#!/usr/bin/env python3
"""Resumable zero-output-cost batch triage runner using gemini-decision-1."""

import concurrent.futures
import json
import os
import subprocess
import sys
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
OUT_FILE = "knowledge/raw/triage_2025_leman.json"
MAX_WORKERS = 2
MAX_CHARS = 8000

WEIGHTS = {
    "clinical_signs": 0.25,
    "necropsy_lesions": 0.25,
    "differential_criteria": 0.20,
    "diagnosis_or_biosecurity": 0.15,
    "technical_signal": 0.15,
}

QUESTIONS = {
    "clinical_signs": {
        "type": "noul",
        "instructions": "Does this document contain specific swine clinical symptoms or susceptible age-group patterns?",
    },
    "necropsy_lesions": {
        "type": "noul",
        "instructions": "Does this document contain gross necropsy or pathological lesion findings?",
    },
    "differential_criteria": {
        "type": "noul",
        "instructions": "Does this document provide differential diagnosis criteria against similar swine diseases?",
    },
    "diagnosis_or_biosecurity": {
        "type": "noul",
        "instructions": "Does this document include laboratory diagnosis methods or biosecurity and control protocols?",
    },
    "technical_signal": {
        "type": "noul",
        "instructions": "Is this technical clinical, physiological, or veterinary material rather than generic marketing fluff?",
    },
}


def extract_pdf_text(path: str) -> tuple[str, int]:
    try:
        out = subprocess.check_output(
            ["pdftotext", path, "-"],
            stderr=subprocess.DEVNULL,
            timeout=30,
        ).decode("utf-8", errors="replace")
    except Exception as exc:
        return f"__EXTRACT_ERROR__:{exc}", 0
    return out[:MAX_CHARS], len(out.strip())


def call_decisions_api(text: str) -> dict:
    payload = json.dumps(
        {"model": MODEL, "input": text, "questions": QUESTIONS}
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
        try:
            with urllib.request.urlopen(req, timeout=45) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                time.sleep(1.8)
                return data
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")[:300]
            last_err = f"HTTP {e.code}: {body}"
            if e.code == 429:
                time.sleep(15 * (attempt + 1))
                continue
            if e.code in (500, 502, 503, 504):
                time.sleep(3 * (2 ** attempt))
                continue
            raise RuntimeError(last_err)
        except Exception as e:
            last_err = str(e)
            time.sleep(2 * (2 ** attempt))
    raise RuntimeError(f"Failed after retries: {last_err}")


def classify(path: str) -> dict:
    rel = os.path.relpath(path, ".")
    ext = os.path.splitext(path)[1].lower()
    size_mb = round(os.path.getsize(path) / (1024 * 1024), 2)
    if ext != ".pdf":
        return {
            "file": rel,
            "ext": ext,
            "size_mb": size_mb,
            "verdict": "NON_PDF",
            "input_tokens": 0,
            "output_tokens": 0,
        }
    text, raw_len = extract_pdf_text(path)
    if text.startswith("__EXTRACT_ERROR__:"):
        return {
            "file": rel,
            "ext": ext,
            "size_mb": size_mb,
            "verdict": "ERROR",
            "error": text,
            "input_tokens": 0,
            "output_tokens": 0,
        }
    if raw_len < 40:
        return {
            "file": rel,
            "ext": ext,
            "size_mb": size_mb,
            "raw_text_chars": raw_len,
            "verdict": "IMAGE_ONLY",
            "input_tokens": 0,
            "output_tokens": 0,
        }
    try:
        data = call_decisions_api(text)
    except Exception as exc:
        return {
            "file": rel,
            "ext": ext,
            "size_mb": size_mb,
            "raw_text_chars": raw_len,
            "verdict": "ERROR",
            "error": str(exc),
            "input_tokens": 0,
            "output_tokens": 0,
        }

    answers = data.get("answers", {})
    criteria = {}
    weighted = 0.0
    for k, w in WEIGHTS.items():
        ans = answers.get(k, {})
        prob = float(ans.get("noul", 0.0))
        criteria[k] = round(prob, 4)
        weighted += prob * w

    tech = criteria["technical_signal"]
    if weighted >= 0.80:
        verdict = "PROCESS"
    elif tech >= 0.80:
        verdict = "PROCESS_MECHANISM"
    elif weighted >= 0.50:
        verdict = "MERGE"
    else:
        verdict = "SKIP"

    usage = data.get("usage") or {}
    return {
        "file": rel,
        "ext": ext,
        "size_mb": size_mb,
        "raw_text_chars": raw_len,
        "weighted_score": round(weighted, 4),
        "verdict": verdict,
        "criteria": criteria,
        "input_tokens": int(usage.get("total_input_tokens", 0)),
        "output_tokens": int(usage.get("total_output_tokens", 0)),
    }


def main() -> None:
    if not API_KEY:
        print("ERROR: Missing GEMINI_TRIAGE_API_KEY", file=sys.stderr)
        sys.exit(1)

    os.makedirs(os.path.dirname(OUT_FILE), exist_ok=True)
    existing = {}
    if os.path.exists(OUT_FILE):
        with open(OUT_FILE, "r", encoding="utf-8") as f:
            prev = json.load(f)
            for item in prev.get("items", []):
                if item.get("verdict") != "ERROR":
                    existing[item["file"]] = item

    targets = []
    for dp, _, fns in os.walk(INBOX_DIR):
        for fn in sorted(fns):
            if fn == ".gitkeep":
                continue
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, ".")
            if rel not in existing:
                targets.append(p)

    print(f"Total cached: {len(existing)}, To triage: {len(targets)}", flush=True)
    lock = threading.Lock()
    results = list(existing.values())
    done = 0

    def save_checkpoint() -> None:
        counts = {}
        in_tok = 0
        out_tok = 0
        for r in results:
            v = r["verdict"]
            counts[v] = counts.get(v, 0) + 1
            in_tok += r.get("input_tokens", 0)
            out_tok += r.get("output_tokens", 0)
        summary = {
            "model": MODEL,
            "total_files": len(results),
            "counts": counts,
            "total_input_tokens": in_tok,
            "total_output_tokens": out_tok,
            "items": sorted(results, key=lambda x: (-x.get("weighted_score", -1), x["file"])),
        }
        tmp = OUT_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
        os.replace(tmp, OUT_FILE)

    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = {ex.submit(classify, p): p for p in targets}
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            with lock:
                results.append(res)
                done += 1
                if done % 15 == 0 or done == len(targets):
                    save_checkpoint()
                    print(f"Progress: {done}/{len(targets)}", flush=True)

    save_checkpoint()
    with open(OUT_FILE, "r", encoding="utf-8") as f:
        final = json.load(f)
    print("DONE:", json.dumps({k: final[k] for k in ("model", "total_files", "counts", "total_input_tokens", "total_output_tokens")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
