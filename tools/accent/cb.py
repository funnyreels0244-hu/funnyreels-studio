"""venv B (chatterbox-tts, MIT). now = today's production voice; turbo_nat = Turbo with the native-language ref;
mtl_en = Chatterbox Multilingual speaking English from the native ref; mtl_nat = same but told the text is the native language (strongest accent)."""
import json, os, inspect, glob
import numpy as np, soundfile as sf, torch
torch.set_num_threads(os.cpu_count() or 4)
CODE = os.environ["CODE"]; C = json.load(open("tools/accent/spec.json"))["countries"][CODE]; O = f"/tmp/ac/{CODE}"; os.makedirs(O, exist_ok=True)
OLD = {"uk": "uk_live"}.get(CODE, CODE); old = f"/tmp/old/{OLD}.wav"
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m = ChatterboxMultilingualTTS.from_pretrained(device=torch.device("cpu")); print(inspect.signature(m.generate))
def save(p, w): sf.write(p, w.squeeze().cpu().numpy().astype(np.float32), m.sr)
nat = f"{O}/native.wav"
if not os.path.exists(nat):   # Danish, Dutch: the multilingual model speaks the native line in today's designed timbre
    torch.manual_seed(5); save(nat, m.generate(C["native"], language_id=C["mtl"], audio_prompt_path=old, exaggeration=.7, cfg_weight=.4)); print("native via mtl")
for i, t in enumerate(C["lines"]):
    for tag, lang, ex, cf in [("mtl_en", "en", .65, .5)] + ([("mtl_nat", C["mtl"], .6, .5)] if C.get("mtl") else [("mtl_en_low", "en", .8, .3)]):
        try: torch.manual_seed(21 + i); save(f"{O}/{tag}_{i}.wav", m.generate(t, language_id=lang, audio_prompt_path=nat, exaggeration=ex, cfg_weight=cf)); print(tag, i, flush=True)
        except Exception as e: print("fail", tag, i, repr(e)[:200])
del m
from chatterbox.tts_turbo import ChatterboxTurboTTS
m = ChatterboxTurboTTS.from_pretrained(device="cpu")
for i, t in enumerate(C["lines"]):
    for tag, ref in [("now", old), ("turbo_nat", nat)]:
        try: torch.manual_seed(31 + i); save(f"{O}/{tag}_{i}.wav", m.generate(t, audio_prompt_path=ref, temperature=.85)); print(tag, i, flush=True)
        except Exception as e: print("fail", tag, i, repr(e)[:200])
