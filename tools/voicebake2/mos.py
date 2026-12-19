"""Predicted MOS (UTMOSv2, MIT) per clip as a naturalness FLOOR check (hint V3). Reel lines only (CPU time).
out: /tmp/vb/mos.json {"<cand>/<key>": mos}"""
import glob, json, os, shutil
LJ = json.load(open("tools/voicebake2/lines.json"))
tmp = "/tmp/mosin"; os.makedirs(tmp, exist_ok=True)
for d in glob.glob("/tmp/vb/bake2_*/"):
    cand = os.path.basename(d.rstrip("/"))
    for k in LJ["reel"]:
        if os.path.exists(f"{d}{k}.wav"): shutil.copy(f"{d}{k}.wav", f"{tmp}/{cand}__{k}.wav")
import utmosv2
m = utmosv2.create_model(pretrained=True, device="cpu")
res = m.predict(input_dir=tmp, device="cpu")
out = {os.path.basename(r["file_path"])[:-4].replace("__", "/"): round(float(r["predicted_mos"]), 2) for r in res}
json.dump(out, open("/tmp/vb/mos.json", "w"), indent=1); print(json.dumps(out, indent=1))
