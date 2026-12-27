#!/usr/bin/env bash
# Commit the given files if they changed, and push.
# Several workflows can push in the same second, so a refused push is tried again.
# Usage: scripts/commit_and_push.sh "message" file...
set -euo pipefail

message=$1
shift
git add -A -- "$@"
if git diff --cached --quiet; then
  echo "Nothing changed."
  exit 0
fi
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git commit --quiet --message "$message"

for attempt in 1 2 3 4 5; do
  if git pull --quiet --rebase origin main && git push --quiet origin HEAD:main; then
    echo "Pushed on attempt $attempt."
    exit 0
  fi
  git rebase --abort 2>/dev/null || true
  sleep $((attempt * 3 + RANDOM % 5))
done
echo "Could not push after 5 attempts." >&2
exit 1
