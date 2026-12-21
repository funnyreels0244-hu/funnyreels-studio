#!/usr/bin/env bash
# Render one 3D episode with the Dec 20 production audio: designed-voice clips (voicecx2) -> prep2.py (trim, inner pauses
# max 0.22 s, -16 LUFS) -> plan.py --preproc -> stems2.py (voice / music with hard mutes before punchlines / sfx + room tone)
# -> tools/voiceab/mix2.sh = mix.sh + AAC-safe 4x-oversampled peak catch (voice EQ + de-ess + 3:1 comp, music carve + sidechain duck, NO master compressor,
# two-pass loudnorm -14 LUFS / -1.5 dBTP) -> render -> mux (audio copied as AAC, no further processing).
# usage: tools/cb3d/run2.sh <slug> <audio_dir with lineNN.wav> <out_dir>
set -euo pipefail
SLUG=$1; AUD=$2; OUT=$3
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd)
EP=$REPO/eps/$SLUG.json; D3=$REPO/eps/$SLUG.3d.json
for f in "$EP" "$D3"; do [ -f "$f" ] || { echo "::error::missing $f"; exit 1; }; done
NL=$(python3 -c "import json,sys;print(len(json.load(open(sys.argv[1]))['lines']))" "$EP")
mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd); W=$OUT/work_$SLUG; mkdir -p "$W"
export CHROME_PATH=${CHROME_PATH:-$(command -v google-chrome || command -v google-chrome-stable || echo /usr/bin/google-chrome)}
bash "$HERE/fetch_cc0.sh"
python3 "$HERE/prep2.py" "$AUD" "$W/clips" "$NL"
python3 "$HERE/plan.py" "$EP" "$W/clips" "$W" --d3="$D3" --preproc
python3 "$HERE/stems2.py" "$W" "$D3" "$W/clips"
bash "$REPO/tools/voiceab/mix2.sh" "$W/voice.wav" "$W/music.wav" "$W/sfx.wav" "$W/final.wav"
T0=$(date +%s)
node "$HERE/render.mjs" "$W" "$W/silent.mp4" 2>&1 | grep -v -E "Canvas2D|status of 404"
echo "RENDER_SECONDS=$(( $(date +%s) - T0 ))"
WANT=$(python3 -c "import json,sys;p=json.load(open(sys.argv[1]));print(round(p['total']*p['fps']))" "$W/plan.json")
GOT=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of default=nw=1:nk=1 "$W/silent.mp4" | head -1 | tr -cd 0-9)
[ "$GOT" = "$WANT" ] || { echo "::error::render has $GOT frames, expected $WANT"; exit 1; }
ffmpeg -v error -y -i "$W/silent.mp4" -i "$W/final.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT/cc_$SLUG.mp4"
SZ=$(stat -c %s "$OUT/cc_$SLUG.mp4")
if [ "$SZ" -gt 90000000 ]; then ffmpeg -v error -y -i "$OUT/cc_$SLUG.mp4" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart "$W/soft.mp4"; mv "$W/soft.mp4" "$OUT/cc_$SLUG.mp4"; fi
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/cc_$SLUG.mp4")
ROWS=$(python3 -c "import math,sys;print(math.ceil(float(sys.argv[1])*2/8))" "$DUR")
ffmpeg -v error -y -i "$OUT/cc_$SLUG.mp4" -vf "fps=2,scale=216:-1,tile=8x$ROWS:padding=4" -frames:v 1 -update 1 "$OUT/cc_$SLUG.jpg"
ffmpeg -hide_banner -i "$OUT/cc_$SLUG.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -A14 Summary | grep -E "I:|Peak:" || true
ls -la "$OUT/cc_$SLUG.mp4" "$OUT/cc_$SLUG.jpg"
