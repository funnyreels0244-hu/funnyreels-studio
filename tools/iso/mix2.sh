#!/bin/bash
# better mix: clearer narrator + music ducks under voice. usage: mix2.sh <epdir> <out.mp4>
set -e; cd "$1"
ffmpeg -y -loglevel error -i voice/vo.wav -i sfx.wav -i music.wav -filter_complex \
"[0]aresample=48000:resampler=soxr,highpass=f=90,equalizer=f=320:t=q:w=1.2:g=-3,equalizer=f=4500:t=q:w=1:g=2,treble=g=3:f=7500,acompressor=threshold=-18dB:ratio=3:attack=4:release=80:makeup=2,asplit=2[v][vk];\
[2]lowpass=f=1800,loudnorm=I=-27:TP=-6[m0];[m0][vk]sidechaincompress=threshold=0.02:ratio=5:attack=25:release=350[m];\
[1]volume=1.3[s];[v][s][m]amix=inputs=3:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=7" -ar 48000 final.wav
ffmpeg -y -loglevel error -i video.mp4 -i final.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest "$2"
ffmpeg -i "$2" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1
