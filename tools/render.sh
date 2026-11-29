#!/bin/bash
# usage: render.sh <epdir>  -> <epdir>/video.mp4 ; log /tmp/render-<name>.log
cd /home/claude/studio
export PRODUCER_STREAMING_ENCODE_MAX_DURATION_SECONDS=300 DO_NOT_TRACK=1 HYPERFRAMES_TELEMETRY=0 HYPERFRAMES_BROWSER_PATH=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)
n=$(basename $1); rm -rf $1/work-*
timeout 3000 .favstash-studio/runtime/node_modules/.bin/hyperframes render $1 --fps 30 --quality high --workers 1 --low-memory-mode --output $1/video.mp4 > /tmp/render-$n.log 2>&1
echo EXIT $? >> /tmp/render-$n.log
