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
ENGINE = os.environ.get("ENGINE", "auto")
SLOT_DEFAULT = {"left": "am_puck", "right": "am_liam", "judge": "am_onyx", "third": "am_fenrir"}
OVR = dict(kv.split("=") for kv in os.environ.get("VOICES", "").split(",") if "=" in kv)
REF_TEXT = {
    "judge": "Alright, alright. Settle down, both of you. I have seen a lot of nonsense in this courtroom, but this? This is a new record.",
    "other": "Yo, okay, listen. I'm not even playing right now. This is literally ours, and everybody knows it. Like, be so for real.",
}
TAG = re.compile(r"\[(laugh|chuckle|gasp|sigh|cough|groan|sniff|clear throat|shush)\]", re.I)


def norm(t):
    return re.sub(r"[^a-z0-9 ]", " ", t.lower()).split()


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
    from kokoro_onnx import Kokoro
    kok = Kokoro(os.environ.get("KOKORO_MODEL", "kokoro-v1.0.onnx"), os.environ.get("KOKORO_VOICES", "voices-v1.0.bin"))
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
        refs = {}
        for who, c in ep["cast"].items():
            v = OVR.get(who) or c.get("kokoro") or SLOT_DEFAULT.get(c.get("slot"), "am_michael")
            txt = REF_TEXT["judge" if c.get("slot") == "judge" else "other"]
            a, sr = kok.create(txt, voice=v, speed=1.05 if c.get("slot") != "judge" else 0.98, lang="en-us")
            p = f"{OUT}/{slug}/ref_{who}.wav"
            sf.write(p, a, sr)
            refs[who] = (p, v)
        rep = {"engine": kind, "voices": {k: v for k, (p, v) in refs.items()}, "lines": []}
        for i, ln in enumerate(ep["lines"]):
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
                live = ear.analyse(tp)["liveliness"] if ear else None
                score = e - (live or 0) * 0.01  # words first, then liveliness breaks ties
                print(f"{slug} {i} take{k} wer={e:.3f} live={live} rtf={secs / max(0.1, len(a) / model.sr):.2f} | {hyp}")
                if best is None or score < best[0]:
                    best = (score, tp, e, live, hyp, secs, len(a) / model.sr)
            a, sr = sf.read(best[1], dtype="float32")
            sf.write(f"{OUT}/{slug}/line{i:02d}.wav", a, sr)
            rep["lines"].append({"i": i, "who": ln["who"], "text": check, "heard": best[4], "wer": round(best[2], 3),
                                 "liveliness": best[3], "cpu_s": round(best[5], 1), "audio_s": round(best[6], 2)})
        json.dump(rep, open(f"{OUT}/{slug}/report.json", "w"), indent=1)
        print(slug, "done", json.dumps({"engine": kind, "mean_wer": round(float(np.mean([l["wer"] for l in rep["lines"]])), 3)}))


if __name__ == "__main__":
    main()
