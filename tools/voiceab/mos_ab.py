"""UTMOSv2 (MIT) predicted MOS per processed clip - a naturalness FLOOR only (it favours flat read speech).
out: /tmp/ab/mos.json {"<VAR>/<key>": mos}"""
import glob, json, os, shutil
tmp = "/tmp/mosin"; os.makedirs(tmp, exist_ok=True)
for p in glob.glob("/tmp/ab/clips/*/*.wav"):
    shutil.copy(p, f"{tmp}/{os.path.basename(os.path.dirname(p))}__{os.path.basename(p)}")
import utmosv2
m = utmosv2.create_model(pretrained=True, device="cpu")
res = m.predict(input_dir=tmp, device="cpu")
out = {os.path.basename(r["file_path"])[:-4].replace("__", "/"): round(float(r["predicted_mos"]), 2) for r in res}
json.dump(out, open("/tmp/ab/mos.json", "w"), indent=1); print(json.dumps(out, indent=1))
