#!/usr/bin/env bash
# ZONOS3-Mini (Zyphra, MIT code) on CPU via the plain-PyTorch reference (python -m zonos3.reference --request req.json).
# Voices: Zyphra's stock default voices (AmericanMale/AmericanFemale) reshaped per character with steering controls
# (pitch/texture/mood/emotions). Nobody real is cloned. Logs -> /tmp/vb/bake_zonos/zonos_log.txt
mkdir -p /tmp/vb/bake_zonos; LOG=/tmp/vb/bake_zonos/zonos_log.txt
exec > >(tee -a $LOG) 2>&1
curl -LsSf https://astral.sh/uv/install.sh | sh; export PATH=$HOME/.local/bin:$PATH
git clone -q --depth 1 --recurse-submodules --shallow-submodules https://github.com/Zyphra/ZONOS3-Mini.git /tmp/z3 || exit 0
cd /tmp/z3; ls assets/default_voices assets/default_voices/English | head -40; ls assets/steering
T0=$(date +%s); uv sync --locked --package zonos3 -q || { echo "ZONOS INSTALL FAILED"; exit 0; }; echo "install_s=$(( $(date +%s) - T0 ))"
uv run --package zonos3 python $GITHUB_WORKSPACE/tools/voicebake/zonos_drive.py
exit 0
