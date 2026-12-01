#!/bin/bash
# Idempotent: builds + renders every work/h_*_s short whose export doesn't exist yet. Safe to re-run after a restart.
# usage: shorts_master.sh <lane 0|1> ep1 ep2 ...   (lane 0 renders even positions, lane 1 odd)
cd /home/claude/studio
LANE=$1; shift
i=0
for e in "$@"; do
  slug=$(python3 -c "import json;print(json.load(open('work/$e/scenes.json'))['slug'])")
  if [ $((i % 2)) -eq "$LANE" ] && [ ! -s "exports/$slug.mp4" ] && ! pgrep -f "rlane.sh $e\$" >/dev/null && ! pgrep -f "make.py work/$e " >/dev/null; then
    if [ ! -s "work/$e/final.wav" ] || [ "work/$e/spec.py" -nt "work/$e/final.wav" ]; then
      python3 tools/hist/make.py work/$e voice page audio > /tmp/build-$e.log 2>&1 || { echo "$e BUILDFAIL" >> /tmp/SM; i=$((i+1)); continue; }
    else
      python3 tools/hist/make.py work/$e page > /dev/null 2>&1
    fi
    tools/hist/rlane.sh $e
    echo "$e done" >> /tmp/SM
  fi
  i=$((i+1))
done
echo "LANE$LANE finished" >> /tmp/SM
