# funnyreels-studio

Code that makes the Funnyreels history Shorts (parchment map + cartoon characters + voice + sound), checks them, and runs the 8-agent team.

- `tools/hist/` - history map engine: `eps.py` (scripts + scene lists), `make.py` (voice -> map -> page -> audio -> mux), `pipeline.sh` (batch), `runtime.js`/`engine.html` (renderer)
- `tools/dialog_voice2.py` - free Kokoro voices, humanized narrator; `tools/align.py` - word timing
- `tools/music_maqsum.py` - Middle-Eastern beat (darbuka, oud, drone); `tools/mix_rich.py` - stereo mix, reverb, ducking, -14 LUFS
- `tools/qa/check_video.py` - automatic QA (size, loudness, silence, captions vs script, pacing)
- `.claude/agents/` - analyst, trend scout, creative director, sound, animator, viral reviewer, final QA, publisher
- `setup.sh` - rebuild the workspace
Map data: historical-basemaps (aourednik, GPL-3).
