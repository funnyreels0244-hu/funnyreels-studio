"""Resolve the production voice refs needed by the given episodes into /tmp/vrefs/<code>.wav.
Order: media:voicerefs/<code>.wav (already stored -> used as is) > media:voicelab/ab10 designed ref (+ shift_st) > design
(listed in /tmp/vrefs/need_design.json for design_refs.py). New refs are listed in /tmp/vrefs/new.txt (pushed to media).
needs: git fetch origin media first.  usage: python3 tools/cb/get_refs.py slug1,slug2"""
import json, os, subprocess, sys
CFG = json.load(open("tools/cb/voicerefs.json"))["refs"]
OUT = "/tmp/vrefs"; os.makedirs(OUT, exist_ok=True)
need = sorted({c["ref"] for s in sys.argv[1].split(",") if s for c in json.load(open(f"eps/{s}.json"))["cast"].values()})
have = set(subprocess.run(["git", "ls-tree", "--name-only", "origin/media", "voicerefs/"], capture_output=True, text=True).stdout.split())
rb = "rubberband" in subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True).stdout
new, design = [], {}


def show(path, dst):
    with open(dst, "wb") as f:
        subprocess.run(["git", "show", f"origin/media:{path}"], stdout=f, check=True)


def shift(p, stv):
    r = 2 ** (stv / 12); o = p[:-4] + ".pre.wav"; os.replace(p, o)
    af = f"rubberband=pitch={r:.5f}:formant=preserved" if rb else f"asetrate=24000*{r:.5f},aresample=24000,atempo={1 / r:.5f}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", o, "-af", af, p], check=True); os.remove(o)
    print("  shifted", stv, "st", "rubberband" if rb else "asetrate")


for code in need:
    p = f"{OUT}/{code}.wav"; c = CFG[code]
    if f"voicerefs/{code}.wav" in have:
        show(f"voicerefs/{code}.wav", p); print(code, "from media:voicerefs (stored)")
    elif c.get("from_ab10"):
        show(f"voicelab/ab10/refs/ref_{code}.wav", p); print(code, "from media:voicelab/ab10")
        if c.get("shift_st"):
            shift(p, c["shift_st"])
        new.append(code)
    elif c.get("design"):
        design[code] = c; new.append(code); print(code, "needs design")
json.dump(design, open(f"{OUT}/need_design.json", "w"), indent=1)
open(f"{OUT}/new.txt", "w").write("\n".join(new))
print("need", need, "new", new, "design", list(design))
