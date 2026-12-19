"""On-location scenes for Country Court: the speaking ball is shown WHERE the story happened.

One camera, several depth planes (idea from anidoodle's camera notes, Apache-2.0):
camera distance D = 1/zoom from the hero plane (z=0); a plane at depth z scales by 1/(D+z)
and slides by the same factor, so far things barely move and near things swing past.
Everything is drawn with PIL shapes: free, no generated images.
"""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
PW = 3000            # plane width in world px (hero plane units)
HORIZON = 1180       # world y of the horizon line
GROUND = 1640        # world y where the ball stands
INK = (22, 22, 26, 255)


def _grad(d, box, top, bot):
    x0, y0, x1, y1 = box
    for y in range(int(y0), int(y1)):
        p = (y - y0) / max(1, (y1 - y0))
        d.line([(x0, y), (x1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * p) for i in range(3)) + (255,))


def _plane():
    return Image.new("RGBA", (PW, H), (0, 0, 0, 0))


def _ridge(d, rnd, y, amp, col, step=120):
    pts = [(0, H)]
    x = 0
    while x <= PW + step:
        pts.append((x, y - rnd.uniform(0, amp)))
        x += step * rnd.uniform(0.6, 1.4)
    pts.append((PW, H))
    d.polygon(pts, fill=col)


def _soft(img, r=6):
    return img.filter(ImageFilter.GaussianBlur(r))


# ---------------------------------------------------------------- building pieces
def house(d, x, base, w, h, wall, roof, style="gable", win=(255, 225, 140)):
    if style == "gable":
        d.rectangle((x, base - h, x + w, base), fill=wall, outline=INK, width=5)
        d.polygon([(x - 12, base - h), (x + w / 2, base - h - w * 0.45), (x + w + 12, base - h)], fill=roof, outline=INK)
    elif style == "pagoda":
        d.rectangle((x, base - h, x + w, base), fill=wall, outline=INK, width=5)
        for k in range(2):
            yy = base - h - k * h * 0.45
            d.polygon([(x - 30, yy), (x + w + 30, yy), (x + w - 10, yy - h * 0.22), (x + 10, yy - h * 0.22)], fill=roof, outline=INK)
            if k == 0:
                d.rectangle((x + 15, yy - h * 0.45, x + w - 15, yy - h * 0.22), fill=wall, outline=INK, width=4)
    elif style == "dome":
        d.rectangle((x, base - h, x + w, base), fill=wall, outline=INK, width=5)
        d.chord((x + w * 0.1, base - h - w * 0.55, x + w * 0.9, base - h + w * 0.25), 180, 360, fill=roof, outline=INK, width=5)
        d.line((x + w / 2, base - h - w * 0.3, x + w / 2, base - h - w * 0.5), fill=(230, 190, 80), width=6)
    elif style == "flat":
        d.rectangle((x, base - h, x + w, base), fill=wall, outline=INK, width=5)
        d.rectangle((x - 8, base - h - 18, x + w + 8, base - h), fill=roof, outline=INK, width=4)
    # windows
    ww = max(14, w * 0.16)
    for i in range(2):
        wx = x + w * (0.22 + 0.4 * i)
        d.rectangle((wx, base - h * 0.62, wx + ww, base - h * 0.62 + ww * 1.2), fill=win, outline=INK, width=3)


def minaret(d, x, base, h, col):
    d.rectangle((x - 14, base - h, x + 14, base), fill=col, outline=INK, width=4)
    d.rectangle((x - 22, base - h * 0.7, x + 22, base - h * 0.66), fill=col, outline=INK, width=3)
    d.polygon([(x - 16, base - h), (x, base - h - 70), (x + 16, base - h)], fill=(90, 120, 160), outline=INK)


def tree(d, x, base, h, leaf=(60, 140, 70), trunk=(110, 70, 40), kind="round"):
    d.rectangle((x - h * 0.05, base - h * 0.45, x + h * 0.05, base), fill=trunk, outline=INK, width=3)
    if kind == "palm":
        for a in range(-60, 61, 30):
            ang = math.radians(a - 90)
            ex, ey = x + math.cos(ang) * h * 0.45, base - h * 0.95 + math.sin(ang) * h * 0.18 + abs(a) * 0.9
            d.line([(x, base - h * 0.95), (ex, ey)], fill=leaf, width=int(h * 0.07))
        d.rectangle((x - h * 0.03, base - h * 0.95, x + h * 0.03, base), fill=trunk, outline=INK, width=3)
    elif kind == "pine":
        for k in range(3):
            yy = base - h * (0.35 + k * 0.22)
            d.polygon([(x - h * (0.3 - k * 0.07), yy), (x, yy - h * 0.32), (x + h * (0.3 - k * 0.07), yy)], fill=leaf, outline=INK)
    else:
        d.ellipse((x - h * 0.3, base - h, x + h * 0.3, base - h * 0.4), fill=leaf, outline=INK, width=4)


def torii(d, x, base, h, col=(210, 50, 40)):
    w = h * 0.9
    for sx in (x - w / 2 + h * 0.08, x + w / 2 - h * 0.08):
        d.rectangle((sx - h * 0.05, base - h, sx + h * 0.05, base), fill=col, outline=INK, width=5)
    d.polygon([(x - w / 2 - h * 0.15, base - h), (x + w / 2 + h * 0.15, base - h), (x + w / 2 + h * 0.1, base - h * 1.1), (x - w / 2 - h * 0.1, base - h * 1.1)], fill=(40, 30, 30), outline=INK)
    d.rectangle((x - w / 2 - h * 0.05, base - h * 0.86, x + w / 2 + h * 0.05, base - h * 0.79), fill=col, outline=INK, width=4)


def lantern(d, x, y, s, col=(240, 90, 60)):
    d.line((x, y - s * 1.2, x, y - s * 0.6), fill=INK, width=3)
    d.ellipse((x - s * 0.5, y - s * 0.6, x + s * 0.5, y + s * 0.6), fill=col, outline=INK, width=4)
    d.line((x - s * 0.5, y, x + s * 0.5, y), fill=(120, 40, 30), width=2)


def ship(d, x, base, L, hull=(40, 60, 90), deck=(230, 230, 230)):
    d.polygon([(x, base - L * 0.12), (x + L, base - L * 0.12), (x + L * 0.92, base), (x + L * 0.06, base)], fill=hull, outline=INK)
    d.rectangle((x + L * 0.62, base - L * 0.3, x + L * 0.85, base - L * 0.12), fill=deck, outline=INK, width=4)
    d.rectangle((x + L * 0.7, base - L * 0.42, x + L * 0.76, base - L * 0.3), fill=(200, 60, 50), outline=INK, width=3)
    for k in range(4):
        d.rectangle((x + L * (0.1 + k * 0.12), base - L * 0.22, x + L * (0.2 + k * 0.12), base - L * 0.12), fill=[(200, 80, 60), (60, 130, 190), (230, 180, 60), (90, 160, 90)][k], outline=INK, width=3)


def tent(d, x, base, w, col=(220, 210, 180)):
    d.polygon([(x, base), (x + w / 2, base - w * 0.6), (x + w, base)], fill=col, outline=INK)
    d.polygon([(x + w * 0.42, base), (x + w / 2, base - w * 0.3), (x + w * 0.58, base)], fill=(60, 45, 35))
    d.line((x + w / 2, base - w * 0.6, x + w / 2, base - w * 0.78), fill=INK, width=4)
    d.polygon([(x + w / 2, base - w * 0.78), (x + w / 2 + 40, base - w * 0.72), (x + w / 2, base - w * 0.66)], fill=(200, 40, 40), outline=INK)


def cannon(d, x, base, s, face=1):
    d.ellipse((x - s * 0.35, base - s * 0.7, x + s * 0.35, base), fill=(110, 70, 40), outline=INK, width=5)
    d.ellipse((x - s * 0.12, base - s * 0.47, x + s * 0.12, base - s * 0.23), fill=(70, 45, 25), outline=INK, width=3)
    bx = x + face * s * 0.2
    d.polygon([(bx, base - s * 0.55), (bx + face * s * 1.1, base - s * 0.85), (bx + face * s * 1.15, base - s * 0.6), (bx, base - s * 0.35)], fill=(50, 50, 56), outline=INK)


def smoke(img, rnd, n, box, col=(200, 200, 200)):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = box
    for _ in range(n):
        x, y, r = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(60, 160)
        d.ellipse((x - r, y - r, x + r, y + r), fill=col + (90,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30)))


# ---------------------------------------------------------------- scenes
def _base(sky_top, sky_bot, sun=None):
    sky = Image.new("RGBA", (PW, H), (0, 0, 0, 255))
    d = ImageDraw.Draw(sky)
    _grad(d, (0, 0, PW, H), sky_top, sky_bot)
    if sun:
        sx, sy, r, col = sun
        glow = Image.new("RGBA", (PW, H), (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse((sx - r * 2.2, sy - r * 2.2, sx + r * 2.2, sy + r * 2.2), fill=col + (70,))
        sky.alpha_composite(glow.filter(ImageFilter.GaussianBlur(60)))
        ImageDraw.Draw(sky).ellipse((sx - r, sy - r, sx + r, sy + r), fill=col + (255,))
    return sky


def _ground(col_top, col_bot, y=HORIZON + 260, path=None):
    g = _plane()
    d = ImageDraw.Draw(g)
    _grad(d, (0, y, PW, H), col_top, col_bot)
    if path:
        d.polygon([(PW / 2 - 160, y), (PW / 2 + 160, y), (PW / 2 + 900, H), (PW / 2 - 900, H)], fill=path)
    return g


def scene_kyoto(rnd):
    sky = _base((250, 170, 140), (255, 225, 190), sun=(PW * 0.62, 760, 90, (255, 240, 200)))
    far = _plane(); d = ImageDraw.Draw(far)
    _ridge(d, rnd, HORIZON - 80, 260, (150, 120, 150, 255), 160)
    mid = _plane(); d = ImageDraw.Draw(mid)
    _ridge(d, rnd, HORIZON + 40, 80, (110, 90, 110, 255), 200)
    for x in range(80, PW, 340):
        house(d, x, HORIZON + 230, 230, 170, (235, 220, 190), (70, 60, 70), "pagoda")
        tree(d, x + 290, HORIZON + 230, 160, (200, 120, 150), kind="round")
    hero = _ground((170, 140, 110), (140, 110, 80), path=(200, 180, 150))
    d = ImageDraw.Draw(hero)
    for k, x in enumerate((PW / 2 - 700, PW / 2 + 700)):
        torii(d, x, GROUND + 30, 620)
    near = _plane(); d = ImageDraw.Draw(near)
    for x in range(60, PW, 330):
        lantern(d, x, 330 + (x % 3) * 30, 44)
        d.line((x - 165, 230, x + 165, 230), fill=INK, width=4)
    return sky, [(far, 2.4), (mid, 1.2), (hero, 0.0), (near, -0.35)], "KYOTO, JAPAN"


def scene_canal(rnd):
    sky = _base((120, 190, 240), (220, 240, 250), sun=(PW * 0.3, 520, 80, (255, 250, 220)))
    far = _plane(); d = ImageDraw.Draw(far)
    _ridge(d, rnd, HORIZON - 40, 220, (70, 130, 80, 255), 140)
    mid = _plane(); d = ImageDraw.Draw(mid)
    d.rectangle((0, HORIZON + 60, PW, HORIZON + 240), fill=(60, 120, 150, 255))
    for x in range(0, PW, 90):
        d.line((x, HORIZON + 120 + (x % 3) * 30, x + 40, HORIZON + 120 + (x % 3) * 30), fill=(150, 200, 220), width=4)
    ship(d, PW * 0.18, HORIZON + 170, 900)
    d.rectangle((0, HORIZON + 230, PW, HORIZON + 300), fill=(150, 140, 120), outline=INK, width=5)
    for x in range(300, PW, 700):  # crane
        d.line((x, HORIZON + 230, x, HORIZON - 260), fill=(220, 170, 40), width=18)
        d.line((x - 60, HORIZON - 240, x + 360, HORIZON - 240), fill=(220, 170, 40), width=14)
        d.line((x + 300, HORIZON - 240, x + 300, HORIZON - 40), fill=INK, width=4)
    hero = _ground((180, 150, 100), (150, 120, 80))
    d = ImageDraw.Draw(hero)
    for x in (PW / 2 - 800, PW / 2 + 650):
        tree(d, x, GROUND + 40, 700, (50, 140, 60), kind="palm")
    near = _plane(); d = ImageDraw.Draw(near)
    for x in range(0, PW, 520):
        d.rectangle((x, H - 380, x + 40, H), fill=(120, 80, 50), outline=INK, width=5)
    d.line((0, H - 340, PW, H - 340), fill=(120, 80, 50), width=16)
    return sky, [(far, 2.4), (mid, 1.1), (hero, 0.0), (near, -0.3)], "PANAMA CANAL"


def scene_ecuador(rnd):
    sky = _base((110, 180, 230), (230, 240, 220), sun=(PW * 0.7, 600, 80, (255, 245, 210)))
    far = _plane(); d = ImageDraw.Draw(far)
    _ridge(d, rnd, HORIZON - 120, 300, (90, 120, 110, 255), 180)
    mid = _plane(); d = ImageDraw.Draw(mid)
    _ridge(d, rnd, HORIZON + 80, 60, (110, 160, 90, 255), 220)
    for x in range(60, PW, 420):
        house(d, x, HORIZON + 250, 210, 140, (210, 180, 130), (170, 140, 70), "gable")
        tree(d, x + 330, HORIZON + 250, 300, (70, 150, 70), kind="palm")
    hero = _ground((200, 175, 120), (170, 140, 90), path=(215, 195, 150))
    d = ImageDraw.Draw(hero)
    for x in (PW / 2 - 650, PW / 2 + 620):  # hats drying on a rack
        d.rectangle((x - 160, GROUND - 160, x + 160, GROUND - 150), fill=(120, 80, 50), outline=INK, width=4)
        for k in range(3):
            hx = x - 110 + k * 110
            d.ellipse((hx - 50, GROUND - 175, hx + 50, GROUND - 150), fill=(240, 225, 180), outline=INK, width=3)
            d.chord((hx - 28, GROUND - 210, hx + 28, GROUND - 155), 180, 360, fill=(240, 225, 180), outline=INK, width=3)
            d.line((hx - 27, GROUND - 168, hx + 27, GROUND - 168), fill=INK, width=5)
    near = _plane(); d = ImageDraw.Draw(near)
    for x in (PW / 2 - 1150, PW / 2 - 700, PW / 2 + 700, PW / 2 + 1150):
        tree(d, x, H + 200, 900, (60, 130, 60), kind="palm")
    return sky, [(far, 2.6), (mid, 1.2), (hero, 0.0), (near, -0.35)], "MONTECRISTI, ECUADOR"


def scene_ottoman(rnd):
    sky = _base((240, 160, 90), (255, 220, 160), sun=(PW * 0.5, 820, 110, (255, 235, 180)))
    far = _plane(); d = ImageDraw.Draw(far)
    for x in range(0, PW, 520):
        house(d, x + 60, HORIZON + 60, 360, 160, (225, 205, 170), (170, 160, 150), "dome")
        minaret(d, x + 20, HORIZON + 60, 420, (225, 205, 170))
        minaret(d, x + 460, HORIZON + 60, 380, (225, 205, 170))
    mid = _plane(); d = ImageDraw.Draw(mid)
    d.rectangle((0, HORIZON + 120, PW, HORIZON + 330), fill=(205, 170, 120), outline=INK, width=5)
    for x in range(40, PW, 180):
        d.chord((x, HORIZON + 170, x + 130, HORIZON + 330), 180, 360, fill=(120, 80, 60))
        d.rectangle((x, HORIZON + 250, x + 130, HORIZON + 330), fill=(120, 80, 60))
    hero = _ground((190, 150, 110), (160, 120, 80))
    d = ImageDraw.Draw(hero)
    d.rectangle((PW / 2 - 420, GROUND - 20, PW / 2 + 420, GROUND + 70), fill=(170, 40, 50), outline=INK, width=5)
    for k in range(8):
        d.line((PW / 2 - 400 + k * 110, GROUND - 10, PW / 2 - 400 + k * 110, GROUND + 60), fill=(230, 180, 70), width=6)
    near = _plane(); d = ImageDraw.Draw(near)
    for x in range(100, PW, 360):
        lantern(d, x, 300, 50, (230, 170, 60))
        d.line((x, 0, x, 240), fill=INK, width=3)
    return sky, [(far, 2.2), (mid, 1.0), (hero, 0.0), (near, -0.35)], "OTTOMAN EMPIRE"


def scene_stockholm(rnd):
    sky = _base((150, 190, 230), (230, 240, 250))
    far = _plane(); d = ImageDraw.Draw(far)
    _ridge(d, rnd, HORIZON - 20, 120, (170, 190, 210, 255), 200)
    mid = _plane(); d = ImageDraw.Draw(mid)
    cols = [(200, 80, 60), (230, 180, 70), (90, 140, 180), (220, 200, 170), (160, 100, 70)]
    for i, x in enumerate(range(0, PW, 190)):
        house(d, x, HORIZON + 260, 180, 260 + (i % 3) * 40, cols[i % 5], (60, 60, 70), "gable")
    hero = _ground((240, 244, 250), (215, 222, 235))
    d = ImageDraw.Draw(hero)
    for x in (PW / 2 - 760, PW / 2 + 720):
        tree(d, x, GROUND + 30, 600, (40, 90, 60), kind="pine")
        d.polygon([(x - 150, GROUND - 210), (x, GROUND - 400), (x + 150, GROUND - 210)], fill=(245, 248, 252))
    near = _plane()
    rr = random.Random(5); dd = ImageDraw.Draw(near)
    for _ in range(140):
        x, y, r = rr.uniform(0, PW), rr.uniform(0, H), rr.uniform(4, 11)
        dd.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 220))
    return sky, [(far, 2.4), (mid, 1.1), (hero, 0.0), (near, -0.3)], "STOCKHOLM, SWEDEN"


def scene_diner(rnd):
    sky = _base((60, 60, 120), (230, 140, 120), sun=None)
    far = _plane(); d = ImageDraw.Draw(far)
    for x in range(0, PW, 260):
        house(d, x, HORIZON + 120, 220, 220 + (x % 4) * 30, (90, 80, 110), (60, 50, 80), "flat", win=(255, 220, 120))
    mid = _plane(); d = ImageDraw.Draw(mid)
    d.rectangle((PW / 2 - 700, HORIZON - 60, PW / 2 + 700, HORIZON + 300), fill=(220, 220, 225), outline=INK, width=6)
    d.rectangle((PW / 2 - 700, HORIZON + 40, PW / 2 + 700, HORIZON + 80), fill=(200, 40, 50))
    for k in range(6):
        d.rectangle((PW / 2 - 640 + k * 220, HORIZON + 110, PW / 2 - 470 + k * 220, HORIZON + 250), fill=(255, 220, 140), outline=INK, width=4)
    d.rounded_rectangle((PW / 2 - 330, HORIZON - 250, PW / 2 + 330, HORIZON - 110), radius=40, fill=(40, 30, 60), outline=(255, 90, 160), width=10)
    try:
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 90)
    except Exception:
        f = ImageFont.load_default()
    d.text((PW / 2, HORIZON - 180), "PIZZA", font=f, fill=(255, 120, 190), anchor="mm")
    hero = _ground((70, 70, 80), (50, 50, 60))
    d = ImageDraw.Draw(hero)
    for x in range(0, PW, 220):
        d.rectangle((x, GROUND + 120, x + 120, GROUND + 136), fill=(240, 220, 120))
    for x in (PW / 2 - 820, PW / 2 + 760):
        tree(d, x, GROUND + 20, 560, (200, 90, 40), kind="round")  # maple
    near = _plane()
    return sky, [(far, 2.0), (mid, 1.0), (hero, 0.0), (near, -0.3)], "CHATHAM, ONTARIO"


def scene_battlefield(rnd):
    sky = _base((120, 70, 60), (240, 160, 100), sun=(PW * 0.4, 700, 120, (255, 200, 140)))
    far = _plane(); d = ImageDraw.Draw(far)
    _ridge(d, rnd, HORIZON - 40, 160, (110, 80, 70, 255), 200)
    smoke(far, rnd, 25, (0, HORIZON - 500, PW, HORIZON), (90, 80, 80))
    mid = _plane(); d = ImageDraw.Draw(mid)
    _ridge(d, rnd, HORIZON + 120, 60, (120, 100, 70, 255), 240)
    for x in range(100, PW, 380):
        tent(d, x, HORIZON + 250, 260)
    hero = _ground((140, 115, 75), (110, 90, 60))
    d = ImageDraw.Draw(hero)
    cannon(d, PW / 2 - 620, GROUND + 40, 300, 1)
    cannon(d, PW / 2 + 620, GROUND + 40, 300, -1)
    near = _plane()
    smoke(near, rnd, 12, (0, H - 500, PW, H + 100), (170, 160, 150))
    return sky, [(far, 2.4), (mid, 1.1), (hero, 0.0), (near, -0.35)], "THE BATTLEFIELD"


def scene_oldtown(rnd):
    """Medieval Baltic town square at night in winter, with a decorated tree on fire (Riga/Tallinn guild party)."""
    sky = _base((20, 30, 70), (70, 80, 130), sun=(PW * 0.78, 260, 70, (245, 245, 225)))
    far = _plane(); d = ImageDraw.Draw(far)
    for i, x in enumerate(range(60, PW, 420)):  # church spires
        d.rectangle((x, HORIZON - 260, x + 70, HORIZON + 60), fill=(50, 55, 85, 255))
        d.polygon([(x - 10, HORIZON - 260), (x + 35, HORIZON - 470 - (i % 2) * 80), (x + 80, HORIZON - 260)], fill=(40, 70, 70, 255))
    mid = _plane(); d = ImageDraw.Draw(mid)
    cols = [(180, 90, 70), (210, 170, 90), (120, 140, 170), (200, 190, 160), (150, 100, 80)]
    for i, x in enumerate(range(0, PW, 170)):
        house(d, x, HORIZON + 260, 160, 300 + (i % 3) * 50, cols[i % 5], (55, 50, 60), "flat" if i % 3 == 1 else "gable")
    hero = _ground((235, 238, 248), (205, 212, 230))
    d = ImageDraw.Draw(hero)
    x, base = PW / 2, GROUND + 40
    tree(d, x, base, 760, (35, 100, 60), kind="pine")
    for k, (dx, dy) in enumerate([(-120, -230), (90, -300), (-60, -420), (130, -480), (-150, -340), (40, -560), (0, -380)]):
        c = [(230, 60, 60), (250, 210, 80), (240, 240, 240), (230, 130, 40)][k % 4]
        d.ellipse((x + dx - 16, base + dy - 16, x + dx + 16, base + dy + 16), fill=c, outline=INK, width=3)
    d.polygon([(x - 30, base - 740), (x, base - 800), (x + 30, base - 740), (x, base - 760)], fill=(250, 215, 80), outline=INK)
    fire = Image.new("RGBA", hero.size, (0, 0, 0, 0)); fd = ImageDraw.Draw(fire)
    for k in range(14):
        fx, fy, r = x + rnd.uniform(-170, 170), base - rnd.uniform(40, 330), rnd.uniform(40, 95)
        fd.ellipse((fx - r, fy - r * 1.5, fx + r, fy + r), fill=(255, 140 + rnd.randint(0, 80), 30, 170))
    hero.alpha_composite(fire.filter(ImageFilter.GaussianBlur(14)))
    near = _plane()
    rr = random.Random(7); dd = ImageDraw.Draw(near)
    for _ in range(160):
        a, b, r = rr.uniform(0, PW), rr.uniform(0, H), rr.uniform(4, 10)
        dd.ellipse((a - r, b - r, a + r, b + r), fill=(255, 255, 255, 210))
    return sky, [(far, 2.4), (mid, 1.1), (hero, 0.0), (near, -0.3)], "OLD TOWN · 1400s"


def scene_port(rnd):
    """Old Mediterranean harbour with a stone church and sailing ships (Myra / Bari, 1000s)."""
    sky = _base((110, 175, 235), (230, 240, 250), sun=(PW * 0.72, 480, 85, (255, 245, 210)))
    far = _plane(); d = ImageDraw.Draw(far)
    _ridge(d, rnd, HORIZON - 30, 180, (150, 140, 110, 255), 160)
    mid = _plane(); d = ImageDraw.Draw(mid)
    d.rectangle((0, HORIZON + 60, PW, HORIZON + 250), fill=(40, 120, 170, 255))
    for x in range(0, PW, 80):
        d.line((x, HORIZON + 110 + (x % 4) * 30, x + 36, HORIZON + 110 + (x % 4) * 30), fill=(170, 215, 235), width=4)
    for sx in (PW * 0.12, PW * 0.62):  # sailing ships
        d.polygon([(sx, HORIZON + 170), (sx + 380, HORIZON + 170), (sx + 320, HORIZON + 230), (sx + 50, HORIZON + 230)], fill=(110, 70, 40), outline=INK)
        d.line((sx + 190, HORIZON + 170, sx + 190, HORIZON - 160), fill=(90, 60, 35), width=10)
        d.polygon([(sx + 200, HORIZON - 150), (sx + 330, HORIZON + 120), (sx + 200, HORIZON + 140)], fill=(240, 232, 210), outline=INK)
    d.rectangle((0, HORIZON + 240, PW, HORIZON + 300), fill=(200, 185, 150), outline=INK, width=5)
    cx_ = PW * 0.42  # stone church with round arches
    d.rectangle((cx_, HORIZON - 220, cx_ + 420, HORIZON + 240), fill=(222, 205, 170), outline=INK, width=5)
    d.polygon([(cx_ - 20, HORIZON - 220), (cx_ + 210, HORIZON - 330), (cx_ + 440, HORIZON - 220)], fill=(180, 90, 60), outline=INK)
    d.rectangle((cx_ + 440, HORIZON - 420, cx_ + 540, HORIZON + 240), fill=(215, 198, 160), outline=INK, width=5)
    for k in range(3):
        ax = cx_ + 60 + k * 120
        d.rectangle((ax, HORIZON + 60, ax + 70, HORIZON + 240), fill=(70, 50, 40))
        d.pieslice((ax, HORIZON + 25, ax + 70, HORIZON + 95), 180, 360, fill=(70, 50, 40))
    d.ellipse((cx_ + 170, HORIZON - 170, cx_ + 250, HORIZON - 90), fill=(90, 130, 170), outline=INK, width=4)
    hero = _ground((205, 185, 140), (175, 150, 110))
    d = ImageDraw.Draw(hero)
    for x in (PW / 2 - 820, PW / 2 + 660):
        tree(d, x, GROUND + 40, 640, (70, 120, 60), kind="round")
    near = _plane(); d = ImageDraw.Draw(near)
    for x in range(0, PW, 560):
        d.rectangle((x, H - 360, x + 46, H), fill=(140, 120, 90), outline=INK, width=5)
    return sky, [(far, 2.4), (mid, 1.1), (hero, 0.0), (near, -0.3)], "OLD HARBOUR"


SCENES = {"kyoto": scene_kyoto, "canal": scene_canal, "ecuador": scene_ecuador, "ottoman": scene_ottoman,
          "stockholm": scene_stockholm, "diner": scene_diner, "battlefield": scene_battlefield, "oldtown": scene_oldtown, "port": scene_port}


@lru_cache(maxsize=8)
def build(name, seed=3):
    sky, planes, label = SCENES[name](random.Random(seed))
    out = []
    for img, z in planes:
        if z > 1.5:
            img = _soft(img, 3)  # far haze
        elif z < 0:
            img = _soft(img, 5)  # near plane out of focus
        out.append((img, z))
    return sky, out, label


# ---------------------------------------------------------------- camera
MOVES = ("truck", "dolly_in", "crane_down", "orbit", "pull_out")


def ease(p):
    return 3 * p * p - 2 * p * p * p


def cam_at(move, p):
    """camera (look_x offset from ball, look_y, zoom, roll_deg) at progress p in 0..1"""
    e = ease(max(0.0, min(1.0, p)))
    if move == "truck":
        return (-150 + 300 * e, GROUND - 520, 1.25, 0.0)
    if move == "dolly_in":
        return (0, GROUND - 520 - 60 * e, 2 ** (math.log2(1.0) + (math.log2(1.55) - math.log2(1.0)) * e), 0.0)
    if move == "crane_down":
        return (60 * e, GROUND - 1150 + 630 * e, 1.1 + 0.2 * e, 0.0)
    if move == "orbit":
        return (130 - 260 * e, GROUND - 540, 1.3 + 0.1 * math.sin(math.pi * e), 1.6 - 3.2 * e)
    if move == "pull_out":
        return (0, GROUND - 560 + 80 * e, 2 ** (math.log2(1.6) + (math.log2(1.05) - math.log2(1.6)) * e), 0.0)
    return (0, GROUND - 520, 1.2, 0.0)


REF_Y = GROUND - 520   # default framing centre (world y)


def _f(z):
    return 1.0 / (1.0 + z)  # parallax factor: hero plane 1, far planes less, near planes more


def _plane_view(img, z, dx, look_y, zoom):
    f = _f(z)
    zl = 1 + (zoom - 1) * f
    cx = PW / 2 + dx * f
    cy = REF_Y + (look_y - REF_Y) * f
    cw, ch = W / zl, H / zl
    x0 = min(max(cx - cw / 2, 0), PW - cw)
    y0 = min(max(cy - ch / 2, 0), H - ch)
    return img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)), zl, (x0, y0)


def render_frame(name, move, p, sprite, bounce=0.0):
    """Returns (RGBA frame, (ball_x, ball_top_y) on screen, place label) for one location frame."""
    sky, planes, label = build(name)
    dx, look_y, zoom, roll = cam_at(move, p)
    sx0 = PW / 2 - W / 2 + dx * 0.05
    frame = sky.crop((int(sx0), 0, int(sx0) + W, H))
    anchor = (W / 2, H / 2)
    for img, z in sorted(planes, key=lambda t: -t[1]):
        v, zl, (x0, y0) = _plane_view(img, z, dx, look_y, zoom)
        frame.alpha_composite(v)
        if z == 0.0:  # the ball stands on the hero plane at world (PW/2, GROUND)
            bx = (PW / 2 - x0) * zl
            by = (GROUND - y0) * zl
            sw, sh = int(sprite.width * zl), int(sprite.height * zl)
            sp = sprite.resize((sw, sh), Image.BILINEAR)
            shw, shh = int(sw * 0.8), max(2, int(sh * 0.12))
            shadow = Image.new("RGBA", (shw, shh), (0, 0, 0, 0))
            ImageDraw.Draw(shadow).ellipse((0, 0, shw, shh), fill=(0, 0, 0, 90))
            frame.alpha_composite(shadow, (int(bx - shw / 2), int(by - shh / 2)))
            top = by - sh * 0.92 - bounce * zl
            frame.alpha_composite(sp, (int(bx - sw / 2), int(top)))
            anchor = (bx, top + sh * 0.12)
    if abs(roll) > 0.05:
        frame = frame.rotate(roll, resample=Image.BILINEAR, center=(W / 2, H / 2), fillcolor=(0, 0, 0, 255))
        frame = frame.resize((W, H), Image.BILINEAR, box=(W * 0.04, H * 0.04, W * 0.96, H * 0.96))
    return frame, anchor, label


def draw_place_tag(img, text, t, fnt):
    """Map-pin lower third that slides in: e.g. KYOTO, JAPAN · 1878"""
    p = max(0.0, min(1.0, t / 0.35))
    x = -700 + (60 + 700) * (1 - (1 - p) ** 3)
    d = ImageDraw.Draw(img)
    tw = fnt.getlength(text)
    y = H - 250
    d.rounded_rectangle((x, y, x + tw + 140, y + 96), radius=48, fill=(20, 20, 26, 230), outline=(255, 214, 110), width=5)
    cx, cy = x + 56, y + 44
    d.ellipse((cx - 22, cy - 26, cx + 22, cy + 18), fill=(230, 50, 60), outline=INK, width=3)
    d.polygon([(cx - 16, cy + 6), (cx + 16, cy + 6), (cx, cy + 36)], fill=(230, 50, 60))
    d.ellipse((cx - 8, cy - 12, cx + 8, cy + 4), fill=(255, 255, 255))
    d.text((x + 100, y + 48), text, font=fnt, fill=(255, 236, 170), anchor="lm")
