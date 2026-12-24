"""Finds things that flash up for 1 or 2 frames and vanish. Contact sheets miss them: xmas_cokesanta had a blank card
over USA and Germany for one frame at 28.7 s, xmas_scone1 one over Scotland at 21.2 s. White flashes on purpose (cuts) are marked.
usage: python flash_scan.py a.mp4 b.mp4   -> second, frames, share of the screen. Blinks and stamps also show up: open each hit before calling it a mistake."""
import subprocess, sys, numpy as np
for f in sys.argv[1:]:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",")
    n, d = map(int, r.split("/")); fps = n / d
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vf", "scale=54:96", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 96, 54, 3).astype(np.int16); last = -9; print(f, len(a), "frames")
    for k in range(1, len(a) - 2):
        for w in (1, 2):
            b, c, m = a[k - 1], a[k + w], a[k + w // 2]; same = np.abs(b - c).mean(); far = min(np.abs(m - b).mean(), np.abs(m - c).mean())
            area = ((np.abs(m - b).max(2) > 50) & (np.abs(m - c).max(2) > 50)).mean()
            if ((area > .15 and same < 10 and far > 2 * same + 3) or (w == 1 and area > .06 and same < 4)) and k / fps - last > .15:
                last = k / fps; white = ((m - b).min(2) > 10).mean() > .6
                print(f"   {k / fps:.2f} s, {w} frame(s), {area:.0%} of the screen{'  (white flash, probably on purpose)' if white else ''}")
