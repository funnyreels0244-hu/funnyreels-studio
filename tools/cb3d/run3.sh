#!/usr/bin/env bash
# Same as run2.sh, but the picture is drawn in N pieces on N machines and joined (Dec 24: a 64 s episode would need ~2 hours on one).
# usage: run3.sh piece <slug> <audio_dir> <out_dir> <k> <n>   -> out/piece_<slug>_KK.mp4
#        run3.sh join  <slug> <audio_dir> <out_dir> <n>       -> out/cc_<slug>.mp4 (+ .jpg), needs all pieces in out_dir
#        run3.sh sound <slug> <audio_dir> <out_dir> <old.mp4> -> new sound under a finished picture (same line timing), 1 minute instead of 25
set -euo pipefail
MODE=$1; SLUG=$2; AUD=$3; OUT=$4; HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd); EP=$REPO/eps/$SLUG.json; D3=$REPO/eps/$SLUG.3d.json
[ -d "$AUD" ] || AUD=$(dirname "$AUD")/$(python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get('voices_of','missing'))" "$EP")   # a shorter cut uses the voices of the long one
NL=$(python3 -c "import json,sys;print(len(json.load(open(sys.argv[1]))['lines']))" "$EP"); mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd); W=$OUT/work_$SLUG; mkdir -p "$W"
export CHROME_PATH=${CHROME_PATH:-$(command -v google-chrome || command -v google-chrome-stable || echo /usr/bin/google-chrome)}
bash "$HERE/fetch_cc0.sh"
python3 "$HERE/prep2.py" "$AUD" "$W/clips" "$NL"; python3 "$HERE/plan.py" "$EP" "$W/clips" "$W" --d3="$D3" --preproc
F=$(python3 -c "import json,sys;p=json.load(open(sys.argv[1]));print(round(p['total']*p['fps']), p['fps'])" "$W/plan.json"); TOT=${F% *}; FPS=${F#* }
cnt() { ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of default=nw=1:nk=1 "$1" | head -1 | tr -cd 0-9; }
if [ "$MODE" = piece ]; then K=$5; N=$6; A=$((TOT * K / N)); B=$((TOT * (K + 1) / N)); P="$OUT/piece_${SLUG}_$(printf %02d $K).mp4"
  node "$HERE/render.mjs" "$W" "$P" --from=$(python3 -c "print($A/$FPS)") --to=$(python3 -c "print($B/$FPS)") 2>&1 | grep -v -E "Canvas2D|status of 404"
  [ "$(cnt "$P")" = $((B - A)) ] || { echo "::error::piece $K has $(cnt "$P") frames, expected $((B - A))"; exit 1; }; exit 0; fi
if [ "$MODE" = sound ]; then ffmpeg -v error -y -i "$5" -map 0:v -c copy "$W/silent.mp4"; G=$(cnt "$W/silent.mp4"); [ $((G > TOT ? G - TOT : TOT - G)) -le 8 ] || { echo "::error::the picture has $(cnt "$W/silent.mp4") frames, the new sound needs $TOT: the lines changed length, render it again"; exit 1; }; else
N=$5; : > "$W/list.txt"; for ((k=0;k<N;k++)); do echo "file '$OUT/piece_${SLUG}_$(printf %02d $k).mp4'" >> "$W/list.txt"; done
ffmpeg -v error -y -f concat -safe 0 -i "$W/list.txt" -c copy "$W/silent.mp4"; [ "$(cnt "$W/silent.mp4")" = "$TOT" ] || { echo "::error::joined $(cnt "$W/silent.mp4") frames, expected $TOT"; exit 1; }; fi
MIXER=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get('mix','tools/voiceab/mix2.sh'))" "$D3"); python3 "$HERE/stems2.py" "$W" "$D3" "$W/clips"; bash "$REPO/$MIXER" "$W/voice.wav" "$W/music.wav" "$W/sfx.wav" "$W/final.wav"; cp "$W/final.wav" "$W/safe.wav"
for LIM in 0.74 0.70 0.64 0.56 end; do ffmpeg -v error -y -i "$W/safe.wav" -c:a aac -b:a 192k "$W/safe.m4a"
  PK=$(ffmpeg -hide_banner -i "$W/safe.m4a" -af ebur128=peak=true -f null - 2>&1 | grep "Peak:" | tail -1 | tr -cd '0-9.-'); echo "finished sound peak $PK dBTP"
  if python3 -c "import sys; sys.exit(0 if float('$PK') <= -1.0 else 1)" || [ "$LIM" = end ]; then break; fi
  ffmpeg -v error -y -i "$W/safe.m4a" -af "aresample=192000,alimiter=limit=$LIM:attack=2:release=60:level=false,aresample=48000" "$W/safe2.wav"; mv "$W/safe2.wav" "$W/safe.wav"; done
ffmpeg -v error -y -i "$W/silent.mp4" -i "$W/safe.m4a" -map 0:v -map 1:a -c copy -shortest -movflags +faststart "$OUT/cc_$SLUG.mp4"
if [ "$(stat -c %s "$OUT/cc_$SLUG.mp4")" -gt 90000000 ]; then ffmpeg -v error -y -i "$OUT/cc_$SLUG.mp4" -c:v libx264 -preset medium -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a copy -movflags +faststart "$W/soft.mp4"; mv "$W/soft.mp4" "$OUT/cc_$SLUG.mp4"; fi
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/cc_$SLUG.mp4"); ROWS=$(python3 -c "import math,sys;print(math.ceil(float(sys.argv[1])*2/8))" "$DUR")
ffmpeg -v error -y -i "$OUT/cc_$SLUG.mp4" -vf "fps=2,scale=216:-1,tile=8x$ROWS:padding=4" -frames:v 1 -update 1 "$OUT/cc_$SLUG.jpg"; echo "$SLUG $DUR s"; ls -la "$OUT/cc_$SLUG.mp4"
