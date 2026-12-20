#!/usr/bin/env bash
# Re-voice Monday's tree episode (same 3D scene/shots as xmas_tree) with one A/B variant and render it on the runner.
# usage: tree_render.sh <VAR> <audio_dir with line00..07.wav> <out_dir>
#   VAR=M_monday -> exact Monday pipeline (media:cbaudio/xmas_tree, plan.py load_clip, old mux.py master) as the baseline
#   any other VAR -> processed A/B clips (--preproc keeps punchline pauses), 0.5 s beat before line 4 and 0.4 s before line 6,
#                    music hard-muted before both punchlines, room tone under them, tools/voiceab/mix.sh master (-14 LUFS / -1.5 dBTP)
set -euo pipefail
VAR=$1; AUD=$2; OUT=$3; mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd); W=$OUT/work_$VAR; rm -rf "$W"; mkdir -p "$W"
export CHROME_PATH=${CHROME_PATH:-$(command -v google-chrome || command -v google-chrome-stable || echo /usr/bin/google-chrome)}
bash tools/cb3d/fetch_cc0.sh
if [ "$VAR" = "M_monday" ]; then
  python3 tools/cb3d/plan.py eps/xmas_tree.json "$AUD" "$W"
else
  python3 - "$W/d3.json" <<'EOF'
import json, sys
d = json.load(open("eps/xmas_tree.3d.json")); A = d["audio"]
A["preproc"] = True
import os
A["gap_before"] = json.loads(os.environ.get("AB_GAPS") or '{"0": 0.05, "4": 0.5, "5": 0.35, "6": 0.4}')
A["music"] = {"fn": "music2", "level": 0.07, "duck": 0.035, "flat_level": float(os.environ.get("AB_MUSIC") or 0.06),
              "mutes": [["S(4) - 0.4", "E(4) + 0.3"], ["S(6) - 0.35", "E(6) + 0.2"]]}
A["room_tone"] = [["0", "total"]] if os.environ.get("AB_ROOMTONE") == "full" else [["S(4) - 0.5", "S(4)"], ["S(6) - 0.4", "S(6)"]]
if os.environ.get("AB_FX_DROP"):
    drop = set(os.environ["AB_FX_DROP"].split(","))
    A["fx"] = [f for f in A["fx"] if f[1] not in drop]
for f in json.loads(os.environ.get("AB_FX_GAIN") or "{}").items():
    A["fx"] = [[a, n, g * f[1] if n == f[0] else g] for a, n, g in A["fx"]]
json.dump(d, open(sys.argv[1], "w"), indent=1)
EOF
  python3 tools/cb3d/plan.py eps/xmas_tree.json "$AUD" "$W" --d3="$W/d3.json" --preproc
  python3 tools/voiceab/tree_stems.py "$W" "$W/d3.json" "$AUD"
  bash tools/voiceab/mix.sh "$W/voice.wav" "$W/music.wav" "$W/sfx.wav" "$W/final.wav"
fi
T0=$(date +%s)
node tools/cb3d/render.mjs "$W" "$W/silent.mp4" > "$W/render.log" 2>&1 || { tail -40 "$W/render.log"; exit 1; }
echo "RENDER_SECONDS=$(( $(date +%s) - T0 ))"
[ -s "$W/silent.mp4" ] || { echo "::error::no silent.mp4"; tail -40 "$W/render.log"; exit 1; }
if [ "$VAR" = "M_monday" ]; then
  python3 tools/cb3d/mux.py "$W" "$OUT/tree_$VAR.mp4"
else
  ffmpeg -v error -y -i "$W/silent.mp4" -i "$W/final.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT/tree_$VAR.mp4"
fi
ffmpeg -v error -y -i "$OUT/tree_$VAR.mp4" -vf scale=720:-2 -c:v libx264 -preset veryfast -crf 27 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$OUT/tree_${VAR}_720.mp4"
ffmpeg -hide_banner -i "$OUT/tree_$VAR.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" || true
ls -la "$OUT"
