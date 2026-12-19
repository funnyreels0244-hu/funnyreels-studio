"""Make ~7 s young-American reference clips per cast member with Kokoro-82M (Apache-2.0), in its own venv.
env: ONLY=slug1,slug2  VOICES=ee=am_puck,...  -> /tmp/cbrefs/<slug>/ref_<who>.wav"""
import json, os
import soundfile as sf
from kokoro_onnx import Kokoro
SLOT_DEFAULT = {"left": "am_puck", "right": "am_liam", "judge": "am_onyx", "third": "am_fenrir"}
OVR = dict(kv.split("=") for kv in os.environ.get("VOICES", "").split(",") if "=" in kv)
REF_TEXT = {
    "judge": "Alright, alright. Settle down, both of you. I have seen a lot of nonsense in this courtroom, but this? This is a new record.",
    "other": "Yo, okay, listen. I'm not even playing right now. This is literally ours, and everybody knows it. Like, be so for real.",
}
kok = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
for slug in [s for s in os.environ.get("ONLY", "").split(",") if s]:
    ep = json.load(open(f"eps/{slug}.json"))
    os.makedirs(f"/tmp/cbrefs/{slug}", exist_ok=True)
    meta = {}
    for who, c in ep["cast"].items():
        v = OVR.get(who) or c.get("kokoro") or SLOT_DEFAULT.get(c.get("slot"), "am_michael")
        judge = c.get("slot") == "judge"
        a, sr = kok.create(REF_TEXT["judge" if judge else "other"], voice=v, speed=0.98 if judge else 1.05, lang="en-us")
        sf.write(f"/tmp/cbrefs/{slug}/ref_{who}.wav", a, sr)
        meta[who] = v
    json.dump(meta, open(f"/tmp/cbrefs/{slug}/voices.json", "w"))
    print(slug, meta)
