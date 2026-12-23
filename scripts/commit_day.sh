#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if [ $# -lt 1 ]; then
  echo "Usage: $0 <day> [message]"
  echo "Example: $0 1 'USB overview'"
  exit 1
fi

day="$1"
shift
msg="${*:-study notes and lab}"
day3=$(printf "%03d" "$day")

python3 scripts/mark_progress.py "$day"

git add -A
if git diff --cached --quiet; then
  echo "No changes to commit."
  exit 0
fi

git commit -m "day-${day3}: ${msg}"

if git remote get-url origin >/dev/null 2>&1; then
  if git push -u origin HEAD; then
    echo "Pushed."
  else
    echo "Committed locally, but push failed. Fix remote/auth and run: git push -u origin HEAD"
  fi
else
  echo "No origin remote. Create a GitHub repo and run:"
  echo "  git remote add origin https://github.com/<you>/<repo>.git"
  echo "  git push -u origin HEAD"
fi
