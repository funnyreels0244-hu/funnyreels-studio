"""Expressive voice lab (Dec 19): Chatterbox (MIT, Resemble AI) performing each line in a young American timbre.

Why: Asem liked the Gen Z slang but said the delivery didn't sound natural. The Phonon voices are posh British
timbres reading American slang. Here each character gets a short Kokoro-82M (Apache-2.0) American reference clip,
then Chatterbox clones that timbre and performs the line with emotion (Turbo understands [gasp] [laugh] tags).
Every take is Whisper-checked; the take with the lowest word error wins. ear.py scores liveliness.

env: ONLY=slug1,slug2  TAKES=2  ENGINE=auto|turbo|original  VOICES=ee=am_puck,lv=am_liam,un=am_onyx
out: /tmp/cbaudio_cx/<slug>/lineNN.wav + report.json (same lineNN.wav names cbrender reads)
"""
import json, os, re, sys, time
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = "/tmp/cbaudio_cx"
ONLY = [s for s in os.environ.get("ONLY", "christmastreegz").split(",") if s]
TAKES = int(os.environ.get("TAKES", "2"))
# REDO="slug:5,6,7;slug2:1,9" re-voices only those lines and keeps the rest from media:cbaudio (fetched to /tmp/prev/<slug>/)
REDO = {k: {int(x) for x in v.split(",") if x.strip()} for k, v in
        (p.split(":", 1) for p in os.environ.get("REDO", "").split(";") if ":" in p)}
ENGINE = os.environ.get("ENGINE", "auto")
SLOT_DEFAULT = {"left": "am_puck", "right": "am_liam", "judge": "am_onyx", "third": "am_fenrir"}
OVR = dict(kv.split("=") for kv in os.environ.get("VOICES", "").split(",") if "=" in kv)
REF_TEXT = {
    "judge": "Alright, alright. Settle down, both of you. I have seen a lot of nonsense in this courtroom, but this? This is a new record.",
    "other": "Yo, okay, listen. I'm not even playing right now. This is literally ours, and everybody knows it. Like, be so for real.",
}
TAG = re.compile(r"\[(laugh|chuckle|gasp|sigh|cough|groan|sniff|clear throat|shush)\]", re.I)


def _num(m):  # Dec 19 review: Whisper writes "1441", scripts say "fourteen forty one"; compare words to words
    try:
        from num2words import num2words
        n = int(m.group(0).replace(",", ""))
        return " " + num2words(n, to="year" if 1000 <= n <= 2099 else "cardinal") + " "
    except Exception:
        return m.group(0)


def norm(t):
    t = re.sub(r"\d[\d,]*", _num, t.lower()).replace("-", " ")
    return [w for w in re.sub(r"[^a-z0-9 ]", " ", t).split() if w != "and"]


def wer(ref, hyp):
    r, h = norm(ref), norm(hyp)
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev, d[j] = d[j], cur
    return d[len(h)] / max(1, len(r))


def main():
    import torch
    torch.set_num_threads(os.cpu_count() or 4)
    model, kind = None, None
    if ENGINE in ("auto", "turbo"):
        try:
            from chatterbox.tts_turbo import ChatterboxTurboTTS
            model, kind = ChatterboxTurboTTS.from_pretrained(device="cpu"), "turbo"
        except Exception as e:
            print("turbo unavailable:", repr(e)[:300])
    if model is None:
        from chatterbox.tts import ChatterboxTTS
        model, kind = ChatterboxTTS.from_pretrained(device="cpu"), "original"
    print("ENGINE", kind)
    from faster_whisper import WhisperModel
    asr = WhisperModel("base.en", device="cpu", compute_type="int8")
    try:
        import ear
    except Exception:
        ear = None
    for slug in ONLY:
        ep = json.load(open(f"eps/{slug}.json"))
        os.makedirs(f"{OUT}/{slug}/takes", exist_ok=True)
        refs = {}  # reference clips come from make_refs.py (Kokoro runs in its own venv so the installs never clash)
        vmeta = json.load(open(f"/tmp/cbrefs/{slug}/voices.json"))
        for who in ep["cast"]:
            p = f"{OUT}/{slug}/ref_{who}.wav"
            a, sr = sf.read(f"/tmp/cbrefs/{slug}/ref_{who}.wav", dtype="float32")
            sf.write(p, a, sr)
            refs[who] = (p, vmeta.get(who))
        rep = {"engine": kind, "voices": {k: v for k, (p, v) in refs.items()}, "lines": []}
        prev_rep = {}
        if slug in REDO and os.path.exists(f"/tmp/prev/{slug}/report.json"):
            prev_rep = {l["i"]: l for l in json.load(open(f"/tmp/prev/{slug}/report.json"))["lines"]}
        for i, ln in enumerate(ep["lines"]):
            if slug in REDO and i not in REDO[slug] and os.path.exists(f"/tmp/prev/{slug}/line{i:02d}.wav"):
                a, sr = sf.read(f"/tmp/prev/{slug}/line{i:02d}.wav", dtype="float32")
                sf.write(f"{OUT}/{slug}/line{i:02d}.wav", a, sr)
                old = dict(prev_rep.get(i, {"i": i, "who": ln["who"], "wer": 0.0}))
                old["kept"] = True
                rep["lines"].append(old)
                print(f"{slug} {i} kept from media")
                continue
            raw = ln.get("tts") or ln.get("say") or ln["text"]
            spoken = raw if kind == "turbo" else TAG.sub("", raw).strip()
            check = TAG.sub("", ln.get("say") or ln["text"]).strip()
            judge = ep["cast"][ln["who"]].get("slot") == "judge"
            best = None
            for k in range(TAKES):
                t0 = time.time()
                torch.manual_seed(1000 * i + k)
                if kind == "turbo":
                    w = model.generate(spoken, audio_prompt_path=refs[ln["who"]][0])
                else:
                    w = model.generate(spoken, audio_prompt_path=refs[ln["who"]][0],
                                       exaggeration=0.5 if judge else 0.75, cfg_weight=0.5 if judge else 0.35)
                a = w.squeeze().cpu().numpy().astype(np.float32)
                secs = time.time() - t0
                tp = f"{OUT}/{slug}/takes/line{i:02d}_t{k}.wav"
                sf.write(tp, a, model.sr)
                segs, _ = asr.transcribe(tp, language="en", beam_size=1)
                hyp = " ".join(s.text for s in segs).strip()
                e = wer(check, hyp)
                an = ear.analyse(tp) if ear else None
                live = an["liveliness"] if an else None
                secs_a = len(a) / model.sr
                wps = len(norm(check)) / max(0.3, secs_a)
                score = e - (live or 0) * 0.01  # words first, then liveliness breaks ties
                if len(norm(hyp)) > 1.5 * max(1, len(norm(check))) or wps > 6.5 or wps < 1.2:
                    score += 1.0  # hallucinated repeats / wrong length: avoid this take
                print(f"{slug} {i} take{k} wer={e:.3f} live={live} rtf={secs / max(0.1, len(a) / model.sr):.2f} | {hyp}")
                if best is None or score < best[0]:
                    best = (score, tp, e, live, hyp, secs, len(a) / model.sr)
            a, sr = sf.read(best[1], dtype="float32")
            sf.write(f"{OUT}/{slug}/line{i:02d}.wav", a, sr)
            rep["lines"].append({"i": i, "who": ln["who"], "text": check, "heard": best[4], "wer": round(best[2], 3),
                                 "liveliness": best[3], "cpu_s": round(best[5], 1), "audio_s": round(best[6], 2)})
        rep["flagged"] = [l["i"] for l in rep["lines"] if not l.get("kept") and l["wer"] > 0.15]  # lines a human/agent must re-check
        json.dump(rep, open(f"{OUT}/{slug}/report.json", "w"), indent=1)
        print(slug, "done", json.dumps({"engine": kind, "mean_wer": round(float(np.mean([l["wer"] for l in rep["lines"]])), 3)}))


if __name__ == "__main__":
    main()
