#!/usr/bin/env bash
set -euo pipefail

MSG="${1:-Update Q&A pages}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

python3 scripts/audit_qa.py
python3 scripts/build_manifest.py

git add -A
if git diff --cached --quiet; then
  echo "No changes to commit."
  exit 0
fi

git commit -m "$MSG"
git push origin main
