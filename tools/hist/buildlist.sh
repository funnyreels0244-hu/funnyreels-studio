#!/bin/bash
# usage: buildlist.sh ep1 ep2 ...   -> voice page audio for each, logs "ep rc" to /tmp/BUILDS
cd /home/claude/studio
for e in "$@"; do python3 tools/hist/make.py work/$e voice page audio > /tmp/build-$e.log 2>&1; echo "$e $?" >> /tmp/BUILDS; done
