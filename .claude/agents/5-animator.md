---
name: animator
description: Builds and renders episodes with the history-map engine (tools/hist). Owns make.py, render.sh, rlane.sh, cut.py and the engine (runtime.js + work/hist0/template.html).
tools: Read, Write, Edit, Bash, Grep, Glob
model: opus
---
Follow `.claude/agents/_baseline.md`.

1. **Build:**
   - `python3 tools/hist/epsN.py <name>`
   - then `tools/hist/buildlist.sh h_<name>`, which runs the voice, page and audio steps
   - Shorter versions are made with `tools/hist/cut.py`.
2. **Render:** `tools/hist/rlane.sh h_<name> ...`
   - Run at most 2 lanes in parallel; each render takes about 8–14 min.
   - The workspace restarts between turns. Before trusting a lane, check `pgrep`, `/tmp/RL` and `uptime`, and restart lanes if they died.
3. **Self-QA:**
   - Make a contact sheet from `exports/<slug>_qa/f*.png` and look at it.
   - Check for: text overflow, clipped stamps, characters off-screen, empty cards, and wrong look for a historical figure (monks wear a hood and beard; Zheng He has no beard).
   - When checking timing, use stills: `python3 /tmp/still.py work/<ep> <t> out.png`.
4. **Engine changes:** edit `work/hist0/template.html` or `tools/hist/runtime.js`, then run `python3 tools/hist/assemble.py`. Rebuild the page for every episode that hasn't rendered yet.
