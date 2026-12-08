#!/usr/bin/env bash
# Always-on picture-painting status window. Refreshes itself, no typing needed.
# Started by Nir's machine automatically; also safe to run by hand.
REPO="/home/nir/strulovitz-website"
LOG="${1:-/tmp/opencode/paint-2026-12-08.log}"
while true; do
  clear
  printf '\033[1mAI PANORAMA — live picture status\033[0m   (%s)\n' "$(date '+%H:%M:%S')"
  echo "--------------------------------------------------------"
  python3 "$REPO/ops/paint-status.py" "$LOG" 2>/dev/null | tail -n +3
  echo
  echo "This window updates by itself every 15 seconds."
  echo "Nothing to type. Leave it open or minimize it."
  sleep 15
done
