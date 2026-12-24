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
if [[ -z "${GEMINI_API_KEY:-}" && -f "${REPO_ROOT}/.env" ]]; then
  set -a
  # shellcheck disable=SC1091
  source "${REPO_ROOT}/.env"
  set +a
fi

if ! command -v jq >/dev/null 2>&1; then
  echo "ERROR: jq is required. Install with: sudo apt-get install -y jq" >&2
  exit 1
fi

# Extract text (supports plain text/markdown and PDF if pdftotext/pypdf is available)
extract_text() {
  local file="$1"
  local lower
  lower="$(echo "$file" | tr '[:upper:]' '[:lower:]')"
  if [[ "$lower" == *.pdf ]]; then
    if command -v pdftotext >/dev/null 2>&1; then
      pdftotext "$file" - | head -c 12000
    elif python3 -c "import pypdf" >/dev/null 2>&1; then
      python3 - "$file" <<'PY' | head -c 12000
import sys, pypdf
reader = pypdf.PdfReader(sys.argv[1])
print("\n".join((p.extract_text() or "") for p in reader.pages))
PY
    else
      echo "ERROR: PDF detected, but neither pdftotext nor python pypdf is installed." >&2
      echo "Install one via: sudo apt-get install -y poppler-utils  OR  pip install pypdf" >&2
      exit 1
    fi
  else
    head -c 12000 "$file"
  fi
}

CONTENT_JSON="$(extract_text "$INPUT_FILE" | jq -Rs .)"
MODEL_NAME="${GEMINI_DECISION_MODEL:-models/gemini-decision-1}"

PAYLOAD="$(jq -n \
  --arg model "$MODEL_NAME" \
  --argjson input "$CONTENT_JSON" \
  '{
    model: $model,
    input: $input,
    questions: [
      "Does this document contain specific swine clinical symptoms or susceptible age-group patterns?",
      "Does this document contain gross necropsy or pathological lesion findings?",
      "Does this document provide differential diagnosis criteria against similar swine diseases?",
      "Does this document include laboratory diagnosis methods or biosecurity and control protocols?",
      "Is this technical clinical or veterinary material rather than generic marketing fluff?"
    ]
  }')"

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "[DRY-RUN] Endpoint: https://generativelanguage.googleapis.com/v1beta/decisions"
  echo "[DRY-RUN] Model: $MODEL_NAME"
  echo "$PAYLOAD" | jq '{model, questions, input_chars: (.input | length)}'
  exit 0
fi

if [[ -z "${GEMINI_API_KEY:-}" ]]; then
  echo "ERROR: GEMINI_API_KEY is not set. Copy .env.example to .env and fill in your Google AI Studio key." >&2
  exit 1
fi

HTTP_BODY_FILE="$(mktemp)"
trap 'rm -f "$HTTP_BODY_FILE"' EXIT

HTTP_CODE="$(curl -sS -o "$HTTP_BODY_FILE" -w "%{http_code}" \
  -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: ${GEMINI_API_KEY}" \
  -d "$PAYLOAD")"

if [[ "$HTTP_CODE" -lt 200 || "$HTTP_CODE" -ge 300 ]]; then
  echo "ERROR: Decisions API returned HTTP ${HTTP_CODE}" >&2
  cat "$HTTP_BODY_FILE" >&2
  exit 1
fi

# Compute weighted triage score if standard probability array is present; always show raw response
python3 - "$INPUT_FILE" "$HTTP_BODY_FILE" <<'PY'
import json, sys

input_file, body_file = sys.argv[1], sys.argv[2]
with open(body_file, "r", encoding="utf-8") as f:
    data = json.load(f)

weights = [0.25, 0.25, 0.20, 0.15, 0.15]
labels = [
    "clinical_signs",
    "necropsy_lesions",
    "differential_criteria",
    "diagnosis_or_biosecurity",
    "technical_signal",
]

def extract_probs(obj):
    for key in ("decisions", "results", "answers", "scores"):
        arr = obj.get(key)
        if isinstance(arr, list) and len(arr) == len(weights):
            probs = []
            for item in arr:
                if isinstance(item, (int, float)):
                    probs.append(float(item))
                elif isinstance(item, dict):
                    for pkey in ("probability", "yesProbability", "yes_probability", "score", "confidence"):
                        if isinstance(item.get(pkey), (int, float)):
                            probs.append(float(item[pkey]))
                            break
            if len(probs) == len(weights):
                return probs
    return None

probs = extract_probs(data)
if probs is not None:
    weighted = sum(p * w for p, w in zip(probs, weights))
    verdict = "PROCESS" if weighted >= 0.80 else ("MERGE" if weighted >= 0.50 else "SKIP")
    summary = {
        "file": input_file,
        "weighted_score": round(weighted, 4),
        "verdict": verdict,
        "criteria": {k: round(v, 4) for k, v in zip(labels, probs)},
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
else:
    print(json.dumps(data, ensure_ascii=False, indent=2))
PY
