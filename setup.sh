#!/usr/bin/env bash
# Funnyreels studio setup for a fresh cloud session (idempotent). Installs: node runtime (hyperframes, gsap, three),
# python audio/voice/whisper tools, earshot (sound effects), the Kokoro voice model, the whisper model.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .favstash-studio/runtime && cp tools/runtime-package.json .favstash-studio/runtime/package.json
(cd .favstash-studio/runtime && npm install --no-audit --no-fund --silent)
pip install --break-system-packages -q kokoro-onnx==0.6.1 faster-whisper==1.2.1 soundfile scipy numpy playwright
python3 -m playwright install chromium-headless-shell >/dev/null 2>&1 || true
pip install --break-system-packages -q "earshot[measure,images] @ git+https://github.com/Leonxlnx/earshot"
# Kokoro model: hyperframes downloads it on first TTS use; force it now
[ -f ~/.cache/hyperframes/tts/models/kokoro-v1.0.onnx ] || npx --prefix .favstash-studio/runtime hyperframes tts --help >/dev/null 2>&1 || true
python3 - <<'PY'
from faster_whisper import WhisperModel; import os
d='/home/claude/models/small'
if not os.path.isdir(d): WhisperModel('small', device='cpu', compute_type='int8', download_root=os.path.expanduser('~/.cache/whisper'))
PY
mkdir -p ~/.claude/agents ~/.claude/skills && cp .claude/agents/*.md ~/.claude/agents/ && cp -r .claude/skills/* ~/.claude/skills/ 2>/dev/null || true
echo "SETUP OK"
