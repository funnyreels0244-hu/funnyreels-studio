"""Gemini TTS (free AI Studio key) for the voice bake-off. Lists the live TTS models, tries the newest first
(Interactions API, then generateContent), per-line style prompt + prebuilt voice per role.
out: /tmp/vb/bake_gemini/<key>.wav + gemini_log.json (no secrets)."""
import base64, io, json, os, re, time, wave
import requests
KEY = os.environ.get("GEMINI_API_KEY", "")
B = "https://generativelanguage.googleapis.com/v1beta"
H = {"x-goog-api-key": KEY, "Content-Type": "application/json"}
LJ = json.load(open("tools/voicebake/lines.json")); L = LJ["lines"]; VOICE = LJ["gemini_voices"]
CAND = os.environ.get("GEM_OUT", "bake_gemini"); SKEY = os.environ.get("GEM_STYLE", "style")
OUT = f"/tmp/vb/{CAND}"; os.makedirs(OUT, exist_ok=True)
log = {"voices": VOICE, "attempts": [], "models": [], "per_line": {}}
times = {}
def safe(t):
    t = str(t)
    return (t.replace(KEY, "***") if KEY else t)[:600]
def pcm2wav(pcm, sr=24000):
    b = io.BytesIO(); w = wave.open(b, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm); w.close()
    return b.getvalue()
try:
    r = requests.get(f"{B}/models", headers=H, params={"pageSize": 1000}, timeout=60)
    log["list_status"] = r.status_code
    ms = r.json().get("models", [])
    log["models"] = [{"name": m["name"], "methods": m.get("supportedGenerationMethods"), "display": m.get("displayName")}
                     for m in ms if "tts" in m["name"].lower() or "speech" in m["name"].lower()]
except Exception as e:
    log["list_err"] = safe(repr(e))
print("LIVE TTS MODELS:", json.dumps(log["models"], indent=1))
PREF = ["gemini-3.8-flash-tts", "gemini-3.1-flash-tts-preview", "gemini-3.8-flash-lite-tts", "gemini-2.5-flash-preview-tts"]
avail = [m["name"].split("/")[-1] for m in log["models"]]
order = [m for m in PREF if m in avail] + [m for m in avail if m not in PREF and "pro" not in m] + [m for m in PREF if m not in avail]
combos = [(m, ep) for m in order for ep in ("interactions", "gc")]
def call_interactions(model, text, style, voice):
    body = {"model": model, "input": [{"type": "user_input", "content": [{"type": "text", "text": text,
            "annotations": [{"type": "speech_metadata", "style": style}]}]}],
            "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": voice}]}}
    r = requests.post(f"{B}/interactions", headers=H, json=body, timeout=170)
    if r.status_code != 200: return None, r.status_code, safe(r.text)
    j = r.json(); data = None
    for s in j.get("steps", []):
        if s.get("type") == "model_output":
            for c in s.get("content", []):
                if c.get("type") == "audio" and c.get("data"): data = c["data"]
    if not data: return None, 200, "no audio: " + safe(json.dumps(j)[:500])
    raw = base64.b64decode(data)
    return (raw if raw[:4] == b"RIFF" else pcm2wav(raw)), 200, "ok"
def call_gc(model, text, style, voice):
    text = text.replace("<laugh>", "[laughs]")
    body = {"contents": [{"parts": [{"text": f"Say it {style}: {text}"}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    r = requests.post(f"{B}/models/{model}:generateContent", headers=H, json=body, timeout=170)
    if r.status_code != 200: return None, r.status_code, safe(r.text)
    j = r.json()
    try: d = j["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
    except Exception: return None, 200, "no audio: " + safe(json.dumps(j)[:500])
    raw = base64.b64decode(d)
    return (raw if raw[:4] == b"RIFF" else pcm2wav(raw)), 200, "ok"
chosen = None; dead = set()
for ln in L:
    voice = VOICE[ln["role"]]; raw = None
    tries = ([chosen] if chosen else []) + [c for c in combos if c != chosen and c[0] not in dead]
    for (m, ep) in tries:
        if m in dead: continue
        for attempt in range(3):
            t = time.time()
            try:
                raw, st, msg = (call_interactions if ep == "interactions" else call_gc)(m, ln["gem_text"], ln[SKEY], voice)
            except Exception as e:
                raw, st, msg = None, -1, safe(repr(e))
            dt = time.time() - t
            log["attempts"].append({"key": ln["key"], "model": m, "ep": ep, "status": st, "msg": "ok" if raw else msg, "secs": round(dt, 1)})
            print(ln["key"], m, ep, st, "ok" if raw else msg[:300])
            if raw: break
            if st == 429:
                if re.search(r"per ?day|PerDay|daily", msg, re.I): dead.add(m); break
                d = re.search(r'"retryDelay":\s*"(\d+)', msg); time.sleep(min(int(d.group(1)) if d else 30, 70) + 2); continue
            if st == 404: dead.add(m)
            break
        if raw:
            open(f"{OUT}/{ln['key']}.wav", "wb").write(raw)
            times[f"{CAND}/{ln['key']}"] = round(dt, 1); chosen = (m, ep)
            log["per_line"][ln["key"]] = {"model": m, "endpoint": ep, "voice": voice, "secs": round(dt, 1)}
            break
    time.sleep(6)
json.dump(log, open(f"{OUT}/gemini_log.json", "w"), indent=1)
json.dump(times, open(f"/tmp/vb/times_{CAND}.json", "w")); print(json.dumps(log["per_line"], indent=1))
