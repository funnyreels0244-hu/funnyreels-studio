#!/bin/bash
cd /home/claude/studio
for e in "$@"; do
  while ! grep -q "^$e " /tmp/A-7ec303 2>/dev/null; do sleep 15; done
  grep -q "^$e 0" /tmp/A-7ec303 || continue
  grep -q "^$e " /tmp/B-7ec303 2>/dev/null && continue
  [ -e /tmp/claim-$e ] && [ ! -e /tmp/rdone-$e ] && continue
  touch /tmp/l2-$e; rm -f /tmp/claim-$e /tmp/rdone-$e
  tools/render.sh work/$e X; python3 tools/hist/make.py work/$e mux > /tmp/qa-$e.log 2>&1; echo "$e $?" >> /tmp/L2; touch /tmp/l2done-$e
done
