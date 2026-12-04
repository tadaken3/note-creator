#!/usr/bin/env bash
# 記事の検査を5本まとめて流す。
#   scripts/check.sh articles/2026-12-04-example/article.md
set -uo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
s="$root/.claude/skills/note-writer/scripts"
f="${1:?article.md のパスを指定してください}"
rc=0
for c in check-note check-phrases check-density check-commas; do
  echo "== $c"
  python3 "$s/$c.py" "$f" || rc=1
done
echo "== check-story（警告だけ）"
python3 "$s/check-story.py" "$f"
echo "== 面白さの判定（緊張と弛緩）は Claude に「この記事を判定して」と頼む"
exit $rc
