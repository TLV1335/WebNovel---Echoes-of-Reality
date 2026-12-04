#!/usr/bin/env bash
# Wrapper calling jcode via omniroute in ultra-compact mode with automatic fallback.
set -euo pipefail

NOVEL_ROOT="/mnt/E/Study/Syllabus/Orther/Something Special/Novel"
PROMPT="${1:-}"
INCLUDE_DRAFTS="${2:-no}"

if [[ -z "$PROMPT" ]]; then
  echo "Usage: $0 \"<query_or_instruction>\" [include_drafts: no|yes]" >&2
  exit 1
fi

DRAFT_RULE="CHI doc cac chuong chinh thuc (bo qua thu muc _drafts/)."
if [[ "$INCLUDE_DRAFTS" == "yes" ]]; then
  DRAFT_RULE="Duoc phep doc ca thu muc _drafts/ theo yeu cau."
fi

FULL_PROMPT="$DRAFT_RULE Tra loi SIEU NGAN trong toi da 5 gach dau dong (duoi 150 chu), kem ten file va so dong cu the. Khong trich dan nguyen van dai dong. Yeu cau: $PROMPT"

MODELS=("auto/best-fast" "auto/best-reasoning" "auto/best-coding")

for MODEL in "${MODELS[@]}"; do
  if OUTPUT=$(jcode run -C "$NOVEL_ROOT" --provider openai-compatible -m "$MODEL" "$FULL_PROMPT" 2>&1); then
    echo "[jcode:$MODEL]"
    echo "$OUTPUT"
    exit 0
  fi
  if echo "$OUTPUT" | grep -qiE "high demand|rate limit|429|503|timeout"; then
    continue
  fi
  echo "$OUTPUT" >&2
  exit 1
done

echo "ERROR: All omniroute fallback models failed or are overloaded." >&2
exit 1
