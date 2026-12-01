#!/bin/bash
# usage: render.sh <epdir> [lane]  -> <epdir>/video.mp4 ; claims so two lanes never render the same ep
cd /home/claude/studio
n=$(basename $1); claim=/tmp/claim-$n
if [ -e /tmp/l2-$n ] && [ "${2:-B}" = "B" ]; then while [ ! -e /tmp/l2done-$n ]; do sleep 10; done; exit 0; fi
if [ -e $claim ] && [ "$(cat $claim)" != "${2:-B}" ]; then while [ ! -e /tmp/rdone-$n ]; do sleep 10; done; exit 0; fi
echo ${2:-B} > $claim
export PRODUCER_STREAMING_ENCODE_MAX_DURATION_SECONDS=300 DO_NOT_TRACK=1 HYPERFRAMES_TELEMETRY=0 HYPERFRAMES_BROWSER_PATH=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell ~/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell 2>/dev/null | head -1)
rm -rf $1/work-*
timeout 3000 .favstash-studio/runtime/node_modules/.bin/hyperframes render $1 --fps 30 --quality high --workers 1 --low-memory-mode --output $1/video.mp4 > /tmp/render-$n.log 2>&1
echo EXIT $? >> /tmp/render-$n.log; touch /tmp/rdone-$n
