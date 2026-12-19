#!/usr/bin/env bash
# ZONOS3-Mini (Zyphra) best-effort CPU attempt via the plain-PyTorch reference path. Logs everything to /tmp/vb/bake_zonos/zonos_log.txt
mkdir -p /tmp/vb/bake_zonos; LOG=/tmp/vb/bake_zonos/zonos_log.txt
exec > >(tee -a $LOG) 2>&1
set -x
curl -LsSf https://astral.sh/uv/install.sh | sh; export PATH=$HOME/.local/bin:$PATH
git clone -q --depth 1 --recurse-submodules --shallow-submodules https://github.com/Zyphra/ZONOS3-Mini.git /tmp/z3 \
  || git clone -q --depth 1 --recurse-submodules --shallow-submodules https://github.com/Zyphra/ZONOS3.git /tmp/z3 || exit 0
cd /tmp/z3; ls; head -80 pyproject.toml; ls packages servers assets/default_voices 2>/dev/null | head -60
cat LICENSE | head -5
T0=$(date +%s)
timeout 1500 uv sync --locked --package zonos3 || timeout 1500 uv sync --package zonos3 || { echo "ZONOS INSTALL FAILED"; exit 0; }
echo "install_s=$(( $(date +%s) - T0 ))"
uv run --package zonos3 python -m zonos3.reference --help || { echo "ZONOS REFERENCE CLI MISSING"; exit 0; }
HELP=$(uv run --package zonos3 python -m zonos3.reference --help 2>&1)
VFLAG=$(echo "$HELP" | grep -oE -- '--(speaker[-_a-z]*|voice[-_a-z]*|reference[-_a-z]*)' | head -1)
echo "voice flag: $VFLAG"
python3 - <<'EOF' > /tmp/zjobs.txt
import json, glob
L = json.load(open(__import__("os").environ["GITHUB_WORKSPACE"] + "/tools/voicebake/lines.json"))["lines"]
v = sorted(glob.glob("/tmp/z3/assets/default_voices/*"))
male = [x for x in v if "male" in x.lower() and "female" not in x.lower()] or v
fem = [x for x in v if "female" in x.lower()] or v
pick = {"left": (male + v)[0] if male else "", "right": (fem + v)[0] if fem else "", "judge": (male[1:] + male + v)[0] if male else ""}
for ln in L:
    print(ln["key"] + "\t" + pick[ln["role"]] + "\t" + ln["text"])
EOF
cat /tmp/zjobs.txt
while IFS=$'\t' read -r key voice text; do
  t=$(date +%s.%N)
  if [ -n "$VFLAG" ] && [ -n "$voice" ]; then
    timeout 600 uv run --package zonos3 python -m zonos3.reference --model hf://Zyphra/ZONOS3-Mini/lm/zonos3_mini --text "$text" -o /tmp/vb/bake_zonos/$key.wav --device cpu $VFLAG "$voice"
  else
    timeout 600 uv run --package zonos3 python -m zonos3.reference --model hf://Zyphra/ZONOS3-Mini/lm/zonos3_mini --text "$text" -o /tmp/vb/bake_zonos/$key.wav --device cpu
  fi
  echo "{\"bake_zonos/$key\": $(python3 -c "import time;print(round(time.time()-$t,1))")}" >> /tmp/vb/zonos_times.jsonl
done < /tmp/zjobs.txt
python3 -c "
import json;d={}
for l in open('/tmp/vb/zonos_times.jsonl'): d.update(json.loads(l))
json.dump(d,open('/tmp/vb/times_zonos.json','w'));print(d)" || true
exit 0
