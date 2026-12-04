#!/usr/bin/env bash
# Build, commit check, push to origin (eddiegulay), then deploy to Vercel through the
# groundhelio copy. Vercel (Hobby) only builds commits authored by groundhelio, so we put
# an empty groundhelio-authored commit on top of main and force-push it to `vercel` only.
#
#   tools/deploy.sh          # build, push origin, deploy
#   tools/deploy.sh --check  # also wait until the live site serves the new build
set -euo pipefail
cd "$(dirname "$0")/.."

LIVE=https://site-v2-story.vercel.app
GH_NAME=groundhelio
GH_EMAIL=239763906+groundhelio@users.noreply.github.com

git remote get-url vercel >/dev/null 2>&1 || git remote add vercel git@github.com:groundhelio/site-v2-story.git

echo "1/4 sync with origin main"
git pull --rebase -q origin main

echo "2/4 build"
python3 build.py
if [ -n "$(git status --porcelain)" ]; then
  echo "Uncommitted changes (or the build changed files). Commit them first, then run again:" >&2
  git status --short >&2
  exit 1
fi

echo "3/4 push origin main"
git push -q origin main

echo "4/4 deploy to Vercel via groundhelio copy"
short=$(git rev-parse --short main)
c=$(GIT_AUTHOR_NAME=$GH_NAME GIT_AUTHOR_EMAIL=$GH_EMAIL GIT_COMMITTER_NAME=$GH_NAME GIT_COMMITTER_EMAIL=$GH_EMAIL \
    git commit-tree "main^{tree}" -p main -m "Deploy $short")
git push -q --force vercel "${c}:refs/heads/main"
echo "Deployed $short. Dashboard: https://vercel.com/groundhelios-projects/site-v2-story/deployments"

if [ "${1:-}" = "--check" ]; then
  want=$(wc -c < site/index.html | tr -d ' ')
  for _ in $(seq 1 60); do
    got=$(curl -s "$LIVE/" | wc -c | tr -d ' ')
    if [ "$got" = "$want" ]; then echo "Live: $LIVE serves $short"; exit 0; fi
    sleep 3
  done
  echo "Live site not updated after 3 minutes; check the dashboard." >&2; exit 1
fi
