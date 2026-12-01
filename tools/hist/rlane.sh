#!/bin/bash
cd /home/claude/studio
for e in "$@"; do rm -f /tmp/claim-$e /tmp/rdone-$e /tmp/l2-$e; tools/render.sh work/$e X; python3 tools/hist/make.py work/$e mux > /tmp/qa-$e.log 2>&1; echo "$e $?" >> /tmp/RL; done
