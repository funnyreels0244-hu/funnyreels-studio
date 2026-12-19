"""Round 2: Chatterbox Turbo (MIT) with EXTRA [laugh]/[chuckle]/[gasp] tags, cloning the SAME synthetic Kokoro reference clips the factory uses
(media:cbaudio/<slug>/ref_<who>.wav, copied to /tmp/refs). 2 takes per line (temperature 0.8 / 1.0), Whisper picks.
out: /tmp/vb/bake_cbturbo/<key>.wav + cb_log.json"""
import inspect, json, os, re, sys, time
import numpy as np, soundfile as sf, torch
sys.path.insert(0, "tools/cb"); sys.path.insert(0, "tools/voicebake2")
from faster_whisper import WhisperModel
from num2words import num2words
torch.set_num_threads(os.cpu_count() or 4)
from chatterbox.tts_turbo import ChatterboxTurboTTS
m = ChatterboxTurboTTS.from_pretrained(device="cpu")
src = inspect.getsource(m.generate)
info = {"signature": str(inspect.signature(m.generate)),
        "exaggeration_ignored_by_turbo": bool(re.search(r"exaggeration[^\n]*(not supported|ignored)|(not supported|ignored)[^\n]*exaggeration", src))}
print(info)
def _num(x):
    n = int(x.group(0).replace(",", "")); return " " + num2words(n, to="year" if 1000 <= n <= 2099 else "cardinal") + " "
def norm(t):
    t = re.sub(r"\d[\d,]*", _num, t.lower()).replace("-", " ")
    return [w for w in re.sub(r"[^a-z0-9 ]", " ", t).split() if w != "and"]
def wer(r, h):
    r, h = norm(r), norm(h); d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (r[i - 1] != h[j - 1]))
    return d[len(h)] / max(1, len(r))
asr = WhisperModel("base.en", device="cpu", compute_type="int8")
L = json.load(open("tools/voicebake2/lines.json"))["lines"]
OUT = "/tmp/vb/bake2_cbtags"; os.makedirs(OUT + "/takes", exist_ok=True)
times, log = {}, {"info": info, "lines": []}
for ln in L:
    ref = f"/tmp/refs/{ln['slug']}/ref_{ln['who']}.wav"
    best = None
    for k, (temp, ex) in enumerate([(0.8, 0.5 if ln["role"] == "judge" else 0.8), (1.0, 0.6 if ln["role"] == "judge" else 1.0)]):
        torch.manual_seed(100 * ln["i"] + k); t = time.time()
        w = m.generate(ln["cbtags_text"], audio_prompt_path=ref, temperature=temp, exaggeration=ex)
        dt = time.time() - t
        a = w.squeeze().cpu().numpy().astype(np.float32); tp = f"{OUT}/takes/{ln['key']}_t{k}.wav"; sf.write(tp, a, m.sr)
        segs, _ = asr.transcribe(tp, language="en", beam_size=1); hyp = " ".join(s.text for s in segs).strip()
        e = wer(ln["check"], hyp); wps = len(norm(ln["check"])) / max(0.3, len(a) / m.sr)
        sc = e + (1.0 if wps > 6.5 or wps < 1.0 or len(norm(hyp)) > 1.5 * max(1, len(norm(ln["check"]))) else 0)
        print(ln["key"], f"take{k} temp={temp} wer={e:.3f} cpu={dt:.1f}s audio={len(a)/m.sr:.1f}s | {hyp}")
        log["lines"].append({"key": ln["key"], "take": k, "temperature": temp, "exaggeration": ex, "wer": round(e, 3), "heard": hyp, "cpu_s": round(dt, 1)})
        if best is None or sc < best[0]: best = (sc, tp, dt)
    a, sr = sf.read(best[1], dtype="float32"); sf.write(f"{OUT}/{ln['key']}.wav", a, sr)
    times[f"bake2_cbtags/{ln['key']}"] = round(best[2], 1)
json.dump(log, open(f"{OUT}/cb_log.json", "w"), indent=1)
json.dump(times, open("/tmp/vb/times_cbtags.json", "w")); print(times)
