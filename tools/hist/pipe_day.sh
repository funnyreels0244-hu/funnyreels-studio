#!/bin/bash
# usage: pipe_day.sh h_a h_b ...  lane A builds, lane B renders+muxes
cd /home/claude/studio
EPS="$@"; tag=$(echo $EPS | md5sum | cut -c1-6)
laneA(){ for e in $EPS; do python3 tools/hist/make.py work/$e voice map page audio > /tmp/build-$e.log 2>&1; echo "$e $?" >> /tmp/A-$tag; done; }
laneB(){ for e in $EPS; do
  while ! grep -q "^$e " /tmp/A-$tag 2>/dev/null; do sleep 10; done
  grep -q "^$e 0" /tmp/A-$tag || { echo "$e SKIP" >> /tmp/B-$tag; continue; }
  rm -f /tmp/claim-$e /tmp/rdone-$e; tools/render.sh work/$e
  python3 tools/hist/make.py work/$e mux > /tmp/qa-$e.log 2>&1; echo "$e $?" >> /tmp/B-$tag; done; }
rm -f /tmp/A-$tag /tmp/B-$tag; echo $tag
laneA & laneB & wait
