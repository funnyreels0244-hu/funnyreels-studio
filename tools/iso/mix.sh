#!/bin/bash
# usage: mix.sh <epdir> <out.mp4>
set -e; cd "$1"
ffmpeg -y -loglevel error -i voice/vo.wav -i sfx.wav -i music.wav -filter_complex \
"[2]lowpass=f=1800,loudnorm=I=-27:TP=-6[m];[1]volume=1.6[s];[0][s][m]amix=inputs=3:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5" -ar 48000 final.wav
ffmpeg -y -loglevel error -i video.mp4 -i final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "$2"
ffmpeg -i "$2" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1
ffprobe -v error -show_entries format=duration -of csv=p=0 "$2"
