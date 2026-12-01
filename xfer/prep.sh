#!/bin/bash
# usage: prep.sh <slug>  -> xfer/<slug>/ small encode + parts, prints Drive refs + sha
set -e; n=$1; v=/home/claude/studio/exports/$n.mp4; d=/home/claude/studio/xfer/$n; rm -rf $d; mkdir -p $d
nice -n 10 ffmpeg -v error -y -i $v -c:v libx264 -preset veryfast -crf 27 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart $d/$n.mp4
cd $d; split -b 2900000 -d -a 2 $n.mp4 part_
echo "SHA $(sha256sum $n.mp4 | cut -c1-64)"
for p in part_*; do echo "sha256:$(sha256sum $p | cut -c1-64):$d/$p"; done
