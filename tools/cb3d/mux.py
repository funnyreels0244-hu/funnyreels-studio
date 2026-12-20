import subprocess, sys
w, out = sys.argv[1:3]
def meas(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = r[r.rfind("Summary"):]
    return float(s.split("I:")[1].split("LUFS")[0]), float(s.split("Peak:")[1].split("dBFS")[0])
vol = 1.2
for it in range(4):
    chain = (f"aresample=192000,acompressor=threshold=-26dB:ratio=4:attack=4:release=90:makeup=8,"
             f"alimiter=limit=0.6:attack=1:release=40:level=false,volume={vol:.2f}dB,aresample=48000")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{w}/silent.mp4", "-i", f"{w}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", chain, "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    I2, pk2 = meas(out); print(f"iter {it}: vol {vol:.2f} -> I {I2} LUFS, TP {pk2} dBTP")
    if abs(I2 + 14) <= 0.3 and pk2 <= -1.0: break
    vol += (-14 - I2)
