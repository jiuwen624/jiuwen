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
MODEL_NAME="${GEMINI_DECISION_MODEL:-gemini-decision-1}"

PAYLOAD="$(jq -n \
  --arg model "$MODEL_NAME" \
  --argjson input "$CONTENT_JSON" \
  '{
    model: $model,
    input: $input,
    questions: {
      clinical_signs: {
        type: "noul",
        instructions: "Does this document contain specific swine clinical symptoms or susceptible age-group patterns?"
      },
      necropsy_lesions: {
        type: "noul",
        instructions: "Does this document contain gross necropsy or pathological lesion findings?"
      },
      differential_criteria: {
        type: "noul",
        instructions: "Does this document provide differential diagnosis criteria against similar swine diseases?"
      },
      diagnosis_or_biosecurity: {
        type: "noul",
        instructions: "Does this document include laboratory diagnosis methods or biosecurity and control protocols?"
      },
      technical_signal: {
        type: "noul",
        instructions: "Is this technical clinical, physiological, or veterinary material rather than generic marketing fluff?"
      }
    }
  }')"

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "[DRY-RUN] Endpoint: https://generativelanguage.googleapis.com/v1beta/decisions"
  echo "[DRY-RUN] Model: $MODEL_NAME"
  echo "$PAYLOAD" | jq '{model, questions, input_chars: (.input | length)}'
  exit 0
fi

if [[ -z "${API_KEY:-}" ]]; then
  echo "ERROR: GEMINI_API_KEY / GEMINI_DECISION_API_KEY is not set. Copy .env.example to .env and fill in your Google AI Studio key." >&2
  exit 1
fi

HTTP_BODY_FILE="$(mktemp)"
trap 'rm -f "$HTTP_BODY_FILE"' EXIT

HTTP_CODE="$(curl -sS -o "$HTTP_BODY_FILE" -w "%{http_code}" \
  -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: ${API_KEY}" \
  -d "$PAYLOAD")"

if [[ "$HTTP_CODE" -lt 200 || "$HTTP_CODE" -ge 300 ]]; then
  echo "ERROR: Decisions API returned HTTP ${HTTP_CODE}" >&2
  cat "$HTTP_BODY_FILE" >&2
  exit 1
fi

# Compute weighted triage score from NoulAnswer map; fall back to printing raw JSON
python3 - "$INPUT_FILE" "$HTTP_BODY_FILE" <<'PY'
import json, sys

input_file, body_file = sys.argv[1], sys.argv[2]
with open(body_file, "r", encoding="utf-8") as f:
    data = json.load(f)

weights = {
    "clinical_signs": 0.25,
    "necropsy_lesions": 0.25,
    "differential_criteria": 0.20,
    "diagnosis_or_biosecurity": 0.15,
    "technical_signal": 0.15,
}

answers = data.get("answers")
if isinstance(answers, dict) and all(k in answers for k in weights):
    criteria = {}
    weighted = 0.0
    for k, w in weights.items():
        ans = answers[k]
        prob = ans.get("noul") if isinstance(ans, dict) else None
        if not isinstance(prob, (int, float)):
            print(json.dumps(data, ensure_ascii=False, indent=2))
            sys.exit(0)
        criteria[k] = {
            "p_true": round(float(prob), 4),
            "confidence": round(float(ans.get("confidence", max(prob, 1 - prob))), 4),
        }
        weighted += float(prob) * w
    tech_prob = criteria["technical_signal"]["p_true"]
    if weighted >= 0.80:
        verdict = "PROCESS"
    elif tech_prob >= 0.80:
        verdict = "PROCESS_MECHANISM"
    elif weighted >= 0.50:
        verdict = "MERGE"
    else:
        verdict = "SKIP"
    summary = {
        "file": input_file,
        "model": data.get("model", "gemini-decision-1"),
        "weighted_score": round(weighted, 4),
        "verdict": verdict,
        "usage": data.get("usage"),
        "criteria": criteria,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
else:
    print(json.dumps(data, ensure_ascii=False, indent=2))
PY
