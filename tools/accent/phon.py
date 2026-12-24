"""Accent maker 3. Native Piper / Kokoro voices speak ENGLISH words with only the sounds their own language has (real accents do exactly that).
Many versions of every line are made; an offline check keeps the one that sounds most foreign and is still understood. No quota, no key.
CODE, LINES (episode slugs or ids, empty = all). out /tmp/a3/<code>/auto_<i>.wav, auto+vc_<i>.wav (our character's own timbre), scores.json"""
import glob, json, os, re, sys, unicodedata
import numpy as np, soundfile as sf, librosa, torch
import urllib.request as U
sys.path.insert(0, "tools/voiceab"); from common import wer, transcribe
CODE = os.environ["CODE"]; ST = os.environ["STAGE"]; C = json.load(open("tools/accent/lines2.json"))[CODE]; O = f"/tmp/a3/{CODE}"; os.makedirs(O, exist_ok=True); L = C["lines"]
SEL = [x for x in os.environ.get("LINES", "").split(",") if x]; IDX = [i for i, l in enumerate(L) if not SEL or (len(l) > 2 and any(l[2] == s or l[2].startswith(s + ":") for s in SEL))]
if ST == "vc":
    _t = torch.load; torch.load = lambda *a, **k: _t(*a, **{**k, "map_location": "cpu"})
    from chatterbox.vc import ChatterboxVC
    vc = ChatterboxVC.from_pretrained("cpu")
    for i in IDX:
        for t in ("auto",):
            f = f"{O}/{t}_{i}.wav"
            if os.path.exists(f):
                w = vc.generate(f, target_voice_path="/tmp/nat/native.wav").squeeze().cpu().numpy(); sf.write(f"{O}/{t}+vc_{i}.wav", w, vc.sr); print("vc", i, flush=True)
    sys.exit()
from faster_whisper import WhisperModel
from speechbrain.inference.classifiers import EncoderClassifier
torch.set_num_threads(4)
asr = WhisperModel("small.en", device="cpu", compute_type="int8"); lid = EncoderClassifier.from_hparams("speechbrain/lang-id-voxlingua107-ecapa", savedir="/tmp/lid"); LL = [lid.hparams.label_encoder.ind2lab[i].split(":")[0] for i in range(107)]
NEAR = {"ua": ["uk", "ru", "be"], "is": ["is", "fo", "no", "nn", "sv", "da"], "dk": ["da", "no", "nn", "sv"], "br": ["pt", "gl", "es"], "de": ["de", "lb", "yi", "nl"], "pl": ["pl", "cs", "sk", "ru", "uk", "be"], "jp": ["ja"], "it": ["it"], "es": ["es", "gl", "ca"], "fr": ["fr", "oc", "br"], "nl": ["nl", "af", "fy", "de", "lb"]}
UKS = CODE in ("sco", "uk")
if UKS: acc = EncoderClassifier.from_hparams("Jzuluaga/accent-id-commonaccent_ecapa", savedir="/tmp/acc"); AL = [acc.hparams.label_encoder.ind2lab[i] for i in range(len(acc.hparams.label_encoder.ind2lab))]
def score(y, sr, say):
    global HEARD; sf.write("/tmp/c.wav", y, sr); HEARD = transcribe(asr, "/tmp/c.wav", 1); w = wer(say, HEARD); z = librosa.resample(np.asarray(y, np.float32), orig_sr=sr, target_sr=16000); z, _ = librosa.effects.trim(z, top_db=35)
    if len(z) < 9000: z = np.tile(z, 3)
    m = acc if UKS else lid
    with torch.no_grad(): p = torch.softmax(m.classify_batch(torch.tensor(z)[None])[0][0] * (30 if UKS else 1), -1).numpy()
    n = float(p[AL.index({"sco": "scotland", "uk": "england"}[CODE])]) if UKS else sum(float(p[LL.index(k)]) for k in NEAR[CODE] if k in LL)
    return round(n, 3), round(float(w), 3)
def get(u, p):
    if not os.path.exists(p): U.urlretrieve(u, p)
    return p
if ST == "score":   # score the +vc clips and choose
    S = json.load(open(f"{O}/scores.json")); 
    for i in IDX:
        f = f"{O}/auto+vc_{i}.wav"
        if os.path.exists(f):
            y, sr = sf.read(f, dtype="float32"); n, w = score(y, sr, L[i][0]); S[str(i)]["vc"] = {"native": n, "wer": w}; print(i, L[i][2] if len(L[i]) > 2 else "", S[str(i)], flush=True)
    json.dump(S, open(f"{O}/scores.json", "w"), indent=1, ensure_ascii=False); sys.exit()
from piper import PiperVoice, SynthesisConfig
from piper.phonemize_espeak import EspeakPhonemizer
ES = EspeakPhonemizer(); SAYAS = [("nein", "nine"), ("shedrik", "shched-rick")]
def en(t, v="en-us"):
    for a, b in SAYAS: t = t.replace(a, b)
    return [unicodedata.normalize("NFC", "".join(s)) for s in ES.phonemize(v, t)]
# sound -> what this country says instead (first one the native voice really knows is used)
TH = {"ua": "zs", "pl": "zs", "fr": "zs", "de": "zs", "it": "dt", "br": "dt", "es": "dt", "dk": "dt", "is": "ðθ", "jp": "zs", "nl": "dt"}
W_ = {"nl": "ʋ", "ua": "v", "pl": "w", "de": "v", "is": "v", "dk": "v", "it": "w", "es": "w", "br": "w", "fr": "w"}
AE = {"nl": "ɛ", "ua": "ɛ", "pl": "ɛ", "de": "ɛ", "it": "ɛ", "es": "a", "br": "ɛ", "fr": "a", "is": "a", "dk": "a"}
SW = {"nl": "ə", "ua": "ɛ", "pl": "ɛ", "de": "ə", "it": "a", "es": "a", "br": "a", "fr": "ə", "is": "ɛ", "dk": "ə"}
HH = {"nl": "h", "ua": "x", "pl": "x", "de": "h", "it": "", "es": "x", "br": "h", "fr": "", "is": "h", "dk": "h"}
FB = {"e": "eɛ", "ɛ": "ɛeæ", "o": "oɔ", "ɔ": "ɔo", "v": "vʋβ", "ʋ": "ʋv", "x": "xhɦχ", "h": "hɦx", "r": "rɾʁʀɹ", "ʃ": "ʃʂɕs", "ʒ": "ʒʐzʃ", "z": "zs", "w": "wʊuv", "i": "iɪ", "ɪ": "ɪi", "u": "uʊ", "a": "aɑä", "ŋ": "ŋn", "j": "ji", "ɡ": "ɡkɣ", "b": "bpβ", "d": "dtð", "ə": "əɐɛea", "ð": "ðd", "θ": "θs", "f": "f", "s": "s", "t": "t", "k": "k", "p": "p", "m": "m", "n": "n", "l": "lɫ", "ː": "ː", "ˈ": "ˈ", "ˌ": "ˌ"}
def accent(ph, inv, k):
    if k == 0: ph = ph.replace("ɪ", "ɪ") if CODE in ("de", "is", "dk") else ph; ph = ph.replace("ɑː", "aː") if CODE in ("dk", "is", "de") else ph
    c = CODE; s = ph.replace("͡", ""); d, t = TH[c]
    for a, b in [("ɚ", "ər" if c not in ("de",) else "a"), ("ɜː", "ɛr"), ("ᵻ", "ɪ"), ("ɑːɹ", "ar"), ("ɔːɹ", "ɔr"), ("oːɹ", "ɔr"), ("ɛɹ", "ɛr"), ("ɪɹ", "ir"), ("ʊɹ", "ur"), ("eɪ", "ɛj" if c != "fr" else "e"), ("aɪ", "aj"), ("ɔɪ", "ɔj"), ("oʊ", "o" if c in ("it", "es", "br", "fr", "de", "is", "dk") else "ɔw" if c == "pl" else "ɔu"), ("aʊ", "aw" if c in ("pl", "it", "es", "br") else "au"), ("ɑː", "ɔ"), ("ɔː", "ɔ"), ("oː", "o"), *([("iː", "iː"), ("uː", "uː")] if k == 0 else [("iː", "i"), ("uː", "u")]), ("ʌ", "a"), ("ɐ", "a"), ("æ", AE[c]), ("ə", SW[c]), ("ɾ", "t"), ("ɹ", "r"), ("ɫ", "l"), ("θ", t), ("ð", d), ("w", W_[c]), ("h", HH[c]), ("g", "ɡ"), ("ʊ", "u")]: s = s.replace(a, b)
    if c in ("it", "es", "br", "fr", "ua", "pl"): s = s.replace("ɪ", "i")
    s = re.sub("r+", "r", s); ws = []
    for w in s.split(" "):
        m = re.match(r"^(.*?)([^\wˈˌː]*)$", w); w, tail = (m.group(1), m.group(2)) if m else (w, "")
        if c in ("de", "pl", "nl") and w: w = w[:-1] + {"b": "p", "d": "t", "ɡ": "k", "v": "f", "z": "s", "ʒ": "ʃ"}.get(w[-1], w[-1])
        if k >= 2 and w:
            if c == "it" and w[-1] in "tdkɡpbf" and len(w) > 2: w += "e" if len(w) % 2 else "a"
            if c == "br" and w[-1] in "tdkɡpb" and len(w) > 2: w += "i"
            if c == "es" and re.match(r"^[ˈˌ]?s[ptkmnl]", w): w = "e" + w
            if c == "br": w = w.replace("ti", "tʃi").replace("di", "dʒi")
            if c == "fr" and "ˈ" in w: w = w.replace("ˈ", ""); v = [q for q in range(len(w)) if w[q] in "aeiouɛɔəɪy"]; w = w[:max(0, v[-1] - 1)] + "ˈ" + w[max(0, v[-1] - 1):] if v else w
            if c in ("ua", "pl") : w = w.replace("ŋ", "nɡ") if w.endswith("ŋ") else w
        ws.append(w + tail)
    out = []
    for ch in " ".join(ws):
        if ch in " .,!?;:'": out.append(ch if ch in inv or ch in " .,!?" else ","); continue
        for x in FB.get(ch, ch):
            if x in inv: out.append(x); break
    return out
S = {}; keep = {}
def consider(i, tag, y, sr):
    y = np.asarray(y, np.float32).squeeze(); n, w = score(y, sr, L[i][0]); T = min(n, .8) - (.6 if tag.endswith("-en") else 0) - 1.3 * w - 2 * max(0, w - .2); keep.setdefault(i, []).append((T, tag, n, w, y, sr, HEARD))
MORE = {"nl": ["nl/nl_NL/pim/medium", "nl/nl_BE/nathalie/medium"][:1], "dk": ["no/no_NO/talesyntese/medium", "sv/sv_SE/nst/medium"], "pl": ["pl/pl_PL/mc_speech/medium"], "is": ["is/is_IS/bui/medium"], "de": ["de/de_DE/karlsson/low"], "fr": ["fr/fr_FR/gilles/low"], "es": ["es/es_ES/carlfm/x_low"], "br": ["pt/pt_BR/edresson/low", "pt/pt_BR/cadu/medium", "pt/pt_BR/jeff/medium"], "ua": []}
for vn, VP in enumerate([C["piper"]] + MORE.get(CODE, []) if C.get("piper") else []):
  try:
    n = VP.split("/"); H = f"https://huggingface.co/rhasspy/piper-voices/resolve/main/{VP}/{n[1]}-{n[2]}-{n[3]}.onnx"; pv = PiperVoice.load(get(H, f"/tmp/pv{vn}.onnx"), config_path=get(H + ".json", f"/tmp/pv{vn}.onnx.json")); VT = n[0] + n[2].replace("_", "")
  except Exception as e: print("fail voice", VP, repr(e)[:120]); continue
  if 1:
    nat = " ".join(l[1] for l in L) + " " + {"nl": "Goedemorgen, ik heet Jan en ik woon in Amsterdam. Het water is koud, wij gaan schaatsen met de kinderen. Gezellig, hoor!", "ua": "Щедрик щедрик щедрівочка, прилетіла ластівочка, стала собі щебетати, господаря викликати. Жінка їхала до хати, г'янтарний ґудзик.", "pl": "Chrząszcz brzmi w trzcinie w Szczebrzeszynie. Żółta łódka płynie, dzień dobry, gdzie jest wódka? Być może, źle.", "is": "Það er mjög kalt í dag. Þetta er húsið mitt og hérna eru börnin að leika sér við hundinn. Góðan daginn, hvað er klukkan?", "dk": "Rødgrød med fløde. Jeg hedder Anders og bor i København. Hvad hedder du? Vi går en tur i skoven med hunden.", "fr": "Bonjour, je m'appelle Jean. Un bon vin blanc, s'il vous plaît, et du pain. Quelle heure est-il? Le gâteau, la vigne, huit, oui.", "de": "Guten Tag, ich heiße Hans. Das Mädchen schläft schön über dem Haus. Achtung, Zeitung, Dschungel, Garage, jung, wir gehen.", "it": "Buongiorno, mi chiamo Giovanni. La famiglia mangia gli gnocchi, che bello! Zucchero, scienza, acqua, uomo, sogno.", "es": "Buenos días, me llamo Juan. El perro corre rápido, la niña come queso. Guerra, zapato, hueso, yo, chico, cada dedo.", "br": "Bom dia, meu nome é João. A gente gosta de dançar, não é? Tchau, dia, rio, carro, coração, linha, folha, água, jeito."}[CODE]
    inv = set("".join("".join(s) for s in pv.phonemize(nat))) & set(pv.config.phoneme_id_map); print("sounds this voice knows:", "".join(sorted(inv)))
    mk = lambda ids, ls, ns: pv.phoneme_ids_to_audio(ids, SynthesisConfig(speaker_id=C.get("spk") if vn == 0 else None, length_scale=ls, noise_scale=ns))
    for i in IDX:
        for k in ((0, 1, 2) if "vye-nahkts" not in L[i][0] and "no-el" not in L[i][0] else ()):
            P = [accent(s, inv, k) for s in en(L[i][0])]
            if CODE == "ua":   # this voice reads letters, not sound signs: write the accent in Cyrillic
                def cy(p):
                    t = "".join(p).replace("ˈ", "").replace("ˌ", "").replace("ː", "")
                    for a_, b_ in [("dʒ", "дж"), ("tʃ", "ч"), ("ju", "ю"), ("ja", "я"), ("ji", "ї"), ("jɛ", "є"), ("jɔ", "йо")] + list(zip("abvɡdɛeʒziɪjklmnɔoprstufxʃəw", "абвґдеежзіийклмноопрстуфхшев")) + [("ŋ", "нґ")]: t = t.replace(a_, b_)
                    return t
                P0 = [accent(s, set("abvɡdɛeʒziɪjklmnɔoprstufxʃŋəwˈˌː"), k) for s in en(L[i][0])]; tx = " ".join(cy(p) for p in P0); print(i, "cyr", tx, flush=True)
                for ls in (1.0, 1.1, 1.2):
                    c = list(pv.synthesize(tx, syn_config=SynthesisConfig(speaker_id=C.get("spk"), length_scale=ls, noise_scale=.6))); consider(i, f"{VT}-cyr{k}", np.concatenate([x.audio_float_array for x in c]), c[0].sample_rate)
                continue
            if k == 1: print(i, L[i][0], "->", " | ".join("".join(p) for p in P), flush=True)
            for ls, ns in ((1.0, .667), (1.12, .8), (1.22, .667), (1.05, .4)):
                try:
                    a = [np.asarray(mk(pv.phonemes_to_ids(p), ls, ns), np.float32).squeeze() for p in P if p]; g = np.zeros(int(.09 * pv.config.sample_rate), np.float32); consider(i, f"{VT}-phon{k}", np.concatenate(sum([[x, g] for x in a], [])), pv.config.sample_rate)
                except Exception as e: print("fail", i, repr(e)[:160])
        for ls2 in (1.0, 1.1, 1.2): c = list(pv.synthesize(L[i][1], syn_config=SynthesisConfig(speaker_id=C.get("spk") if vn == 0 else None, length_scale=ls2, noise_scale=.7))); consider(i, f"{VT}-respell", np.concatenate([x.audio_float_array for x in c]), c[0].sample_rate)
KV = {"it": ["im_nicola"], "es": ["em_alex", "em_santa"], "br": ["pm_alex", "pm_santa"], "jp": ["jm_kumo"], "uk": ["bm_george", "bm_fable", "bm_lewis"]}.get(CODE, [])
if KV:
    from kokoro_onnx import Kokoro
    R = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"; ko = Kokoro(get(R + "kokoro-v1.0.onnx", "/tmp/k.onnx"), get(R + "voices-v1.0.bin", "/tmp/k.bin"))
    KANA = json.load(open("tools/accent/kana.json")) if CODE == "jp" else None
    def jp(t):   # katakana -> Kokoro's Japanese sounds
        s, o = t, ""; j = 0
        while j < len(s):
            if s[j:j + 2] in KANA: o += KANA[s[j:j + 2]]; j += 2
            elif s[j] == "ッ": nx = KANA.get(s[j + 1:j + 3]) or KANA.get(s[j + 1:j + 2]) or ""; o += "ʔ" if nx[:1] in "" else nx[0]; j += 1
            else: o += KANA.get(s[j], s[j]); j += 1
        return o
    def light(ph, m_=2):   # Japanese speaker with decent English
        s = ph.replace("͡", "")
        for a, b in [("ɚ", "aː"), ("ɜː", "aː"), ("ᵻ", "i"), ("ɑːɹ", "aː"), ("ɔːɹ", "oː"), ("oːɹ", "oː"), ("ɛɹ", "ea"), ("ɪɹ", "ia"), ("eɪ", "eː"), ("aɪ", "ai"), ("ɔɪ", "oi"), ("oʊ", "oː"), ("aʊ", "aɯ"), ("ɑː", "a"), ("ɔː", "oː"), ("iː", "iː"), ("uː", "ɯː"), ("ʌ", "a"), ("ɐ", "a"), ("æ", "a"), ("ə", "a"), ("ɔ", "o"), ("ɾ", "t"), ("ɹ", "ɾ"), ("l", "ɾ"), ("ɫ", "ɾ"), ("θ", "s"), ("ð", "z"), ("v", "b"), ("ɛ", "e"), ("ɪ", "i"), ("ʊ", "ɯ"), ("g", "ɡ"), ("tʃ", "ʨ"), ("dʒ", "ʥ"), ("ʃ", "ɕ"), ("f", "ɸ")]: s = s.replace(a, b)
        o = ""; V = "aieoɯː"
        for q, ch in enumerate(s):   # a small vowel after a consonant that has none
            o += ch; nx = next((z for z in s[q + 1:] if z not in "ˈˌ"), " ")
            if ch in "ptkbdɡszɕʨʥmɾɸ" and nx not in V + "j" and (m_ == 2 or (m_ == 1 and nx in " .,!?" and ch not in "sz")): o += "o" if ch in "td" else "i" if ch in "ʨʥɕ" else "ɯ"
        return o.replace("ˌ", "").replace("ˈ", "")
    for i in IDX:
        for v in KV:
            for sp in (.95, 1.05):
                try:
                    if CODE == "jp":
                        consider(i, v + "-kana", *ko.create(jp(L[i][1]), voice=v, speed=sp, is_phonemes=True)); [consider(i, v + f"-light{m_}", *ko.create(" ".join(light(s, m_) for s in en(L[i][0])), voice=v, speed=sp, is_phonemes=True)) for m_ in (0, 1, 2)]; consider(i, v + "-en", *ko.create(L[i][0], voice=v, speed=sp, lang="en-us"))
                    elif CODE == "uk": consider(i, v, *ko.create(L[i][0], voice=v, speed=sp, lang="en-gb"))
                    else:
                        kin = set("aeioujklmnprstvwxzbdfhɡɪʊəɛɔʃʒŋɲʎθðβɣɾɐˈˌ ,.!?ː") 
                        for k in (1, 2): consider(i, f"{v}-{k}", *ko.create(" ".join("".join(accent(s, kin, k)) for s in en(L[i][0])), voice=v, speed=sp, is_phonemes=True))
                except Exception as e: print("fail", v, i, repr(e)[:200])
if CODE in ("sco",):
    H = "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_GB/vctk/medium/en_GB-vctk-medium.onnx"; v = PiperVoice.load(get(H, "/tmp/v.onnx"), config_path=get(H + ".json", "/tmp/v.onnx.json")); M = json.load(open("/tmp/v.onnx.json"))["speaker_id_map"]
    for i in IDX:
        for sp in ("p252", "p281", "p285", "p284", "p272"):
            if sp not in M: continue
            for txt, vo in ((L[i][0], "en-gb-scotland"), (L[i][1], "en-gb-scotland"), (L[i][0], "en-gb-x-rp")):
                try:
                    P = [[x for x in s if x in v.config.phoneme_id_map] for s in en(txt, vo)]; a = [np.asarray(v.phoneme_ids_to_audio(v.phonemes_to_ids(p), SynthesisConfig(speaker_id=M[sp], length_scale=1.0, noise_scale=.7)), np.float32).squeeze() for p in P if p]; g = np.zeros(1800, np.float32); consider(i, f"{sp}-{vo[6:]}", np.concatenate(sum([[x, g] for x in a], [])), v.config.sample_rate)
                except Exception as e: print("fail", sp, vo, repr(e)[:160])
# one speaker for the whole country: the family (voice) with the best total, then the best take per line inside it
fam = lambda t: t.split("-")[0]
tot = {}
for f in {fam(c[1]) for v_ in keep.values() for c in v_}: tot[f] = float(np.mean([max([c[0] for c in v_ if fam(c[1]) == f] or [-9]) for v_ in keep.values()]))
best = max(tot, key=tot.get); print("voices:", {k: round(v, 2) for k, v in tot.items()}, "->", best)
for i, v_ in keep.items():
    b = max([c for c in v_ if fam(c[1]) == best], key=lambda c: c[0]); sf.write(f"{O}/auto_{i}.wav", b[4], b[5]); S[str(i)] = {"id": L[i][2] if len(L[i]) > 2 else None, "say": L[i][0], "tag": b[1], "native": b[2], "wer": b[3], "voice": best}; S[str(i)]["heard"] = b[6]; print("BEST", i, S[str(i)], flush=True); [print("     ", round(q[0], 2), q[1], q[2], q[3], q[6]) for q in sorted(v_, key=lambda q: -q[0])[:4]]
    for f in tot:
        if f != best and len(tot) > 1: q = max([c for c in v_ if fam(c[1]) == f] or [None], key=lambda c: c[0] if c else -9); q and sf.write(f"{O}/alt-{f}_{i}.wav", q[4], q[5])
json.dump(S, open(f"{O}/scores.json", "w"), indent=1, ensure_ascii=False)
