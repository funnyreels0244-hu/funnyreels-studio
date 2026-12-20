#!/usr/bin/env bash
# Fetch the Kenney CC0 sounds used by sfx.py (impact hits + music jingles) from the public mirrors and convert
# them exactly like the local copies (mono, 48 kHz, 16-bit WAV). Prints whether each file matches the local build.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)/sfx_cc0; mkdir -p "$D"; cd "$D"
IMP="https://raw.githubusercontent.com/Boyquotes/kenney-impact-sounds-for-godot/main/addons/kenney%20impact%20sounds"
JIN="https://raw.githubusercontent.com/Boyquotes/kenney-music-jingles-for-godot/main/addons/kenney%20music%20jingles"
while read -r name sha; do
  [ -f "$name.wav" ] && continue
  case $name in impact_*) u="$IMP/$name.ogg";; jingles_pizzi_*) u="$JIN/Pizzicato%20jingles/$name.ogg";; jingles_sax_*) u="$JIN/Sax%20jingles/$name.ogg";; esac
  curl -sfL --retry 3 </dev/null -o "$name.ogg" "$u" || { echo "::error::could not fetch $u"; exit 1; }
  ffmpeg -nostdin -v error -y -i "$name.ogg" -ac 1 -ar 48000 "$name.wav" && rm -f "$name.ogg"
  got=$(sha256sum "$name.wav" | cut -c1-64)
  [ "$got" = "$sha" ] && echo "cc0 $name ok" || echo "::warning::cc0 $name differs from the local build (ffmpeg version?)"
done <<EOF
impact_glass_light_002 af0d2e351f5e509ea2ac4d9c1d04daee5970f15214a3d943e188d3b90e416101
impact_metal_heavy_002 39b3d6749ab062811615bab80319e2678ab14ef3b8194af00067884ce4ba13b8
impact_plate_medium_001 3d8af713b93e4e72c7520e61ffbf80bb553d0a87c6d61b63c7cf2a962d4c4bd7
impact_punch_heavy_001 d23451f9e54d09d9cec5de1ef8a1644eb36a3080e5413154ed7550ab20ce2d5e
impact_punch_heavy_003 ca0d05af27a84c87a6f380bb512b7b1d09d9763dbb864ffe35462869f968460e
impact_soft_heavy_001 a730a39288e0902bbf8416471f052e83cf57b8f0bd7f97ba219438ac7af6161c
impact_soft_heavy_003 66629cb5410a38f02fb8a99356d529606867b93a895f3a676af96463d318cad0
impact_wood_heavy_000 f492769cc4c5a0f4b013595b453ef8e8b9e5c28c9ef15170a6048f8ea09b31db
impact_wood_heavy_002 452d426ff9bca8c8ac5c556242908eccb72db1d8e0d8f151aedd85afe352daec
jingles_pizzi_1 f5c68708c91c1fc5a3f82ddc883af794c4228e2027b04fd7218a99561ae9af08
jingles_pizzi_2 a2f473b104755f07955ddedd5188d2220d4a03a68e35669884cf041f6f119d5d
jingles_sax_1 3c93e8cc5f468e9f05ecd2ba2ccdf6d062d1e732a40d440893fac10c0c8e28a9
jingles_sax_5 efaa39c001bd5ea9ed1f31ac54cb4a61192955c4d0278389b4a15eb98f7d4e0d
EOF
