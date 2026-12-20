"""Variant A (control) references: Kokoro-82M (Apache-2.0) stock voice per character, same reference text as today's
tools/cb/make_refs.py. Runs in its own venv. out: /tmp/ab/krefs/ref_<who>.wav"""
import json, os
import soundfile as sf
from kokoro_onnx import Kokoro
LJ = json.load(open("tools/voiceab/lines.json"))
REF_TEXT = {
    "judge": "Alright, alright. Settle down, both of you. I have seen a lot of nonsense in this courtroom, but this? This is a new record.",
    "other": "Yo, okay, listen. I'm not even playing right now. This is literally ours, and everybody knows it. Like, be so for real.",
}
kok = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
os.makedirs("/tmp/ab/krefs", exist_ok=True)
for who, v in LJ["kokoro_control"].items():
    judge = who in LJ.get("judges", [])
    a, sr = kok.create(REF_TEXT["judge" if judge else "other"], voice=v, speed=0.98 if judge else 1.05,
                       lang="en-gb" if v.startswith("b") else "en-us")
    sf.write(f"/tmp/ab/krefs/ref_{who}.wav", a, sr)
    print(who, v)
