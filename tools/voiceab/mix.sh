#!/bin/bash
# Funnyreels mix chain (audio research Dec 20, = out/audio_research/mixtest.sh): voice bus EQ + de-ess + 3:1 comp + limiter,
# music bus -5 dB, carve 2.5 kHz, sidechain-ducked by the voice; NO master compressor; two-pass loudnorm -14 LUFS / -1.5 dBTP.
# usage: mix.sh voice.wav music.wav sfx.wav out.wav
set -euo pipefail
V=$1; M=$2; S=$3; OUT=$4; PRE="${OUT%.wav}.pre.wav"
FC="[0:a]aresample=48000,highpass=f=90,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=3,\
deesser=i=0.4:m=0.5:f=0.5:s=o,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:knee=4:makeup=3,\
alimiter=limit=0.5:attack=2:release=50:level=false,asplit=2[vb][sc];\
[1:a]aresample=48000,volume=${MIX_MUS:--5}dB,highpass=f=120,equalizer=f=2500:t=q:w=1.0:g=-4[mb];\
[mb][sc]sidechaincompress=threshold=0.04:ratio=3.5:attack=20:release=${MIX_REL:-300}:knee=6:makeup=1[md];\
[2:a]aresample=48000[sx];\
[vb][md][sx]amix=inputs=3:normalize=0:duration=first[mx]"
ffmpeg -y -loglevel error -i "$V" -i "$M" -i "$S" -filter_complex "$FC" -map "[mx]" "$PRE"
J=$(ffmpeg -hide_banner -i "$PRE" -af loudnorm=I=${MIX_I:--14}:TP=${MIX_LNTP:--1.5}:LRA=7:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
mi=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -y -loglevel error -i "$PRE" -af "loudnorm=I=${MIX_I:--14}:TP=${MIX_LNTP:--1.5}:LRA=7:linear=true:$mi,aresample=192000,alimiter=limit=${MIX_PEAK:-1}:attack=1:release=60:level=false,aresample=48000" "$OUT"
rm -f "$PRE"
ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tr -s ' ' | tr '\n' ' '; echo
