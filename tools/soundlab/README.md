# Sound lab (Dec 25, 2026)
We test sound effects the same way we test voices: a listener has to recognize them.
- `tag.py`: two free sound recognizers (AudioSet, sherpa-onnx models "zipformer-audio-tagging" and "ced-base", from the k2-fsa GitHub releases). `tag(y, sr)` tells what a sound sounds like. Rule: a new effect only goes in if the recognizers name the right thing, never "Fart", "Grunt" or "Static".
- `design.py`, `climb.py`: make hundreds of versions of an effect and keep the best recognized one.
- `pick.py`: scores real CC0 recordings. Sources are listed in tools/cb3d/sfx_real_SOURCES.md.
- `tools/cb3d/make_crowd.py`: crowd ooh/aww/aah/huh/what from many of our voices, gasp from real breaths.
- `tools/cb3d/make_real.py`: packs everything into sfx_real.json. `sfx.py` uses it by itself. "moo:0.9" in a story's sound list = first 0.9 seconds only.
