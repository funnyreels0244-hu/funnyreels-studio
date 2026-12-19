#!/usr/bin/env bash
# Round 2: ZONOS3-Mini (Zyphra; code MIT, weights Apache-2.0) on CPU via python -m zonos3.reference.
# Voices: Zyphra's shipped stock preset voices, one different preset per character (+ steering if the CLI accepts it).
mkdir -p /tmp/vb/bake2_zonos; LOG=/tmp/vb/bake2_zonos/zonos_log.txt
exec > >(tee -a $LOG) 2>&1
curl -LsSf https://astral.sh/uv/install.sh | sh; export PATH=$HOME/.local/bin:$PATH
git clone -q --depth 1 --recurse-submodules --shallow-submodules https://github.com/Zyphra/ZONOS3-Mini.git /tmp/z3 || exit 0
cd /tmp/z3
T0=$(date +%s); uv sync --locked --package zonos3 -q || { echo "ZONOS INSTALL FAILED"; exit 0; }; echo "install_s=$(( $(date +%s) - T0 ))"
uv run --package zonos3 python -m zonos3.reference --help | head -60
grep -rn "steer.bundle\|STEER_BUNDLE" model/src/zonos3/reference* model/src/zonos3/*.py 2>/dev/null | head -20
uv run --package zonos3 python $GITHUB_WORKSPACE/tools/voicebake2/zonos_drive.py
exit 0
