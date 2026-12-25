"""Packs the real recordings and the redesigned effects into sfx_real.json (Dec 25).
Real clips: only recordings their authors released as CC0 (no rights reserved) on Freesound, found through the ESC-50 list. Every one is credited in sfx_real_SOURCES.md anyway.
usage: make_real.py <esc_audio_dir> <crowd_dir> <designed_dir> <esc_cc0.json>"""
import sys, os, io, json, base64
import numpy as np, soundfile as sf, librosa
ESC, CR, DS, LIC = sys.argv[1:5]; SR = 44100; H = os.path.dirname(os.path.abspath(__file__))
SPOT = {  # name: file, start, length
 "laugh": ("3-119459-A-26", 1.96, 2.0), "applause": ("5-221567-A-22", 0.0, 2.2), "glass": ("2-112213-A-39", 2.8, 1.4), "horn": ("4-178402-A-43", .08, .9), "knock": ("3-144510-A-30", .03, .9),
 "slurp": ("4-188191-A-29", 2.2, 1.0), "gulp": ("5-243635-A-29", 1.3, .6), "rooster": ("3-116135-A-1", 0.0, 2.0), "churchbell": ("5-219044-A-46", 0.0, 2.6), "can": ("5-244327-A-34", .68, .5), "pour": ("5-214362-A-17", .18, 1.6),
 "crow": ("4-188287-A-9", .03, .4), "sheep": ("3-197408-A-8", 0.0, 1.3), "moo": ("5-194899-C-3", .78, 1.8), "oink": ("4-132383-B-2", 0.0, 1.2), "creak": ("3-103401-A-33", 3.07, 1.2), "thunder": ("3-144891-A-19", .58, 2.6),
 "flush": ("5-182404-A-18", 1.2, 2.0), "sneeze": ("3-150231-A-21", .22, .75), "cough2": ("5-184871-A-24", .22, 1.0), "snore": ("4-183882-B-28", 0.0, 1.8), "alarm": ("4-189332-A-37", 3.7, .6), "firework": ("2-117615-A-48", 1.45, 1.7),
 "siren": ("2-70938-A-42", 0.0, 1.8), "tick": ("3-143933-A-38", 0.0, 2.0), "hinge": ("1-51805-E-33", .74, .9), "wave": ("4-182613-A-11", 3.28, 1.6)}
BED = {"rain": "2-82367-A-10", "sea": "4-182613-A-11", "crickets": "3-134802-A-13", "clap": "3-149465-A-22"}
who = {f[:-4]: (n, u, b) for v in json.load(open(LIC)).values() for f, n, u, b in v}
def load(f): y, sr = sf.read(f"{ESC}/{f}.wav", dtype="float32"); return (y if y.ndim == 1 else y.mean(1)), sr
def enc(y, sr=SR): b = io.BytesIO(); sf.write(b, np.clip(y, -1, 1), sr, format="FLAC", subtype="PCM_16"); return base64.b64encode(b.getvalue()).decode()
out = {}; src = []
for n, (f, a, d) in SPOT.items():
    y, sr = load(f); y = y[int(a * sr):int((a + d) * sr)].copy(); y -= y.mean(); k = int(.006 * sr); y[:k] *= np.linspace(0, 1, k); k = int(min(.25, d / 3) * sr); y[-k:] *= np.cos(np.linspace(0, np.pi / 2, k)) ** 2
    out[n] = enc(y / np.abs(y).max() * .9, sr); src.append((n, f))
for n, f in BED.items():
    y, sr = load(f); y = y - y.mean(); k = int(.6 * sr); z = y[:-k].copy(); w = np.sin(np.linspace(0, np.pi / 2, k)); z[:k] = z[:k] * w + y[-k:] * np.cos(np.linspace(0, np.pi / 2, k)); b = io.BytesIO(); sf.write(b, z / np.abs(z).max() * .9, sr, format="OGG", subtype="VORBIS"); out["bed_" + n] = base64.b64encode(b.getvalue()).decode(); src.append(("bed " + n, f))
for n in ("ooh", "aww", "aah", "huh", "what", "gasp"): y, sr = sf.read(f"{CR}/{n}.wav", dtype="float32"); out["r_" + n] = enc(librosa.resample(y, orig_sr=sr, target_sr=SR))
for n in ("whoosh0", "whoosh1", "whoosh2", "whoosh3", "scratch", "camera", "rimshot", "crunch", "cash"): y, sr = sf.read(f"{DS}/d_{n}.wav", dtype="float32"); out[n] = enc(librosa.resample(y, orig_sr=sr, target_sr=SR))
json.dump(out, open(f"{H}/sfx_real.json", "w"))
with open(f"{H}/sfx_real_SOURCES.md", "w") as g:
    g.write("# Where our real sounds come from\nAll of these were released by their authors as CC0 (no rights reserved) on freesound.org. Clip list: ESC-50 LICENSE file. We cut and leveled them.\nEverything not listed here (whooshes, record scratch, camera, drums, crunch, cash, crowd ooh/aww/aah/huh/what) is made by our own code. The gasp mixes six CC0 breathing clips (5-233260, 3-108160, 2-95567, 3-112557, 5-235593, 3-166125).\n\n| Sound | Original | Author | Link |\n|---|---|---|---|\n")
    for n, f in src: a, u, b = who[f]; g.write(f"| {n} | {a.strip()} | {b} | {u} |\n")
print(len(out), os.path.getsize(f"{H}/sfx_real.json"))
