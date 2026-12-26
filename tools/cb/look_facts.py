"""Plain measurements of a finished video. No opinions, so nobody can be nice about them.
look_facts.py video.mp4 -> dict: places, share of time in the most used place, how much changes, empty floor."""
import json, subprocess, sys
import numpy as np

W, H, FPS = 72, 128, 4


def frames(path):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-an", "-vf", f"fps={FPS},scale={W}:{H}:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
    n = len(p) // (W * H * 3)
    return np.frombuffer(p[: n * W * H * 3], np.uint8).reshape(n, H, W, 3).astype(np.float32) / 255


def wall(f):
    """colour print of the background: the top 35% of the picture, light taken out a little"""
    t = f[: int(H * .35)].reshape(-1, 3)
    mx, mn = t.max(1), t.min(1); s = (mx - mn) / (mx + 1e-6); d = mx - mn + 1e-6
    r, g, b = t.T
    h = np.where(mx == r, (g - b) / d % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) / 6
    v = np.histogramdd(np.stack([h, s, mx], 1), bins=(8, 3, 3), range=((0, 1), (0, 1), (0, 1)))[0].ravel()
    v = np.sqrt(v / v.sum())
    return v


def facts(path):
    F = frames(path); V = np.array([wall(f) for f in F]); C = []; lab = []
    for v in V:
        sim = [float(v @ (c / np.linalg.norm(c))) for c in C]
        if sim and max(sim) > .72:
            k = int(np.argmax(sim)); C[k] = C[k] + v
        else:
            C.append(v.copy()); k = len(C) - 1
        lab.append(k)
    n = len(lab); cnt = np.bincount(lab); keep = [c for c in cnt if c >= FPS * 1.0]
    mx, mn = F.max(-1), F.min(-1); sat = float(((mx - mn) / (mx + 1e-6)).mean())
    top = int(np.argmax(cnt)); run = best = 0
    for l in lab:
        run = run + 1 if l == top else 0; best = max(best, run)
    return {"seconds": round(n / FPS, 1), "places": len(keep), "main_place_share": round(float(cnt.max() / n), 2),
            "longest_in_one_place_s": round(best / FPS, 1), "colour": round(sat, 2),
            "movement": round(float(np.abs(np.diff(F, axis=0)).mean() * 100), 2)}


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(p.split("/")[-1], json.dumps(facts(p)))
