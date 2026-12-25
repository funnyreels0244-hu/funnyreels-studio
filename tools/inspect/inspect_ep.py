"""The Inspector (replaces the old critic's one-number grade). Asem, Dec 24: "look at where the video goes bad and fix the part there."
Every skill gets its own check. Every problem comes out with the exact seconds and line, so only that part gets fixed.
A video passes only if NO skill has a blocking problem. usage: SLUGS="a b" python inspect_ep.py   -> inspect_out/<slug>.json"""
import base64, difflib, glob, json, os, random, re, subprocess, sys
import numpy as np
sys.path.insert(0, "tools/voiceab"); from common import wer, norm, strip_tags, transcribe
import listen as Lm, librosa
from faster_whisper import WhisperModel
OUT = "inspect_out"; os.makedirs(OUT, exist_ok=True); FPS = 2
av = Lm.pick_models(); C = av if isinstance(av, list) else av.get("flash", []) + av.get("lite", [])
pref = os.environ.get("MODEL", "gemini-3-flash-preview"); C = sorted(C, key=lambda n: n != pref); J = Lm.Model(C, "inspect")
asr = WhisperModel("small.en", device="cpu", compute_type="int8")
NAMES = {"us": ["american", "usa", "us", "united states"], "en": ["england", "english", "british", "uk"], "uk": ["england", "english", "british", "uk"], "sco": ["scotland", "scottish"], "dk": ["denmark", "danish"], "it": ["italy", "italian"],
         "es": ["spain", "spanish"], "jp": ["japan", "japanese"], "br": ["brazil", "brazilian", "portug"], "fr": ["france", "french"], "de": ["germany", "german"], "nl": ["netherlands", "dutch"], "tr": ["turkey", "turkish"], "is": ["iceland", "icelandic"],
         "pl": ["poland", "polish"], "ua": ["ukraine", "ukrainian"], "ca": ["canad", "american"], "se": ["swed"], "no": ["norw"], "fi": ["finland", "finnish"], "gr": ["greece", "greek"]}
sh = lambda *a: subprocess.run(a, capture_output=True, text=True)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
def ask(parts, tries=3):
    for _ in range(tries):
        r = J.call(parts, gap=6.0)
        if isinstance(r, dict) and r: return r
    return {}

def num(x, d=0.0):
    """numbers from the model can come back as 2.0, "2.0s", "0:14" or "7/10" """
    if isinstance(x, (int, float)): return float(x)
    m = re.match(r"\s*(\d+):(\d+(?:\.\d+)?)", str(x))
    if m: return int(m[1]) * 60 + float(m[2])
    m = re.search(r"-?\d+(?:\.\d+)?", str(x)); return float(m[0]) if m else d
def lines_of(ep, slug=""):
    """a shorter cut leaves lines out (audio.drop in eps/<slug>.3d.json): never test lines that aren't in the video"""
    f = f"eps/{slug}.3d.json"; drop = set((json.load(open(f)).get("audio") or {}).get("drop") or []) if os.path.exists(f) else set()
    return [dict(l, i=i, say=strip_tags(l.get("tts") or l["text"])) for i, l in enumerate(ep["lines"]) if i not in drop]

def align(L, wav):
    """when is each line said, in the finished video"""
    y, _ = librosa.load(wav, sr=16000, mono=True); segs, _ = asr.transcribe(y, language="en", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    W = [(n, w.start, w.end) for s in segs for w in s.words for n in norm(w.word)]; T = [(n, l["i"]) for l in L for n in norm(l["say"])]
    m = difflib.SequenceMatcher(None, [w[0] for w in W], [t[0] for t in T], autojunk=False)
    hit = {}
    for a, b, n in m.get_matching_blocks():
        for k in range(n): hit.setdefault(T[b + k][1], []).append(W[a + k])
    for l in L:
        h = hit.get(l["i"], []); l["n"] = len(norm(l["say"])); l["heard"] = round(len(h) / max(1, l["n"]), 2); l["t0"] = round(h[0][1], 2) if h else None; l["t1"] = round(h[-1][2], 2) if h else None
    last = 0.0
    for k, l in enumerate(L):
        if l["t0"] is None:
            nx = next((x["t0"] for x in L[k + 1:] if x["t0"] is not None), last + 1.0); l["t0"], l["t1"] = round(last, 2), round(nx, 2)
        last = l["t1"]
    return L, len(y) / 16000

def run(slug):
    vid = next(f for f in (f"media/{d}/cc_{slug}.mp4" for d in os.environ.get("DIRS", "cc2 cc").split()) if os.path.exists(f)); ep = json.load(open(f"eps/{slug}.json")); L = lines_of(ep, slug); I = []; skills = {}
    wav = "/tmp/m.wav"; sh("ffmpeg", "-v", "error", "-y", "-i", vid, "-ac", "1", "-ar", "48000", wav); L, dur = align(L, wav); at = lambda l: (l["t0"], l["t1"])
    def bad(skill, t, what, fix, line=None, block=True): I.append({"skill": skill, "from": round(num(t[0]), 1), "to": round(num(t[1]), 1), "line": line, "problem": what, "fix": fix, "blocks": bool(block)})
    # 1. WORDS: can you understand every line in the finished mix?
    dry = f"media/{os.environ.get('AUDIO', 'cbaudio_cx')}/{slug}"
    if ep.get("voices_of") and not glob.glob(f"{dry}/line*.wav"):  # a cut that uses another episode's voice lines
        base = f"https://raw.githubusercontent.com/{os.environ.get('GITHUB_REPOSITORY', 'funnyreels0244-hu/funnyreels-studio')}/media/{os.environ.get('AUDIO', 'cbaudio_cx')}/{ep['voices_of']}"; os.makedirs(dry, exist_ok=True)
        for l in L: sh("curl", "-sfL", "--retry", "3", "-o", f"{dry}/line{l['i']:02d}.wav", f"{base}/line{l['i']:02d}.wav")
    for l in L:
        f = f"{dry}/line{l['i']:02d}.wav"; l["wer"] = round(wer(l["say"], transcribe(asr, f, 5)), 2) if os.path.exists(f) else None
        if l["wer"] is not None and l["wer"] > 0.34: bad("words", at(l), f"the voice says it unclearly: \"{l['say']}\"", "re-record this line", l["i"])
        elif l["heard"] < 0.5 and l["n"] > 1: bad("words", at(l), f"hard to hear over the music or effects: \"{l['say']}\"", "lower the music/effects under this line", l["i"])
    # 2+3. ACCENT and HUMAN: blind, shuffled, two passes, nobody told which country it is
    acc = {l["i"]: [] for l in L}; have = [l for l in L if os.path.exists(f"{dry}/line{l['i']:02d}.wav")]
    for p in range(2):
        o = have[:]; random.Random(slug + str(p)).shuffle(o)
        parts = [{"text": f"You are a dialect coach and voice director for a funny animated cartoon. You get {len(o)} short clips from different speakers in random order. Judge ONLY the sound of the voice. The words can mention any country on purpose, so never guess the accent from the words.\nReturn ONLY JSON: {{\"clips\":[{{\"clip\":1,\"accent_heard\":\"country the speaker sounds like they are from, or american, or none\",\"sure\":1-10,\"accent_quality\":1-10 (10 = like a real native of that country speaking good English, 1 = fake or barely there),\"human\":1-10 (10 = real voice actor, 5 = clearly AI, 1 = robot),\"fits_the_line\":1-10 (emotion and energy match the words),\"what_is_wrong\":\"short, or empty\"}}]}}"}]
        for k, l in enumerate(o):
            sh("ffmpeg", "-v", "error", "-y", "-i", f"{dry}/line{l['i']:02d}.wav", "-af", "loudnorm=I=-16", "-ar", "24000", "-ac", "1", "/tmp/x.wav"); parts += [{"text": f"Clip {k+1}:"}, {"inline_data": {"mime_type": "audio/wav", "data": b64("/tmp/x.wav")}}]
        r = ask(parts)
        for c in r.get("clips", []):
            k = int(num(c.get("clip", 0))) - 1
            if 0 <= k < len(o): acc[o[k]["i"]].append(c)
    who = {}; blank = set()
    if have and sum(len(v) for v in acc.values()) < len(have): blank |= {"accent", "voice"}  # the listener did not answer: never count that as a pass
    have = [l for l in have if acc[l["i"]]]
    for l in have:
        cs = acc[l["i"]]; code = ep["cast"][l["who"]].get("flag") or l["who"]; code = code if code in NAMES else l["who"]; ok = [any(n in str(c.get("accent_heard", "")).lower() for n in NAMES.get(code, [code])) for c in cs]; m = lambda k: round(float(np.mean([num(c.get(k)) for c in cs])), 1) if cs else 0
        l["voice"] = {"heard": [c.get("accent_heard") for c in cs], "accent": m("accent_quality"), "human": m("human"), "fits": m("fits_the_line")}; who.setdefault(l["who"], []).append((l, any(ok), m("accent_quality"), m("human")))
        why = next((c.get("what_is_wrong") for c in cs if c.get("what_is_wrong")), "")
        if m("human") < 5.5: bad("voice", at(l), f"sounds like a robot ({m('human')}/10). {why}", "re-record this line with more takes", l["i"])
        elif m("fits_the_line") < 5.5: bad("voice", at(l), f"the feeling doesn't match the words ({m('fits_the_line')}/10). {why}", "re-record with a different mood tag", l["i"])
    chars = {}
    for w, xs in who.items():
        hit = np.mean([x[1] for x in xs]); q = round(float(np.mean([x[2] for x in xs])), 1); nm = ep["cast"][w].get("name", w); chars[w] = {"name": nm, "lines": len(xs), "recognised": round(float(hit), 2), "accent": q, "human": round(float(np.mean([x[3] for x in xs])), 1)}
        if w in ("kid", "narrator", "un"): continue
        if hit < 0.6 or q < 6.5:
            for l, good, qq, _ in xs:
                if not good or qq < 6.5: bad("accent", at(l), (f"{nm} doesn't sound like {nm.title()} here. A blind listener heard: {' and '.join(dict.fromkeys(map(str, l['voice']['heard'])))}" if not good else f"{nm}'s accent is weak here ({qq}/10)"), f"new {nm} voice, then re-record this line", l["i"])
    # 4. SOUND LEVELS
    e = sh("ffmpeg", "-hide_banner", "-i", vid, "-af", "ebur128=peak=true", "-f", "null", "-").stderr; g = lambda p: float(re.findall(p, e)[-1]) if re.findall(p, e) else None; lufs, peak = g(r"I:\s+(-?[\d.]+) LUFS"), g(r"Peak:\s+(-?[\d.]+) dBFS")
    if peak is not None and peak > -0.5: bad("sound", (0, dur), f"the sound clips (peak {peak} dB)", "re-limit the final sound")
    if lufs is not None and not -17.5 <= lufs <= -11: bad("sound", (0, dur), f"overall loudness {lufs} LUFS (should be about -14)", "re-level the final sound")
    y, _ = librosa.load(wav, sr=48000, mono=True); n = 4800; rms = np.array([20 * np.log10(np.sqrt(np.mean(y[i:i + n] ** 2)) + 1e-7) for i in range(0, len(y) - n, n)]); q0 = None
    for i, v in enumerate(np.append(rms, 0)):
        if v < -48: q0 = i if q0 is None else q0
        else:
            if q0 is not None and i - q0 >= 7: bad("sound", (q0 / 10, i / 10), f"dead silence for {(i - q0) / 10:.1f} seconds", "add room sound or tighten the gap")
            q0 = None
    gaps = [(a, b) for a, b in zip(L, L[1:]) if b["t0"] - a["t1"] > 1.6]
    for a, b in gaps: bad("pace", (a["t1"], b["t0"]), f"nobody talks for {b['t0'] - a['t1']:.1f} seconds", "tighten the gap unless something big happens on screen", b["i"], block=b["t0"] - a["t1"] > 2.4)
    # 5. PICTURE: two frames a second, with the time printed under each
    subprocess.run(f"rm -rf /tmp/fr; mkdir -p /tmp/fr; ffmpeg -v error -i {vid} -vf fps={FPS},scale=360:640 -q:v 4 /tmp/fr/%04d.jpg", shell=True); F = sorted(glob.glob("/tmp/fr/*.jpg")); from PIL import Image, ImageDraw
    im = [np.asarray(Image.open(f).convert("L").resize((45, 80)), dtype=float) for f in F]; still = 0
    for k in range(1, len(im) + 1):
        if k < len(im) and np.mean(np.abs(im[k] - im[k - 1])) < 1.1: still += 1; continue
        if still / FPS >= 3: bad("picture", ((k - 1 - still) / FPS, (k - 1) / FPS), "nothing moves on screen", "add a move, a cut or a reaction")
        still = 0
    sheets = []
    for s in range(0, len(F), 12):
        S = Image.new("RGB", (6 * 366, 2 * 672), "white"); D = ImageDraw.Draw(S)
        for k, f in enumerate(F[s:s + 12]): x, yy = (k % 6) * 366, (k // 6) * 672; S.paste(Image.open(f), (x, yy)); D.text((x + 130, yy + 646), f"{(s + k) / FPS:.1f} s", fill="black", font_size=22)
        p = f"/tmp/sheet{s}.jpg"; S.save(p, quality=88); sheets.append(p)
    script = "\n".join(f"{l['t0']:.1f}-{l['t1']:.1f}s line {l['i']} {ep['cast'].get(l['who'], {}).get('name', l['who'])}: {l['text']}" for l in L)
    r = ask([{"text": f"You check a finished 3D countryball cartoon Short for mistakes. Frames are every {1/FPS} s; the time is printed under each frame. What is said:\n{script}\n\nList ONLY real mistakes you can point to in a specific frame: a face or eyes cut off or covered, a speaking character not visible while an important line is said, text cut off, misspelled or covered, wrong flag, objects going through each other, floating things that should not float, a scene too dark to read, a picture that contradicts the words. Do not list style opinions. If there are none, return an empty list. Return ONLY JSON: {{\"mistakes\":[{{\"from\":s,\"to\":s,\"what\":\"plain words\",\"fix\":\"plain words\",\"how_bad\":1-10 (7+ = a normal viewer notices)}}]}}"}] + [{"inline_data": {"mime_type": "image/jpeg", "data": b64(p)}} for p in sheets])
    if not r: blank.add("picture")
    for m in r.get("mistakes", []): bad("picture", (m.get("from", 0), m.get("to", m.get("from", 0))), str(m.get("what")), str(m.get("fix")), block=num(m.get("how_bad")) >= 7)
    # 5b. WHO IS ON SCREEN (Critic, Dec 25: a cut with no characters for 45 s passed, because the question above never asked). One small job per sheet: which frames have no ball with eyes?
    empty = []; seen = 0
    for s, p in zip(range(0, len(F), 12), sheets):
        n = min(12, len(F) - s); r = ask([{"text": f"This picture is a grid of {n} frames from a cartoon, read left to right, top row first. Characters are round balls with two big eyes; animals with eyes count too. For EACH frame count the characters whose eyes you can see. Posters, signs, hats, furniture, money bags, scenery and speed-line blurs are not characters. Return ONLY JSON: {{\"count\":[{n} numbers in order]}}"}, {"inline_data": {"mime_type": "image/jpeg", "data": b64(p)}}]); c = r.get("count") or []
        if len(c) != n: continue
        seen += n; empty += [s + k for k, v in enumerate(c) if num(v, 1) == 0]
    if seen < len(F): blank.add("picture")
    runs = []
    for k in empty:
        if runs and k == runs[-1][1] + 1: runs[-1][1] = k
        else: runs.append([k, k])
    for a, b in runs:
        t0, t1 = a / FPS, (b + 1) / FPS; who_ = next((l for l in L if l["who"] not in ("n", "narrator") and l["t0"] < t1 and l["t1"] > t0), None)
        if t1 - t0 >= 1.5 or who_: bad("picture", (t0, t1), "no character on screen" + (f" while {ep['cast'].get(who_['who'], {}).get('name', who_['who'])} is talking" if who_ else ""), "open the frame; if it is really empty, put the character back", who_["i"] if who_ else None, block=t1 - t0 >= 1.5)
    # 6. FIRST SECONDS (rule from our own viewer graphs) + 7. STORY
    early = [l for l in L if l["t0"] < 8 and l["i"] > 0]
    for l in early:
        if re.search(r"\d{3,}|\b(sixteen|seventeen|eighteen|nineteen|fourteen|fifteen) (hundred|\w+ty)", l["say"], re.I): bad("first seconds", at(l), f"a year or big number before second 8: \"{l['text']}\". This is where our viewers leave", "swap in an action or a comeback; move the fact later", l["i"])
    if len(L) > 1 and L[1]["n"] > 8: bad("first seconds", at(L[1]), f"line 2 is {L[1]['n']} words long: \"{L[1]['text']}\"", "cut it to 6 words or fewer", 1, block=L[1]["n"] > 10)
    if L[0]["t0"] > 1.2: bad("first seconds", (0, L[0]["t0"]), f"first word only at {L[0]['t0']} s", "start talking in the first second")
    r = ask([{"text": f"You are a 17-year-old who scrolls Shorts for hours and swipes fast. Below is a cartoon Short, line by line with times. Go line by line. For each line say if it makes you want the NEXT line. Then name every moment you would swipe away and why. Also say if anything does not make sense or if the ending just stops. Our proven problem: people leave when a line turns into a history lesson (years, unknown towns or people) before second 10.\n{script}\nReturn ONLY JSON: {{\"swipe\":[{{\"line\":n,\"second\":s,\"why\":\"plain words\",\"fix\":\"a rewritten line, same facts, max 9 words\",\"chance\":0-100 (percent of viewers who leave here)}}],\"confusing\":[{{\"line\":n,\"why\":\"...\"}}],\"ending\":\"loops|lands|just stops\",\"best_line\":n}}"}] + [{"inline_data": {"mime_type": "image/jpeg", "data": b64(sheets[0])}}])
    if not r: blank |= {"story"}
    for m in r.get("swipe", []):
        k = m.get("line"); l = next((x for x in L if x["i"] == k), None); bad("story", at(l) if l else (m.get("second", 0),) * 2, f"people may swipe here ({m.get('chance')}%): {m.get('why')}", str(m.get("fix")), k, block=num(m.get("chance")) >= 25)
    for m in r.get("confusing", []):
        k = m.get("line"); l = next((x for x in L if x["i"] == k), None); bad("story", at(l) if l else (0, dur), f"doesn't make sense: {m.get('why')}", "rewrite this line", k, block=False)
    # 8. ENDING
    if dur - L[-1]["t1"] < 0.12: bad("ending", (L[-1]["t0"], dur), "the last word is cut off", "add a quarter second after the last word", L[-1]["i"])
    if r.get("ending") == "just stops": bad("ending", (L[-1]["t0"], dur), "it just stops", "end on a reaction that leads back to the first shot", L[-1]["i"], block=False)
    # 9. FACTS on file
    fx = ep.get("facts") or []
    if not fx: bad("facts", (0, dur), "no facts with sources saved for this video", "fact-check and save 2 sources per claim", block=False)
    I.sort(key=lambda x: (not x["blocks"], x["from"]))
    for s in ["words", "accent", "voice", "sound", "pace", "picture", "first seconds", "story", "ending", "facts"]: b = [x for x in I if x["skill"] == s]; skills[s] = "fail" if any(x["blocks"] for x in b) else "check" if b else "pass"
    if not have: blank |= {"accent", "voice"}
    for k in blank:
        if skills[k] != "fail": skills[k] = "not tested"
    d = {"slug": slug, "seconds": round(dur, 1), "passed": not any(v in ("fail", "not tested") for v in skills.values()), "skills": skills, "fix_list": I, "characters": chars, "lines": [{k: l.get(k) for k in ("i", "who", "text", "t0", "t1", "heard", "wer", "voice")} for l in L], "loudness": lufs, "peak": peak, "model": J.name}
    json.dump(d, open(f"{OUT}/{slug}.json", "w"), indent=1, ensure_ascii=False)
    print(f"\n#### {slug} {'PASS' if d['passed'] else 'FAIL'} {json.dumps(skills)}\n  voices {json.dumps(chars)}"); [print(f"  {'X' if x['blocks'] else '-'} {x['from']}-{x['to']}s [{x['skill']}] {x['problem']} -> {x['fix']}") for x in I]; sys.stdout.flush()

import traceback; F = 0
for s in os.environ["SLUGS"].split():
    try: run(s)
    except Exception: traceback.print_exc(); F += 1
sys.exit(1 if F else 0)
