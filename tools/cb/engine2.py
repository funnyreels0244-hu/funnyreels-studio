"""Country Court v2 renderer: courtroom set with depth layers, 3D-style camera shots,
expressive faces with talking mouths, name tags, Earth-ball judge in a wig.

Free stack: flag-icons (MIT), Phonon/Kokoro voices (Apache-2.0), PIL, numpy, ffmpeg.
usage: python3 engine2.py episode.json out.mp4 [audio_dir]
"""
import io, json, math, os, random, subprocess, sys
from functools import lru_cache

import numpy as np
import random
import cv2
import cairosvg
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes  # on-location shots (Dec 11)

HERE = os.path.dirname(os.path.abspath(__file__))
FLAGS = os.environ.get("CB_FLAGS", os.path.join(HERE, "..", "package", "flags", "4x3"))
F_HEAD = os.path.join(HERE, "fonts", "Anton-Regular.ttf")
F_BODY = os.path.join(HERE, "fonts", "Poppins-Bold.ttf")
W, H, FPS, SR = 1080, 1920, 30, 24000
INK = (22, 22, 26, 255)
M = 360            # layer margin (px) so camera moves never show an edge
FLOOR_Y = 1660     # where the debaters stand
JUDGE_Y = 1010     # judge ball center line (behind the bench)
BACKF = 0.72      # parallax factor of the courtroom set (judge shares it)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_io(p):
    return 3 * p * p - 2 * p * p * p


def ease_out(p):
    return 1 - (1 - p) ** 3


def back_out(p, s=1.8):
    p -= 1
    return p * p * ((s + 1) * p + s) + 1


@lru_cache(maxsize=64)
def font(path, size):
    return ImageFont.truetype(path, max(4, int(size)))


@lru_cache(maxsize=64)
def flag_png(code, w, h):
    png = cairosvg.svg2png(url=os.path.join(FLAGS, f"{code}.svg"), output_width=w, output_height=h)
    return Image.open(io.BytesIO(png)).convert("RGBA")


# ------------------------------------------------------------------ faces
EARTH_LAND = [  # rough continents in unit-ball coords (x,y in -1..1)
    [(-0.85, -0.45), (-0.55, -0.62), (-0.32, -0.48), (-0.38, -0.2), (-0.55, -0.05), (-0.62, 0.1), (-0.78, -0.12)],
    [(-0.55, 0.12), (-0.38, 0.18), (-0.3, 0.42), (-0.42, 0.78), (-0.55, 0.62), (-0.6, 0.35)],
    [(0.02, -0.55), (0.25, -0.62), (0.36, -0.4), (0.18, -0.3), (0.05, -0.36)],
    [(0.04, -0.22), (0.3, -0.24), (0.42, 0.05), (0.3, 0.45), (0.16, 0.6), (0.08, 0.3), (-0.02, 0.02)],
    [(0.38, -0.66), (0.86, -0.5), (0.9, -0.12), (0.62, 0.05), (0.45, -0.18)],
    [(0.62, 0.42), (0.86, 0.38), (0.84, 0.6), (0.66, 0.62)],
]


def body_layer(code, size, box, flip=False):
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    if code == "earth":
        d = ImageDraw.Draw(layer)
        d.rectangle(box, fill=(52, 128, 214, 255))
        for poly in EARTH_LAND:
            pts = [(x0 + bw / 2 + px * bw / 2, y0 + bh / 2 + py * bh / 2) for px, py in poly]
            d.polygon(pts, fill=(88, 178, 84, 255))
        return layer
    fh = int(bh + 6)
    fw = int(fh * 4 / 3)
    # Dec 13: flags whose crest sits where the face goes use the official civil flag (no crest)
    f = flag_png(CIVIL_FLAG.get(code, code), fw, fh)
    if flip:
        f = f.transpose(Image.FLIP_LEFT_RIGHT)
    layer.paste(f, (int(x0 + (bw - fw) / 2), int(y0 + (bh - fh) / 2)))
    return layer


CIVIL_FLAG = {"ec": "co"}  # Ecuador civil ensign = same tricolor, no coat of arms


def auto_mood(ln, cast):
    """Dec 13: lines with no mood get one from how they read, so faces react."""
    t = ln.get("text", "").strip()
    judge = cast.get(ln["who"], {}).get("slot") == "judge"
    if t.lower().startswith("your verdict"):
        return "happy"
    if t.startswith("ORDER"):
        return "angry"
    if t.lower().startswith("not so fast"):
        return "smug"
    if "?!" in t or t.endswith("!?"):
        return "shock"
    if t.startswith("...") or t.startswith("…"):
        return "sad"
    if not judge and t.endswith("!"):
        return "angry"
    return "neutral"


SOFT_HALO = (0, 0, 0, 0)  # Dec 13: halo removed (Asem: white around the mouth)


def draw_mouth(d, cx, cy, w, mood, openq, lw):
    """Mouth below the eyes. openq 0..4 = how open (talking). Dec 11: smaller, softer mouths (old ones read as creepy)."""
    dark, tongue = (70, 30, 34, 255), (232, 110, 118, 255)
    o = openq / 4.0
    hw = lw + 2
    if o > 0.05:
        mw = w * (0.36 if mood != "happy" else 0.44)
        mh = w * (0.08 + 0.27 * o) * (1.2 if mood == "shock" else 1.0)
        box = (cx - mw / 2, cy - mh * 0.4, cx + mw / 2, cy + mh * 0.6)
        if mood == "happy":  # small rounded D, flat top
            d.chord((box[0], box[1] - mh * 0.5, box[2], box[3]), 0, 180, fill=dark, outline=INK, width=lw)
        else:
            d.ellipse(box, fill=dark, outline=INK, width=lw)
        if mh > lw * 5:
            d.chord((cx - mw * 0.25, box[3] - mh * 0.38, cx + mw * 0.25, box[3] - lw * 0.6), 180, 360, fill=tongue)
        return
    mw = w * 0.36
    _closed_mouth(d, cx, cy, mw, mood, None, lw)


def _closed_mouth(d, cx, cy, mw, mood, col, lw):
    ink = col or INK
    if mood == "happy":
        d.arc((cx - mw * 0.5, cy - mw * 0.35, cx + mw * 0.5, cy + mw * 0.3), 20, 160, fill=ink, width=lw)
    elif mood in ("sad", "angry"):
        h = 0.45 if mood == "sad" else 0.35
        d.arc((cx - mw * 0.4, cy, cx + mw * 0.4, cy + mw * h), 205, 335, fill=ink, width=lw)
    elif mood == "shock":
        r = mw * 0.13
        d.ellipse((cx - r, cy - r * 0.6, cx + r, cy + r * 1.4), fill=(col or (70, 30, 34, 255)), outline=None if col else INK, width=lw)
    elif mood == "smug":
        d.arc((cx - mw * 0.3, cy - mw * 0.4, cx + mw * 0.5, cy + mw * 0.18), 35, 125, fill=ink, width=lw)
    else:
        d.arc((cx - mw * 0.35, cy - mw * 0.25, cx + mw * 0.35, cy + mw * 0.18), 35, 145, fill=ink, width=lw)


def draw_wig(im, box, s):
    """Barrister wig: curly white top and side rolls."""
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    cx = x0 + bw / 2
    curl = (246, 246, 240, 255)
    edge = (150, 150, 150, 255)
    lw = max(2, int(bw * 0.012))
    r = bw * 0.085
    # one row of curls along the very top
    r = bw * 0.072
    for i in range(9):
        a = math.pi * (1.1 + 0.8 * i / 8)
        px, py = cx + math.cos(a) * bw * 0.46, y0 + bh * 0.5 + math.sin(a) * bh * 0.5
        d.ellipse((px - r, py - r, px + r, py + r), fill=curl, outline=edge, width=lw)
    # side rolls
    for side in (-1, 1):
        for k in range(3):
            px = cx + side * bw * 0.5
            py = y0 + bh * (0.5 + 0.13 * k)
            d.ellipse((px - r * 1.05, py - r * 0.8, px + r * 1.05, py + r * 0.8), fill=curl, outline=edge, width=lw)


STYLE = "2d"  # Dec 19 pm: outside critic + Asem ("looks worse than before"): flat outlined balls read as countryballs; 3D gloss warped flags. An episode can still set "style": "3d"


@lru_cache(maxsize=64)
def body3d(code, size, box):
    """Flag wrapped on a lit sphere: diffuse + specular + soft rim, baked once per ball size."""
    flat = np.asarray(body_layer(code, size, box).convert("RGB"), dtype=np.float32) / 255.0
    W_, H_ = size
    x0, y0, x1, y1 = box
    cxb, cyb, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
    nx, ny = (xx + 0.5 - cxb) / rx, (yy + 0.5 - cyb) / ry
    rr = np.sqrt(nx ** 2 + ny ** 2)
    nz = np.sqrt(np.clip(1 - rr ** 2, 0, 1))
    lon = np.arctan2(nx, np.maximum(nz, 1e-4)) / (np.pi / 2)        # -1..1 across the visible half
    lat = np.arcsin(np.clip(ny, -1, 1)) / (np.pi / 2)
    u = np.clip(cxb + lon * rx * 0.98, x0, x1 - 1).astype(np.int32)
    v = np.clip(cyb + lat * ry * 0.98, y0, y1 - 1).astype(np.int32)
    col = flat[v, u]
    L = np.array([-0.45, -0.6, 0.66], np.float32); L /= np.linalg.norm(L)
    diff = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
    hv = L + np.array([0, 0, 1], np.float32); hv /= np.linalg.norm(hv)
    spec = np.clip(nx * hv[0] + ny * hv[1] + nz * hv[2], 0, 1) ** 36
    rim = (1 - nz) ** 3 * 0.2
    out = col * (0.34 + 0.78 * diff)[..., None] + spec[..., None] * 0.5 + rim[..., None] * np.array([0.6, 0.7, 1.0], np.float32)
    a = np.clip((1 - rr) * min(rx, ry) + 0.5, 0, 1)
    rgba = np.dstack([np.clip(out * 255, 0, 255), a * 255]).astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")


@lru_cache(maxsize=1024)
def ball_sprite(code, r, mood, look, blink, openq, wig=False):
    global INK
    SS = 2
    R = r * SS
    bw, bh = int(R * 2.08), int(R * 1.94)
    pad = int(R * 0.28)
    size = (bw + 2 * pad, bh + 2 * pad)
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    box = (pad, pad, pad + bw, pad + bh)
    layer = body3d(code, size, box) if STYLE == "3d" else body_layer(code, size, box)
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).ellipse(box, fill=255)
    if STYLE == "3d":
        im.alpha_composite(layer)
    else:
        im.paste(layer, (0, 0), mask)
    # shading + rim light for a rounder, more 3D look
    shade = Image.new("L", size, 0)
    ImageDraw.Draw(shade).ellipse((pad + bw * 0.22, pad + bh * 0.3, pad + bw * 1.3, pad + bh * 1.4), fill=70)
    if STYLE != "3d":
        shade = ImageChops.multiply(shade.filter(ImageFilter.GaussianBlur(R * 0.08)), mask)
        im.paste((0, 0, 0, 255), (0, 0), shade)
        hl = Image.new("L", size, 0)
        ImageDraw.Draw(hl).ellipse((pad + bw * 0.16, pad + bh * 0.1, pad + bw * 0.42, pad + bh * 0.3), fill=95)
        hl = ImageChops.multiply(hl.filter(ImageFilter.GaussianBlur(R * 0.05)), mask)
        im.paste((255, 255, 255, 255), (0, 0), hl)
    d = ImageDraw.Draw(im)
    ow = max(2, int(bw * 0.045))
    if STYLE != "3d":
        d.ellipse(box, outline=INK, width=ow)
    cx, cy = pad + bw / 2 + look * bw * 0.12, pad + bh * 0.4
    ew, eh = bw * 0.19, bh * 0.27  # Dec 19: bigger eyes so emotions read on a phone
    _ink0 = INK
    _lum = np.asarray(layer.convert("RGB").convert("L"), dtype=np.float32)
    def _dark_at(x0_, y0_, x1_, y1_):  # Dec 19: face lines vanished on dark flag bands (Estonia's black stripe)
        reg = _lum[max(0, int(y0_)):max(1, int(y1_)), max(0, int(x0_)):max(1, int(x1_))]
        return reg.size > 0 and float(np.median(reg)) < 75
    if _dark_at(cx - ew * 1.6, cy - eh, cx + ew * 1.6, cy + eh * 0.6):
        INK = (246, 244, 238, 255)
    gap = ew * 0.5
    lw = max(2, int(ow * 0.75))
    for side in (-1, 1):
        ex = cx + side * (gap / 2 + ew / 2)
        e = [ex - ew / 2, cy - eh / 2, ex + ew / 2, cy + eh / 2]
        if blink or mood == "happy":
            if mood == "happy":
                d.arc(e, 200, 340, fill=INK, width=lw * 2)
            else:
                d.line([(e[0], cy + eh * 0.1), (e[2], cy + eh * 0.1)], fill=INK, width=lw * 2)
        else:
            if mood == "shock":
                e = [ex - ew * 0.62, cy - eh * 0.6, ex + ew * 0.62, cy + eh * 0.6]
            d.ellipse(e, fill=(255, 255, 255, 255), outline=INK, width=lw)
            # Dec 13: pupils + shine so eyes look alive (Asem: expressions not human)
            pr = 0.36 if mood == "shock" else 0.5
            pw_, ph_ = (e[2] - e[0]) * pr, (e[3] - e[1]) * pr * 1.05
            px_ = (e[0] + e[2]) / 2 + max(-1, min(1, look * 4)) * (e[2] - e[0]) * 0.2
            py_ = (e[1] + e[3]) / 2 + (e[3] - e[1]) * (0.12 if mood == "sad" else 0.06)
            d.ellipse((px_ - pw_ / 2, py_ - ph_ / 2, px_ + pw_ / 2, py_ + ph_ / 2), fill=(28, 24, 30, 255))
            sr = pw_ * 0.22
            d.ellipse((px_ - pw_ * 0.28 - sr, py_ - ph_ * 0.28 - sr, px_ - pw_ * 0.28 + sr, py_ - ph_ * 0.28 + sr), fill=(255, 255, 255, 255))
            if mood in ("neutral", "happy"):  # soft brow
                d.arc((ex - ew * 0.55, e[1] - eh * 0.42, ex + ew * 0.55, e[1] + eh * 0.18), 205, 335, fill=INK, width=lw)
            if mood in ("angry", "sad", "smug"):
                inner, outer, top = ex - side * ew / 2, ex + side * ew / 2, e[1]
                if mood == "angry":
                    yi, yo = top + eh * 0.47, top - eh * 0.06
                elif mood == "sad":
                    yi, yo = top - eh * 0.06, top + eh * 0.47
                else:
                    yi = yo = top + eh * 0.4
                pm = Image.new("L", size, 0)
                ImageDraw.Draw(pm).polygon([(inner, yi), (outer, yo), (outer, top - eh), (inner, top - eh)], fill=255)
                em = Image.new("L", size, 0)
                ImageDraw.Draw(em).ellipse((e[0] - lw, e[1] - lw, e[2] + lw, e[3] + lw), fill=255)
                im.paste(layer, (0, 0), ImageChops.multiply(pm, em))
                d = ImageDraw.Draw(im)
                d.line([(inner, yi), (outer, yo)], fill=INK, width=lw * 2)
        if mood == "shock":  # raised brows
            d.arc((ex - ew * 0.6, e[1] - eh * 0.55, ex + ew * 0.6, e[1] + eh * 0.05), 200, 340, fill=INK, width=lw)
    if mood in ("happy", "smug") and code != "earth":  # light cheeks
        ck = Image.new("RGBA", size, (0, 0, 0, 0))
        cd = ImageDraw.Draw(ck)
        for side in (-1, 1):
            hx, hy = cx + side * ew * 1.15, cy + eh * 0.75
            cd.ellipse((hx - ew * 0.42, hy - eh * 0.16, hx + ew * 0.42, hy + eh * 0.16), fill=(255, 120, 130, 80))
        im.alpha_composite(ck.filter(ImageFilter.GaussianBlur(R * 0.03)))
        d = ImageDraw.Draw(im)
    INK = (246, 244, 238, 255) if _dark_at(cx - bw * 0.18, pad + bh * 0.64, cx + bw * 0.18, pad + bh * 0.78) else _ink0
    draw_mouth(d, cx, pad + bh * 0.71, bw * 0.68, mood, openq, int(lw * 1.25))  # Dec 19: bigger mouths, emotions read on a phone
    INK = _ink0
    if code != "earth" or mood in ("angry", "shock"):
        emotion_marks(im, mood, pad, bw, bh, cx, cy, ew, eh, lw)
    if wig:
        draw_wig(im, box, 1)
    return im.resize((size[0] // SS, size[1] // SS), Image.LANCZOS)


def emotion_marks(im, mood, pad, bw, bh, cx, cy, ew, eh, lw):
    """Dec 13: cartoon emotion marks so feelings read at a glance (Asem: more emotion)."""
    d = ImageDraw.Draw(im)
    BLUE = (120, 200, 255, 255)
    def drop(x, y, s):  # teardrop, point up
        d.polygon([(x, y - s * 1.9), (x - s * 0.86, y - s * 0.35), (x + s * 0.86, y - s * 0.35)], fill=BLUE)
        d.ellipse((x - s, y - s, x + s, y + s), fill=BLUE)
        d.line([(x, y - s * 1.9), (x - s * 0.9, y - s * 0.3)], fill=INK, width=lw)
        d.line([(x, y - s * 1.9), (x + s * 0.9, y - s * 0.3)], fill=INK, width=lw)
        d.arc((x - s, y - s, x + s, y + s), -30, 210, fill=INK, width=lw)
        d.ellipse((x - s * 0.5, y - s * 0.45, x - s * 0.1, y - s * 0.05), fill=(255, 255, 255, 255))
    if mood == "shock":  # sweat drop + 3 thin surprise lines
        drop(pad + bw * 0.9, pad + bh * 0.2, bw * 0.055)
        ax_, ay_ = pad + bw / 2, pad + bh / 2
        for a in (-62, -90, -118):
            r0, r1 = bw * 0.55, bw * 0.7
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            d.line([(ax_ + r0 * ca, ay_ + r0 * sa), (ax_ + r1 * ca, ay_ + r1 * sa)], fill=INK, width=int(lw * 1.3))
    elif mood == "angry":  # classic red anger vein (4 curved marks)
        vx, vy, s = pad + bw * 0.16, pad + bh * 0.12, bw * 0.072
        for col, wd in (((255, 255, 255, 255), lw * 3.4), ((225, 30, 40, 255), lw * 1.8)):
            for qx, qy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
                ox, oy = vx + qx * s * 1.1, vy + qy * s * 1.1
                mid = math.degrees(math.atan2(-qy, -qx))
                d.arc((ox - s, oy - s, ox + s, oy + s), mid - 52, mid + 52, fill=col, width=int(wd))
    elif mood == "sad":  # one tear per eye + gloom lines
        for side in (-1, 1):
            drop(cx + side * ew * 0.95, cy + eh * 0.85, bw * 0.032)
        for k in range(4):
            gx = pad + bw * (0.3 + 0.13 * k)
            d.line([(gx, pad + bh * 0.02), (gx, pad + bh * 0.1)], fill=(90, 90, 140, 170), width=lw)
    elif mood in ("smug", "happy"):  # sparkle
        sx, sy, s = pad + bw * 0.9, pad + bh * 0.08, bw * 0.06
        pts = []
        for k in range(8):
            rr = s if k % 2 == 0 else s * 0.3
            a = math.radians(k * 45 - 90)
            pts.append((sx + rr * math.cos(a), sy + rr * math.sin(a)))
        d.polygon(pts, fill=(255, 225, 80, 255), outline=INK)


# ------------------------------------------------------------------ set (layers)
def flag_banner(code, w, h):
    """A hanging flag banner with soft fold shading."""
    f = flag_png(code, w, h).copy()
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    for i in range(0, w, 2):
        v = int(40 * (0.5 + 0.5 * math.sin(i / w * math.pi * 3)))
        d.line((i, 0, i, h), fill=(0, 0, 0, v))
    f.alpha_composite(sh)
    return f


def make_layers(ep):
    left = [c for c in ep["cast"] if ep["cast"][c]["slot"] == "left"][0]
    right = [c for c in ep["cast"] if ep["cast"][c]["slot"] == "right"][0]
    LW, LH = W + 2 * M, H + 2 * M
    ox, oy = M, M  # world (0,0) of the screen at zoom 1 sits at (M,M) in a layer
    # ---- wall (far)
    wall = Image.new("RGBA", (LW, LH), (0, 0, 0, 255))
    d = ImageDraw.Draw(wall)
    top, bot = (196, 160, 120), (150, 104, 70)
    for y in range(LH):
        p = y / LH
        d.line([(0, y), (LW, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * p) for i in range(3)))
    # soft light from the top corners
    shafts = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shafts)
    for x0_, x1_, x2_, x3_ in ((ox - 100, ox + 120, ox + 560, ox + 180), (ox + W - 120, ox + W + 100, ox + W - 180, ox + W - 560)):
        sd.polygon([(x0_, oy + 280), (x1_, oy + 280), (x2_, oy + 1400), (x3_, oy + 1400)], fill=(255, 240, 200, 34))
    wall.alpha_composite(shafts.filter(ImageFilter.GaussianBlur(40)))
    d = ImageDraw.Draw(wall)
    # crown moulding
    d.rectangle((0, oy + 300, LW, oy + 330), fill=(130, 88, 56))
    d.line((0, oy + 330, LW, oy + 330), fill=(90, 60, 38), width=6)
    # wood wainscot
    d.rectangle((0, oy + 900, LW, LH), fill=(118, 70, 40))
    for x in range(0, LW, 180):
        d.rectangle((x + 20, oy + 950, x + 160, oy + 1270), outline=(92, 52, 28), width=8)
    d.line((0, oy + 900, LW, oy + 900), fill=(80, 46, 24), width=14)
    # country banners behind each side
    for code, bx in ((left, ox + 95), (right, ox + W - 95 - 240)):
        d.rectangle((bx - 18, oy + 392, bx + 258, oy + 404), fill=(200, 160, 60), outline=INK, width=4)
        wall.alpha_composite(flag_banner(code, 240, 180), (bx, oy + 404))
        d = ImageDraw.Draw(wall)
        d.rectangle((bx, oy + 404, bx + 240, oy + 584), outline=INK, width=5)
    # court seal
    sx, sy = ox + W / 2, oy + 560
    d.ellipse((sx - 150, sy - 150, sx + 150, sy + 150), fill=(220, 180, 80), outline=INK, width=8)
    d.ellipse((sx - 118, sy - 118, sx + 118, sy + 118), fill=(52, 128, 214), outline=(120, 90, 30), width=6)
    for poly in EARTH_LAND:
        d.polygon([(sx + px * 118, sy + py * 118) for px, py in poly], fill=(88, 178, 84))
    d.text((sx, sy + 190), "COUNTRY COURT", font=font(F_HEAD, 64), fill=(255, 230, 150), anchor="mm", stroke_width=5, stroke_fill=INK)
    # columns
    for cxp in (ox - 40, ox + W + 40):
        d.rectangle((cxp - 70, 0, cxp + 70, LH), fill=(226, 210, 184), outline=(150, 130, 100), width=6)
        for k in range(-2, 3):
            d.line((cxp + k * 24, 0, cxp + k * 24, LH), fill=(196, 178, 150), width=6)
    # ---- bench + floor (mid)
    mid = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    d = ImageDraw.Draw(mid)
    fy = oy + 1330
    for y in range(fy, LH):
        p = (y - fy) / (LH - fy)
        c = (int(70 + 40 * p), int(44 + 26 * p), int(28 + 16 * p))
        d.line((0, y, LW, y), fill=c)
    vx = ox + W / 2  # perspective floor boards
    for k in range(-14, 15):
        d.line((vx + k * 40, fy, vx + k * 240, LH), fill=(58, 34, 20), width=4)
    bx0, bx1, by0, by1 = ox + 250, ox + W - 250, oy + 1060, oy + 1360
    d.rounded_rectangle((bx0 - 30, by0 - 30, bx1 + 30, by0 + 20), radius=14, fill=(96, 56, 30), outline=INK, width=7)
    d.rectangle((bx0, by0, bx1, by1), fill=(128, 76, 40), outline=INK, width=7)
    for k in range(3):
        px0 = bx0 + 30 + k * (bx1 - bx0 - 60) / 3
        d.rectangle((px0 + 10, by0 + 50, px0 + (bx1 - bx0 - 60) / 3 - 10, by1 - 30), outline=(96, 56, 30), width=6)
    d.rounded_rectangle((vx - 170, by0 + 90, vx + 170, by0 + 170), radius=12, fill=(214, 178, 90), outline=INK, width=5)
    d.text((vx, by0 + 130), ep["cast"][[c for c in ep["cast"] if ep["cast"][c]["slot"] == "judge"][0]]["name"], font=font(F_HEAD, 50), fill=(60, 36, 18), anchor="mm")
    # ---- foreground railing (near)
    fg = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    d = ImageDraw.Draw(fg)
    ry = oy + 1800
    d.rectangle((0, ry, LW, ry + 34), fill=(84, 46, 24), outline=INK, width=6)
    for x in range(-40, LW, 120):
        d.rounded_rectangle((x, ry + 30, x + 46, LH), radius=16, fill=(104, 60, 32), outline=INK, width=5)
    fg = fg.filter(ImageFilter.GaussianBlur(3))
    back = wall.copy()
    back.alpha_composite(mid)
    fy0 = oy + 1760
    strip = fg.crop((0, fy0, LW, LH))
    layers = {"back": (back, BACKF), "fg": (strip, 1.3, fy0)}
    blurred = {"back": (back.filter(ImageFilter.GaussianBlur(14)), BACKF)}  # Dec 19 pm: critic measured the sharp court sign fighting the title; heavy blur on close shots again
    return layers, blurred


def view(layer_img, factor, cam):
    """Crop+scale one layer for camera cam=(cx,cy,zoom), with parallax factor."""
    cx, cy, z = cam
    zl = 1 + (z - 1) * factor
    lx = W / 2 + M + (cx - W / 2) * factor
    ly = H / 2 + M + (cy - H / 2) * factor
    cw, ch = W / zl, H / zl
    LW, LH = layer_img.size
    x0 = clamp(lx - cw / 2, 0, LW - cw)
    y0 = clamp(ly - ch / 2, 0, LH - ch)
    return layer_img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


def view_strip(strip, factor, y0_layer, cam, frame):
    """Composite a horizontal strip layer (rows y0_layer.. of a full layer) without resizing the whole frame."""
    cx, cy, z = cam
    zl = 1 + (z - 1) * factor
    lx = W / 2 + M + (cx - W / 2) * factor
    ly = H / 2 + M + (cy - H / 2) * factor
    cw, ch = W / zl, H / zl
    LW = strip.size[0]
    LH = y0_layer + strip.size[1]
    x0 = clamp(lx - cw / 2, 0, LW - cw)
    y0 = clamp(ly - ch / 2, 0, LH - ch)
    top = max(y0, y0_layer)
    if top >= y0 + ch:
        return
    out_top = int((top - y0) * zl)
    out_h = H - out_top
    if out_h <= 2:
        return
    part = strip.resize((W, out_h), Image.BILINEAR, box=(x0, top - y0_layer, x0 + cw, y0 + ch - y0_layer))
    frame.alpha_composite(part, (0, out_top))


def to_screen(x, y, cam, factor=1.0):
    cx, cy, z = cam
    zl = 1 + (z - 1) * factor
    sx = (x - (W / 2 + (cx - W / 2) * factor)) * zl + W / 2
    sy = (y - (H / 2 + (cy - H / 2) * factor)) * zl + H / 2
    return sx, sy, zl


# ------------------------------------------------------------------ props
def draw_prop(img, name, cx, cy, s):
    if s <= 0.02:
        return
    d = ImageDraw.Draw(img)
    k = 150 * s
    lw = max(2, int(k * 0.05))
    if name == "cup":
        x0, y0 = cx - k * 0.42, cy - k * 0.25
        d.rounded_rectangle((x0, y0, x0 + k * 0.7, y0 + k * 0.62), radius=k * 0.12, fill=(250, 250, 250), outline=INK, width=lw)
        d.ellipse((x0 + k * 0.06, y0 - k * 0.05, x0 + k * 0.64, y0 + k * 0.12), fill=(92, 55, 30), outline=INK, width=lw)
        d.arc((x0 + k * 0.58, y0 + k * 0.08, x0 + k * 0.92, y0 + k * 0.42), 270, 90, fill=INK, width=lw)
        for i in range(3):
            sx = x0 + k * (0.18 + 0.17 * i)
            d.arc((sx - k * 0.06, y0 - k * 0.42, sx + k * 0.06, y0 - k * 0.22), 90, 270, fill=(255, 255, 255), width=lw)
            d.arc((sx - k * 0.06, y0 - k * 0.24, sx + k * 0.06, y0 - k * 0.06), 270, 90, fill=(255, 255, 255), width=lw)
    elif name == "tree":  # small decorated fir (Christmas cases)
        d.rectangle((cx - k * 0.07, cy + k * 0.2, cx + k * 0.07, cy + k * 0.4), fill=(110, 70, 40), outline=INK, width=lw)
        for j in range(3):
            yy = cy + k * (0.25 - j * 0.22)
            d.polygon([(cx - k * (0.42 - j * 0.1), yy), (cx, yy - k * 0.36), (cx + k * (0.42 - j * 0.1), yy)], fill=(40, 120, 65), outline=INK)
        for j, (dx, dy, c) in enumerate([(-0.18, 0.12, (230, 60, 60)), (0.15, 0.02, (250, 210, 80)), (-0.06, -0.12, (240, 240, 240)), (0.1, -0.28, (230, 60, 60))]):
            d.ellipse((cx + k * dx - k * 0.05, cy + k * dy - k * 0.05, cx + k * dx + k * 0.05, cy + k * dy + k * 0.05), fill=c, outline=INK, width=max(1, lw // 2))
        d.polygon([(cx - k * 0.07, cy - k * 0.55), (cx, cy - k * 0.66), (cx + k * 0.07, cy - k * 0.55), (cx, cy - k * 0.5)], fill=(250, 215, 80), outline=INK)
    elif name == "plant":
        d.line((cx, cy + k * 0.45, cx, cy - k * 0.4), fill=(70, 120, 40), width=max(3, int(k * 0.07)))
        for dx, dy in [(-1, -0.25), (1, -0.05), (-1, 0.15), (1, 0.3)]:
            lx, ly = cx + dx * k * 0.22, cy + dy * k
            d.ellipse((lx - k * 0.2, ly - k * 0.09, lx + k * 0.2, ly + k * 0.09), fill=(60, 150, 60), outline=INK, width=2)
        for dx, dy in [(0.08, -0.1), (-0.08, 0.05), (0.1, 0.2)]:
            d.ellipse((cx + dx * k - k * 0.07, cy + dy * k - k * 0.07, cx + dx * k + k * 0.07, cy + dy * k + k * 0.07), fill=(210, 30, 40), outline=INK, width=2)
    elif name == "moon":
        d.rounded_rectangle((cx - k * 0.62, cy - k * 0.62, cx + k * 0.62, cy + k * 0.62), radius=k * 0.12, fill=(40, 40, 90))
        d.ellipse((cx - k * 0.4, cy - k * 0.4, cx + k * 0.4, cy + k * 0.4), fill=(255, 240, 170), outline=INK, width=lw)
        d.ellipse((cx - k * 0.12, cy - k * 0.52, cx + k * 0.6, cy + k * 0.28), fill=(40, 40, 90))
        for sx, sy in [(-0.6, -0.5), (0.7, -0.6), (-0.7, 0.3)]:
            d.text((cx + sx * k, cy + sy * k), "✦", font=font("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", k * 0.3), fill=(255, 240, 170), anchor="mm")
    elif name == "paper":
        d.rectangle((cx - k * 0.35, cy - k * 0.45, cx + k * 0.35, cy + k * 0.45), fill=(255, 255, 250), outline=INK, width=lw)
        for i in range(5):
            y = cy - k * 0.3 + i * k * 0.14
            d.line((cx - k * 0.24, y, cx + k * 0.24, y), fill=(150, 150, 160), width=max(2, int(k * 0.025)))
    elif name == "papyrus":
        d.rectangle((cx - k * 0.38, cy - k * 0.45, cx + k * 0.38, cy + k * 0.45), fill=(214, 186, 120), outline=INK, width=lw)
        for i in range(7):
            x = cx - k * 0.32 + i * k * 0.107
            d.line((x, cy - k * 0.42, x, cy + k * 0.42), fill=(176, 146, 86), width=max(2, int(k * 0.03)))
        for i in range(6):
            y = cy - k * 0.36 + i * k * 0.145
            d.line((cx - k * 0.36, y, cx + k * 0.36, y), fill=(190, 160, 100), width=max(1, int(k * 0.02)))
    elif name == "croissant":
        for k2, (ox, oy, rr, col) in enumerate([(-0.42, 0.1, 0.24, (214, 150, 70)), (-0.2, -0.05, 0.3, (226, 166, 84)), (0.0, -0.1, 0.34, (236, 178, 92)), (0.2, -0.05, 0.3, (226, 166, 84)), (0.42, 0.1, 0.24, (214, 150, 70))]):
            d.ellipse((cx + ox * k - rr * k, cy + oy * k - rr * k * 0.8, cx + ox * k + rr * k, cy + oy * k + rr * k * 0.8), fill=col, outline=INK, width=lw)
        for ox in (-0.2, 0.0, 0.2):
            d.arc((cx + ox * k - k * 0.12, cy - k * 0.25, cx + ox * k + k * 0.12, cy + k * 0.15), 250, 290, fill=(150, 95, 40), width=lw)
    elif name == "ball":
        d.ellipse((cx - k * 0.42, cy - k * 0.42, cx + k * 0.42, cy + k * 0.42), fill=(255, 255, 255), outline=INK, width=lw)
        pts = [(cx + k * 0.16 * math.cos(a), cy + k * 0.16 * math.sin(a)) for a in [math.radians(-90 + 72 * i) for i in range(5)]]
        d.polygon(pts, fill=(30, 30, 30))
        for a in [math.radians(-90 + 72 * i) for i in range(5)]:
            px, py = cx + k * 0.33 * math.cos(a), cy + k * 0.33 * math.sin(a)
            d.line((cx + k * 0.16 * math.cos(a), cy + k * 0.16 * math.sin(a), px, py), fill=INK, width=max(1, lw // 2))
            d.ellipse((px - k * 0.07, py - k * 0.07, px + k * 0.07, py + k * 0.07), fill=(30, 30, 30))
    elif name == "digits":
        d.rounded_rectangle((cx - k * 0.6, cy - k * 0.32, cx + k * 0.6, cy + k * 0.32), radius=k * 0.08, fill=(30, 60, 40), outline=(140, 95, 50), width=max(3, int(k * 0.06)))
        d.text((cx, cy + k * 0.02), "1 2 3", font=font(F_HEAD, k * 0.42), fill=(245, 245, 235), anchor="mm")
    elif name == "type":  # movable type: a tray of little metal letter blocks
        d.rounded_rectangle((cx - k * 0.6, cy - k * 0.42, cx + k * 0.6, cy + k * 0.42), radius=k * 0.06, fill=(150, 100, 55), outline=INK, width=lw)
        fs = font(F_HEAD, k * 0.2)
        for r_ in range(3):
            for c_ in range(4):
                bx, by = cx - k * 0.45 + c_ * k * 0.3, cy - k * 0.27 + r_ * k * 0.27
                d.rounded_rectangle((bx - k * 0.12, by - k * 0.11, bx + k * 0.12, by + k * 0.11), radius=k * 0.03, fill=(180, 184, 192), outline=INK, width=max(1, lw // 2))
                d.text((bx, by + k * 0.01), "ABCDEFGHIJKL"[r_ * 4 + c_], font=fs, fill=(40, 40, 48), anchor="mm")
    elif name == "press":  # a wooden screw press
        w_ = max(3, int(k * 0.08))
        d.rectangle((cx - k * 0.5, cy - k * 0.5, cx - k * 0.38, cy + k * 0.5), fill=(140, 90, 45), outline=INK, width=lw)
        d.rectangle((cx + k * 0.38, cy - k * 0.5, cx + k * 0.5, cy + k * 0.5), fill=(140, 90, 45), outline=INK, width=lw)
        d.rectangle((cx - k * 0.5, cy - k * 0.55, cx + k * 0.5, cy - k * 0.42), fill=(120, 75, 35), outline=INK, width=lw)
        d.line((cx, cy - k * 0.42, cx, cy - k * 0.05), fill=(90, 90, 100), width=w_)
        d.line((cx - k * 0.28, cy - k * 0.25, cx + k * 0.28, cy - k * 0.25), fill=(120, 75, 35), width=w_)
        d.rectangle((cx - k * 0.3, cy - k * 0.07, cx + k * 0.3, cy + k * 0.03), fill=(120, 75, 35), outline=INK, width=lw)
        d.rectangle((cx - k * 0.32, cy + k * 0.2, cx + k * 0.32, cy + k * 0.3), fill=(255, 255, 250), outline=INK, width=max(1, lw // 2))
        d.rectangle((cx - k * 0.5, cy + k * 0.3, cx + k * 0.5, cy + k * 0.42), fill=(120, 75, 35), outline=INK, width=lw)
    elif name == "noodles":
        for i in range(6):
            x = cx - k * 0.3 + i * k * 0.12
            d.arc((x - k * 0.1, cy - k * 0.55, x + k * 0.1, cy + k * 0.05), 180, 360, fill=(240, 205, 110), width=max(3, int(k * 0.05)))
            d.line((x - k * 0.1, cy - k * 0.25, x - k * 0.1, cy + k * 0.02), fill=(240, 205, 110), width=max(3, int(k * 0.05)))
        d.line((cx + k * 0.15, cy - k * 0.75, cx + k * 0.05, cy - k * 0.05), fill=(150, 100, 50), width=max(3, int(k * 0.05)))
        d.line((cx + k * 0.3, cy - k * 0.72, cx + k * 0.12, cy - k * 0.05), fill=(150, 100, 50), width=max(3, int(k * 0.05)))
        d.chord((cx - k * 0.55, cy - k * 0.45, cx + k * 0.55, cy + k * 0.55), 0, 180, fill=(200, 60, 50), outline=INK, width=lw)
        d.line((cx - k * 0.55, cy + k * 0.05, cx + k * 0.55, cy + k * 0.05), fill=INK, width=lw)
        d.line((cx - k * 0.3, cy + k * 0.28, cx + k * 0.3, cy + k * 0.28), fill=(245, 215, 120), width=max(2, int(k * 0.03)))
    elif name == "pasta":  # a plate of spaghetti with tomato sauce
        d.ellipse((cx - k * 0.6, cy - k * 0.3, cx + k * 0.6, cy + k * 0.4), fill=(250, 250, 250), outline=INK, width=lw)
        for i in range(7):
            d.arc((cx - k * 0.38 + i * k * 0.04, cy - k * 0.2 + (i % 3) * k * 0.04, cx + k * 0.38 - i * k * 0.03, cy + k * 0.25), 160 + i * 20, 160 + i * 20 + 220, fill=(240, 205, 110), width=max(3, int(k * 0.045)))
        d.ellipse((cx - k * 0.16, cy - k * 0.12, cx + k * 0.16, cy + k * 0.1), fill=(200, 45, 35), outline=INK, width=max(1, lw // 2))
        d.ellipse((cx - k * 0.05, cy - k * 0.1, cx + k * 0.05, cy - k * 0.02), fill=(70, 150, 60))
    elif name == "plane":  # an early biplane, side view
        w_ = max(3, int(k * 0.05))
        d.rectangle((cx - k * 0.6, cy - k * 0.38, cx + k * 0.45, cy - k * 0.22), fill=(235, 220, 180), outline=INK, width=max(2, lw // 2))
        d.rectangle((cx - k * 0.6, cy + k * 0.04, cx + k * 0.45, cy + k * 0.2), fill=(235, 220, 180), outline=INK, width=max(2, lw // 2))
        for x in (-0.45, -0.1, 0.25):
            d.line((cx + x * k, cy - k * 0.24, cx + x * k, cy + k * 0.06), fill=INK, width=w_)
        d.line((cx - k * 0.2, cy - k * 0.09, cx + k * 0.6, cy - k * 0.09), fill=(140, 90, 45), width=max(3, int(k * 0.06)))
        d.rectangle((cx + k * 0.55, cy - k * 0.2, cx + k * 0.66, cy + k * 0.02), fill=(235, 220, 180), outline=INK, width=lw)
        d.ellipse((cx - k * 0.72, cy - k * 0.2, cx - k * 0.6, cy + k * 0.02), fill=(160, 160, 170), outline=INK, width=max(1, lw // 2))
        for x in (-0.3, 0.1):
            d.ellipse((cx + x * k - k * 0.07, cy + k * 0.22, cx + x * k + k * 0.07, cy + k * 0.36), fill=(40, 40, 44))
        d.line((cx - k * 0.3, cy + k * 0.14, cx - k * 0.3, cy + k * 0.24), fill=INK, width=w_)
        d.line((cx + k * 0.1, cy + k * 0.14, cx + k * 0.1, cy + k * 0.24), fill=INK, width=w_)
    elif name == "bulb":
        d.ellipse((cx - k * 0.55, cy - k * 0.75, cx + k * 0.55, cy + k * 0.3), fill=(255, 240, 150, 120))
        d.ellipse((cx - k * 0.32, cy - k * 0.55, cx + k * 0.32, cy + k * 0.1), fill=(255, 236, 140), outline=INK, width=lw)
        d.polygon([(cx - k * 0.18, cy + k * 0.02), (cx + k * 0.18, cy + k * 0.02), (cx + k * 0.13, cy + k * 0.22), (cx - k * 0.13, cy + k * 0.22)], fill=(255, 236, 140), outline=INK)
        d.rectangle((cx - k * 0.14, cy + k * 0.22, cx + k * 0.14, cy + k * 0.4), fill=(170, 170, 178), outline=INK, width=lw)
        for yy in (0.28, 0.34):
            d.line((cx - k * 0.14, cy + k * yy, cx + k * 0.14, cy + k * yy), fill=INK, width=max(1, lw // 2))
        d.line((cx - k * 0.08, cy + k * 0.02, cx - k * 0.08, cy - k * 0.2, cx, cy - k * 0.28, cx + k * 0.08, cy - k * 0.2, cx + k * 0.08, cy + k * 0.02), fill=(200, 110, 30), width=max(2, int(k * 0.03)))
    elif name == "chocolate":  # a bar with a bite out of the corner
        d.rounded_rectangle((cx - k * 0.5, cy - k * 0.36, cx + k * 0.5, cy + k * 0.36), radius=k * 0.05, fill=(92, 52, 30), outline=INK, width=lw)
        for r_ in range(2):
            for c_ in range(3):
                x0 = cx - k * 0.44 + c_ * k * 0.3; y0 = cy - k * 0.3 + r_ * k * 0.31
                d.rounded_rectangle((x0, y0, x0 + k * 0.26, y0 + k * 0.27), radius=k * 0.03, fill=(118, 70, 40), outline=(70, 38, 20), width=max(1, lw // 2))
        d.ellipse((cx + k * 0.32, cy - k * 0.52, cx + k * 0.66, cy - k * 0.18), fill=(255, 252, 240))
    elif name == "cacao":  # a cacao pod
        d.ellipse((cx - k * 0.28, cy - k * 0.55, cx + k * 0.28, cy + k * 0.55), fill=(214, 140, 40), outline=INK, width=lw)
        for x in (-0.12, 0.0, 0.12):
            d.line((cx + x * k, cy - k * 0.42, cx + x * k * 1.3, cy, cx + x * k, cy + k * 0.42), fill=(170, 100, 25), width=max(2, int(k * 0.03)), joint="curve")
        d.line((cx, cy - k * 0.55, cx + k * 0.06, cy - k * 0.72), fill=(90, 60, 30), width=max(3, int(k * 0.05)))
    elif name == "phone":  # old candlestick telephone
        d.rectangle((cx - k * 0.06, cy - k * 0.35, cx + k * 0.06, cy + k * 0.32), fill=(40, 40, 44), outline=INK, width=max(1, lw // 2))
        d.ellipse((cx - k * 0.3, cy + k * 0.26, cx + k * 0.3, cy + k * 0.44), fill=(40, 40, 44), outline=INK, width=max(1, lw // 2))
        d.ellipse((cx - k * 0.17, cy - k * 0.52, cx + k * 0.17, cy - k * 0.3), fill=(60, 60, 66), outline=INK, width=max(1, lw // 2))
        d.line((cx + k * 0.06, cy - k * 0.1, cx + k * 0.32, cy - k * 0.1), fill=(40, 40, 44), width=max(3, int(k * 0.04)))
        d.rounded_rectangle((cx + k * 0.3, cy - k * 0.3, cx + k * 0.44, cy + k * 0.05), radius=k * 0.05, fill=(40, 40, 44), outline=INK, width=max(1, lw // 2))
        d.ellipse((cx + k * 0.28, cy - k * 0.36, cx + k * 0.46, cy - k * 0.24), fill=(70, 70, 76), outline=INK, width=max(1, lw // 2))
    elif name == "fries":
        for i, a in enumerate((-12, -6, 0, 6, 12, -3, 3)):
            x = cx + (i - 3) * k * 0.08
            top = cy - k * (0.62 if i % 2 else 0.5)
            d.line((x, top, x + a * k * 0.006, cy), fill=(245, 200, 70), width=max(4, int(k * 0.07)))
        d.polygon([(cx - k * 0.36, cy - k * 0.12), (cx + k * 0.36, cy - k * 0.12), (cx + k * 0.28, cy + k * 0.5), (cx - k * 0.28, cy + k * 0.5)], fill=(210, 40, 40), outline=INK)
        d.ellipse((cx - k * 0.12, cy + k * 0.08, cx + k * 0.12, cy + k * 0.3), fill=(255, 235, 120), outline=INK)
    elif name == "golf":  # flag on a green, ball, club
        d.ellipse((cx - k * 0.6, cy + k * 0.18, cx + k * 0.6, cy + k * 0.5), fill=(90, 170, 70), outline=INK, width=max(1, lw // 2))
        d.ellipse((cx + k * 0.08, cy + k * 0.28, cx + k * 0.26, cy + k * 0.36), fill=(30, 30, 30))
        d.line((cx + k * 0.17, cy + k * 0.32, cx + k * 0.17, cy - k * 0.55), fill=INK, width=max(3, int(k * 0.035)))
        d.polygon([(cx + k * 0.17, cy - k * 0.55), (cx + k * 0.5, cy - k * 0.43), (cx + k * 0.17, cy - k * 0.31)], fill=(220, 40, 40), outline=INK)
        d.ellipse((cx - k * 0.34, cy + k * 0.18, cx - k * 0.22, cy + k * 0.3), fill=(255, 255, 255), outline=INK, width=max(1, lw // 3))
        d.line((cx - k * 0.5, cy - k * 0.5, cx - k * 0.38, cy + k * 0.22), fill=(150, 150, 160), width=max(3, int(k * 0.035)))
        d.line((cx - k * 0.38, cy + k * 0.22, cx - k * 0.26, cy + k * 0.24), fill=(150, 150, 160), width=max(4, int(k * 0.06)))
    elif name == "meatballs":  # plate of meatballs with gravy
        d.ellipse((cx - k * 0.62, cy - k * 0.22, cx + k * 0.62, cy + k * 0.42), fill=(250, 250, 250), outline=INK, width=lw)
        d.ellipse((cx - k * 0.48, cy - k * 0.12, cx + k * 0.48, cy + k * 0.32), fill=(176, 120, 70))
        for ox, oy in [(-0.26, 0.02), (0.0, -0.08), (0.26, 0.02), (-0.13, 0.16), (0.13, 0.16)]:
            x, y = cx + ox * k, cy + oy * k
            d.ellipse((x - k * 0.15, y - k * 0.14, x + k * 0.15, y + k * 0.14), fill=(120, 70, 40), outline=INK, width=max(1, lw // 2))
            d.ellipse((x - k * 0.08, y - k * 0.09, x - k * 0.01, y - k * 0.03), fill=(170, 110, 70))
    elif name == "jam":  # lingonberry jam jar
        d.rounded_rectangle((cx - k * 0.32, cy - k * 0.3, cx + k * 0.32, cy + k * 0.5), radius=k * 0.1, fill=(190, 30, 50), outline=INK, width=lw)
        d.rectangle((cx - k * 0.36, cy - k * 0.48, cx + k * 0.36, cy - k * 0.3), fill=(240, 240, 240), outline=INK, width=lw)
        d.rounded_rectangle((cx - k * 0.22, cy - k * 0.05, cx + k * 0.22, cy + k * 0.25), radius=k * 0.04, fill=(255, 250, 235), outline=INK, width=max(1, lw // 2))
        for ox in (-0.1, 0.0, 0.1):
            d.ellipse((cx + ox * k - k * 0.04, cy + k * 0.06, cx + ox * k + k * 0.04, cy + k * 0.14), fill=(200, 30, 50))
        d.ellipse((cx - k * 0.2, cy - k * 0.24, cx - k * 0.1, cy - k * 0.1), fill=(240, 120, 130))
    elif name in ("pizza", "pineapple_pizza"):  # slice of pizza with pineapple + ham
        d.polygon([(cx - k * 0.55, cy - k * 0.4), (cx + k * 0.55, cy - k * 0.4), (cx, cy + k * 0.6)], fill=(250, 200, 80), outline=INK)
        d.rounded_rectangle((cx - k * 0.62, cy - k * 0.55, cx + k * 0.62, cy - k * 0.36), radius=k * 0.09, fill=(210, 150, 70), outline=INK, width=lw)
        for ox, oy in [(-0.28, -0.22), (0.22, -0.2), (0.0, 0.05), (-0.08, 0.3)]:
            d.ellipse((cx + ox * k - k * 0.09, cy + oy * k - k * 0.07, cx + ox * k + k * 0.09, cy + oy * k + k * 0.07), fill=(220, 120, 130), outline=INK, width=1)
        for ox, oy in [(0.02, -0.25), (-0.18, 0.0), (0.18, 0.0), (0.04, 0.22)]:
            x, y = cx + ox * k, cy + oy * k
            d.polygon([(x - k * 0.08, y - k * 0.05), (x + k * 0.08, y - k * 0.05), (x + k * 0.05, y + k * 0.06), (x - k * 0.05, y + k * 0.06)], fill=(255, 225, 60), outline=INK)
    elif name == "pineapple":
        for a in (-35, -15, 0, 15, 35):
            r_ = math.radians(a - 90)
            d.polygon([(cx - k * 0.05, cy - k * 0.3), (cx + k * 0.05, cy - k * 0.3), (cx + k * 0.42 * math.cos(r_), cy - k * 0.3 + k * 0.42 * math.sin(r_))], fill=(60, 150, 60), outline=INK)
        d.ellipse((cx - k * 0.3, cy - k * 0.35, cx + k * 0.3, cy + k * 0.55), fill=(240, 180, 50), outline=INK, width=lw)
        for i in range(-3, 4):
            d.line((cx + i * k * 0.09 - k * 0.2, cy - k * 0.25, cx + i * k * 0.09 + k * 0.2, cy + k * 0.45), fill=(180, 120, 30), width=max(1, lw // 2))
            d.line((cx + i * k * 0.09 + k * 0.2, cy - k * 0.25, cx + i * k * 0.09 - k * 0.2, cy + k * 0.45), fill=(180, 120, 30), width=max(1, lw // 2))
        d.ellipse((cx - k * 0.3, cy - k * 0.35, cx + k * 0.3, cy + k * 0.55), outline=INK, width=lw)
    elif name == "hat":  # straw panama hat with black band
        d.ellipse((cx - k * 0.7, cy + k * 0.02, cx + k * 0.7, cy + k * 0.34), fill=(236, 214, 160), outline=INK, width=lw)
        d.rounded_rectangle((cx - k * 0.36, cy - k * 0.42, cx + k * 0.36, cy + k * 0.2), radius=k * 0.16, fill=(240, 220, 170), outline=INK, width=lw)
        d.line((cx, cy - k * 0.42, cx, cy - k * 0.25), fill=(200, 175, 120), width=max(2, lw))
        d.rectangle((cx - k * 0.36, cy - k * 0.04, cx + k * 0.36, cy + k * 0.08), fill=(30, 30, 34))
        for i in range(-5, 6):
            d.line((cx + i * k * 0.06, cy + k * 0.1, cx + i * k * 0.12, cy + k * 0.3), fill=(205, 182, 125), width=1)
    elif name == "cookie":  # fortune cookie with a paper slip
        d.pieslice((cx - k * 0.55, cy - k * 0.38, cx + k * 0.05, cy + k * 0.38), 90, 270, fill=(232, 176, 90), outline=INK, width=lw)
        d.pieslice((cx - k * 0.05, cy - k * 0.38, cx + k * 0.55, cy + k * 0.38), 270, 90, fill=(232, 176, 90), outline=INK, width=lw)
        d.polygon([(cx - k * 0.25, cy - k * 0.3), (cx, cy + k * 0.08), (cx + k * 0.25, cy - k * 0.3)], fill=(214, 150, 70), outline=INK)
        d.polygon([(cx - k * 0.08, cy + k * 0.05), (cx + k * 0.72, cy + k * 0.18), (cx + k * 0.7, cy + k * 0.34), (cx - k * 0.1, cy + k * 0.2)], fill=(255, 255, 250), outline=INK)
        d.line((cx + k * 0.1, cy + k * 0.17, cx + k * 0.55, cy + k * 0.25), fill=(200, 40, 40), width=max(1, lw // 2))
    elif name in ("king", "knight", "elephant"):
        ch = {"king": "♚", "knight": "♞", "elephant": "♝"}[name]
        d.ellipse((cx - k * 0.55, cy - k * 0.55, cx + k * 0.55, cy + k * 0.55), fill=(255, 255, 255, 235), outline=INK, width=lw)
        d.text((cx, cy + k * 0.04), ch, font=font("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", k * 0.85), fill=(30, 30, 30), anchor="mm")


def draw_gavel(img, cx, cy, s, ang):
    k = 120 * s
    g = Image.new("RGBA", (int(k * 2.4), int(k * 2.4)), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    o = k * 1.2
    d.rounded_rectangle((o - k * 0.06, o - k * 0.95, o + k * 0.06, o), radius=k * 0.04, fill=(140, 85, 40), outline=INK, width=max(2, int(k * 0.035)))
    d.rounded_rectangle((o - k * 0.32, o - k * 1.12, o + k * 0.32, o - k * 0.82), radius=k * 0.06, fill=(120, 70, 30), outline=INK, width=max(2, int(k * 0.04)))
    g = g.rotate(-ang, resample=Image.BICUBIC, center=(o, o))
    img.alpha_composite(g, (int(cx - o), int(cy - o)))


def draw_nametag(img, text, cx, top, s):
    d = ImageDraw.Draw(img)
    f = font(F_HEAD, 46 * s)
    tw = f.getlength(text)
    pw, ph = tw + 44 * s, 66 * s
    d.rounded_rectangle((cx - pw / 2, top, cx + pw / 2, top + ph), radius=14 * s, fill=(28, 28, 34, 235), outline=(255, 214, 110), width=max(2, int(4 * s)))
    d.text((cx, top + ph / 2 + 1), text, font=f, fill=(255, 236, 170), anchor="mm")


# ------------------------------------------------------------------ text UI
def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if f.getlength(t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_bubble(img, text, shown, ax, ay, side, pop=1.0, min_y=300):
    d = ImageDraw.Draw(img)
    f = font(F_BODY, 60)
    lines = wrap(text, f, 860)
    lh = 76
    tw = max(f.getlength(l) for l in lines)
    bw, bh = tw + 70, lh * len(lines) + 46
    bx = clamp(ax - bw / 2 + side * 60, 36, W - 36 - bw)
    by = max(min_y, min(ay - 60 - bh, H - 420 - bh))
    if pop < 1:
        cx, cy = bx + bw / 2, by + bh
        d.rounded_rectangle((cx - bw * pop / 2, cy - bh * pop, cx + bw * pop / 2, cy), radius=34 * pop, fill=(255, 255, 255), outline=INK, width=7)
        return
    tx = clamp(ax, bx + 60, bx + bw - 60)
    tip = (clamp(ax, 40, W - 40), clamp(ay - 14, by + bh + 20, H - 40))
    d.polygon([(tx - 34, by + bh - 6), (tx + 34, by + bh - 6), tip], fill=(255, 255, 255))
    d.line([(tx - 34, by + bh), tip, (tx + 34, by + bh)], fill=INK, width=7, joint="curve")
    d.rounded_rectangle((bx, by, bx + bw, by + bh), radius=34, fill=(255, 255, 255), outline=INK, width=7)
    d.rectangle((tx - 30, by + bh - 9, tx + 30, by + bh - 1), fill=(255, 255, 255))
    count = 0
    for i, l in enumerate(lines):
        show = []
        for w_ in l.split():
            if count < shown:
                show.append(w_)
            count += 1
        if show:
            d.text((bx + 35, by + 23 + i * lh), " ".join(show), font=f, fill=(20, 20, 24))


def draw_header(img, title, t, badge):
    top = Image.new("RGBA", (W, 420), (0, 0, 0, 0))
    gd = ImageDraw.Draw(top)
    for y in range(420):
        gd.line((0, y, W, y), fill=(10, 8, 6, int(150 * (1 - y / 420) ** 1.5)))
    img.alpha_composite(top)
    d = ImageDraw.Draw(img)
    p = clamp(t / 0.35)
    s = 0.88 + 0.12 * back_out(p) if p < 1 else 1.0
    shrink = ease_io(clamp((t - 2.0) / 0.4))
    s *= 1 - 0.36 * shrink
    f = font(F_HEAD, 112 * s)
    y = 196 - 44 * shrink
    for i, line in enumerate(title.split("\n")):
        d.text((W / 2, y + i * 128 * s), line, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=max(1, int(9 * s)), stroke_fill=INK)
    fb = font(F_BODY, 34)
    tb = fb.getlength(badge)
    d.rounded_rectangle((W / 2 - tb / 2 - 22, 58, W / 2 + tb / 2 + 22, 108), radius=25, fill=(230, 40, 50), outline=INK, width=4)
    d.text((W / 2, 84), badge, font=fb, fill="white", anchor="mm")


# ------------------------------------------------------------------ audio
def env(n, a=0.002, r=0.1):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)


def sfx(name, seed=0):
    rng = np.random.default_rng(seed)
    if name == "thud":
        n = int(0.25 * SR); t = np.arange(n) / SR
        return 0.9 * np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t * 8) + 45) / SR) * env(n, 0.002, 0.07)
    if name == "boing":
        n = int(0.32 * SR); t = np.arange(n) / SR
        f = 420 + 160 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 6)
        return 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.005, 0.12)
    if name == "pop":
        n = int(0.09 * SR); t = np.arange(n) / SR
        return 0.45 * np.sin(2 * np.pi * np.cumsum(900 * np.exp(-t * 30) + 300) / SR) * env(n, 0.001, 0.03)
    if name == "gavel":
        out = np.zeros(int(0.5 * SR))
        for k, off in enumerate((0.0, 0.18)):
            n = int(0.16 * SR); t = np.arange(n) / SR
            knock = rng.normal(0, 1, n) * env(n, 0.0005, 0.012) * 0.6
            body = np.sin(2 * np.pi * 180 * t) * env(n, 0.001, 0.05) * 0.8
            s = int(off * SR)
            out[s:s + n] += (knock + body) * (1.0 if k == 0 else 0.8)
        return out
    if name == "whoosh":
        n = int(0.28 * SR)
        x = rng.normal(0, 1, n)
        y = np.zeros(n); a = 0.0
        for i in range(n):
            c = 0.02 + 0.25 * math.sin(math.pi * i / n)
            a += c * (x[i] - a); y[i] = a
        return 0.5 * y * np.sin(np.linspace(0, math.pi, n))
    if name == "ding":
        n = int(0.9 * SR); t = np.arange(n) / SR
        return 0.3 * (np.sin(2 * np.pi * 1318 * t) + 0.5 * np.sin(2 * np.pi * 1976 * t)) * env(n, 0.002, 0.35)
    if name == "scratch":
        n = int(0.35 * SR); t = np.arange(n) / SR
        f = 1400 * (1 - t / 0.35) + 200
        return 0.25 * (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.6 + rng.normal(0, 1, n) * 0.4) * env(n, 0.002, 0.15)
    if name == "boom":
        n = int(0.7 * SR); t = np.arange(n) / SR
        return 0.8 * np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t * 3) + 30) / SR) * env(n, 0.003, 0.25) + rng.normal(0, 1, n) * env(n, 0.001, 0.05) * 0.15
    raise ValueError(name)


def music(dur):
    bpm = 112; beat = 60 / bpm
    n = int(dur * SR); out = np.zeros(n)
    prog = [(220.0, [261.6, 329.6, 440.0]), (174.6, [261.6, 349.2, 440.0]), (196.0, [246.9, 293.7, 392.0]), (164.8, [246.9, 329.6, 415.3])]
    b, t0 = 0, 0.0
    while t0 < dur:
        root, ch = prog[(b // 4) % 4]
        s = int(t0 * SR); m = int(beat * SR); t = np.arange(m) / SR
        seg = np.sin(2 * np.pi * root / 2 * t) * env(m, 0.005, 0.18) * 0.5
        if b % 2 == 1:
            seg = seg + sum(np.sin(2 * np.pi * f * t) * env(m, 0.003, 0.09) for f in ch) * 0.16
        if b % 4 == 0:
            seg = seg + np.random.default_rng(b).normal(0, 1, m) * env(m, 0.0005, 0.02) * 0.08
        e = min(n, s + m)
        out[s:e] += seg[: e - s]
        b += 1; t0 += beat
    return out


_LAST = {"line": None}
def src_last_is(nxt):
    return nxt is _LAST["line"]


def turn_gap(ln, nxt, cast, rng):
    """Dec 13: human turn-taking instead of one fixed 0.12 s gap (Asem: voices not fluent)."""
    if nxt is None:
        return 0.12
    # Dec 19 pm critic: lines were stepping on each other (0.03-0.12 s gaps); punchlines need a beat
    if src_last_is(nxt):
        return rng.uniform(0.6, 0.8)             # beat before the final ruling/punchline
    words = len(nxt["text"].split())
    same = nxt["who"] == ln["who"]
    if nxt["text"].startswith("..."):
        return rng.uniform(0.45, 0.6)          # hesitation
    if ln["text"].rstrip().endswith("!") and not same and (nxt.get("mood") in ("angry", "shock") or words <= 4):
        return rng.uniform(0.04, 0.1)          # snaps back fast, no overlap
    if words <= 4 and not same:
        return rng.uniform(0.18, 0.28)         # quick comeback, still lets the joke land
    if cast[nxt["who"]]["slot"] == "judge" and cast[ln["who"]]["slot"] != "judge":
        return rng.uniform(0.45, 0.6)          # judge takes a beat
    if ln["text"].rstrip().endswith("?"):
        return rng.uniform(0.3, 0.4)
    if same:
        return rng.uniform(0.3, 0.4)
    return rng.uniform(0.25, 0.35)


_IR = {}
def _room_ir(kind):
    if kind not in _IR:
        r = np.random.default_rng(5 if kind == "court" else 9)
        n = int(SR * (0.45 if kind == "court" else 0.18))
        t = np.arange(n) / SR
        ir = r.standard_normal(n) * np.exp(-t / (0.09 if kind == "court" else 0.03))
        ir[: int(0.004 * SR)] = 0
        _IR[kind] = ir / np.sqrt(np.sum(ir ** 2))
    return _IR[kind]


def humanize_voice(a, slot, outdoors=False):
    """Light room + mic chain: high-pass, gentle compression, 5-10% room reverb, 1 ms of breathy air."""
    a = a.astype(np.float64)
    # high-pass ~90 Hz (one-pole)
    k = math.exp(-2 * math.pi * 90 / SR); y = np.empty_like(a); prev_x = prev_y = 0.0
    for i in range(len(a)):
        prev_y = k * (prev_y + a[i] - prev_x); prev_x = a[i]; y[i] = prev_y
    a = y
    # gentle compression (soft knee, 2:1 above -18 dB)
    env = np.convolve(np.abs(a), np.ones(240) / 240, mode="same") + 1e-6
    peak = np.max(env)
    thr = peak * 0.125
    gain = np.where(env > thr, (thr + (env - thr) / 2) / env, 1.0)
    a = a * gain
    ir = _room_ir("out" if outdoors else "court")
    wet = np.convolve(a, ir)[: len(a) + int(0.05 * SR)]
    a = np.pad(a, (0, len(wet) - len(a)))
    mixw = 0.05 if outdoors else (0.1 if slot == "judge" else 0.08)
    a = a + wet * mixw * (np.max(np.abs(a)) / (np.max(np.abs(wet)) + 1e-9))
    return a.astype(np.float32)



# Dec 19 color grade (Asem: "colors, everything"): gentle S-curve contrast + vibrance, applied to every frame.
_GRADE_LUT = None
def grade(frame_rgba):
    global _GRADE_LUT
    import cv2
    a = np.asarray(frame_rgba.convert("RGB"))
    if _GRADE_LUT is None:
        x = np.arange(256, dtype=np.float32) / 255.0
        y = x + 0.10 * np.sin(2 * np.pi * (x - 0.5)) * 0.5 * (1 - np.abs(2 * x - 1)) * 2  # soft S-curve
        _GRADE_LUT = np.clip(y * 255, 0, 255).astype(np.uint8)
    a = cv2.LUT(a, _GRADE_LUT)
    gray = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
    gray3 = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)
    a = cv2.addWeighted(a, 1.14, gray3, -0.14, 0)  # vibrance +14%
    return a.tobytes()

def load_line_audio(path, tempo):
    """Load a line wav, resample to SR and speed it up without changing pitch (ffmpeg atempo)."""
    tmp = path + f".t{tempo}.wav"
    if not os.path.exists(tmp):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-af",
                        f"silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                        f"silenceremove=stop_periods=-1:stop_duration=0.16:stop_threshold=-42dB:stop_silence=0.1,atempo={tempo}",  # Dec 19: squeeze long mid-line pauses to ~0.1 s (energy)
                        "-ar", str(SR), "-ac", "1", tmp], check=True)
    a, sr = sf.read(tmp, dtype="float32")
    return a


def kokoro_lines(ep):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(HERE, "..", "dl", "kokoro-v1.0.int8.onnx"), os.path.join(HERE, "..", "dl", "voices-v1.0.bin"))
    out = []
    for ln in ep["lines"]:
        c = ep["cast"][ln["who"]]
        a, _ = k.create(ln.get("say", ln["text"]), voice=c["voice"], speed=c.get("speed", 1.1), lang="en-us")
        out.append(a.astype(np.float32))
    return out


# ------------------------------------------------------------------ shots
def plan_shots(ep, lines, enter, cast, slots):
    """One shot per line: (kind, target x,y, zoom0, zoom1, dof, ots_blur_code, tilt)."""
    shots = []
    seen = set()
    last_kind = None
    n = len(lines)
    for i, ln in enumerate(lines):
        who = ln["who"]
        slot = cast[who]["slot"]
        x, y = slots[slot]
        other = [c for c in cast if c != who and cast[c]["slot"] != "judge"]
        new_entry = who not in seen and i > 0
        seen.add(who)
        payoff = ln.get("payoff") or (i == n - 2)
        if i == 0:
            shot = ("hook_close", x, y - 120, 1.45, 1.85, 0.8, None, 0)
        elif new_entry and slot != "judge":
            shot = ("wide", W / 2, H / 2 + 120, 1.0, 1.16, 0.0, None, 0)
        elif slot == "judge":
            if new_entry:
                shot = ("judge_drop", W / 2, JUDGE_Y + 80, 1.1, 1.38, 0.3, None, 0)
            elif i == n - 1:
                shot = ("pullback", W / 2, H / 2 + 60, 1.28, 1.0, 0.0, None, 0)
            else:
                shot = ("judge_low", W / 2, JUDGE_Y + 120, 1.4, 1.72, 0.7, None, 0)
        elif payoff:
            shot = ("payoff_push", x, y - 140, 1.5, 1.95, 1.0, None, -2.5 if x < W / 2 else 2.5)
        else:
            kind = "ots" if last_kind != "ots" and other else "close"
            if kind == "ots":
                o = other[0]
                ox_, oy_ = slots[cast[o]["slot"]]
                shot = ("ots", x + (x - ox_) * 0.18, y - 160, 1.42, 1.7, 0.6, o, 0)
            else:
                shot = ("close", x, y - 130, 1.55, 1.9, 0.8, None, 0)
        last_kind = shot[0]
        shots.append(shot)
    return shots


# ------------------------------------------------------------------ main
def render(ep, out_path, audio_dir=None, tempo=1.05, work="work"):
    global STYLE
    STYLE = ep.get("style", "2d")
    os.makedirs(work, exist_ok=True)
    cast = ep["cast"]
    for _ln in ep["lines"]:
        if "mood" not in _ln:
            _ln["mood"] = auto_mood(_ln, cast)
    slots = {"left": (290, FLOOR_Y), "right": (790, FLOOR_Y), "judge": (W / 2, JUDGE_Y)}
    radius = {"left": 205, "right": 205, "judge": 132}
    # ---- voices
    if audio_dir:
        def _tempo(ln):  # Dec 19: per-character speed finally applies (Asem: delivery felt slow, "like reading a book")
            c = ep["cast"].get(ln["who"], {})
            return round(float(ln.get("tempo") or ep.get("tempo") or (c.get("speed") if c.get("speed", 0) >= 1.0 else 0) or tempo), 3)
        clips = [load_line_audio(os.path.join(audio_dir, f"line{i:02d}.wav"), _tempo(ln)) for i, ln in enumerate(ep["lines"])]
    else:
        clips = kokoro_lines(ep)
    lines, t = [], 0.0
    vrng = random.Random(ep.get("theme", {}).get("seed", 1))
    LOUD = {"angry": 1.0, "shock": 0.95, "happy": 0.88, "smug": 0.84, "neutral": 0.86, "sad": 0.68}
    src = ep["lines"]
    _LAST["line"] = src[-1] if src else None
    for i, (ln, a) in enumerate(zip(src, clips)):
        mood = ln.get("mood") or auto_mood(ln, cast)
        a = humanize_voice(a, cast[ln["who"]]["slot"], outdoors=bool(ln.get("scene")))
        a = a / (np.max(np.abs(a)) + 1e-6) * LOUD.get(mood, 0.86) * vrng.uniform(0.94, 1.0)
        dur = len(a) / SR
        lines.append(dict(ln, start=t, end=t + dur, audio=a))
        t += dur + (ln["gap"] if "gap" in ln else turn_gap(ln, src[i + 1] if i + 1 < len(src) else None, cast, vrng))
    total = t + ep.get("tail", 0.9)  # Dec 19: last word always finishes, then a quick cut back to frame 1 so the Short loops (critic: a dead-air card kills rewatches)
    for i, ln in enumerate(lines):
        ln["until"] = lines[i + 1]["start"] if i + 1 < len(lines) else total
        # mouth envelope (per video frame)
        a = ln["audio"]
        hop = SR // FPS
        rms = np.array([np.sqrt(np.mean(a[j:j + hop] ** 2)) if j < len(a) else 0 for j in range(0, len(a) + hop, hop)])
        ln["mouth"] = np.clip(rms / (np.percentile(rms, 90) + 1e-6), 0, 1)

    enter = {c: None for c in cast}
    for ln in lines:
        if enter[ln["who"]] is None:
            enter[ln["who"]] = ln["start"] - 0.35
    for c in cast:
        if enter[c] is None:
            enter[c] = 0
    first = lines[0]["who"]
    enter[first] = -10
    shots = plan_shots(ep, lines, enter, cast, slots)

    # ---- sound
    fx = []
    for c, te in enter.items():
        if te > 0:
            fx += [(te, "whoosh", 0.5), (te + 0.33, "thud", 0.9), (te + 0.34, "boing", 0.5)]
    for i, ln in enumerate(lines):
        if cast[ln["who"]]["slot"] == "judge":
            fx.append((ln["start"] - 0.05, "gavel", 0.9))
        for s in ln.get("sfx", []):
            fx.append((ln["start"] + s.get("at", 0), s["name"], s.get("gain", 0.8)))
        if ln.get("prop"):
            fx.append((ln["start"] + 0.05, "pop", 0.7))
        if ln.get("scene"):
            fx.append((ln["start"] - 0.06, "whoosh", 0.7))
        if i > 0 and shots[i][0] in ("ots", "payoff_push", "wide"):
            fx.append((ln["start"] - 0.08, "whoosh", 0.3))
        if shots[i][0] == "payoff_push":
            fx.append((ln["start"], "boom", 0.5))
    n = int(total * SR) + SR
    mix = np.zeros(n)
    vo = np.zeros(n)
    for ln in lines:
        s = int(ln["start"] * SR); a = ln["audio"]
        mix[s:s + len(a)] += a
        vo[s:s + len(a)] = 1
    for st, name, g in fx:
        a = sfx(name, seed=abs(int(st * 100)))
        s = max(0, int(st * SR)); e = min(n, s + len(a))
        mix[s:e] += a[: e - s] * g * 0.7
    kern = np.ones(int(0.15 * SR)) / int(0.15 * SR)
    vo = np.convolve(vo, kern, mode="same")
    mus = music(total + 1)[:n]
    mus = np.pad(mus, (0, n - len(mus)))
    mix += mus * (0.2 - 0.11 * vo)
    rt = np.cumsum(np.random.default_rng(3).standard_normal(n)); rt -= np.convolve(rt, np.ones(2400) / 2400, mode="same")
    mix += rt / (np.max(np.abs(rt)) + 1e-9) * 0.004   # faint room tone so silences aren't digital zero
    mix = mix[: int(total * SR)]
    mix = mix / (np.max(np.abs(mix)) + 1e-6) * 0.95
    wav = os.path.join(work, "mix.wav")
    sf.write(wav, mix.astype(np.float32), SR)

    # ---- frames
    layers, blurred = make_layers(ep)
    nframes = int(total * FPS)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-i", wav, "-c:v", "libx264", "-preset", os.environ.get("CB_PRESET", "medium"), "-tune", "animation", "-crf", "15", "-maxrate", "16M", "-bufsize", "32M", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-shortest", "-movflags", "+faststart", out_path],
        stdin=subprocess.PIPE)
    rnd = random.Random(7)
    blinks = {c: sorted(rnd.uniform(0.5, total) for _ in range(int(total / 2.6) + 1)) for c in cast}
    shakes = [ln["start"] for ln in lines if cast[ln["who"]]["slot"] == "judge" and ln.get("mood") == "angry"]
    shakes += [ln["start"] for i, ln in enumerate(lines) if shots[i][0] == "payoff_push"]
    log = []
    for fi in range(nframes):
        tt = fi / FPS
        li = max([i for i, ln in enumerate(lines) if ln["start"] - 0.02 <= tt] or [0])
        ln = lines[li]
        if ln.get("scene") and cast[ln["who"]]["slot"] != "judge":
            # ON LOCATION: cut from the courtroom to where the story happened; one camera moving through depth planes
            ti = tt - ln["start"]
            p = clamp(ti / max(0.4, ln["until"] - ln["start"]))
            fidx = int(ti * FPS)
            m_ = ln["mouth"][fidx] if 0 <= fidx < len(ln["mouth"]) else 0
            bl = any(0 <= tt - b < 0.12 for b in blinks[ln["who"]])
            spr = ball_sprite(cast[ln["who"]].get("flag", ln["who"]), 230, ln.get("mood", "neutral"), 0.0, bl, int(round(m_ * 4)))
            move = ln.get("move") or scenes.MOVES[li % len(scenes.MOVES)]
            hp = ti / 0.3
            bounce = 50 * math.sin(math.pi * hp) if 0 <= hp < 1 else 0.0
            frame, (ax, ay), label = scenes.render_frame(ln["scene"], move, p, spr, bounce)
            if ti < 0.14:
                frame = frame.filter(ImageFilter.BoxBlur(int(2 + 16 * (1 - ti / 0.14))))
            draw_header(frame, ep["title"], tt, ep["badge"])
            scenes.draw_place_tag(frame, ln.get("place", label), ti, font(F_HEAD, 46))
            dur = max(0.3, ln["end"] - ln["start"])
            nwords = len(ln["text"].split())
            shown = int(clamp(ti / (dur * 0.85)) * nwords + 0.999)
            hdr_bottom = 196 + 128 + 70 - (196 + 128 + 70 - 300) * ease_io(clamp((tt - 2.0) / 0.4))
            draw_bubble(frame, ln["text"], max(1, shown), ax, ay, 0, pop=clamp((ti + 0.02) / 0.12), min_y=hdr_bottom)
            d = ImageDraw.Draw(frame)
            d.text((W / 2, H - 52), "@funnyreels · ai voices", font=font(F_BODY, 28), fill=(255, 255, 255, 210), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0))
            ff.stdin.write(grade(frame))
            if fi % FPS == 0:
                log.append((round(tt, 1), li, "location:" + ln["scene"]))
            continue
        kind, tx, ty, z0, z1, dof, ots_code, tilt = shots[li]
        seg_start, seg_end = ln["start"], ln["until"]
        if ln["until"] - ln["start"] > 3.2 and kind in ("close", "ots", "hook_close", "judge_low") and tt >= (ln["start"] + ln["until"]) / 2:
            # cut to a second angle so nothing holds longer than ~2.5 s
            seg_start = (ln["start"] + ln["until"]) / 2
            sx_, sy_ = slots[cast[ln["who"]]["slot"]]
            if kind == "judge_low":
                kind, tx, ty, z0, z1, dof, ots_code, tilt = ("judge_wide", W / 2, JUDGE_Y + 220, 1.3, 1.12, 0.3, None, 0)
            elif kind == "ots":
                kind, tx, ty, z0, z1, dof, ots_code, tilt = ("close2", sx_, sy_ - 150, 1.95, 1.75, 1.0, None, 0)
            else:
                others = [c for c in cast if c != ln["who"] and cast[c]["slot"] != "judge"]
                o = others[0] if others else None
                ox_ = slots[cast[o]["slot"]][0] if o else W / 2
                kind, tx, ty, z0, z1, dof, ots_code, tilt = ("ots", sx_ + (sx_ - ox_) * 0.18, sy_ - 160, 1.7, 1.48, 0.6, o, 0)
        sp = clamp((tt - seg_start) / max(0.4, seg_end - seg_start))
        if kind == "pullback":
            zp = ease_io(clamp((tt - ln["start"]) / 1.2))
        elif kind == "payoff_push":
            zp = ease_out(clamp((tt - ln["start"]) / 0.9))
        else:
            zp = ease_io(sp)
        z = z0 + (z1 - z0) * zp
        cx, cy = tx, ty
        # whip pan in: first 4 frames of an ots/close shot slide in from the previous side
        whip = 0.0
        if li > 0 and kind in ("ots", "payoff_push", "close") and tt - seg_start < 0.2 and abs(shots[li - 1][1] - tx) > 120:
            whip = 1 - ease_out((tt - seg_start) / 0.2)
            px = shots[li - 1][1]
            cx = tx + (px - tx) * whip
        # reaction punch-in: quick zoom bump when someone gets shocked or angry
        if (ln.get("mood") in ("angry", "shock") or "shock" in (ln.get("react") or {}).values()):
            dtp = tt - ln["start"]
            if 0 <= dtp < 0.35:
                z *= 1 + 0.14 * math.sin(math.pi * dtp / 0.35)
        # handheld drift so no shot is ever dead still
        cx += 7 * math.sin(tt * 1.3) + 3 * math.sin(tt * 3.1)
        cy += 6 * math.sin(tt * 1.7 + 1.0)
        # shake
        for s0 in shakes:
            dt = tt - s0
            if 0 <= dt < 0.3:
                amp = 16 * (1 - dt / 0.3)
                cx += amp * math.sin(dt * 90); cy += amp * math.cos(dt * 77)
        # keep the visible window inside the set
        zc = max(1.0, z)
        cx = clamp(cx, W / 2 - (W / 2) * (1 - 1 / zc) - 60, W / 2 + (W / 2) * (1 - 1 / zc) + 60) if zc > 1.001 else W / 2
        cam = (cx, cy, max(1.0, z))
        dofv = dof if kind != "pullback" else dof * (1 - zp)
        # background layers
        frame = view((blurred if dofv >= 0.5 else layers)["back"][0], BACKF, cam)
        # moods
        moods = {c: cast[c].get("mood", "neutral") for c in cast}
        for l2 in lines:
            if l2["start"] - 0.02 <= tt:
                moods[l2["who"]] = l2.get("mood", "neutral")
                for c, mm in l2.get("react", {}).items():
                    moods[c] = mm

        def place(code):
            slot = cast[code]["slot"]
            factor = BACKF if slot == "judge" else 1.0
            te = enter[code]
            x, gy = slots[slot]
            r = radius[slot]
            pe = clamp((tt - te) / 0.33)
            yoff = -1300 * (1 - pe) ** 2 if pe < 1 else 0
            sx = sy = 1.0
            land = tt - (te + 0.33)
            if 0 <= land < 0.22:
                q = math.sin(math.pi * land / 0.22)
                sx, sy = 1 + 0.18 * q, 1 - 0.18 * q
            openq = 0
            if ln["who"] == code:
                hp = (tt - ln["start"]) / 0.3
                if 0 <= hp < 1:
                    yoff += -50 * math.sin(math.pi * hp)
                    sy *= 1 + 0.06 * math.sin(math.pi * hp); sx *= 1 - 0.05 * math.sin(math.pi * hp)
                fidx = int((tt - ln["start"]) * FPS)
                if 0 <= fidx < len(ln["mouth"]):
                    m_ = ln["mouth"][fidx]
                    openq = int(round(m_ * 4))
                    sy *= 1 + 0.02 * m_; sx *= 1 - 0.015 * m_
            sy *= 1 + 0.012 * math.sin(tt * 2.6 + (hash(code) % 7))
            if ln["who"] != code:
                look = clamp((slots[cast[ln["who"]]["slot"]][0] - x) / 300, -1, 1)
            else:
                others = [slots[cast[c]["slot"]][0] for c in cast if c != code and cast[c]["slot"] != "judge" and tt >= enter[c]]
                look = clamp(((others[0] if others else W / 2) - x) / 300, -1, 1) if slot != "judge" else 0
            look = round(look * 2) / 2
            bl = any(0 <= tt - b < 0.12 for b in blinks[code])
            flag = cast[code].get("flag", code)
            spr = ball_sprite(flag, r, moods.get(code, "neutral"), look, bl, openq, wig=(slot == "judge"))
            px, py, zl = to_screen(x, gy, cam, factor)
            ws, hs = max(2, int(spr.width * sx * zl)), max(2, int(spr.height * sy * zl))
            return dict(code=code, slot=slot, spr=spr, ws=ws, hs=hs, px=px, py=py + yoff * zl, zl=zl, x=x, r=r, factor=factor, yoff=yoff)

        visible = [c for c in cast if tt >= enter[c]]
        judges = [c for c in visible if cast[c]["slot"] == "judge"]
        boxes = []  # on-screen ball boxes, so the prop card can dodge them
        debaters = [c for c in visible if cast[c]["slot"] != "judge"]
        # judge behind the bench
        for c in judges:
            p = place(c)
            spr = p["spr"].resize((p["ws"], p["hs"]), Image.BILINEAR)
            frame.alpha_composite(spr, (int(p["px"] - p["ws"] / 2), int(p["py"] - p["hs"] / 2)))
            boxes.append((p["px"] - p["ws"] * 0.42, p["py"] - p["hs"] * 0.42, p["px"] + p["ws"] * 0.42, p["py"] + p["hs"] * 0.42))
            ang = 0
            if ln["who"] == c:
                g = tt - ln["start"] + 0.05
                ang = 70 * max(0.0, math.sin(math.pi * clamp(g / 0.17))) + 55 * max(0.0, math.sin(math.pi * clamp((g - 0.18) / 0.15)))
            gx, gy2, zl = to_screen(slots["judge"][0] + 170, slots["judge"][1] + 40 + p["yoff"], cam, BACKF)
            draw_gavel(frame, gx, gy2, zl, 20 + ang)
            p["anchor"] = (p["px"], p["py"] - p["hs"] * 0.42)
            judge_anchor = p["anchor"]
        anchors = {}
        tags = []
        for c in judges:
            anchors[c] = judge_anchor
        for c in debaters:
            p = place(c)
            # contact shadow
            sx_, sy_, zl = to_screen(p["x"], slots[p["slot"]][1], cam)
            shw = int(p["r"] * 2.1 * zl); shh = max(2, int(p["r"] * 0.35 * zl))
            sh = Image.new("RGBA", (shw, shh), (0, 0, 0, 0))
            ImageDraw.Draw(sh).ellipse((0, 0, shw, shh), fill=(0, 0, 0, int(90 * (1 - min(1, -p["yoff"] / 700)))))
            frame.alpha_composite(sh, (int(sx_ - shw / 2), int(sy_ - shh / 2 - 10 * zl)))
            spr = p["spr"].resize((p["ws"], p["hs"]), Image.BILINEAR)
            if ots_code == c:
                spr = spr.filter(ImageFilter.GaussianBlur(6))
            frame.alpha_composite(spr, (int(p["px"] - p["ws"] / 2), int(p["py"] - p["hs"] + p["spr"].height * 0.17 * p["zl"])))
            top_y = p["py"] - p["hs"] + p["spr"].height * 0.17 * p["zl"] + p["hs"] * 0.12
            anchors[c] = (p["px"], top_y)
            boxes.append((p["px"] - p["ws"] * 0.40, top_y - p["hs"] * 0.05, p["px"] + p["ws"] * 0.40, top_y + p["hs"] * 0.80))
            boxes.append((p["px"] - p["ws"] * 0.30, top_y + p["hs"] * 0.10, p["px"] + p["ws"] * 0.30, top_y + p["hs"] * 0.62))  # face counts again (x2 weight)
            boxes.append((p["px"] - p["ws"] * 0.30, top_y + p["hs"] * 0.10, p["px"] + p["ws"] * 0.30, top_y + p["hs"] * 0.62))
            if ots_code != c and 60 < p["px"] < W - 60:
                tags.append((cast[c]["name"], p["px"], sy_ + 22 * zl, min(1.25, zl * 0.9)))
        view_strip(layers["fg"][0], layers["fg"][1], layers["fg"][2], cam, frame)
        # props: a picture card placed where it covers the least ball (drawn in front of the rail)
        if ln.get("prop") and tt < ln["until"] and ln["who"] in anchors:
            pp = clamp((tt - ln["start"]) / 0.25)
            s_ = back_out(pp) if pp < 1 else 1.0
            ax, ay = anchors[ln["who"]]
            far = W - 215 if ax < W / 2 else 215
            if cast[ln["who"]]["slot"] == "judge":
                far = W - 215
            # the wall sign text and the flag banners count as things not to cover too
            for wx0, wy0, wx1, wy1, rep in ((W / 2 - 250, 690, W / 2 + 250, 800, 2), (W / 2 - 160, 400, W / 2 + 160, 720, 1), (95, 392, 335, 590, 1), (W - 335, 392, W - 95, 590, 1)):
                p0 = to_screen(wx0, wy0, cam, BACKF); p1 = to_screen(wx1, wy1, cam, BACKF)
                boxes.extend([(p0[0], p0[1], p1[0], p1[1])] * rep)
            # try a few spots/sizes, keep the one that covers the least ball (faces stay clear in close-ups)
            best = None
            far2 = 170 if far < W / 2 else W - 170
            for k, (cx_, cy_, sz) in enumerate([(far, 700, 330), (far2, 735, 260), (far, 1080, 330), (W - far, 700, 330), (far, 1500, 300), (W - far, 1500, 300), (far, 640, 260), (far, 1120, 260), (W - far, 640, 260), (far, 600, 210)]):
                bx = (cx_ - sz / 2, cy_ - sz / 2, cx_ + sz / 2, cy_ + sz / 2)
                ov = sum(max(0, min(bx[2], q[2]) - max(bx[0], q[0])) * max(0, min(bx[3], q[3]) - max(bx[1], q[1])) for q in boxes)
                score = ov / (sz * sz) + 0.03 * k
                if best is None or score < best[0]:
                    best = (score, cx_, cy_, sz)
            if not hasattr(render, "_pc") or render._pc[0] != (id(ln), seg_start):
                render._pc = ((id(ln), seg_start), best)  # lock the spot for the whole line so the card never jumps
            _, card_x, card_y, base = render._pc[1]
            cs = base * s_
            if cs > 4:
                shadow = Image.new("RGBA", (int(cs) + 40, int(cs) + 40), (0, 0, 0, 0))
                ImageDraw.Draw(shadow).rounded_rectangle((20, 26, int(cs) + 20, int(cs) + 26), radius=int(cs * 0.12), fill=(0, 0, 0, 110))
                frame.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(10)), (int(card_x - cs / 2 - 20), int(card_y - cs / 2 - 20)))
                dd = ImageDraw.Draw(frame)
                dd.rounded_rectangle((card_x - cs / 2, card_y - cs / 2, card_x + cs / 2, card_y + cs / 2), radius=cs * 0.12, fill=(255, 252, 240), outline=INK, width=max(2, int(8 * s_)))
                draw_prop(frame, ln["prop"], card_x, card_y, 1.45 * s_ * base / 330)
        for name, tx_, ty_, ts in tags:  # name tags sit in front of the railing and always on screen
            ph = 66 * ts
            draw_nametag(frame, name, clamp(tx_, 130 * ts, W - 130 * ts), min(ty_, H - 150 - ph), ts)
        if tilt:
            frame = frame.rotate(tilt * ease_out(clamp((tt - ln["start"]) / 0.6)), resample=Image.BILINEAR, expand=False, fillcolor=(0, 0, 0, 255), center=(W / 2, H / 2))
            frame = frame.resize((W, H), Image.BILINEAR, box=(W * 0.03, H * 0.03, W * 0.97, H * 0.97))
        if whip > 0:
            frame = frame.filter(ImageFilter.BoxBlur(int(2 + 14 * whip)))
        # UI
        if whip > 0.15:
            arr = np.asarray(frame.convert("RGB"))
            k = max(3, int(60 * whip)) | 1
            ker = np.zeros((1, k), np.float32); ker[0, :] = 1.0 / k
            frame = Image.fromarray(cv2.filter2D(arr, -1, ker)).convert("RGBA")
        draw_header(frame, ep["title"], tt, ep["badge"])
        if ln["who"] in anchors:
            ax, ay = anchors[ln["who"]]
            if tilt:
                ax, ay = (ax - W * 0.03) / 0.94, (ay - H * 0.03) / 0.94
            dur = max(0.3, ln["end"] - ln["start"])
            nwords = len(ln["text"].split())
            shown = int(clamp((tt - ln["start"]) / (dur * 0.85)) * nwords + 0.999)
            if li == 0:
                shown = max(shown, 2)
            pop = 1.0 if li == 0 else clamp((tt - ln["start"] + 0.02) / 0.12)
            side = -1 if ax > W / 2 + 40 else (1 if ax < W / 2 - 40 else 0)
            hdr_bottom = 196 + 128 + 70 - (196 + 128 + 70 - 300) * ease_io(clamp((tt - 2.0) / 0.4))
            draw_bubble(frame, ln["text"], max(1, shown), ax, ay, side, pop=pop, min_y=hdr_bottom)
        d = ImageDraw.Draw(frame)
        d.text((W / 2, H - 52), "@funnyreels · ai voices", font=font(F_BODY, 28), fill=(255, 255, 255, 210), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0))
        v_in = tt - (lines[-1]["start"] + 0.35)
        if v_in > 0:  # verdict overlay rides on the final line (no separate end card, so the loop stays tight)
            pe = back_out(clamp(v_in / 0.25))
            bw_, bh_ = int(700 * pe), int(96 * pe)
            if bw_ > 20:
                card = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd_ = ImageDraw.Draw(card)
                y0_ = H * 0.72  # Dec 19 critic: keep it clear of the bottom app UI (y 1350-1450)
                cd_.rounded_rectangle((W / 2 - bw_ / 2, y0_ - bh_ / 2, W / 2 + bw_ / 2, y0_ + bh_ / 2), radius=28, fill=(255, 205, 40, 240), outline=(28, 26, 22, 255), width=6)
                if pe > 0.85:
                    cd_.text((W / 2, y0_), "YOUR VERDICT? COMMENT BELOW", font=font(F_HEAD, 52), fill=(28, 26, 22), anchor="mm")
                frame.alpha_composite(card)
        ff.stdin.write(grade(frame))
        if fi % FPS == 0:
            log.append((round(tt, 1), li, kind))
    ff.stdin.close()
    ff.wait()
    json.dump({"total": total, "shots": [s[0] for s in shots], "lines": [{k: v for k, v in l.items() if k in ("who", "text", "start", "end")} for l in lines]},
              open(os.path.join(work, "timing.json"), "w"), indent=1)
    return total, shots


if __name__ == "__main__":
    ep = json.load(open(sys.argv[1]))
    audio = sys.argv[3] if len(sys.argv) > 3 else None
    tot, shots = render(ep, sys.argv[2], audio_dir=audio, work=os.path.splitext(sys.argv[2])[0] + "_work")
    print("rendered", sys.argv[2], round(tot, 2), "s", [s[0] for s in shots])
