"""Blind judge: Whisper word error + a free Gemini model that guesses the accent WITHOUT being told the country."""
import base64, glob, json, os, random, subprocess, sys
sys.path.insert(0, "tools/voiceab"); sys.path.insert(0, "tools/cb")
from common import wer, transcribe
from faster_whisper import WhisperModel
import listen as Lm
S = json.load(open("tools/accent/spec.json"))["countries"]; asr = WhisperModel("base.en", device="cpu", compute_type="int8")
av = Lm.pick_models(); J = Lm.Model(av.get("flash", []) + av.get("lite", []), "flash+lite") if isinstance(av, dict) else Lm.Model(av, "x")
P = """You are a dialect coach casting a warm, funny animated cartoon where every character is a country. You hear {n} clips of the SAME English line, "{line}".
For EACH clip, judge only what you hear. Do not assume all clips have the same accent; some may have none.
Return ONLY JSON: {{"clips":[{{"clip":1,"accent_heard":"which country the speaker sounds like they are from (or 'american'/'neutral')","sure":1-10,"accent_quality":1-10 (10 = like a real native of that country speaking good English, 1 = fake or absent),
"human":1-10 (10 = real voice actor, 1 = robot),"energy":1-10,"clear":1-10 (every word understood on a phone),"mocking":true/false,"note":"short"}}]}}"""
R = {}
ONLY = os.environ.get("CODES", "").split()
for code in (ONLY or sorted(S)):
    d = f"ac/{code}"
    if not os.path.isdir(d): continue
    R[code] = {}
    for i, line in enumerate(S[code]["lines"]):
        fs = sorted(f for f in glob.glob(f"{d}/*_{i}.wav") if "native" not in f); random.Random(code + str(i)).shuffle(fs); parts = [{"text": P.format(n=len(fs), line=line)}]
        for k, f in enumerate(fs):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-af", "loudnorm=I=-16", "-ar", "24000", "-ac", "1", "/tmp/x.wav"], check=True)
            parts += [{"text": f"Clip {k+1}:"}, {"inline_data": {"mime_type": "audio/wav", "data": base64.b64encode(open("/tmp/x.wav", "rb").read()).decode()}}]
        r = J.call(parts, gap=6.0); C = {c.get("clip"): c for c in (r.get("clips", []) if isinstance(r, dict) else [])}
        if not C: print("judge failed", code, i, str(r)[:200])
        for k, f in enumerate(fs):
            v = os.path.basename(f)[:-6]; R[code].setdefault(v, []).append({"line": i, "wer": round(wer(line, transcribe(asr, f, 1)), 2), "model": J.name, **C.get(k + 1, {})})
    json.dump(R[code], open(f"ac/scores_{code}.json", "w"), indent=1)
    print("==", code)
    for v, rs in sorted(R[code].items()):
        g = lambda k: round(sum(float(x.get(k) or 0) for x in rs) / len(rs), 1); print(f"  {v:11s} quality {g('accent_quality')} sure {g('sure')} human {g('human')} energy {g('energy')} clear {g('clear')} wer {g('wer')} heard {[x.get('accent_heard') for x in rs]} mocking {sum(bool(x.get('mocking')) for x in rs)}", flush=True)
json.dump(R, open("ac/scores.json", "w"), indent=1)
