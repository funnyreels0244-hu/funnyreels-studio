#!/usr/bin/env bash
# Fetch the Kenney CC0 sounds used by sfx.py (impact hits + music jingles) from the public mirrors and convert
# them exactly like the local copies (mono, 48 kHz, 16-bit WAV). Prints whether each file's samples match the local build.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)/sfx_cc0; mkdir -p "$D"; cd "$D"
IMP="https://raw.githubusercontent.com/Boyquotes/kenney-impact-sounds-for-godot/main/addons/kenney%20impact%20sounds"
JIN="https://raw.githubusercontent.com/Boyquotes/kenney-music-jingles-for-godot/main/addons/kenney%20music%20jingles"
while read -r name sha; do
  [ -f "$name.wav" ] && continue
  case $name in impact_*) u="$IMP/$name.ogg";; jingles_pizzi_*) u="$JIN/Pizzicato%20jingles/$name.ogg";; jingles_sax_*) u="$JIN/Sax%20jingles/$name.ogg";; esac
  # our own copy first (media branch, CC0), then the public mirror: one missing sound stopped a whole render on Dec 24
  OWN="https://raw.githubusercontent.com/${GITHUB_REPOSITORY:-funnyreels0244-hu/funnyreels-studio}/media/cc0/$name.ogg"
  if [ -f "/tmp/mw/cc0/$name.ogg" ]; then cp "/tmp/mw/cc0/$name.ogg" "$name.ogg"
  else ok=0; for try in 1 2 3 4; do for l in "$OWN" "$u"; do curl -sfL -m 40 </dev/null -o "$name.ogg" "$l" && { ok=1; break 2; }; done; sleep $((try * 3)); done
    [ $ok = 1 ] || { echo "::error::could not fetch $name"; exit 1; }; fi
  ffmpeg -nostdin -v error -y -i "$name.ogg" -ac 1 -ar 48000 "$name.wav" && rm -f "$name.ogg"
  # compare the audio samples (the WAV header carries the ffmpeg version string)
  got=$(ffmpeg -nostdin -v error -i "$name.wav" -f s16le - | sha256sum | cut -c1-64)
  [ "$got" = "$sha" ] && echo "cc0 $name ok" || echo "::warning::cc0 $name samples differ from the local build (other ffmpeg/vorbis build)"
done <<EOF
impact_glass_light_002 5b4f0ad01a669b066b0c2cbe3b22891ee3b295b1f96014a32526c55a7a1fb168
impact_metal_heavy_002 13b02f902e3b13afe124be8acb7fc06184e43d40f52dda3a5aa3e8c9348fffaa
impact_plate_medium_001 2e78c7a383299184673f4cec0cf48d67bbbf989a695df43d9bc5fc9c6077917f
impact_punch_heavy_001 99401428bcb4d40e9df1fbd7b87aa349f3b4b2a0be94a39bfd411bd1be980e4e
impact_punch_heavy_003 8dd7246e84572dc1d7eacd7539e2892fd047c2988a8e627604e6049778ca475f
impact_soft_heavy_001 c1660f7c16cee223856c7b4146d11432217d78d381123d4a7f2ab72ea00dad52
impact_soft_heavy_003 77503e0daf76b88451f2b69a69d03a734250052c63ca270ae540f98beae3548c
impact_wood_heavy_000 1274c62426fcc1728d040a9ad0e5446e2fb2fcd973d5ec6b235d6bad200b0423
impact_wood_heavy_002 9717030c245d4de34ccc3e130980fbff81d94ef99fdb7c1100ba0e3ec2630564
jingles_pizzi_1 f5e8ed5b71e6accaf85ff61c187254c08d4db8e528b29a94b19f78e4dca4cbba
jingles_pizzi_2 38ce8d464aeb34638b3536326164eac129df77e4adf28fe7d89ff7b467ef2a31
jingles_sax_1 db52eda1210db4a24fefe884deacf58113ce872e269a4865c011d0ff01576006
jingles_sax_5 840f4224bcffaaf0f409a8786d4c105c1d5b9cb69574dc723b0172444f873f94
EOF
