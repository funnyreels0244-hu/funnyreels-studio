"""One method per call, all its lines joined (longer evidence), no country names in the lines. The judge gives odds for 3 countries. Two runs each."""
import base64, glob, json, os, re, subprocess, sys
import numpy as np, soundfile as sf, librosa
sys.path.insert(0, "tools/voiceab"); from common import wer, transcribe
import listen as Lm
from faster_whisper import WhisperModel
CODE = os.environ["CODE"]; ALL = json.load(open("tools/accent/lines2.json")); C = ALL[CODE]; O = f"/tmp/a2/{CODE}"; asr = WhisperModel("small.en", device="cpu", compute_type="int8")
av = Lm.pick_models(); F = av if isinstance(av, list) else av["flash"]; J = Lm.Model(sorted(F, key=lambda n: n != "gemini-3-flash-preview"), "j")
NM = {"it": ["ital"], "es": ["spain", "spanish"], "jp": ["japan"], "br": ["brazil", "portug"], "dk": ["denmark", "danish", "norw", "swed", "scandinav"], "sco": ["scot"], "ua": ["ukrain", "russia", "belarus"], "pl": ["poland", "polish"], "is": ["iceland", "norw", "scandinav", "danish", "denmark", "swed", "faroe"], "fr": ["france", "french"], "de": ["german", "austria", "swiss", "switz"], "uk": ["engl", "brit", "united kingdom"]}[CODE]
P = """Listen to ONE speaker in a funny cartoon. Where is this speaker from, judging ONLY the accent? The words are not a clue. Be a strict dialect coach: if it is a plain American or British voice, say so.
Return ONLY JSON: {"guesses":[{"country":"...","percent":0-100},{...},{...}],"accent_strength":0-10 (0 = none, 10 = very thick),"believable":1-10 (real person from there, not a bad impression),"human":1-10,"clear":1-10 (understood on a phone the first time),"funny_cartoon_energy":1-10,"insulting":true/false,"what_you_heard":"exact words"}"""
R = {}
for m in sorted({os.path.basename(f).rsplit("_", 1)[0] for f in glob.glob(O + "/*.wav") if "group" not in f}):
    ws = []; W = []
    for i, (say, *_) in enumerate(C["lines"]):
        f = f"{O}/{m}_{i}.wav"
        if os.path.exists(f): W.append(round(wer(say, transcribe(asr, f, 5)), 2))
    try:
        for i in C["group"]: y, _ = librosa.load(f"{O}/{m}_{i}.wav", sr=24000); y, _ = librosa.effects.trim(y, top_db=35); ws += [y * .1 / (np.sqrt(np.mean(y ** 2)) + 1e-6), np.zeros(8000)]
    except Exception as e: print("skip", m, repr(e)[:80]); continue
    sf.write(f"{O}/group_{m}.wav", np.clip(np.concatenate(ws), -.99, .99), 24000); b = base64.b64encode(open(f"{O}/group_{m}.wav", "rb").read()).decode(); rs = []
    for _ in range(2):
        r = J.call([{"text": P}, {"inline_data": {"mime_type": "audio/wav", "data": b}}], gap=6.0)
        if isinstance(r, dict) and r.get("guesses"): rs.append(r)
    pr = [sum(float(g.get("percent") or 0) for g in r["guesses"] if any(n in str(g.get("country")).lower() for n in NM)) for r in rs]; av_ = lambda k: round(float(np.mean([float(r.get(k) or 0) for r in rs])), 1) if rs else None
    R[m] = {"right_country_percent": round(float(np.mean(pr))) if pr else None, "strength": av_("accent_strength"), "believable": av_("believable"), "human": av_("human"), "clear": av_("clear"), "energy": av_("funny_cartoon_energy"), "insulting": sum(bool(r.get("insulting")) for r in rs), "wer": W, "guesses": [r["guesses"][:3] for r in rs], "heard": [r.get("what_you_heard") for r in rs], "model": J.name}
    json.dump(R, open(f"{O}/scores.json", "w"), indent=1, ensure_ascii=False); x = R[m]; print(f"{CODE} {m:14s} right {x['right_country_percent']}% strength {x['strength']} believable {x['believable']} human {x['human']} clear {x['clear']} energy {x['energy']} insulting {x['insulting']} wer {W} {[(g['country'], g['percent']) for r in rs for g in r['guesses'][:2]]}", flush=True)
