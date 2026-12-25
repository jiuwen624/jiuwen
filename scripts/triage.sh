#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

DRY_RUN=0
if [[ "${1:-}" == "--dry-run" ]]; then
  DRY_RUN=1
  shift
fi

if [[ $# -lt 1 ]]; then
  echo "Usage: bash scripts/triage.sh [--dry-run] <path-to-file>" >&2
  exit 1
fi

INPUT_FILE="$1"
if [[ ! -f "$INPUT_FILE" ]]; then
  echo "ERROR: File not found: $INPUT_FILE" >&2
  exit 1
fi

# Load local .env safely without printing secrets
if [[ -z "${GEMINI_TRIAGE_API_KEY:-}" && -z "${GEMINI_DECISION_API_KEY:-}" && -z "${GEMINI_API_KEY:-}" && -f "${REPO_ROOT}/.env" ]]; then
  set -a
  # shellcheck disable=SC1091
  source "${REPO_ROOT}/.env"
  set +a
fi

API_KEY="${GEMINI_TRIAGE_API_KEY:-${GEMINI_DECISION_API_KEY:-${GEMINI_API_KEY:-}}}"

python3 - "$INPUT_FILE" "$DRY_RUN" <<'PY'
import base64
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

input_file = sys.argv[1]
dry_run = sys.argv[2] == "1"
model_name = os.environ.get("GEMINI_DECISION_MODEL", "gemini-decision-1")
endpoint = "https://generativelanguage.googleapis.com/v1beta/decisions"
api_key = (
    os.environ.get("GEMINI_TRIAGE_API_KEY")
    or os.environ.get("GEMINI_DECISION_API_KEY")
    or os.environ.get("GEMINI_API_KEY")
    or ""
)

MAX_TEXT_CHARS = 4500
MAX_MINI_PDF_BYTES = 15 * 1024 * 1024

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


def get_pdf_pages(path: str) -> int:
    try:
        out = subprocess.check_output(
            ["pdfinfo", path], stderr=subprocess.DEVNULL, timeout=15
        ).decode("utf-8", errors="replace")
        m = re.search(r"Pages:\s+(\d+)", out)
        return int(m.group(1)) if m else 0
    except Exception:
        return 0


def build_input(path: str):
    base = os.path.basename(path)
    lower = path.lower()
    if lower.endswith(".pdf"):
        pages = get_pdf_pages(path)
        try:
            raw_txt = subprocess.check_output(
                ["pdftotext", path, "-"], stderr=subprocess.DEVNULL, timeout=25
            ).decode("utf-8", errors="replace")
        except Exception:
            raw_txt = ""
        stripped = raw_txt.strip()
        if len(stripped) >= 40:
            return f"Filename: {base}\n\n{stripped[:MAX_TEXT_CHARS]}", "text", pages, len(stripped)

        # Scanned / image-only PDF fallback: inline first min(5, pages) pages
        end_page = min(5, pages) if pages > 0 else 5
        try:
            with tempfile.TemporaryDirectory() as td:
                subprocess.check_call(
                    ["pdfseparate", "-f", "1", "-l", str(end_page), path, os.path.join(td, "p-%d.pdf")],
                    stderr=subprocess.DEVNULL,
                    timeout=30,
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
                            timeout=30,
                        )
                    if os.path.getsize(mini) <= MAX_MINI_PDF_BYTES:
                        b64 = base64.b64encode(open(mini, "rb").read()).decode("utf-8")
                        return (
                            [
                                {"type": "text", "text": f"Filename: {base}"},
                                {"type": "document", "data": b64, "mime_type": "application/pdf"},
                            ],
                            "pdf_5page",
                            pages,
                            len(stripped),
                        )
        except Exception:
            pass
        return f"Filename: {base}", "filename_fallback", pages, len(stripped)

    with open(path, "r", encoding="utf-8", errors="replace") as f:
        txt = f.read(MAX_TEXT_CHARS)
    return f"Filename: {base}\n\n{txt}", "text", 0, len(txt.strip())


inp, input_mode, pages, raw_chars = build_input(input_file)
payload = {"model": model_name, "input": inp, "questions": QUESTIONS}

if dry_run:
    print(f"[DRY-RUN] Endpoint: {endpoint}")
    print(f"[DRY-RUN] Model: {model_name}")
    print(json.dumps({
        "file": input_file,
        "input_mode": input_mode,
        "pages": pages,
        "raw_text_chars": raw_chars,
        "question_keys": list(QUESTIONS.keys()),
        "domains": list(DOMAIN_CRITERIA.keys()),
        "templates": list(TEMPLATE_CRITERIA.keys()),
        "verdict": "INCLUDE",
    }, ensure_ascii=False, indent=2))
    sys.exit(0)

if not api_key:
    print("ERROR: GEMINI_TRIAGE_API_KEY / GEMINI_DECISION_API_KEY / GEMINI_API_KEY is not set.", file=sys.stderr)
    sys.exit(1)

req = urllib.request.Request(
    endpoint,
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
    method="POST",
)
try:
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
except urllib.error.HTTPError as e:
    body = e.read().decode("utf-8", errors="replace")
    print(f"ERROR: Decisions API returned HTTP {e.code}\n{body}", file=sys.stderr)
    sys.exit(1)

answers = data.get("answers", {})
dom = answers.get("domain", {})
tpl = answers.get("card_template", {})
core = answers.get("is_core_swine_disease", {})
core_prob = float(core.get("noul", 0.0))
priority = "P0" if core_prob >= 0.80 else ("P1" if core_prob >= 0.40 else "P2")

out = {
    "file": input_file,
    "model": model_name,
    "verdict": "INCLUDE",
    "domain": dom.get("choice"),
    "domain_confidence": round(float(dom.get("confidence", 0.0)), 4),
    "card_template": tpl.get("choice"),
    "template_confidence": round(float(tpl.get("confidence", 0.0)), 4),
    "is_core_swine_disease": round(core_prob, 4),
    "priority": priority,
    "input_mode": input_mode,
    "pages": pages,
    "raw_text_chars": raw_chars,
    "usage": data.get("usage"),
}
print(json.dumps(out, ensure_ascii=False, indent=2))
PY
