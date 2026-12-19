"""Gemini TTS round 2, 'duo' variant (hint V1): one request per SCENE with up to 2 speakers (multi-speaker), so lines are
answered, not read. 4 requests cover both episodes. Short per-turn styles. Split back into lines at pauses, falling back to
Whisper word timestamps. out: /tmp/vb/bake2_gemduo/<key>.wav + gemduo_log.json (no secrets)."""
import base64, io, json, os, re, time, wave
import numpy as np, requests
KEY = os.environ.get("GEMINI_API_KEY", "")
B = "https://generativelanguage.googleapis.com/v1beta"
H = {"x-goog-api-key": KEY, "Content-Type": "application/json"}
LJ = json.load(open("tools/voicebake2/lines.json")); L = {l["key"]: l for l in LJ["lines"]}
VOICE = dict(LJ["gemini_voices"], **json.loads(os.environ.get("GEM_VOICES") or "{}"))
CAND = os.environ.get("GEM_OUT", "bake2_gemduo"); OUT = f"/tmp/vb/{CAND}"; os.makedirs(OUT, exist_ok=True)
PREF = [m for m in os.environ.get("GEM_MODELS", "gemini-3.8-flash-tts,gemini-3.8-flash-lite-tts,gemini-2.5-flash-preview-tts").split(",") if m]
SPK = {"left": "Lefty", "right": "Righty", "third": "Third", "judge": "Judge"}
log = {"voices": VOICE, "models_pref": PREF, "attempts": [], "groups": [], "per_line": {}}; times = {}
def safe(t): t = str(t); return (t.replace(KEY, "***") if KEY else t)[:700]
def wav_of(raw, sr=24000):
    if raw[:4] == b"RIFF":
        w = wave.open(io.BytesIO(raw)); sr = w.getframerate(); raw = w.readframes(w.getnframes())
    return np.frombuffer(raw, dtype=np.int16).copy(), sr
def save(path, a, sr):
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(a.astype(np.int16).tobytes()); w.close()
def req_interactions(model, G, roles, fmt):
    if fmt == "meta_speaker":
        content = [{"type": "text", "text": L[k]["gem_text"], "annotations": [{"type": "speech_metadata", "speaker": SPK[L[k]["role"]], "style": L[k]["style_short"]}]} for k in G]
    else:
        content = [{"type": "text", "text": f'{SPK[L[k]["role"]]}: {L[k]["gem_text"]}', "annotations": [{"type": "speech_metadata", "style": L[k]["style_short"]}]} for k in G]
    sc = {"speakers": [{"speaker": SPK[r], "voice": VOICE[r]} for r in roles]} if len(roles) > 1 else [{"voice": VOICE[roles[0]]}]
    body = {"model": model, "input": [{"type": "user_input", "content": content}], "response_format": {"type": "audio"}, "generation_config": {"speech_config": sc}}
    r = requests.post(f"{B}/interactions", headers=H, json=body, timeout=170)
    if r.status_code != 200: return None, r.status_code, safe(r.text)
    datas = [c["data"] for s in r.json().get("steps", []) if s.get("type") == "model_output" for c in s.get("content", []) if c.get("type") == "audio" and c.get("data")]
    return ([base64.b64decode(d) for d in datas], 200, "ok") if datas else (None, 200, "no audio: " + safe(r.text[:400]))
def req_gc(model, G, roles, fmt):
    tr = "\n".join(f'{SPK[L[k]["role"]]}: ({L[k]["style_short"]}) {L[k]["gem_text"].replace("<laugh>", "[laughs]")}' for k in G)
    prompt = "TTS the following scene. The words in brackets are acting directions, do not read them aloud.\n" + tr
    if len(roles) > 1:
        sc = {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [{"speaker": SPK[r], "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE[r]}}} for r in roles]}}
    else: sc = {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE[roles[0]]}}}
    body = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": sc}}
    r = requests.post(f"{B}/models/{model}:generateContent", headers=H, json=body, timeout=170)
    if r.status_code != 200: return None, r.status_code, safe(r.text)
    try: return [base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])], 200, "ok"
    except Exception: return None, 200, "no audio: " + safe(r.text[:400])
dead = set(); last = [0.0]
def call(G, roles):
    for m in PREF:
        if m in dead: continue
        tries = [("interactions", "meta_speaker"), ("interactions", "prefix"), ("gc", "")] if "3.8" in m else [("gc", "")]
        for ep, fmt in tries:
            for attempt in range(3):
                wait = 21 - (time.time() - last[0])
                if wait > 0: time.sleep(wait)
                t = time.time(); last[0] = t
                try: res, st, msg = (req_interactions if ep == "interactions" else req_gc)(m, G, roles, fmt)
                except Exception as e: res, st, msg = None, -1, safe(repr(e))
                dt = time.time() - t
                log["attempts"].append({"group": G, "model": m, "ep": ep, "fmt": fmt, "status": st, "msg": "ok" if res else msg, "secs": round(dt, 1)})
                print(m, ep, fmt, G, st, "ok" if res else msg[:300], flush=True)
                if res: return res, m, ep, fmt, dt
                if st == 429:
                    if re.search(r"per ?day|PerDay|daily", msg, re.I): dead.add(m); break
                    d = re.search(r"retry in (\d+(?:\.\d+)?)s|\"retryDelay\":\s*\"(\d+)", msg)
                    time.sleep(min(float((d.group(1) or d.group(2))) if d else 30, 70) + 2); continue
                if st == 404: dead.add(m)
                break
            if m in dead: break
    return None, None, None, None, None
def rms_frames(a, sr, hop_s):
    hop = int(hop_s * sr); fr = len(a) // hop
    return np.sqrt(np.mean(a[:fr * hop].astype(np.float64).reshape(fr, hop) ** 2, axis=1) + 1e-9), hop
def split_sil(a, sr, n, min_gap=0.12):
    if n == 1: return [a]
    rms, hop = rms_frames(a, sr, 0.02); sil = rms < max(rms.max() * 0.025, 40); nz = np.where(~sil)[0]
    if len(nz) == 0: return None
    runs, s = [], None
    for i in range(nz[0], nz[-1] + 1):
        if sil[i] and s is None: s = i
        if not sil[i] and s is not None: runs.append((i - s, s, i)); s = None
    runs = sorted(runs, reverse=True)[:n - 1]
    if len(runs) < n - 1 or runs[-1][0] * 0.02 < min_gap: return None
    cuts = sorted((st + en) // 2 * hop for _, st, en in runs)
    return [a[x:y] for x, y in zip([0] + cuts, cuts + [len(a)])]
def norm(t): return [w for w in re.sub(r"[^a-z0-9 ]", " ", re.sub(r"<[^>]+>", " ", t.lower())).split()]
_asr = []
def split_whisper(a, sr, G):
    from faster_whisper import WhisperModel
    if not _asr: _asr.append(WhisperModel("base.en", device="cpu", compute_type="int8"))
    save("/tmp/_g.wav", a, sr)
    segs, _ = _asr[0].transcribe("/tmp/_g.wav", language="en", word_timestamps=True)
    words = [w for s in segs for w in s.words]
    counts = [len(norm(L[k]["gem_text"])) for k in G]; tot = sum(counts)
    if len(words) < 0.6 * tot: return None
    cuts, c = [], 0
    for n in counts[:-1]:
        c += n; i = min(len(words) - 1, round(c * len(words) / tot))
        cuts.append(int(((words[i - 1].end + words[i].start) / 2) * sr))
    return [a[x:y] for x, y in zip([0] + cuts, cuts + [len(a)])]
def trim(a, sr):
    rms, hop = rms_frames(a, sr, 0.01)
    if len(rms) < 3: return a
    nz = np.where(rms > max(rms.max() * 0.02, 30))[0]
    return a if len(nz) == 0 else a[max(0, (nz[0] - 6) * hop): min(len(a), (nz[-1] + 12) * hop)]
for G in LJ["duo_groups"]:
    roles = []
    for k in G:
        if L[k]["role"] not in roles: roles.append(L[k]["role"])
    res, m, ep, fmt, dt = call(G, roles); how = None; parts = None
    if res:
        dec = [wav_of(x) for x in res]; sr = dec[0][1]
        if len(dec) == len(G): parts = [d[0] for d in dec]; how = "per_item_audio"
        else:
            a = np.concatenate([d[0] for d in dec]); save(f"{OUT}/scene_{G[0]}.wav", a, sr)
            parts = split_sil(a, sr, len(G)); how = "silence"
            if parts is None:
                try: parts = split_whisper(a, sr, G); how = "whisper_words"
                except Exception as e: print("whisper split failed", e)
    log["groups"].append({"group": G, "roles": roles, "model": m, "ep": ep, "fmt": fmt, "split": how if parts else None, "secs": round(dt or 0, 1)})
    if parts:
        for k, p in zip(G, parts):
            save(f"{OUT}/{k}.wav", trim(p, sr), sr); times[f"{CAND}/{k}"] = round(dt / len(G), 1)
            log["per_line"][k] = {"model": m, "voice": VOICE[L[k]["role"]], "scene_request": G[0], "api_s": round(dt / len(G), 1), "split": how}
    json.dump(log, open(f"{OUT}/gemduo_log.json", "w"), indent=1)
json.dump(times, open(f"/tmp/vb/times_{CAND}.json", "w")); print(json.dumps(log["groups"], indent=1))
