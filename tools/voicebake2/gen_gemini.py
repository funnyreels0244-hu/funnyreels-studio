"""Gemini TTS (free AI Studio key), bake-off round 2. Free tier is tiny (gemini-3.8-flash-tts: 10 requests/day, 3/min),
so each character's lines in one episode go in ONE request (one content item per line, each with its own style note),
then the audio is cut back into lines at the longest pauses. Falls back to one request per line if a cut fails.
out: /tmp/vb/bake2_gemini/<key>.wav + gemini_log.json (no secrets)."""
import base64, io, json, os, re, time, wave
import numpy as np, requests
KEY = os.environ.get("GEMINI_API_KEY", "")
B = "https://generativelanguage.googleapis.com/v1beta"
H = {"x-goog-api-key": KEY, "Content-Type": "application/json"}
LJ = json.load(open("tools/voicebake2/lines.json")); L = LJ["lines"]; VOICE = LJ["gemini_voices"]; RS = LJ["role_style"]
CAND = os.environ.get("GEM_OUT", "bake2_gemini"); OUT = f"/tmp/vb/{CAND}"; os.makedirs(OUT, exist_ok=True)
PREF = [m for m in os.environ.get("GEM_MODELS", "gemini-3.8-flash-tts,gemini-3.8-flash-lite-tts,gemini-2.5-flash-preview-tts,gemini-3.1-flash-tts-preview").split(",") if m]
log = {"voices": VOICE, "models_pref": PREF, "attempts": [], "per_line": {}, "groups": []}; times = {}
def safe(t): t = str(t); return (t.replace(KEY, "***") if KEY else t)[:700]
try:
    r = requests.get(f"{B}/models", headers=H, params={"pageSize": 1000}, timeout=60)
    log["live_tts_models"] = [m["name"] for m in r.json().get("models", []) if "tts" in m["name"].lower()]
    r = requests.get(f"{B}/voices", headers=H, timeout=60); log["voices_status"] = r.status_code
    if r.status_code == 200: log["voices_list"] = safe(json.dumps(r.json()))[:600]
except Exception as e: log["list_err"] = safe(repr(e))
print("LIVE TTS MODELS:", log.get("live_tts_models"))
def wav_of(raw, sr=24000):
    if raw[:4] == b"RIFF":
        w = wave.open(io.BytesIO(raw)); sr = w.getframerate(); raw = w.readframes(w.getnframes())
    return np.frombuffer(raw, dtype=np.int16).copy(), sr
def save(path, a, sr):
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(a.astype(np.int16).tobytes()); w.close()
def interactions(model, items, voice):
    content = [{"type": "text", "text": t, "annotations": [{"type": "speech_metadata", "style": s}]} for t, s in items]
    body = {"model": model, "input": [{"type": "user_input", "content": content}], "response_format": {"type": "audio"},
            "generation_config": {"speech_config": [{"voice": voice}]}}
    r = requests.post(f"{B}/interactions", headers=H, json=body, timeout=170)
    if r.status_code != 200: return None, r.status_code, safe(r.text)
    datas = [c["data"] for s in r.json().get("steps", []) if s.get("type") == "model_output" for c in s.get("content", []) if c.get("type") == "audio" and c.get("data")]
    if not datas: return None, 200, "no audio: " + safe(r.text[:400])
    return [base64.b64decode(d) for d in datas], 200, "ok"
def gc(model, items, voice):
    if len(items) == 1: prompt = f"Say it {items[0][1]}: {items[0][0]}"
    else: prompt = "Read each numbered line in character, as directed, with a clear two-second pause between lines. Do not read the numbers or the directions.\n" + \
        "\n".join(f"{i+1}. ({s}) {t}" for i, (t, s) in enumerate(items))
    body = {"contents": [{"parts": [{"text": prompt.replace("<laugh>", "[laughs]")}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    r = requests.post(f"{B}/models/{model}:generateContent", headers=H, json=body, timeout=170)
    if r.status_code != 200: return None, r.status_code, safe(r.text)
    try: return [base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])], 200, "ok"
    except Exception: return None, 200, "no audio: " + safe(r.text[:400])
def split(a, sr, n):
    if n == 1: return [a]
    hop = int(0.02 * sr); fr = len(a) // hop
    rms = np.sqrt(np.mean(a[:fr * hop].astype(np.float64).reshape(fr, hop) ** 2, axis=1) + 1e-9)
    sil = rms < max(rms.max() * 0.025, 40)
    nz = np.where(~sil)[0]
    if len(nz) == 0: return None
    runs, s = [], None
    for i in range(nz[0], nz[-1] + 1):
        if sil[i] and s is None: s = i
        if not sil[i] and s is not None: runs.append((i - s, s, i)); s = None
    runs = sorted(runs, reverse=True)[:n - 1]
    if len(runs) < n - 1 or runs[-1][0] * 0.02 < 0.18: return None
    cuts = sorted((st + en) // 2 * hop for _, st, en in runs)
    return [a[x:y] for x, y in zip([0] + cuts, cuts + [len(a)])]
def trim(a, sr):
    hop = int(0.01 * sr); fr = len(a) // hop
    if fr < 3: return a
    rms = np.sqrt(np.mean(a[:fr * hop].astype(np.float64).reshape(fr, hop) ** 2, axis=1) + 1e-9)
    nz = np.where(rms > max(rms.max() * 0.02, 30))[0]
    if len(nz) == 0: return a
    return a[max(0, (nz[0] - 6) * hop): min(len(a), (nz[-1] + 12) * hop)]
dead = set(); last = [0.0]
def call(items, voice):
    for m in PREF:
        if m in dead: continue
        for ep in (("interactions", "gc") if "3.8" in m else ("gc",)):
            for attempt in range(3):
                wait = 21 - (time.time() - last[0])
                if wait > 0: time.sleep(wait)
                t = time.time(); last[0] = t
                try: res, st, msg = (interactions if ep == "interactions" else gc)(m, items, voice)
                except Exception as e: res, st, msg = None, -1, safe(repr(e))
                dt = time.time() - t
                log["attempts"].append({"n_lines": len(items), "model": m, "ep": ep, "status": st, "msg": "ok" if res else msg, "secs": round(dt, 1)})
                print(m, ep, len(items), st, "ok" if res else msg[:300], flush=True)
                if res: return res, m, ep, dt
                if st == 429:
                    if re.search(r"per ?day|PerDay|daily|requests per day", msg, re.I): dead.add(m); break
                    d = re.search(r"retry in (\d+(?:\.\d+)?)s|\"retryDelay\":\s*\"(\d+)", msg)
                    time.sleep(min(float((d.group(1) or d.group(2))) if d else 30, 70) + 2); continue
                if st == 404: dead.add(m)
                break
            if m in dead: break
    return None, None, None, None
groups = {}
for ln in L: groups.setdefault((ln["slug"], ln["role"]), []).append(ln)
for (slug, role), G in groups.items():
    voice = VOICE[role]; items = [(ln["gem_text"], ln["style"]) for ln in G]
    res, m, ep, dt = call(items, voice); parts = None
    if res:
        if len(res) == len(G): parts = [wav_of(x) for x in res]
        else:
            dec = [wav_of(x) for x in res]; sr = dec[0][1]; a = np.concatenate([d[0] for d in dec])
            sp = split(a, sr, len(G)); parts = [(p, sr) for p in sp] if sp else None
    log["groups"].append({"slug": slug, "role": role, "n": len(G), "model": m, "ep": ep, "split_ok": bool(parts), "secs": round(dt or 0, 1)})
    if parts:
        for ln, (p, sr) in zip(G, parts):
            save(f"{OUT}/{ln['key']}.wav", trim(p, sr), sr); times[f"{CAND}/{ln['key']}"] = round(dt / len(G), 1)
            log["per_line"][ln["key"]] = {"model": m, "endpoint": ep, "voice": voice, "batched": len(G), "api_s": round(dt / len(G), 1)}
        continue
    for ln in G:   # fallback: one request per line
        res, m, ep, dt = call([(ln["gem_text"], ln["style"])], voice)
        if not res: continue
        a, sr = wav_of(res[0]); save(f"{OUT}/{ln['key']}.wav", trim(a, sr), sr); times[f"{CAND}/{ln['key']}"] = round(dt, 1)
        log["per_line"][ln["key"]] = {"model": m, "endpoint": ep, "voice": voice, "batched": 1, "api_s": round(dt, 1)}
    json.dump(log, open(f"{OUT}/gemini_log.json", "w"), indent=1)
json.dump(log, open(f"{OUT}/gemini_log.json", "w"), indent=1)
json.dump(times, open(f"/tmp/vb/times_{CAND}.json", "w")); print(json.dumps(log["groups"], indent=1)); print(json.dumps(log["per_line"], indent=1))
