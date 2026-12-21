"""Dec 21 voice-fix test: make TAKES raw takes per line for one route (no picking here; pick.py does that the same way
for every route). MODE=cbx  Chatterbox ORIGINAL 500M, exaggeration EXAG (1.0), cfg CFG (0.3), tags stripped
MODE=qvd+qvc  Qwen3 VoiceDesign voices the line from the character description + a delivery direction (acting from
          instructions), then Chatterbox VC converts it onto the character's stored reference (same voice all week)
MODE=idx  IndexTTS-2 clones the stored reference, emotion from emo_vector (run inside the index-tts uv env)
in: tools/voicewed/lines6.json, /tmp/vrefs/<ref>.wav  out: /tmp/vw/<MODE>/takes/<id>_t<k>.wav + gen_log.json"""
import json, os, re, sys, time
import numpy as np, soundfile as sf, torch
torch.set_num_threads(os.cpu_count() or 4)
MODE = os.environ["MODE"]; TAKES = int(os.environ.get("TAKES") or 5); RNAME = os.environ.get("ROUTE_NAME") or MODE
EMO_SCALE = float(os.environ.get("EMO_SCALE") or 1.0)
L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lines6.json")))
OUT = f"/tmp/vw/{RNAME}/takes"; os.makedirs(OUT, exist_ok=True)
strip = lambda t: re.sub(r"\s+", " ", re.sub(r"\[[a-z ]+\]\s*", "", t)).strip()
log = {"mode": MODE, "route": RNAME, "emo_scale": EMO_SCALE, "takes": TAKES, "lines": []}
TEMPS = [0.8, 0.9, 0.75, 0.95, 0.85]
if MODE == "cbx":
    from chatterbox.tts import ChatterboxTTS
    m = ChatterboxTTS.from_pretrained(device="cpu")
    EX, CFG = float(os.environ.get("EXAG") or 1.0), float(os.environ.get("CFG") or 0.3)
    log.update(exaggeration=EX, cfg=CFG)
    def make(ln, k):
        torch.manual_seed(900 + 31 * k)
        a = m.generate(strip(ln["tts"]), audio_prompt_path=f"/tmp/vrefs/{ln['ref']}.wav", exaggeration=EX, cfg_weight=CFG, temperature=TEMPS[k % 5])
        return a.squeeze().cpu().numpy(), m.sr
elif MODE == "qvd":  # step 1 of qvc (own venv: qwen-tts and chatterbox pin different libs)
    from qwen_tts import Qwen3TTSModel
    try:
        q = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    except Exception as e:
        print("sdpa failed", repr(e)[:200]); q = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)
    OUT = "/tmp/vw/qvc/acted"; os.makedirs(OUT, exist_ok=True)
    def make(ln, k):
        torch.manual_seed(500 + 37 * k)
        w, sr = q.generate_voice_design(text=strip(ln["tts"]), language="English", instruct=L["chars"][ln["who"]] + " " + ln["direction"], max_new_tokens=1024)
        return np.asarray(w[0], dtype=np.float32).squeeze(), sr
elif MODE == "qvc":  # step 2: Chatterbox VC onto the character's stored reference
    from chatterbox.vc import ChatterboxVC
    vc = ChatterboxVC.from_pretrained("cpu")
    def make(ln, k):
        src = f"/tmp/vw/qvc/acted/{ln['id']}_t{k}.wav"
        if not os.path.exists(src):
            raise FileNotFoundError(src)
        a = vc.generate(audio=src, target_voice_path=f"/tmp/vrefs/{ln['ref']}.wav")
        return a.squeeze().cpu().numpy(), vc.sr
elif MODE == "idx":
    sys.path.insert(0, os.environ.get("ITTS", "/tmp/itts"))
    from indextts.infer_v2 import IndexTTS2
    d = os.environ.get("ITTS", "/tmp/itts") + "/checkpoints_2"
    m = IndexTTS2(cfg_path=f"{d}/config.yaml", model_dir=d, use_fp16=False, use_cuda_kernel=False, use_deepspeed=False)
    def make(ln, k):
        torch.manual_seed(700 + 41 * k); p = f"/tmp/vw/{RNAME}/_t.wav"
        m.infer(spk_audio_prompt=f"/tmp/vrefs/{ln['ref']}.wav", text=strip(ln["tts"]), output_path=p, emo_vector=[round(v * EMO_SCALE, 3) for v in ln["emo"]],
                use_random=False, verbose=False)
        a, sr = sf.read(p, dtype="float32"); return (a if a.ndim == 1 else a.mean(1)), sr
for ln in L["lines"]:
    for k in range(TAKES):
        t0 = time.time()
        try:
            a, sr = make(ln, k)
        except Exception as e:
            print(ln["id"], k, "FAILED", repr(e)[:300], flush=True); log["lines"].append({"id": ln["id"], "k": k, "error": repr(e)[:300]}); continue
        sf.write(f"{OUT}/{ln['id']}_t{k}.wav", np.asarray(a, dtype=np.float32), sr)
        log["lines"].append({"id": ln["id"], "k": k, "audio_s": round(len(a) / sr, 2), "cpu_s": round(time.time() - t0, 1)})
        print(MODE, log["lines"][-1], flush=True)
        json.dump(log, open(f"/tmp/vw/{RNAME}_gen_log.json", "w"), indent=1)
