#!/bin/sh
# Usage: sh cloud_release/send.sh selftest
#        sh cloud_release/send.sh app  DIR   -> hidden draft, Kuruchi taps Publish
#        sh cloud_release/send.sh pack DIR --his-ok   -> LIVE swap, only after he said yes to this pack
# DIR holds text.md and the 3 signed files. Everything pushed is public at once.
set -eu
cd "$(dirname "$0")/.."
B=claude/project-thread-62327a
export GH_REPO=Kuruchiii/FFBE-Forever---Kupo-Forge
act=$1; dir=${2:-}
[ "$(git branch --show-current)" = "$B" ] || { echo "Switch to $B first"; exit 1; }
[ -z "$(git status --porcelain)" ] || { echo "Commit or remove local changes first"; exit 1; }
[ "$act" != pack ] || [ "${3:-}" = --his-ok ] || { echo "Pack goes LIVE at once. Add --his-ok only after his yes."; exit 1; }
if [ "$act" != selftest ]; then
  python3 cloud_release/release.py check "$act" "$dir"
  rm -rf "cloud_release/$act"; mkdir "cloud_release/$act"
  cp "$dir"/* "cloud_release/$act/"
  git add -f "cloud_release/$act"
fi
echo "$act" > cloud_release/go.txt
git add -f cloud_release/go.txt
T="

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git commit -qm "Cloud release: $act$T"
git push -q -u origin "$B"
sha=$(git rev-parse HEAD); st=""
for i in $(seq 90); do
  sleep 4
  st=$(gh api "repos/$GH_REPO/actions/runs?head_sha=$sha" --jq '.workflow_runs[0]|"\(.status) \(.conclusion) \(.html_url)"')
  case "$st" in completed*) break ;; esac
done
echo "$st"
# take the files off the branch again (they stay in git history)
git rm -rqf cloud_release/go.txt; [ "$act" = selftest ] || git rm -rqf "cloud_release/$act"
git commit -qm "Cloud release: clean up$T"; git push -q origin "$B"
case "$st" in "completed success"*) echo DONE ;; *) echo "FAILED, read the run page"; exit 1 ;; esac
