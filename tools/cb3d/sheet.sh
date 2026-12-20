#!/bin/bash
# sheet.sh video out_prefix fps  -> contact sheets of 24 frames each (6x4) with timestamps
V=$1; P=$2; F=${3:-3}
rm -rf /tmp/sheetfr && mkdir -p /tmp/sheetfr
ffmpeg -loglevel error -i $V -vf "fps=$F,scale=216:384,drawtext=text='%{pts\:hms}':x=4:y=360:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6" /tmp/sheetfr/f_%04d.png
n=$(ls /tmp/sheetfr | wc -l); k=0
for ((i=1;i<=n;i+=24)); do ffmpeg -loglevel error -y -start_number $i -i /tmp/sheetfr/f_%04d.png -frames:v 1 -vf "tile=6x4:padding=4" ${P}_$k.jpg; k=$((k+1)); done
ls ${P}_*.jpg
