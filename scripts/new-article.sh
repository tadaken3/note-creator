#!/usr/bin/env bash
# 新しい記事のフォルダを作る。
#   scripts/new-article.sh スラッグ        例: scripts/new-article.sh sauna-driven-dev
set -euo pipefail
cd "$(dirname "$0")/.."
slug="${1:?スラッグを指定してください（例: sauna-driven-dev）}"
dir="articles/$(date +%F)-${slug}"
if [ -e "$dir" ]; then
  echo "すでにあります: $dir" >&2
  exit 1
fi
cp -r articles/_template "$dir"
echo "作りました: $dir"
echo "  $dir/brief.md   ネタと筋書き"
echo "  $dir/article.md 本文"
