#!/usr/bin/env bash
set -euo pipefail
shopt -s nullglob

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

ERRORS=0

fail() {
  echo "BLOCKED: $1" >&2
  ERRORS=$((ERRORS + 1))
}

# 1. Secret leak scan across knowledge/ and .agents/
if grep -rnE 'AIzaSy[0-9A-Za-z_-]{20,}|GEMINI_API_KEY=[0-9A-Za-z_-]{10,}' \
  "${REPO_ROOT}/knowledge" "${REPO_ROOT}/.agents" 2>/dev/null; then
  fail "检测到疑似 API Key 泄露，已阻断。"
fi

# 2. Validate knowledge cards
for f in "${REPO_ROOT}"/knowledge/cards/*.md; do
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
    fail "${rel} 缺少横向鉴别诊断 Markdown 表格"
  fi
done

# 3. Validate quizzes
for f in "${REPO_ROOT}"/knowledge/quizzes/*.md; do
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
done

if [[ "$ERRORS" -gt 0 ]]; then
  echo "GUARD FAILED (${ERRORS} error(s))" >&2
  exit 2
fi

echo "GUARD PASS"
