#!/bin/bash
# usage: qaprep.sh <slug>  -> /tmp/sheet-<slug>.jpg + prep parts + story clip
cd /home/claude/studio; s=$1
n=$(ls exports/${s}_qa/f*.png | wc -l)
ffmpeg -y -loglevel error -pattern_type glob -i "exports/${s}_qa/f*.png" -vf "scale=216:-1,tile=8x$(( (n+7)/8 ))" -frames:v 1 /tmp/sheet-$s.jpg
xfer/prep.sh $s > /tmp/prep-$s.txt 2>&1
xfer/story.sh $s > /dev/null 2>&1
echo DONE >> /tmp/prep-$s.txt
