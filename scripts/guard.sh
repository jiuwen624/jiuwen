#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

ERRORS=0

fail() {
  echo "BLOCKED: $1" >&2
  ERRORS=$((ERRORS + 1))
}

# 1. Secret leak scan across knowledge/ and .agents/
if grep -rnE 'AIzaSy[0-9A-Za-z_-]{20,}|AQ\.[0-9A-Za-z_-]{20,}|GEMINI_(TRIAGE_|DECISION_)?API_KEY=[0-9A-Za-z._-]{10,}' \
  "${REPO_ROOT}/knowledge" "${REPO_ROOT}/.agents" 2>/dev/null; then
  fail "检测到疑似 API Key 泄露，已阻断。"
fi

# 2. Recursively validate knowledge cards across all domain subdirectories
if [[ -d "${REPO_ROOT}/knowledge/cards" ]]; then
  while IFS= read -r -d '' f; do
    rel="${f#"${REPO_ROOT}/"}"
    if [[ ! -s "$f" ]]; then
      fail "${rel} 为空文件"
      continue
    fi

    if ! grep -qE "来源|出处|原文" "$f"; then
      fail "${rel} 缺少原文来源标注（需含“来源/出处/原文”）"
    fi

    if grep -qE "mg/kg|停药期|剂量|处方|给药|非洲猪瘟|口蹄疫|猪瘟" "$f" \
      && ! grep -qE "执业兽医|官方规范" "$f"; then
      fail "${rel} 涉及用药参数或重大动物疫病，但缺少“执业兽医/官方规范”合规提示"
    fi

    if ! grep -qE '\|[[:space:]]*:?-+:?[[:space:]]*\|' "$f"; then
      fail "${rel} 缺少横向对比 Markdown 表格"
    fi
  done < <(find "${REPO_ROOT}/knowledge/cards" -type f -name '*.md' -print0 | sort -z)
fi

# 3. Recursively validate quizzes across all domain subdirectories
if [[ -d "${REPO_ROOT}/knowledge/quizzes" ]]; then
  while IFS= read -r -d '' f; do
    rel="${f#"${REPO_ROOT}/"}"
    if [[ ! -s "$f" ]]; then
      fail "${rel} 为空文件"
      continue
    fi

    if ! grep -qE "原文|依据|解析|来源" "$f"; then
      fail "${rel} 缺少题目解析或原文依据"
    fi

    if grep -qE "mg/kg|停药期|剂量|处方|给药|非洲猪瘟|口蹄疫|猪瘟" "$f" \
      && ! grep -qE "执业兽医|官方规范" "$f"; then
      fail "${rel} 涉及用药参数或重大动物疫病，但缺少“执业兽医/官方规范”合规提示"
    fi
  done < <(find "${REPO_ROOT}/knowledge/quizzes" -type f -name '*.md' -print0 | sort -z)
fi

if [[ "$ERRORS" -gt 0 ]]; then
  echo "GUARD FAILED (${ERRORS} error(s))" >&2
  exit 2
fi

echo "GUARD PASS"
