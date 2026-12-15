#!/bin/bash
# Build the site and publish it if anything changed. Safe to run every day, also from a scheduler.
set -euo pipefail
cd "$(dirname "$0")"

python3 build.py

if grep -q '"url": *""' site.json; then
  echo "Not publishing: set \"url\" in site.json first." >&2; exit 1
fi
if grep -rIlE "OpenBot|/Users/|Learner|fully right|Not yet scored" site; then
  echo "Not publishing: private-looking text found in the files above." >&2; exit 1
fi

git add -A
if git diff --cached --quiet; then
  echo "Nothing new to publish."; exit 0
fi
git commit -q -m "Update lessons $(date +%F)"
git push -q -u origin HEAD
echo "Published."
