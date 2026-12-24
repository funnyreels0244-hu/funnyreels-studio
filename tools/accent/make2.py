"""CODE, STAGE=qwen|cbx|small. out /tmp/a2/<code>/<method>_<i>.wav"""
import json, os, sys
import numpy as np, soundfile as sf, torch
torch.set_num_threads(os.cpu_count() or 4); CODE = os.environ["CODE"]; C = json.load(open("tools/accent/lines2.json"))[CODE]; O = f"/tmp/a2/{CODE}"; os.makedirs(O, exist_ok=True); L = C["lines"]; NAT = "/tmp/nat/native.wav"; st = os.environ["STAGE"]
S1 = json.load(open("tools/accent/spec.json"))["countries"].get(CODE, {})
ONLY = [x for x in os.environ.get("ONLY", "").split(",") if x]; LINES = [x for x in os.environ.get("LINES", "").split(",") if x]
def tryit(tag, i, f):
    if ONLY and tag not in ONLY and tag + "+vc" not in ONLY: return
    if LINES and not (len(L[i]) > 2 and any(L[i][2] == x or L[i][2].startswith(x + ":") for x in LINES)): return
    try:
        w, sr = f(); w = np.asarray(w, np.float32).squeeze(); sf.write(f"{O}/{tag}_{i}.wav", w, sr); print(tag, i, round(len(w) / sr, 2), flush=True)
    except Exception as e: print("fail", tag, i, repr(e)[:200], flush=True)
if st == "qwen":
    from qwen_tts import Qwen3TTSModel
    load = lambda m: Qwen3TTSModel.from_pretrained(m, device_map="cpu", dtype=torch.float32)
    d = load("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign")
    def des(t, lang, seed):
        torch.manual_seed(seed); w, sr = d.generate_voice_design(text=t, language=lang, instruct=C["thick"], max_new_tokens=900); return w[0], sr
    for i, (say, resp, *_) in enumerate(L):
        tryit("design", i, lambda: des(resp if C.get("kind") else say, "English", 70))
        if C.get("qwen"): tryit("designnat", i, lambda: des(say, C["qwen"], 70)); tryit("designresp", i, lambda: des(resp, C["qwen"], 70))
    del d
    if C.get("qwen"):
        b = load("Qwen/Qwen3-TTS-12Hz-1.7B-Base"); a, sr = sf.read(NAT, dtype="float32"); p = b.create_voice_clone_prompt(ref_audio=(a, sr), ref_text=S1["native"], x_vector_only_mode=False)
        for i, (say, resp, *_) in enumerate(L):
            def g():
                torch.manual_seed(9 + i); w, r = b.generate_voice_clone(text=resp, language=C["qwen"], voice_clone_prompt=p, max_new_tokens=600); return w[0], r
            tryit("qwenresp", i, g)
if st == "cbx" and C.get("mtl"):
    _tl = torch.load; torch.load = lambda *a, **k: _tl(*a, **{**k, "map_location": "cpu"})
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    for i, (say, resp, *_) in enumerate(L):
        def g():
            torch.manual_seed(9 + i); return m.generate(resp, language_id=C["mtl"], audio_prompt_path=NAT, exaggeration=.65, cfg_weight=.5).squeeze().cpu().numpy(), m.sr
        tryit("mtlresp", i, g)
        def g2():
            torch.manual_seed(9 + i); return m.generate(say, language_id=C["mtl"], audio_prompt_path=NAT, exaggeration=.6, cfg_weight=.5).squeeze().cpu().numpy(), m.sr
        tryit("mtlnat", i, g2)
    del m
if st == "cbx" and os.path.exists(NAT):   # keep the accent, swap the timbre to our own designed voice
    import glob
    _t2 = torch.load; torch.load = lambda *a, **k: _t2(*a, **{**k, "map_location": "cpu"})
    from chatterbox.vc import ChatterboxVC
    vc = ChatterboxVC.from_pretrained("cpu")
    for f in sorted(glob.glob(O + "/piper*_*.wav") + glob.glob(O + "/vctk*_*.wav") + glob.glob(O + "/kokoro*_*.wav")):
        t, i = os.path.basename(f)[:-4].rsplit("_", 1)
        tryit(t + "+vc", int(i), lambda: (vc.generate(f, target_voice_path=NAT).squeeze().cpu().numpy(), vc.sr))
if st == "small":
    import urllib.request as U
    def get(u, p):
        if not os.path.exists(p): U.urlretrieve(u, p)
        return p
    if C.get("piper"):
        from piper import PiperVoice, SynthesisConfig
        n = C["piper"].split("/"); H = f"https://huggingface.co/rhasspy/piper-voices/resolve/main/{C['piper']}/{n[1]}-{n[2]}-{n[3]}.onnx"; pv = PiperVoice.load(get(H, "/tmp/pv.onnx"), config_path=get(H + ".json", "/tmp/pv.onnx.json"))
        for i, (say, resp, *_) in enumerate(L):
            def g():
                c = list(pv.synthesize(resp, syn_config=SynthesisConfig(speaker_id=C.get("spk"), length_scale=1.0, noise_scale=.8))); return np.concatenate([x.audio_float_array for x in c]), c[0].sample_rate
            tryit("piperresp", i, g)
    if CODE == "uk":
        from kokoro_onnx import Kokoro
        R = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"; k = Kokoro(get(R + "kokoro-v1.0.onnx", "/tmp/k.onnx"), get(R + "voices-v1.0.bin", "/tmp/k.bin"))
        for v in ("bm_george", "bm_fable", "bm_lewis"):
            for i, (say, *_) in enumerate(L): tryit("kokoro-" + v[3:], i, lambda: k.create(say, voice=v, speed=.98, lang="en-gb"))
    if CODE in ("sco", "uk"):
        from piper import PiperVoice, SynthesisConfig
        H = "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_GB/vctk/medium/en_GB-vctk-medium.onnx"; v = PiperVoice.load(get(H, "/tmp/v.onnx"), config_path=get(H + ".json", "/tmp/v.onnx.json")); M = json.load(open("/tmp/v.onnx.json"))["speaker_id_map"]
        for sp in (("p246", "p252", "p281") if CODE == "sco" else ("p232", "p256")):
            if sp not in M: print("no", sp); continue
            for i, (say, *_) in enumerate(L):
                def g():
                    c = list(v.synthesize(say, syn_config=SynthesisConfig(speaker_id=M[sp], length_scale=.95, noise_scale=.8))); return np.concatenate([x.audio_float_array for x in c]), c[0].sample_rate
                tryit("vctk-" + sp, i, g)
