"""Light accents: a clear, human Kokoro voice says normal English and only swaps the 3-6 sounds people know that country by."""
import json, re, sys, unicodedata, numpy as np, soundfile as sf, warnings, os
warnings.filterwarnings("ignore")
from piper.phonemize_espeak import EspeakPhonemizer
from kokoro_onnx import Kokoro
ES = EspeakPhonemizer(); ko = Kokoro(os.environ.get("KM","/tmp/ko/k.onnx"), os.environ.get("KV","/tmp/ko/v.bin"))
def en(t, v="en-us"): t = t.replace("nein", "nine"); return " ".join(unicodedata.normalize("NFC", "".join(s)) for s in ES.phonemize(v, t))
# voice blend, pace
GB = ("en", "uk", "adm", "au", "nz", "gun", "pm", "em")   # start from British English, not American
CAST = {"in": ({"am_liam": .5, "hm_omega": .5}, 1.02), "et": ({"am_eric": .5, "am_onyx": .5}, 1.0), "cn": ({"zm_yunxia": .7, "am_liam": .3}, 1.0), "mc": ({"am_puck": .5, "bm_fable": .5}, 1.04), "id": ({"am_liam": .6, "am_eric": .4}, 1.02), "en": ({"bm_george": 1.0}, 1.0), "it2": ({"im_nicola": .7, "am_liam": .3}, 1.05), "be": ({"am_liam": .6, "bm_fable": .4}, 1.04), "pe": ({"em_alex": .5, "am_puck": .5}, 1.02), "ca": ({"am_liam": .6, "am_puck": .4}, 1.04), "adm": ({"bm_lewis": .55, "bm_daniel": .45}, .97), "tour": ({"am_liam": .6, "am_puck": .4}, 1.04), "au": ({"am_fenrir": .5, "bm_fable": .5}, 1.06), "nz": ({"am_puck": .5, "bm_daniel": .5}, 1.04), "gun": ({"am_eric": .5, "bm_lewis": .5}, 1.05), "pm": ({"bm_george": .6, "bm_daniel": .4}, 1.02), "em": ({"am_onyx": .65, "bm_lewis": .35}, .9), "lv": ({"am_echo": .7, "pm_alex": .3}, 1.0), "ee": ({"am_eric": .75, "em_alex": .25}, .98), "tr": ({"am_adam": .6, "im_nicola": .4}, 1.0), "fi": ({"am_onyx": .55, "bm_lewis": .45}, .95), "ua": ({"am_fenrir": .7, "pm_alex": .3}, 1.0), "pl": ({"am_onyx": .75, "im_nicola": .25}, .95), "de": ({"bm_daniel": .6, "am_adam": .4}, 1.0), "fr": ({"bm_fable": .55, "ff_siwis": .2, "im_nicola": .25}, .92),
        "is": ({"am_puck": .8, "pm_alex": .2}, .97), "dk": ({"am_michael": .7, "bm_george": .3}, 1.0), "it": ({"im_nicola": .55, "am_puck": .45}, 1.1), "es": ({"em_alex": .55, "am_michael": .45}, 1.05),
        "br": ({"pm_alex": .55, "am_puck": .45}, 1.05), "jp": ({"jm_kumo": .6, "am_michael": .4}, 1.0), "nl": ({"am_liam": .7, "bm_lewis": .3}, 1.0), "sco": ({"bm_fable": .5, "am_fenrir": .5}, 1.03), "uk": ({"bm_george": 1.0}, 1.0),
        "ye": ({"am_adam": .55, "em_alex": .45}, 1.04), "eg": ({"am_onyx": .5, "em_alex": .3, "am_adam": .2}, 1.02), "ch": ({"bm_lewis": .55, "am_michael": .45}, 1.03), "ch2": ({"am_puck": .7, "bm_lewis": .3}, 1.0), "li": ({"am_echo": .5, "bm_fable": .5}, 1.06)}
R1 = {"in": [("ð", "d"), ("θ", "t"), ("ɹ", "ɾ")], "et": [("ð", "d"), ("θ", "t"), ("ɹ", "r")], "cn": [], "mc": [("ð", "z"), ("θ", "s"), ("h", ""), ("ɹ", "ʁ")], "id": [("ð", "d"), ("θ", "t"), ("ɹ", "r"), ("v", "f"), ("z", "s")], "en": [], "it2": [("ð", "d"), ("θ", "t"), ("h", ""), ("ɹ", "r")], "be": [("ð", "d"), ("θ", "t"), ("ɹ", "r")], "pe": [("ð", "d"), ("θ", "t"), ("ɹ", "r"), ("z", "s")], "ca": [], "adm": [], "tour": [], "au": [("eɪ", "æɪ"), ("aɪ", "ɑɪ")], "gun": [("eɪ", "æɪ"), ("aɪ", "ɑɪ")], "nz": [("ɛ", "ɪ")], "pm": [], "em": [],
   # consonants everybody hears
 "lv": [("ð", "d"), ("θ", "t"), ("w", "v"), ("ɹ", "r")], "ee": [("ð", "d"), ("θ", "t"), ("w", "v"), ("ɹ", "r"), ("z", "s")], "tr": [("ð", "d"), ("θ", "t"), ("w", "v"), ("ɹ", "ɾ")], "fi": [("ð", "d"), ("θ", "t"), ("w", "v"), ("ɹ", "r"), ("z", "s")],
 "ua": [("ð", "z"), ("θ", "s"), ("w", "v"), ("ɹ", "r"), ("h", "x")], "pl": [("ð", "d"), ("θ", "t"), ("ɹ", "r"), ("h", "x")], "de": [("ð", "z"), ("θ", "s"), ("w", "v"), ("ɹ", "ʁ")],
 "fr": [("ð", "z"), ("θ", "s"), ("h", ""), ("ɹ", "ʁ")], "is": [("w", "v"), ("ɹ", "r"), ("z", "s")], "dk": [("ð", "d"), ("θ", "t"), ("w", "v"), ("ɹ", "ʁ"), ("z", "s")],
 "it": [("ð", "d"), ("θ", "t"), ("h", ""), ("ɹ", "r")], "es": [("ð", "d"), ("θ", "t"), ("ɹ", "r"), ("z", "s"), ("v", "b"), ("h", "x")], "br": [("ð", "d"), ("θ", "t"), ("ɹ", "ɾ"), ("h", "x")],
 "jp": [("ð", "z"), ("θ", "s"), ("l", "ɾ"), ("ɹ", "ɾ"), ("v", "b")], "nl": [("ð", "d"), ("θ", "t"), ("ɹ", "r"), ("w", "ʋ")], "sco": [("ɹ", "r"), ("aʊ", "u"), ("oʊ", "oː"), ("eɪ", "eː"), ("ʊ", "u")], "uk": [],
 "ye": [("p", "b"), ("ð", "z"), ("θ", "s"), ("v", "f"), ("ɹ", "ɾ")], "eg": [("p", "b"), ("ð", "z"), ("θ", "s"), ("v", "f"), ("ɹ", "ɾ")], "ch": [("ð", "d"), ("θ", "s"), ("w", "v"), ("ɹ", "r"), ("z", "s")], "ch2": [("w", "v"), ("ɹ", "r")], "li": [("w", "v"), ("ɹ", "r")]}
R2 = {"in": [], "et": [], "cn": [], "mc": [("ɪ", "i"), ("oʊ", "o")], "id": [("ɪ", "i"), ("oʊ", "o")], "en": [], "it2": [("ɪ", "i"), ("æ", "a"), ("ʌ", "a"), ("oʊ", "o"), ("ə", "a")], "be": [], "pe": [], "ca": [], "adm": [], "tour": [], "au": [], "gun": [], "nz": [], "pm": [], "em": [],
   # vowels, the second step
 "lv": [("ɪ", "i"), ("æ", "ɛ"), ("oʊ", "o")], "ee": [("æ", "ɛ"), ("oʊ", "oː"), ("ʌ", "a")], "tr": [("ɪ", "i"), ("æ", "ɛ"), ("oʊ", "o"), ("ʌ", "a")], "fi": [("æ", "ɛ"), ("oʊ", "oː"), ("ʌ", "a")],
 "ua": [("ɪ", "i"), ("æ", "ɛ"), ("oʊ", "o")], "pl": [("ɪ", "i"), ("æ", "ɛ"), ("oʊ", "o"), ("ʌ", "a")], "de": [("æ", "ɛ"), ("oʊ", "oː"), ("ʌ", "a")], "fr": [("ɪ", "i"), ("ʌ", "ɔ"), ("oʊ", "o"), ("eɪ", "ɛ")],
 "is": [("oʊ", "oː"), ("ʌ", "ɔ")], "dk": [("æ", "ɛ"), ("oʊ", "oː"), ("ʌ", "ɔ")], "it": [("ɪ", "i"), ("æ", "a"), ("ʌ", "a"), ("oʊ", "o"), ("ə", "a")], "es": [("ɪ", "i"), ("æ", "a"), ("ʌ", "a"), ("oʊ", "o"), ("ə", "a")],
 "br": [("ɪ", "i"), ("æ", "ɛ"), ("ʌ", "a"), ("oʊ", "o")], "jp": [("æ", "a"), ("ʌ", "a"), ("oʊ", "oː"), ("ɪ", "i"), ("ɜːɹ", "aː"), ("ɚ", "aː")], "nl": [("æ", "ɛ"), ("oʊ", "oː")], "sco": [("ɑː", "ɔ")], "uk": [],
 "ye": [("ɪ", "i"), ("oʊ", "oː"), ("ʌ", "a")], "eg": [("ɪ", "i"), ("oʊ", "oː"), ("ʌ", "a")], "ch": [("æ", "ɛ"), ("oʊ", "oː"), ("ʌ", "a")], "ch2": [("æ", "ɛ"), ("oʊ", "oː"), ("ʌ", "a")], "li": [("oʊ", "oː"), ("ʌ", "a")]}
def light(t, c, lv):
    s = en(t, "en-gb-x-rp" if c in GB else "en-us").replace("͡", "").replace("g", "ɡ").replace("ᵻ", "ɪ")
    if c not in GB: s = s.replace("ɾ", "t").replace("ɚ", "əɹ").replace("ɜː", "ɜːɹ").replace("ɹɹ", "ɹ")
    if c == "jp" and lv >= 2: s = s.replace("ɜːɹ", "aː").replace("əɹ", "aː")
    prot = {"aʊ": "\x01", "aɪ": "\x02", "ɔɪ": "\x03", "eɪ": "\x04", "oʊ": "\x05"}; rr = [x for x in R1[c] if x[0] in "ðθwvz"] if lv == 0 else R1[c] + (R2[c] if lv >= 2 else [])
    for a, b in rr:                       # whole diphthongs first
        if a in prot: s = s.replace(a, b)
    for a, b in prot.items(): s = s.replace(a, b)
    for a, b in rr:
        if a not in prot: s = s.replace(a, b)
    for a, b in prot.items(): s = s.replace(b, a)
    if c in ("de", "nl", "pl") and lv >= 2: s = re.sub(r"[dvzɡb](?=[ ,.!?]|$)", lambda m: {"d": "t", "v": "f", "z": "s", "ɡ": "k", "b": "p"}[m.group()], s)
    if c == "it" and lv >= 2: s = re.sub(r"([tdkɡpb])(?=[,.!?]|$)", r"\1ə", s)
    if c == "es": s = re.sub(r"(^| )([ˈˌ]?)s(?=[ptkmnl])", r"\1\2ɛs", s)
    if c in ("ua", "pl"): s = re.sub(r"ŋ(?=[ ,.!?]|$)", "nɡ", s)
    return s
def style(c):
    b, sp = CAST[c]; return sum(ko.get_voice_style(v) * w for v, w in b.items()), sp
def say(t, c, lv, sp=1.0):
    st, p = style(c); y, sr = ko.create(light(t, c, lv), voice=st.astype(np.float32), speed=p * sp, is_phonemes=True); return y, sr
if __name__ == "__main__":
    L = json.load(open("lines2.json")); out = sys.argv[1]; want = sys.argv[2].split(",") if len(sys.argv) > 2 else None
    for c in CAST:
        for i, l in enumerate(L.get(c, {}).get("lines", [])):
            if len(l) < 3 or ":" not in l[2] or (want and not any(l[2].startswith(w) for w in want)): continue
            os.makedirs(f"{out}/{c}", exist_ok=True); t = {"vye-nahkts-mahn!": "vi-nockts-mahn!", "pair no-el!": "pair no-ell!"}.get(l[0], l[0])
            for lv in (1, 2): y, sr = say(t, c, lv); sf.write(f"{out}/{c}/L{lv}_{i}.wav", y, sr)
            print(c, i, l[2], light(t, c, 1), "|", light(t, c, 2), flush=True)
