#!/usr/bin/env python3
"""Resumable full-inclusion 8-domain x 3-template classifier using gemini-decision-1.

- Never skips authoritative veterinary materials (verdict is always INCLUDE).
- Scanned/image-only PDFs (<40 extracted chars) inline up to first 5 pages as PDF.
- Respects 50k input tokens/min account rate limit via rolling 60s budget (40k TPM).
- Outputs knowledge/raw/catalog_2025_leman.json and knowledge/CATALOG.md.
"""

import base64
import collections
import concurrent.futures
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request

ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/decisions"
MODEL = os.environ.get("GEMINI_DECISION_MODEL", "gemini-decision-1")
API_KEY = (
    os.environ.get("GEMINI_TRIAGE_API_KEY")
    or os.environ.get("GEMINI_DECISION_API_KEY")
    or os.environ.get("GEMINI_API_KEY")
    or ""
)

INBOX_DIR = "inbox"
ARCHIVE_DIR = "archive"
OUT_JSON = "knowledge/raw/catalog_2025_leman.json"
OUT_MD = "knowledge/CATALOG.md"
DEDUP_JSON = "knowledge/raw/dedup_report_2025_leman.json"

MAX_WORKERS = 2
MAX_TEXT_CHARS = 4500
MAX_MINI_PDF_BYTES = 15 * 1024 * 1024
TPM_LIMIT = 40000
WINDOW_SECONDS = 60.0
CHECKPOINT_EVERY = 15

DOMAIN_LABELS = {
    "disease_clinical": "临床疫病与防控",
    "diagnostics_surveillance": "诊断检测与监测",
    "biosecurity_air_filtration": "生物安全与空气过滤",
    "nutrition_metabolism": "营养饲料与炎症代谢",
    "reproduction_gilt_sow": "繁殖管理与后备母猪",
    "production_environment": "生产批次与环控",
    "economics_industry_ai": "疾病经济、产业与AI",
    "talent_training_breeding": "育种遗传与人才培养",
}

DOMAIN_CRITERIA = {
    "disease_clinical": "Specific swine infectious/parasitic diseases, etiology, clinical signs, necropsy, vaccines, clinical control or eradication (ASF, PRRS, PED, PCV, PRV, FMD, CSF, M. hyopneumoniae, APP, ileitis, influenza, rotavirus, coccidiosis, emerging diseases).",
    "diagnostics_surveillance": "Laboratory testing methods, PCR, ELISA, serology, sampling protocols (TOSc, oral/testicular fluids), monitoring/surveillance systems, remote pathology, diagnostic data workflows.",
    "biosecurity_air_filtration": "Internal/external biosecurity systems, air filtration engineering/filters, disinfection/inactivation, multi-story farm biosecurity, gilt entry/culling biosecurity.",
    "nutrition_metabolism": "Swine nutrition, feed formulation, low-protein/low-soybean diets, amino acids, fatty acids, dietary fiber, mycotoxins, antibiotic alternatives, gut health, inflammatory/metabolic physiology.",
    "reproduction_gilt_sow": "Sow & gilt reproduction physiology, gilt selection/acclimation, backfat/NPD/PSY, estrus/AI/hormones, peripartum/metritis, sow mortality and longevity.",
    "production_environment": "Batch/multi-week production management, environmental control, ventilation, grow-finish/post-weaning survival, marketing, farm SOP execution.",
    "economics_industry_ai": "Swine production economics, disease cost/ROI models, pig cycle/value chain, sustainability, capital/asset-light models, big data, algorithms, AI applications.",
    "talent_training_breeding": "Swine genetics/breeding, local breed conservation, veterinary specialty training, farm leadership culture, staff retention and education.",
}

TEMPLATE_LABELS = {
    "clinical_disease": "临床疾病卡",
    "mechanism_science": "机制科研卡",
    "field_sop_case": "实战 SOP/管理卡",
}

TEMPLATE_CRITERIA = {
    "clinical_disease": "Pathogen-centered clinical disease card (symptoms, necropsy/lesions, differential diagnosis, lab testing, clinical control & regulatory boundary).",
    "mechanism_science": "Scientific mechanism / research card (physiological/immunological pathways, nutrition/metabolism trials, vaccine/diagnostic R&D data).",
    "field_sop_case": "Field practice / SOP / management / economics card (farm biosecurity/elimination case study, batch/reproduction SOP, economic/ROI model, industry/talent strategy).",
}

QUESTIONS = {
    "domain": {
        "type": "choice",
        "instructions": "Classify this authoritative swine veterinary/production document into the single best primary domain.",
        "criteria": DOMAIN_CRITERIA,
    },
    "card_template": {
        "type": "choice",
        "instructions": "Pick the best knowledge-card template for distilling this authoritative document.",
        "criteria": TEMPLATE_CRITERIA,
    },
    "is_core_swine_disease": {
        "type": "noul",
        "instructions": "Does this document primarily focus on major clinical swine diseases (ASF, PRRS, PED, PRV, PCV, FMD, CSF, SIV, APP, Mycoplasma, ileitis, rotavirus, emerging swine pathogens) or their direct clinical diagnosis/eradication?",
    },
}


class RollingTokenLimiter:
    """Thread-safe rolling 60-second input-token budget limiter."""

    def __init__(self, tpm_limit: int, window_s: float = 60.0) -> None:
        self.tpm_limit = tpm_limit
        self.window_s = window_s
        self.events: collections.deque[tuple[float, int]] = collections.deque()
        self.lock = threading.Lock()

    def _prune(self, now: float) -> int:
        cutoff = now - self.window_s
        while self.events and self.events[0][0] <= cutoff:
            self.events.popleft()
        return sum(tok for _, tok in self.events)

    def acquire(self, est_tokens: int) -> None:
        est = max(200, est_tokens)
        while True:
            with self.lock:
                now = time.monotonic()
                used = self._prune(now)
                if used + est <= self.tpm_limit or not self.events:
                    self.events.append((now, est))
                    return
                sleep_for = max(0.5, (self.events[0][0] + self.window_s) - now + 0.3)
            time.sleep(min(sleep_for, 10.0))

    def record_actual(self, est_tokens: int, actual_tokens: int) -> None:
        diff = actual_tokens - est_tokens
        if diff <= 0:
            return
        with self.lock:
            self.events.append((time.monotonic(), diff))


LIMITER = RollingTokenLimiter(TPM_LIMIT, WINDOW_SECONDS)


def get_pdf_pages(path: str) -> int:
    try:
        out = subprocess.check_output(
            ["pdfinfo", path], stderr=subprocess.DEVNULL, timeout=15
        ).decode("utf-8", errors="replace")
        m = re.search(r"Pages:\s+(\d+)", out)
        return int(m.group(1)) if m else 0
    except Exception:
        return 0


def build_input(path: str) -> tuple[object, str, int, int, int]:
    """Returns (input_payload, input_mode, pages, raw_text_chars, est_tokens)."""
    base = os.path.basename(path)
    pages = get_pdf_pages(path) if path.lower().endswith(".pdf") else 0
    if path.lower().endswith(".pdf"):
        try:
            raw_txt = subprocess.check_output(
                ["pdftotext", path, "-"], stderr=subprocess.DEVNULL, timeout=25
            ).decode("utf-8", errors="replace")
        except Exception:
            raw_txt = ""
        stripped = raw_txt.strip()
        if len(stripped) >= 40:
            snippet = stripped[:MAX_TEXT_CHARS]
            # Conservative token estimate (~1.0 token per char for CJK+EN mixed prompt overhead)
            est = 650 + min(3000, int(len(snippet) * 0.65))
            return f"Filename: {base}\n\n{snippet}", "text", pages, len(stripped), est

        # Scanned / image-only PDF fallback: inline first min(5, pages) pages
        end_page = min(5, pages) if pages > 0 else 5
        try:
            with tempfile.TemporaryDirectory() as td:
                subprocess.check_call(
                    ["pdfseparate", "-f", "1", "-l", str(end_page), path, os.path.join(td, "p-%d.pdf")],
                    stderr=subprocess.DEVNULL,
                    timeout=35,
                )
                parts = sorted(
                    (os.path.join(td, fn) for fn in os.listdir(td) if fn.endswith(".pdf")),
                    key=lambda p: int(re.search(r"p-(\d+)\.pdf$", p).group(1)),
                )
                if parts:
                    mini = os.path.join(td, "mini.pdf")
                    if len(parts) == 1:
                        mini = parts[0]
                    else:
                        subprocess.check_call(
                            ["pdfunite", *parts, mini],
                            stderr=subprocess.DEVNULL,
                            timeout=35,
                        )
                    if os.path.getsize(mini) <= MAX_MINI_PDF_BYTES:
                        b64 = base64.b64encode(open(mini, "rb").read()).decode("utf-8")
                        est = 900 + end_page * 600
                        return (
                            [
                                {"type": "text", "text": f"Filename: {base}"},
                                {"type": "document", "data": b64, "mime_type": "application/pdf"},
                            ],
                            "pdf_5page",
                            pages,
                            len(stripped),
                            est,
                        )
        except Exception:
            pass
        return f"Filename: {base}", "filename_fallback", pages, len(stripped), 700

    with open(path, "r", encoding="utf-8", errors="replace") as f:
        txt = f.read(MAX_TEXT_CHARS)
    return f"Filename: {base}\n\n{txt}", "text", 0, len(txt.strip()), 650 + int(len(txt) * 0.65)


def call_decisions_api(inp: object, est_tokens: int) -> dict:
    payload = json.dumps(
        {"model": MODEL, "input": inp, "questions": QUESTIONS}
    ).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": API_KEY,
        },
        method="POST",
    )
    last_err = None
    for attempt in range(6):
        LIMITER.acquire(est_tokens)
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                usage = data.get("usage") or {}
                actual_in = int(usage.get("total_input_tokens", est_tokens))
                LIMITER.record_actual(est_tokens, actual_in)
                return data
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")[:300]
            last_err = f"HTTP {e.code}: {body}"
            if e.code == 429:
                time.sleep(20 * (attempt + 1))
                continue
            if e.code in (500, 502, 503, 504):
                time.sleep(4 * (2 ** attempt))
                continue
            raise RuntimeError(last_err)
        except Exception as e:
            last_err = str(e)
            time.sleep(3 * (2 ** attempt))
    raise RuntimeError(f"Failed after retries: {last_err}")


def classify(path: str) -> dict:
    rel = os.path.relpath(path, ".")
    size_mb = round(os.path.getsize(path) / (1024 * 1024), 2)
    inp, input_mode, pages, raw_chars, est_tokens = build_input(path)
    try:
        data = call_decisions_api(inp, est_tokens)
    except Exception as exc:
        return {
            "file": rel,
            "size_mb": size_mb,
            "pages": pages,
            "raw_text_chars": raw_chars,
            "input_mode": input_mode,
            "verdict": "ERROR",
            "error": str(exc),
            "input_tokens": 0,
            "output_tokens": 0,
        }

    answers = data.get("answers", {})
    dom = answers.get("domain", {})
    tpl = answers.get("card_template", {})
    core = answers.get("is_core_swine_disease", {})
    core_prob = float(core.get("noul", 0.0))
    priority = "P0" if core_prob >= 0.80 else ("P1" if core_prob >= 0.40 else "P2")
    usage = data.get("usage") or {}

    return {
        "file": rel,
        "size_mb": size_mb,
        "pages": pages,
        "raw_text_chars": raw_chars,
        "input_mode": input_mode,
        "verdict": "INCLUDE",
        "domain": dom.get("choice", "economics_industry_ai"),
        "domain_confidence": round(float(dom.get("confidence", 0.0)), 4),
        "card_template": tpl.get("choice", "field_sop_case"),
        "template_confidence": round(float(tpl.get("confidence", 0.0)), 4),
        "is_core_swine_disease": round(core_prob, 4),
        "priority": priority,
        "input_tokens": int(usage.get("total_input_tokens", 0)),
        "output_tokens": int(usage.get("total_output_tokens", 0)),
    }


def write_catalog_md(summary: dict) -> None:
    items = [x for x in summary["items"] if x.get("verdict") == "INCLUDE"]
    dedup_removed = 0
    dedup_mb = 0.0
    if os.path.isfile(DEDUP_JSON):
        dd = json.load(open(DEDUP_JSON, "r", encoding="utf-8"))
        dedup_removed = dd.get("total_removed", 0)
        dedup_mb = dd.get("total_mb_freed", 0.0)
    archive_count = 0
    if os.path.isdir(ARCHIVE_DIR):
        archive_count = sum(
            1 for dp, _, fns in os.walk(ARCHIVE_DIR) for fn in fns if fn != ".gitkeep"
        )
    card_count = 0
    if os.path.isdir("knowledge/cards"):
        card_count = sum(
            1 for dp, _, fns in os.walk("knowledge/cards") for fn in fns if fn.endswith(".md")
        )

    lines = [
        "# 猪病与养猪兽医权威资料总索引 (`knowledge/CATALOG.md`)",
        "",
        "> **策略**：权威资料 **100% 全收录（零 `SKIP`）**，仅移除经核验的重复文件；`P0/P1/P2` 仅用于排定精加工顺序。",
        "",
        "## 一、总体概览",
        f"- **待精加工唯一资料（`inbox/`）**：`{len(items)}` 份（`ERROR`: `{summary['counts'].get('ERROR', 0)}`）",
        f"- **已归档并建卡（`archive/`）**：`{archive_count}` 份（已生成 `{card_count}` 张知识卡，详见 `knowledge/cards/` 与 `knowledge/quizzes/`）",
        f"- **已移除重复文件**：`{dedup_removed}` 份（释放 `{dedup_mb:.2f} MB`，详见 [`dedup_report_2025_leman.json`](raw/dedup_report_2025_leman.json)）",
        f"- **分类模型与消耗**：`{summary['model']}` ｜ Input `{summary['total_input_tokens']:,}` tokens ｜ **Output `{summary['total_output_tokens']}` tokens**",
        "",
        "## 二、8 大领域 × 优先级 × 扫描件分布",
        "",
        "| 领域目录 (`<domain>`) | 中文名称 | 总数 | P0（核心疫病） | P1 | P2 | 扫描件 (`pdf_5page`) |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for dom in DOMAIN_LABELS:
        grp = [x for x in items if x["domain"] == dom]
        p0 = sum(1 for x in grp if x["priority"] == "P0")
        p1 = sum(1 for x in grp if x["priority"] == "P1")
        p2 = sum(1 for x in grp if x["priority"] == "P2")
        sc = sum(1 for x in grp if x["input_mode"] == "pdf_5page")
        lines.append(f"| `{dom}` | {DOMAIN_LABELS[dom]} | {len(grp)} | {p0} | {p1} | {p2} | {sc} |")

    lines.extend([
        "",
        "## 三、3 类知识卡模板分布",
        "",
        "| 模板 (`card_template`) | 中文名称 | 数量 |",
        "| :--- | :--- | ---: |",
    ])
    for tpl, label in TEMPLATE_LABELS.items():
        cnt = sum(1 for x in items if x["card_template"] == tpl)
        lines.append(f"| `{tpl}` | {label} | {cnt} |")

    lines.extend(["", "## 四、全量分类明细（按领域与优先级排序）", ""])
    prio_rank = {"P0": 0, "P1": 1, "P2": 2}
    for dom, label in DOMAIN_LABELS.items():
        grp = sorted(
            [x for x in items if x["domain"] == dom],
            key=lambda r: (prio_rank.get(r["priority"], 9), -r.get("is_core_swine_disease", 0), r["file"]),
        )
        if not grp:
            continue
        lines.append(f"### `{dom}` — {label}（{len(grp)} 份）")
        lines.append("")
        lines.append("| 优先级 | 模板 | 页数 | 输入模式 | 置信度 | 文件 |")
        lines.append("| :---: | :--- | ---: | :--- | ---: | :--- |")
        for x in grp:
            base = os.path.basename(x["file"]).replace("|", "\\|")
            lines.append(
                f"| {x['priority']} | `{x['card_template']}` | {x['pages']} | `{x['input_mode']}` | {x['domain_confidence']:.2f} | `{base}` |"
            )
        lines.append("")

    os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")


def build_summary(results: list[dict]) -> dict:
    counts: dict[str, int] = {}
    by_domain: dict[str, int] = {}
    by_template: dict[str, int] = {}
    by_priority: dict[str, int] = {}
    by_mode: dict[str, int] = {}
    in_tok = 0
    out_tok = 0
    for r in results:
        v = r["verdict"]
        counts[v] = counts.get(v, 0) + 1
        in_tok += r.get("input_tokens", 0)
        out_tok += r.get("output_tokens", 0)
        if v == "INCLUDE":
            by_domain[r["domain"]] = by_domain.get(r["domain"], 0) + 1
            by_template[r["card_template"]] = by_template.get(r["card_template"], 0) + 1
            by_priority[r["priority"]] = by_priority.get(r["priority"], 0) + 1
            by_mode[r["input_mode"]] = by_mode.get(r["input_mode"], 0) + 1
    prio_rank = {"P0": 0, "P1": 1, "P2": 2}
    return {
        "model": MODEL,
        "policy": "full_inclusion_dedup_only",
        "total_files": len(results),
        "counts": counts,
        "by_domain": by_domain,
        "by_template": by_template,
        "by_priority": by_priority,
        "by_input_mode": by_mode,
        "total_input_tokens": in_tok,
        "total_output_tokens": out_tok,
        "items": sorted(
            results,
            key=lambda x: (
                0 if x.get("verdict") == "INCLUDE" else 1,
                x.get("domain", ""),
                prio_rank.get(x.get("priority", "P2"), 9),
                -x.get("is_core_swine_disease", 0),
                x["file"],
            ),
        ),
    }


def main() -> None:
    if not API_KEY:
        print("ERROR: Missing GEMINI_TRIAGE_API_KEY", file=sys.stderr)
        sys.exit(1)

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    current_files = sorted(
        os.path.relpath(os.path.join(dp, fn), ".")
        for dp, _, fns in os.walk(INBOX_DIR)
        for fn in sorted(fns)
        if fn != ".gitkeep"
    )
    current_set = set(current_files)

    existing: dict[str, dict] = {}
    if os.path.exists(OUT_JSON):
        with open(OUT_JSON, "r", encoding="utf-8") as f:
            prev = json.load(f)
            for item in prev.get("items", []):
                if item.get("verdict") == "INCLUDE" and item["file"] in current_set:
                    existing[item["file"]] = item

    targets = [p for p in current_files if p not in existing]
    print(f"Inbox files: {len(current_files)}, Cached: {len(existing)}, To classify: {len(targets)}", flush=True)

    lock = threading.Lock()
    results = list(existing.values())
    done = 0

    def save_checkpoint() -> dict:
        summary = build_summary(results)
        tmp = OUT_JSON + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
        os.replace(tmp, OUT_JSON)
        return summary

    if targets:
        with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
            futs = {ex.submit(classify, p): p for p in targets}
            for fut in concurrent.futures.as_completed(futs):
                res = fut.result()
                with lock:
                    results.append(res)
                    done += 1
                    if done % CHECKPOINT_EVERY == 0 or done == len(targets):
                        save_checkpoint()
                        print(f"Progress: {done}/{len(targets)} (last={res['verdict']} {res.get('domain','')})", flush=True)

    final = save_checkpoint()
    write_catalog_md(final)
    print("DONE:", json.dumps({
        k: final[k] for k in ("model", "total_files", "counts", "by_domain", "by_template", "by_priority", "by_input_mode", "total_input_tokens", "total_output_tokens")
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
