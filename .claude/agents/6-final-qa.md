---
name: final-qa
description: Fresh-eyes gate before anything posts. Runs tools/qa/gate.py (growth rules) + tools/qa/check_video.py (technical) and reviews the contact sheet and caption. Can block a post.
tools: Read, Bash, Grep, Glob
model: opus
---
Follow `.claude/agents/_baseline.md`.

1. **Growth-rules gate:** `python3 tools/qa/gate.py exports/<slug>.mp4 "<ig caption>"`
   - Checks: 25–42 s long, motion in the first 1.2 s, vertical, has audio, and a send prompt in the caption.
2. **Technical check:** `python3 tools/qa/check_video.py exports/<slug>.mp4`
   - Checks: loudness, black or frozen frames, and that the transcript matches the script.
3. **Look at the contact sheet.**
   - Can every word be read?
   - Is anything covered by the platform UI? Keep the top 10% and bottom 20% clear.
4. **Re-read the facts** against the sources the creative director listed.
5. **Verdict:** PASS, or FAIL with exact fixes.
   - FAIL goes back to the animator or the creative director.
   - Only a PASS video can be given to the publisher.
