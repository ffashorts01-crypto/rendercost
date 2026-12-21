#!/usr/bin/env bash
# Usage: ci_issue.sh <label> "<title>" <body-file>   -> create the issue or update the open one (comment only when HASH changed)
#        ci_issue.sh --close <label>                  -> close the open issue for that label (if any)
# Needs: GH_TOKEN, GITHUB_REPOSITORY (set by GitHub Actions), gh CLI.
set -uo pipefail
if [ "${1:-}" = "--close" ]; then
  label="$2"
  n=$(gh issue list --label "$label" --state open --json number --jq '.[0].number // empty' 2>/dev/null)
  [ -n "$n" ] && gh issue close "$n" --comment "Resolved: the latest run is healthy. Closing automatically." || echo "no open $label issue"
  exit 0
fi
label="$1"; title="$2"; body="$3"; hash="${HASH:-none}"
gh label create "$label" --force --color D93F0B --description "Opened automatically by GitHub Actions" >/dev/null 2>&1 || true
printf '\n<!-- hash:%s -->\n' "$hash" >> "$body"
n=$(gh issue list --label "$label" --state open --json number --jq '.[0].number // empty')
if [ -n "$n" ]; then
  old=$(gh issue view "$n" --json body --jq .body | grep -o 'hash:[a-zA-Z0-9]*' | head -1 || true)
  gh issue edit "$n" --body-file "$body"
  if [ "$old" != "hash:$hash" ] && [ "$label" != "site-health" ]; then
    gh issue comment "$n" --body "The set of affected sources changed. See the updated description."
  fi
  echo "updated issue #$n"
else
  gh issue create --title "$title" --label "$label" --body-file "$body"
fi
