#!/usr/bin/env bash
# Render one 3D Country Court episode end to end.
# usage: tools/cb3d/run.sh <slug> <audio_dir> <out_dir>
#   needs eps/<slug>.json (script), eps/<slug>.3d.json (timing, sfx cues, shots, scene name),
#   tools/cb3d/scenes/<scene>.js and <audio_dir>/lineNN.wav (one clip per script line)
# writes <out_dir>/cc_<slug>.mp4, cc_<slug>.jpg (contact sheet), qa_<slug>.txt, work_<slug>/
set -euo pipefail
SLUG=$1; AUD=$2; OUT=$3
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd)
EP=$REPO/eps/$SLUG.json; D3=$REPO/eps/$SLUG.3d.json
for f in "$EP" "$D3"; do [ -f "$f" ] || { echo "::error::missing $f"; exit 1; }; done
SCENE=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['scene'])" "$D3")
[ -f "$HERE/scenes/$SCENE.js" ] || { echo "::error::missing scene tools/cb3d/scenes/$SCENE.js"; exit 1; }
NL=$(python3 -c "import json,sys;print(len(json.load(open(sys.argv[1]))['lines']))" "$EP")
for ((i=0;i<NL;i++)); do f=$(printf "%s/line%02d.wav" "$AUD" $i); [ -f "$f" ] || { echo "::error::missing audio $f"; exit 1; }; done
mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd); W=$OUT/work_$SLUG; rm -rf "$W"; mkdir -p "$W"
export CHROME_PATH=${CHROME_PATH:-$(command -v google-chrome || command -v google-chrome-stable || echo /usr/bin/google-chrome)}

bash "$HERE/fetch_cc0.sh"
echo "== plan ($SCENE, $NL lines)"
python3 "$HERE/plan.py" "$EP" "$AUD" "$W"
echo "mix.wav sha256 $(sha256sum "$W/mix.wav" | cut -c1-64)"
echo "== render"
T0=$(date +%s)
node "$HERE/render.mjs" "$W" "$W/silent.mp4" 2>&1 | grep -v -E "Canvas2D|status of 404"
echo "RENDER_SECONDS=$(( $(date +%s) - T0 ))"
WANT=$(python3 -c "import json,sys;p=json.load(open(sys.argv[1]));print(round(p['total']*p['fps']))" "$W/plan.json")
GOT=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of default=nw=1:nk=1 "$W/silent.mp4" | head -1 | tr -cd 0-9)
[ "$GOT" = "$WANT" ] || { echo "::error::render has $GOT frames, expected $WANT"; exit 1; }
echo "== mux"
python3 "$HERE/mux.py" "$W" "$OUT/cc_$SLUG.mp4"
# GitHub refuses files over 100 MB: re-encode a little softer if needed
SZ=$(stat -c %s "$OUT/cc_$SLUG.mp4")
if [ "$SZ" -gt 90000000 ]; then
  echo "::warning::$SZ bytes, re-encoding video at crf 20"
  ffmpeg -v error -y -i "$OUT/cc_$SLUG.mp4" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart "$W/soft.mp4"
  mv "$W/soft.mp4" "$OUT/cc_$SLUG.mp4"
  [ "$(stat -c %s "$OUT/cc_$SLUG.mp4")" -lt 99000000 ] || { echo "::error::video still over 99 MB"; exit 1; }
fi
echo "== qa"
node "$HERE/qa.mjs" "$W" 10 | tee "$OUT/qa_$SLUG.txt"
echo "== contact sheet"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/cc_$SLUG.mp4")
ROWS=$(python3 -c "import math,sys;print(math.ceil(float(sys.argv[1])*2/8))" "$DUR")
ffmpeg -v error -y -i "$OUT/cc_$SLUG.mp4" -vf "fps=2,scale=216:-1,tile=8x$ROWS:padding=4" -frames:v 1 -update 1 "$OUT/cc_$SLUG.jpg"
ffmpeg -hide_banner -i "$OUT/cc_$SLUG.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -A14 Summary | grep -E "I:|Peak:" || true
ls -la "$OUT/cc_$SLUG.mp4" "$OUT/cc_$SLUG.jpg"
