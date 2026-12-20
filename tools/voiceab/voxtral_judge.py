"""Second, independent judge family (best effort): Voxtral Mini 3B (Mistral, Apache-2.0, open weights) listens on the CPU
runner to the same blind clips (audio only) and answers a short version of the panel questions.
out: listen/voxtral.json"""
import glob, json, os, re, subprocess, time
import torch
from transformers import VoxtralForConditionalGeneration, AutoProcessor
MEDIA = os.environ.get("MEDIA", "media/voicelab/ab10"); os.makedirs("listen", exist_ok=True)
REPO = "mistralai/Voxtral-Mini-3B-2507"
torch.set_num_threads(os.cpu_count() or 4)
proc = AutoProcessor.from_pretrained(REPO)
model = VoxtralForConditionalGeneration.from_pretrained(REPO, torch_dtype=torch.bfloat16, device_map="cpu")
Q = ("You are a voice director for animated comedy shorts. Listen to the whole clip. Rate the VOICES and SOUND 1-10 and return ONLY JSON: "
     '{"sounds_human_not_ai": n, "characters_distinct": n, "energy_fits_line": n, "punchlines_land": n, "music_sfx_never_cover_words": n, '
     '"overall_audio": n, "swipe_second": n or null, "most_robotic_moment": "...", "best_moment": "..."}  '
     "1 = obviously AI text-to-speech / bad, 10 = indistinguishable from great human voice actors.")
files = sorted(glob.glob(f"{MEDIA}/vid/*.mp4")) + sorted(glob.glob(f"{MEDIA}/reels/*.mp3"))
res = {}
for f in files:
    wav = f"/tmp/{os.path.basename(f)}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-ac", "1", "-ar", "16000", wav], check=True)
    conv = [{"role": "user", "content": [{"type": "audio", "path": wav}, {"type": "text", "text": Q}]}]
    t = time.time()
    try:
        inp = proc.apply_chat_template(conv)
        inp = inp.to("cpu", dtype=torch.bfloat16)
        out = model.generate(**inp, max_new_tokens=260, do_sample=False)
        txt = proc.batch_decode(out[:, inp.input_ids.shape[1]:], skip_special_tokens=True)[0]
        m = re.search(r"\{.*\}", txt, re.S)
        try:
            r = json.loads(m.group(0)) if m else {"raw": txt}
        except Exception:
            r = {"raw": txt}
    except Exception as e:
        r = {"error": repr(e)[:300]}
    r["cpu_s"] = round(time.time() - t, 1)
    res[os.path.basename(f).rsplit(".", 1)[0]] = r
    print(os.path.basename(f), json.dumps(r)[:300], flush=True)
    json.dump({"model": REPO, "results": res}, open("listen/voxtral.json", "w"), indent=1)
