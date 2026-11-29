#!/bin/bash
# wait for any running render, then render each ep dir given, then mix2 to exports/<name>
cd /home/claude/studio
export DO_NOT_TRACK=1 HYPERFRAMES_TELEMETRY=0 HYPERFRAMES_BROWSER_PATH=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)
while pgrep -f "hyperframes render" >/dev/null; do sleep 10; done
for pair in "$@"; do ep=${pair%%:*}; name=${pair##*:}
 rm -rf work/*/work-*
 echo "== $ep start $(date +%T)"
 .favstash-studio/runtime/node_modules/.bin/hyperframes render work/$ep --fps 30 --quality high --workers 2 --low-memory-mode --output work/$ep/video.mp4 > /tmp/claude-0/r-$ep.log 2>&1 && tools/iso/mix2.sh work/$ep /home/claude/studio/exports/$name.mp4 && echo "== $ep done $(date +%T)" || echo "== $ep FAILED"
done
