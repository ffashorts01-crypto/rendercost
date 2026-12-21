#!/usr/bin/env bash
# Commit snapshot diffs (pending price snapshots / new baselines) to a bot branch and open or update ONE review PR.
# Never merges. Never touches data/*.json or data/seed_*.py. Falls back to an Issue if Actions may not create PRs.
set -uo pipefail
BR="collector/pending"
git config user.name "rendercost-collector[bot]"
git config user.email "rendercost-collector@users.noreply.github.com"
git checkout -B "$BR"
git add snapshots/text
if git diff --cached --quiet; then
  echo "No snapshot diff to review (signals only)."
  if [ "${N_SIGNAL:-0}" != "0" ]; then
    gh label create collector-signal --force --color FBCA04 >/dev/null 2>&1 || true
    HASH="$(date -u +%F)" bash scripts/ci_issue.sh collector-signal "Collector: shutdown or cutback signal needs review" pr_body.md
  fi
  exit 0
fi
git commit -q -m "Collector: price page changes $(date -u +%F)"
git push --force origin "$BR"
gh label create price-review --force --color 1F5EFF --description "Collector found changed price pages" >/dev/null 2>&1 || true
existing=$(gh pr list --head "$BR" --state open --json number --jq '.[0].number // empty')
if [ -n "$existing" ]; then
  gh pr edit "$existing" --body-file pr_body.md
  gh pr comment "$existing" --body "Collector run $(date -u +%F): branch updated with the latest snapshots."
  echo "updated PR #$existing"
elif gh pr create --base main --head "$BR" --title "Price page changes detected ($(date -u +%F)) - review required" --body-file pr_body.md --label price-review; then
  echo "PR created"
else
  echo "PR creation not permitted; opening an Issue with the compare link instead."
  gh label create collector-changes --force --color 1F5EFF >/dev/null 2>&1 || true
  { cat pr_body.md; echo; echo "Branch: https://github.com/$GITHUB_REPOSITORY/compare/main...$BR?expand=1 (open the PR from here)."; echo "Owner action: Settings > Actions > General > allow GitHub Actions to create pull requests."; } > pr_issue.md
  HASH="$(date -u +%F)" bash scripts/ci_issue.sh collector-changes "Collector: price page changes need review" pr_issue.md
fi
