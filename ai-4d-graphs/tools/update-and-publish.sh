#!/usr/bin/env bash
# =============================================================================
#  UPDATE AND PUBLISH "AI MODELS IN 4-D"   (Nir's desktop icon runs this)
# =============================================================================
#  1. reads the three headline charts of artificialanalysis.ai/models
#     (tools/fetch_artificial_analysis.py: exact numbers + colours, no AI model)
#  2. saves them to ai-4d-graphs/site/data/latest.json
#  3. commits ONLY that one file and pushes it to GitHub
#  4. checks that www.strulovitz.org shows the new numbers
#  If step 1 finds anything wrong, it stops and NOTHING is published: the old
#  graph stays online exactly as it was.
# =============================================================================
set -uo pipefail

REPO="$HOME/strulovitz-website"
SELF="$REPO/ai-4d-graphs/tools/update-and-publish.sh"
DATA="ai-4d-graphs/site/data/latest.json"

# A double-click from the desktop opens a terminal window so Nir can watch.
if [ "${1:-}" = "--in-terminal" ] && [ -z "${AI4D_IN_TERMINAL:-}" ]; then
  for t in gnome-terminal x-terminal-emulator konsole; do
    if command -v "$t" >/dev/null 2>&1; then
      if [ "$t" = gnome-terminal ]; then
        exec gnome-terminal -- bash -c "AI4D_IN_TERMINAL=1 '$SELF'; echo; read -p 'Press Enter to close this window.'"
      else
        exec "$t" -e bash -c "AI4D_IN_TERMINAL=1 '$SELF'; echo; read -p 'Press Enter to close this window.'"
      fi
    fi
  done
fi

STARTED=$(date +%s)
step() { printf '\n[%s/4] %3s%%  %s   (running %ss)\n' "$1" "$(( $1 * 25 ))" "$2" "$(( $(date +%s) - STARTED ))"; }
fail() { printf '\n!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!\n'
         printf 'STOPPED: %s\n' "$1"
         printf '!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!\n'; exit 1; }

echo "AI MODELS IN 4-D - update and publish"
echo "started $(date '+%Y-%m-%d %H:%M:%S')"
cd "$REPO" || fail "the folder $REPO is missing"

step 1 "Getting the newest version from GitHub first..."
git pull --ff-only --quiet || fail "git pull failed, so nothing was published (the old graph stays online)."

step 2 "Reading artificialanalysis.ai..."
python3 "$REPO/ai-4d-graphs/tools/fetch_artificial_analysis.py" || exit 1

step 3 "Publishing (only the data file goes to GitHub)..."
git add -- "$DATA"
if git diff --cached --quiet -- "$DATA"; then
  echo "      nothing changed since the last update - nothing to publish."
else
  WHEN=$(python3 -c "import json;print(json.load(open('$DATA'))['fetched_at_utc'])")
  git commit --quiet -m "AI Models in 4-D: data from Artificial Analysis, read $WHEN" -- "$DATA" || fail "git commit failed."
  git push --quiet || fail "git push failed. The new data is saved on this computer, but GitHub does not have it yet."
  echo "      pushed to GitHub"
fi

step 4 "Checking the live website..."
WANT=$(python3 -c "import json;print(json.load(open('$DATA'))['fetched_at_utc'])")
LIVE=$(curl -s --max-time 20 -H 'Cache-Control: no-cache' "https://www.strulovitz.org/ai-4d-graphs/data/latest.json?nocache=$(date +%s)" \
       | python3 -c "import json,sys;print(json.load(sys.stdin)['fetched_at_utc'])" 2>/dev/null)
if [ "$LIVE" = "$WANT" ]; then
  echo "      LIVE: www.strulovitz.org/ai-4d-graphs/ shows the numbers read at $WANT"
else
  echo "      The live site does not show the new numbers yet."
  echo "      (If the LAPTOP is hosting the website right now, it shows them after its next 'sites-on'.)"
fi
echo
echo "DONE in $(( $(date +%s) - STARTED )) seconds."
