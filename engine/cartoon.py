import math, random, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont

W, H, S, FPS = 1080, 1920, 2, 30
OUT = (40, 30, 25)
TEL = '/home/claude/fonts/rama.woff'
LAT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
DEV = '/home/claude/fonts/fontsource-noto-sans-devanagari/files/noto-sans-devanagari-devanagari-700-normal.woff'
FEET = 1700

# ---------------- text ----------------
_fc = {}
def font(path, size):
    k = (path, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]

def is_tel(c):
    o = ord(c)
    if 0x0900 <= o <= 0x097F or o == 0x20B9 and False: return 2
    return 1 if (0x0C00 <= o <= 0x0C7F or c in '‌‍') else 0

def runs(text):
    out = []
    for c in text:
        t = is_tel(c) if c != ' ' else (out[-1][0] if out else 1)
        if out and out[-1][0] == t:
            out[-1][1] += c
        else:
            out.append([t, c])
    return out

def fnt(t, size):
    if t == 2: return font(DEV, int(size * 0.9))
    return font(TEL, size) if t else font(LAT, int(size * 0.8))

def tw(text, size):
    return sum(fnt(t, size).getlength(s) for t, s in runs(text))

def draw_text(d, x, y, text, size, fill, stroke=0, sfill=None, center=False):
    if center:
        x -= tw(text, size) / 2
    for t, s in runs(text):
        f = fnt(t, size)
        d.text((x, y), s, font=f, fill=fill, anchor='ls', stroke_width=stroke, stroke_fill=sfill)
        x += f.getlength(s)

def wrap(text, size, maxw):
    lines, cur = [], ''
    for wd in text.split(' '):
        cand = (cur + ' ' + wd).strip()
        if tw(cand, size) <= maxw or not cur:
            cur = cand
        else:
            lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

# ---------------- world drawing (2x) ----------------
class Wd:
    def __init__(s, img):
        s.img = img; s.d = ImageDraw.Draw(img)
    def P(s, pts): return [(x * S, y * S) for x, y in pts]
    def B(s, b): return [b[0] * S, b[1] * S, b[2] * S, b[3] * S]
    def ell(s, b, fill=None, out=OUT, w=6):
        s.d.ellipse(s.B(b), fill=fill, outline=out, width=int(w * S) if out else 0)
    def circ(s, cx, cy, r, **k): s.ell((cx - r, cy - r, cx + r, cy + r), **k)
    def rect(s, b, fill=None, out=OUT, w=6, r=0):
        if r: s.d.rounded_rectangle(s.B(b), radius=r * S, fill=fill, outline=out, width=int(w * S) if out else 0)
        else: s.d.rectangle(s.B(b), fill=fill, outline=out, width=int(w * S) if out else 0)
    def poly(s, pts, fill=None, out=OUT, w=6):
        s.d.polygon(s.P(pts), fill=fill, outline=out, width=int(w * S) if out else 0)
    def line(s, pts, fill=OUT, w=6, caps=True):
        s.d.line(s.P(pts), fill=fill, width=int(w * S), joint='curve')
        if caps:
            for x, y in (pts[0], pts[-1]):
                r = w / 2
                s.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=fill)
    def arc(s, b, a0, a1, fill=OUT, w=6): s.d.arc(s.B(b), a0, a1, fill=fill, width=int(w * S))
    def chord(s, b, a0, a1, fill, out=OUT, w=6):
        s.d.chord(s.B(b), a0, a1, fill=fill, outline=out, width=int(w * S) if out else 0)
    def text(s, x, y, txt, size, fill, center=True, stroke=0, sfill=OUT):
        draw_text(s.d, x * S, y * S, txt, size * S, fill, stroke * S, sfill, center)
    def limb(s, pts, w, col):
        s.line(pts, OUT, w + 12); s.line(pts, col, w)

def ease(u):
    u = max(0, min(1, u)); return u * u * (3 - 2 * u)

def lerp(a, b, u): return a + (b - a) * u

def elbow(sh, hd, bend):
    mx, my = (sh[0] + hd[0]) / 2, (sh[1] + hd[1]) / 2
    dx, dy = hd[0] - sh[0], hd[1] - sh[1]
    L = math.hypot(dx, dy) or 1
    return (mx - dy / L * bend, my + dx / L * bend)

SKIN_B = (198, 138, 92); SKIN_R = (172, 110, 68)
BLUE = (66, 128, 205); TROU = (58, 60, 72); YEL = (255, 200, 20)
WHITE = (250, 250, 244); BROWN = (100, 66, 42); GOLD = (240, 190, 40)

def eyes_draw(wd, ex, ey, kind, look, r=20, lid_col=None):
    lx, ly = look
    for sx in (-1, 1):
        cx = ex + sx * 0 if False else ex
    return

def draw_eye(wd, cx, cy, kind, look, r, skin):
    lx, ly = look
    if kind == 'blink':
        wd.line([(cx - r, cy), (cx + r, cy)], OUT, 6); return
    rr = r * (1.35 if kind == 'wide' else 1)
    wd.ell((cx - rr, cy - rr * 1.1, cx + rr, cy + rr * 1.1), fill=WHITE, w=5)
    pr = r * (0.3 if kind == 'wide' else 0.48)
    px, py = cx + lx * r * 0.45, cy + ly * r * 0.45
    wd.circ(px, py, pr, fill=OUT, out=None)
    wd.circ(px - pr * 0.35, py - pr * 0.35, pr * 0.3, fill=WHITE, out=None)
    if kind in ('half', 'sly'):
        wd.chord((cx - rr - 2, cy - rr * 1.1 - 2, cx + rr + 2, cy + rr * 1.1 + 2), 180, 360, fill=skin, out=None)
        wd.line([(cx - rr - 2, cy), (cx + rr + 2, cy)], OUT, 6)

def babu(wd, x, y, mouth='smile', eyes='normal', look=(0, 0), gdy=0, hands=(None, None),
         bob=0, step=0, sweat=False, shades=False, brow=0):
    y = y - bob
    # legs
    l1 = -step * 14; l2 = step * 14
    wd.rect((x - 52, y - 335, x - 8, y - 35 + l1), fill=TROU)
    wd.rect((x + 8, y - 335, x + 52, y - 35 + l2), fill=TROU)
    wd.ell((x - 78, y - 52 + l1, x - 4, y + 2 + l1), fill=(70, 45, 30))
    wd.ell((x + 4, y - 52 + l2, x + 78, y + 2 + l2), fill=(70, 45, 30))
    # torso
    wd.rect((x - 82, y - 655, x + 82, y - 305), fill=BLUE, r=38)
    wd.rect((x - 82, y - 345, x + 82, y - 312), fill=(45, 40, 40), out=None)
    wd.rect((x - 18, y - 345, x + 18, y - 312), fill=(200, 200, 200), w=4)
    wd.poly([(x - 34, y - 655), (x, y - 608), (x + 34, y - 655)], fill=(120, 170, 230), w=5)
    wd.rect((x + 22, y - 575, x + 62, y - 535), fill=(90, 150, 220), w=4)
    wd.line([(x + 34, y - 590), (x + 34, y - 560)], (210, 40, 40), 6)
    wd.line([(x - 30, y - 650), (x - 40, y - 560)], (220, 40, 40), 5, caps=False)
    wd.rect((x - 62, y - 565, x - 22, y - 510), fill=WHITE, w=4, r=4)
    wd.rect((x - 56, y - 558, x - 28, y - 540), fill=(66, 128, 205), out=None)
    # neck + head
    wd.rect((x - 22, y - 690, x + 22, y - 645), fill=SKIN_B, w=5)
    wd.ell((x - 100, y - 790, x - 70, y - 740), fill=SKIN_B)
    wd.ell((x + 70, y - 790, x + 100, y - 740), fill=SKIN_B)
    wd.ell((x - 86, y - 870, x + 86, y - 668), fill=SKIN_B)
    # helmet
    wd.chord((x - 96, y - 935, x + 96, y - 735), 180, 360, fill=YEL)
    wd.rect((x - 116, y - 842, x + 116, y - 820), fill=YEL, r=10)
    wd.line([(x, y - 932), (x, y - 845)], (220, 165, 0), 8, caps=False)
    # brows
    for sx in (-1, 1):
        wd.line([(x + sx * 58, y - 806 - brow), (x + sx * 18, y - 812 - brow * 1.3)], OUT, 8)
    # eyes
    for sx in (-1, 1):
        draw_eye(wd, x + sx * 37, y - 768, eyes, look, 18, SKIN_B)
    # nose
    wd.arc((x - 14, y - 760, x + 14, y - 724), 300, 120 + 360 - 360, OUT, 5) if False else wd.arc((x - 12, y - 755, x + 12, y - 728), 20, 200, OUT, 5)
    # mouth
    mouth_draw(wd, x, y - 700, mouth, 1.0)
    # glasses
    gy = y - 768 + gdy
    for sx in (-1, 1):
        wd.circ(x + sx * 37, gy, 32, fill=(30, 30, 40) if shades else None, w=6)
        if shades:
            wd.line([(x + sx * 37 - 14, gy - 12), (x + sx * 37 - 2, gy - 18)], WHITE, 5)
    wd.line([(x - 6, gy - 2), (x + 6, gy - 2)], OUT, 6)
    wd.line([(x - 69, gy - 4), (x - 86, gy - 12)], OUT, 5)
    wd.line([(x + 69, gy - 4), (x + 86, gy - 12)], OUT, 5)
    if sweat:
        sweat_drop(wd, x + 100, y - 860); sweat_drop(wd, x - 108, y - 820)
    # arms
    sl, sr = (x - 70, y - 625), (x + 70, y - 625)
    hl = hands[0] or (x - 98, y - 385)
    hr = hands[1] or (x + 98, y - 385)
    for sh, hd, b in ((sl, hl, -25), (sr, hr, 25)):
        e = elbow(sh, hd, b)
        wd.limb([sh, e], 30, BLUE)
        wd.limb([e, hd], 22, SKIN_B)
        wd.circ(hd[0], hd[1], 21, fill=SKIN_B)
    return {'hl': hl, 'hr': hr, 'head': (x, y - 900)}

def sweat_drop(wd, x, y):
    wd.poly([(x, y - 24), (x - 12, y), (x + 12, y)], fill=(130, 200, 255), out=None)
    wd.circ(x, y + 2, 12, fill=(130, 200, 255), w=4)

def mouth_draw(wd, x, y, kind, k, gold=False):
    if kind == 'smile':
        wd.arc((x - 30 * k, y - 22 * k, x + 30 * k, y + 14 * k), 20, 160, OUT, 6)
    elif kind == 'talk':
        wd.ell((x - 22 * k, y - 14 * k, x + 22 * k, y + 20 * k), fill=(90, 20, 25), w=5)
        wd.ell((x - 12 * k, y + 4 * k, x + 12 * k, y + 18 * k), fill=(230, 90, 100), out=None)
    elif kind == 'o':
        wd.ell((x - 13 * k, y - 12 * k, x + 13 * k, y + 16 * k), fill=(90, 20, 25), w=5)
    elif kind == 'flat':
        wd.line([(x - 24 * k, y), (x + 24 * k, y)], OUT, 6)
    elif kind == 'grin':
        wd.chord((x - 42 * k, y - 26 * k, x + 42 * k, y + 30 * k), 0, 180, fill=WHITE, w=6)
        wd.line([(x - 36 * k, y + 4 * k), (x + 36 * k, y + 4 * k)], OUT, 3, caps=False)
        if gold:
            wd.rect((x + 6 * k, y + 4 * k, x + 20 * k, y + 20 * k), fill=GOLD, w=3)
    elif kind == 'drop':
        wd.ell((x - 40 * k, y - 18 * k, x + 40 * k, y + 150 * k), fill=(90, 20, 25), w=6)
        wd.ell((x - 26 * k, y + 95 * k, x + 26 * k, y + 140 * k), fill=(230, 90, 100), out=None)

def raju(wd, x, y, mouth='grin', eyes='sly', look=(0, 0), hands=(None, None), bob=0, step=0,
         sweat=False, brow=0, point=None, shake=0):
    x += shake
    y = y - bob
    l1 = -step * 14; l2 = step * 14
    wd.rect((x - 92, y - 300, x - 24, y - 35 + l1), fill=BROWN)
    wd.rect((x + 24, y - 300, x + 92, y - 35 + l2), fill=BROWN)
    wd.ell((x - 120, y - 55 + l1, x - 20, y + 2 + l1), fill=(25, 25, 25))
    wd.ell((x + 20, y - 55 + l2, x + 120, y + 2 + l2), fill=(25, 25, 25))
    # belly
    wd.ell((x - 178, y - 700, x + 178, y - 250), fill=WHITE)
    for i in range(5):
        wd.circ(x, y - 610 + i * 70, 7, fill=(200, 200, 200), w=3)
    wd.rect((x + 50, y - 600, x + 110, y - 545), fill=(235, 235, 228), w=4)
    wd.line([(x + 62, y - 615), (x + 62, y - 580)], (30, 30, 160), 6)
    # neck/head
    wd.rect((x - 36, y - 700, x + 36, y - 660), fill=SKIN_R, w=5)
    # chain
    wd.arc((x - 78, y - 735, x + 78, y - 560), 25, 155, GOLD, 12)
    wd.circ(x, y - 562, 16, fill=GOLD, w=4)
    wd.ell((x - 126, y - 810, x - 92, y - 750), fill=SKIN_R)
    wd.ell((x + 92, y - 810, x + 126, y - 750), fill=SKIN_R)
    wd.ell((x - 108, y - 900, x + 108, y - 662), fill=SKIN_R)
    # hair
    wd.chord((x - 110, y - 915, x + 110, y - 760), 180, 360, fill=(25, 20, 20))
    for i in range(5):
        wd.circ(x - 80 + i * 40, y - 900, 22, fill=(25, 20, 20), out=None)
    # brows
    for sx in (-1, 1):
        wd.line([(x + sx * 75, y - 818 - brow), (x + sx * 20, y - 802 - brow * 0.4)], (20, 15, 15), 14)
    for sx in (-1, 1):
        draw_eye(wd, x + sx * 42, y - 775, eyes, look, 20, SKIN_R)
    wd.ell((x - 22, y - 770, x + 22, y - 722), fill=(160, 95, 58), w=5)
    # moustache
    mouth_draw(wd, x, y - 684, mouth, 1.0, gold=True)
    for sx in (-1, 1):
        wd.ell((x + sx * 4 - (90 if sx < 0 else 0), y - 728, x + sx * 4 + (90 if sx > 0 else 0), y - 694),
               fill=(20, 15, 15), out=None)
        wd.arc((x + sx * 100 - 15, y - 745, x + sx * 100 + 15, y - 715), 0, 360, (20, 15, 15), 9)
    if sweat:
        sweat_drop(wd, x + 125, y - 880); sweat_drop(wd, x - 130, y - 850); sweat_drop(wd, x + 140, y - 780)
    sl, sr = (x - 140, y - 615), (x + 140, y - 615)
    hl = hands[0] or (x - 195, y - 380)
    hr = hands[1] or (x + 195, y - 380)
    for sh, hd, b in ((sl, hl, -30), (sr, hr, 30)):
        e = elbow(sh, hd, b)
        wd.limb([sh, e, hd], 40, WHITE)
        wd.circ(hd[0], hd[1], 26, fill=SKIN_R)
        wd.circ(hd[0] + 8, hd[1] + 10, 7, fill=GOLD, w=3)
    if point:
        h = hl
        wd.limb([h, (h[0] + point[0], h[1] + point[1])], 10, SKIN_R)
    return {'hl': hl, 'hr': hr, 'head': (x, y - 910)}

# ---------------- props ----------------
def bill_file(wd, cx, cy, ang=0):
    for i in range(4, 0, -1):
        wd.rect((cx - 115 + i * 4, cy - 85 - i * 9, cx + 115 + i * 4, cy + 85 - i * 9), fill=(250, 250, 250), w=4)
    wd.rect((cx - 115, cy - 85, cx + 115, cy + 85), fill=(200, 40, 40), r=8)
    wd.rect((cx - 95, cy - 60, cx + 95, cy + 60), fill=WHITE, w=4, r=6)
    wd.text(cx, cy - 12, 'RA బిల్లు', 40, (40, 40, 40))
    wd.text(cx, cy + 42, '₹2 కోట్లు', 44, (200, 30, 30))

def paper(wd, cx, cy):
    wd.rect((cx - 70, cy - 85, cx + 70, cy + 85), fill=WHITE, w=5, r=6)
    for i in range(3):
        wd.line([(cx - 50, cy - 55 + i * 22), (cx + 50, cy - 55 + i * 22)], (170, 170, 190), 4, caps=False)
    wd.text(cx, cy + 10, 'గోడ', 34, (40, 40, 40))
    wd.text(cx, cy + 62, '10 మీ', 44, (210, 30, 30))

def cheque(wd, cx, cy):
    wd.rect((cx - 120, cy - 55, cx + 120, cy + 55), fill=(200, 238, 205), w=5, r=6)
    wd.text(cx - 50, cy - 8, 'చెక్కు', 34, (30, 90, 40))
    wd.text(cx, cy + 38, '₹2,00,00,000', 34, (30, 30, 30))

def shovel(wd, grip, tip):
    wd.line([grip, tip], (140, 90, 40), 14)
    dx, dy = tip[0] - grip[0], tip[1] - grip[1]
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; px, py = -uy, ux
    bx, by = tip
    pts = [(bx - px * 34, by - py * 34), (bx + px * 34, by + py * 34),
           (bx + ux * 60 + px * 26, by + uy * 60 + py * 26), (bx + ux * 80, by + uy * 80),
           (bx + ux * 60 - px * 26, by + uy * 60 - py * 26)]
    wd.poly(pts, fill=(160, 165, 175), w=5)
    wd.line([(grip[0] - px * 26, grip[1] - py * 26), (grip[0] + px * 26, grip[1] + py * 26)], (140, 90, 40), 14)

def wall(wd, x0, x1, top):
    wd.rect((x0, top, x1, FEET), fill=(190, 85, 60))
    bh = 38; bw = 76
    r = 0
    y = top
    while y < FEET - 2:
        wd.line([(x0, y), (x1, y)], (230, 215, 200), 4, caps=False)
        off = (bw / 2) if r % 2 else 0
        xx = x0 + off
        while xx < x1:
            if xx > x0: wd.line([(xx, y), (xx, min(FEET, y + bh))], (230, 215, 200), 4, caps=False)
            xx += bw
        y += bh; r += 1
    wd.rect((x0, top, x1, FEET), fill=None)

# ---------------- background ----------------
def background(with_wall=False):
    img = Image.new('RGB', (W * S, H * S))
    d = ImageDraw.Draw(img)
    hz = 1400
    for yy in range(0, hz * S, 4):
        u = yy / (hz * S)
        c = tuple(int(lerp(a, b, u)) for a, b in zip((95, 175, 235), (200, 232, 250)))
        d.rectangle([0, yy, W * S, yy + 4], fill=c)
    wd = Wd(img)
    # sun
    wd.circ(990, 820, 85, fill=(255, 225, 90), out=None)
    wd.circ(990, 820, 62, fill=(255, 240, 150), out=None)
    for cx, cy, sc in ((160, 900, 1.0), (640, 860, 0.8)):
        for dx, dy, r in ((0, 0, 50), (55, -20, 60), (115, 0, 48), (55, 20, 45)):
            wd.circ(cx + dx * sc, cy + dy * sc, r * sc, fill=WHITE, out=None)
    # building frame (left)
    for i in range(4):
        x = 20 + i * 95
        wd.rect((x, 1020, x + 28, hz), fill=(160, 160, 165), w=4)
    for j in range(5):
        y = 1020 + j * 95
        wd.rect((0, y, 330, y + 20), fill=(175, 175, 180), w=4)
    # crane
    wd.rect((880, 980, 915, hz), fill=None, out=(230, 170, 20), w=6)
    for k in range(0, 420, 35):
        wd.line([(880, 980 + k), (915, 1015 + k)], (230, 170, 20), 4, caps=False)
    wd.line([(560, 985), (1080, 985)], (230, 170, 20), 10, caps=False)
    wd.line([(650, 985), (650, 1080)], (90, 90, 90), 3, caps=False)
    wd.rect((630, 1080, 670, 1110), fill=(110, 110, 110), w=4)
    # ground
    wd.rect((0, hz, W, H), fill=(226, 190, 140), out=None)
    for i in range(12):
        x = i * 100
        wd.rect((x, hz - 60, x + 50, hz - 10), fill=(250, 120, 40) if i % 2 == 0 else WHITE, w=4)
    wd.line([(0, hz - 35), (W, hz - 35)], OUT, 4, caps=False)
    random.seed(3)
    for _ in range(40):
        x = random.uniform(0, W); y = random.uniform(hz + 30, H - 10)
        r = random.uniform(4, 10)
        wd.ell((x - r * 1.5, y - r, x + r * 1.5, y + r), fill=(200, 160, 115), out=None)
    # sand pile + bricks + cement bags in background
    wd.chord((700, 1340, 1000, 1560), 180, 360, fill=(215, 175, 120), w=5)
    for j in range(3):
        for i in range(4 - j):
            wd.rect((60 + i * 54 + j * 27, 1450 - j * 30, 112 + i * 54 + j * 27, 1478 - j * 30), fill=(190, 85, 60), w=3)
    if with_wall:
        wall(wd, 450, 820, 1470)
    return img

# ---------------- UI overlays (1x) ----------------
def header(d):
    draw_text(d, 40, 78, 'SAIRAM STUDIOS', 40, (255, 255, 255), 5, OUT)
    d.rounded_rectangle([40, 105, 1040, 205], radius=50, fill=(35, 30, 60), outline=(255, 200, 20), width=5)
    draw_text(d, 540, 178, 'అండర్‌గ్రౌండ్ కొలత', 66, (255, 210, 40), center=True)

def bubble(d, text, who, tail_x, size=62, big=False):
    col = (205, 40, 40) if who == 'రాజు' else (40, 100, 200)
    maxw = 880
    lines = wrap(text, size, maxw)
    lh = int(size * 1.45)
    top = 245
    h = len(lines) * lh + 70
    x0, x1 = 50, 1030
    bot = top + h
    tx = max(140, min(940, tail_x))
    d.polygon([(tx - 45, bot - 8), (tx + 45, bot - 8), (tail_x, bot + 110)], fill=WHITE, outline=OUT)
    d.line([(tx - 45, bot), (tail_x, bot + 110), (tx + 45, bot)], fill=OUT, width=7)
    d.rounded_rectangle([x0, top, x1, bot], radius=45, fill=WHITE, outline=OUT, width=7)
    d.polygon([(tx - 40, bot - 6), (tx + 40, bot - 6), (tail_x, bot + 98)], fill=WHITE)
    d.rounded_rectangle([x0 + 30, top - 34, x0 + 210, top + 30], radius=30, fill=col, outline=OUT, width=5)
    draw_text(d, x0 + 120, top + 16, who, 44, WHITE, center=True)
    y = top + 50 + size
    for ln in lines:
        draw_text(d, 540, y, ln, size, (30, 25, 25), center=True)
        y += lh

def sign_pop(d, cx, cy, text, size, scale, fill=(255, 255, 255), bg=(210, 30, 30)):
    if scale <= 0: return
    s = int(size * scale)
    w = tw(text, s) + 60 * scale
    hgt = s * 1.5
    d.rounded_rectangle([cx - w / 2, cy - hgt / 2, cx + w / 2, cy + hgt / 2], radius=int(20 * scale), fill=bg, outline=OUT, width=6)
    draw_text(d, cx, cy + s * 0.4, text, s, fill, center=True)

def pop_scale(t, t0, dur=0.35):
    u = (t - t0) / dur
    if u <= 0: return 0
    if u >= 1: return 1
    return 1 + 0.25 * math.sin(u * math.pi) * (1 - u) * 3 if u > 0.4 else u / 0.4 * 1.2

def talk_mouth(t, t0, t1, rest):
    if t0 <= t < t1:
        return 'talk' if int(t * 9) % 2 == 0 else 'o'
    return rest

def blink(t, phase=0):
    return 'blink' if ((t + phase) % 3.1) < 0.12 else None

def finish(img2x, cam=None):
    if cam:
        cx, cy, z = cam
        if z > 1.001:
            cw, ch = W * S / z, H * S / z
            x0 = max(0, min(W * S - cw, cx * S - cw / 2)); y0 = max(0, min(H * S - ch, cy * S - ch / 2))
            return img2x.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    return img2x.reduce(2)

# ---------------- scenes ----------------
BG = {}
def bg(kind):
    if kind not in BG: BG[kind] = background(kind == 'wall')
    return BG[kind].copy()

SC1 = 'సార్, ఈ నెల RA బిల్లు… జస్ట్ 2 కోట్లు మాత్రమే సార్!'
SC2 = 'రాజు గారు… బిల్లులో గోడ 10 మీటర్లు అని రాశారు. ఇది 3 మీటర్లు కూడా లేదు!'
SC3 = 'సార్… మిగతా 7 మీటర్లు అండర్‌గ్రౌండ్‌లో ఉంది సార్. కనపడదు, కానీ ఉంది!'
SC4a = 'సరే రాజు గారు. అండర్‌గ్రౌండ్ పనికి పేమెంట్ కూడా…'
SC4b = '…అండర్‌గ్రౌండ్‌లోనే!'

DUR = {1: 8.5, 2: 10.0, 3: 9.0, 4: 10.5, 5: 3.5}
TALK = {1: [(1.0, 4.2, 'raju')], 2: [(2.8, 6.8, 'babu')], 3: [(0.8, 4.8, 'raju')],
        4: [(0.3, 3.3, 'babu'), (5.05, 6.4, 'babu')]}

def scene1(t):
    img = bg('plain'); wd = Wd(img)
    bx = 300
    # raju walk in
    u = t / 1.8
    rx = lerp(1320, 760, ease(u)) if t < 1.8 else 760
    walking = t < 1.8
    bob = abs(math.sin(t * 11)) * 14 if walking else 0
    step = math.sin(t * 11) if walking else 0
    # file position
    fr = (rx - 60, FEET - 470 - bob)
    fb = (bx + 175, FEET - 470)
    if t < 1.9: fpos = fr; holder = 'raju'
    elif t < 2.6: fpos = (lerp(fr[0], fb[0], ease((t - 1.9) / 0.7)), lerp(fr[1], fb[1], ease((t - 1.9) / 0.7)) - math.sin(min(1, (t - 1.9) / 0.7) * math.pi) * 60); holder = 'move'
    else: fpos = fb; holder = 'babu'
    shocked = t >= 6.0
    jit = (math.sin(t * 60) * 4) if shocked else 0
    if holder == 'babu': fpos = (fpos[0] + jit, fpos[1])
    gdy = 34 * ease((t - 6.0) / 0.5)
    beyes = 'wide' if shocked else (blink(t) or 'normal')
    blook = (0.2, 1) if 2.6 <= t < 6.0 else ((0, 0) if shocked else (1, 0))
    bm = 'o' if shocked else 'smile'
    bh = (None, (fpos[0] - 110, fpos[1] + 25)) if holder != 'raju' else (None, None)
    if holder == 'babu':
        bh = ((fpos[0] - 200, fpos[1] + 30), (fpos[0] - 90, fpos[1] + 40))
    babu(wd, bx, FEET, mouth=bm, eyes=beyes, look=blook, gdy=gdy, hands=bh, sweat=t > 6.5, brow=10 if shocked else 0)
    rh = ((fpos[0] - 105, fpos[1] + 30), (fpos[0] + 105, fpos[1] + 30)) if holder == 'raju' else (None, None)
    rm = talk_mouth(t, 1.0, 5.6, 'grin')
    brow = (math.sin(t * 18) * 12) if 6.8 < t < 8.4 else 0
    if holder == 'raju':
        raju(wd, rx, FEET, mouth=rm, eyes=blink(t, 1) or 'sly', look=(-1, 0), hands=rh, bob=bob, step=step, brow=brow)
        bill_file(wd, *fpos)
    else:
        raju(wd, rx, FEET, mouth=rm, eyes=blink(t, 1) or 'sly', look=(-1, 0), hands=rh, brow=brow)
        bill_file(wd, *fpos)
        if holder == 'babu':
            for hd in bh: wd.circ(hd[0], hd[1], 21, fill=SKIN_B)
    out = finish(img); d = ImageDraw.Draw(out); header(d)
    if t >= 0.9: bubble(d, SC1, 'రాజు', int(rx))
    if shocked: sign_pop(d, 300, 700, '₹2 కోట్లా?!', 56, pop_scale(t, 6.1), bg=(255, 200, 20), fill=(30, 25, 25))
    return out

def tape(wd, x0, x1, y):
    if x1 <= x0 + 2: return
    wd.rect((x0, y - 14, x1, y + 14), fill=(255, 215, 40), w=4)
    k = x0 + 12
    while k < x1 - 4:
        wd.line([(k, y - 14), (k, y - 2)], OUT, 3, caps=False); k += 24

def scene2(t):
    img = bg('wall'); wd = Wd(img)
    bx = 210
    raju(wd, 990, FEET, mouth='o', eyes=blink(t, 2) or 'normal', look=(0.3, -1), brow=6)
    x1 = 455 + (820 - 455) * ease((t - 0.4) / 1.4)
    tape(wd, 455, x1, 1455)
    deadpan = t >= 2.6
    look = (0, 0) if deadpan else (1, 0.3)
    mouth = talk_mouth(t, 2.8, 9.3, 'flat' if deadpan else 'smile')
    eyes = (blink(t) or ('half' if deadpan else 'normal'))
    info = babu(wd, bx, FEET, mouth=mouth, eyes=eyes, look=look, hands=((bx - 120, FEET - 470), (440, 1462)))
    wd.rect((420, 1430, 470, 1482), fill=(255, 200, 20), r=8)
    wd.circ(445, 1456, 12, fill=(120, 120, 120), w=3)
    paper(wd, bx - 120, FEET - 570)
    wd.circ(bx - 120, FEET - 470, 21, fill=SKIN_B)
    out = finish(img); d = ImageDraw.Draw(out); header(d)
    if t >= 1.9: sign_pop(d, 637, 1355, '3 మీ', 78, pop_scale(t, 1.9))
    if t >= 2.7: bubble(d, SC2, 'బాబు', bx)
    return out

def scene3(t):
    img = bg('wall'); wd = Wd(img)
    bx, rx = 210, 935
    # cutaway
    cut = ease((t - 3.3) / 0.5)
    if cut > 0:
        ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); od = Wd(ov)
        a = int(255 * cut)
        od.rect((440, FEET, 830, H + 10), fill=(120, 80, 50, a), out=None)
        for yy in range(FEET + 10, H, 45):
            for xx in range(455, 820, 80):
                od.d.rectangle([(xx) * S, yy * S, (xx + 70) * S, (yy + 35) * S], outline=(255, 255, 255, int(a * 0.8)), width=6)
        img.paste(ov, (0, 0), ov)
        for i, (qx, ph) in enumerate(((500, 0), (640, 1.3), (775, 2.1))):
            qy = 1790 + math.sin(t * 5 + ph) * 18
            wd.text(qx, qy, '?', 70, (255, 230, 60), stroke=4)
        wd.text(637, 1885, '7 మీ ???', 64, WHITE, stroke=4)
    deadp = t > 6.7
    babu(wd, bx, FEET, mouth='flat' if deadp else 'o', eyes=blink(t) or ('half' if deadp else 'normal'),
         look=(1, 0) if deadp else (1, 0.6), hands=((bx - 120, FEET - 470), None))
    paper(wd, bx - 120, FEET - 570); wd.circ(bx - 120, FEET - 470, 21, fill=SKIN_B)
    brow = math.sin(t * 16) * 12 if 3.4 < t < 7.5 else 0
    raju(wd, rx, FEET, mouth=talk_mouth(t, 0.8, 6.4, 'grin'), eyes=blink(t, 0.7) or 'sly', look=(-1, 0.4),
         hands=((rx - 160, 1500), None), point=(-20, 55), brow=brow)
    z = 1 + 1.3 * ease((t - 0.3) / 0.6) - 1.3 * ease((t - 2.6) / 0.5)
    out = finish(img, (rx - 30, FEET - 740, z)); d = ImageDraw.Draw(out); header(d)
    if t >= 0.7: bubble(d, SC3, 'రాజు', rx if z < 1.05 else 760)
    return out

def scene4(t):
    img = bg('wall'); wd = Wd(img)
    hole = (430, 1810)
    walk = ease((t - 7.0) / 2.0)
    bx = lerp(210, -260, walk)
    walking = 7.0 < t < 9.0
    bob = abs(math.sin(t * 11)) * 14 if walking else 0
    step = math.sin(t * 11) if walking else 0
    # hole
    g = ease((t - 0.2) / 3.0); f = ease((t - 5.2) / 0.8)
    if g > 0 and f < 1:
        rxh, ryh = 100 * g * (1 - f), 36 * g * (1 - f)
        wd.ell((hole[0] - rxh, hole[1] - ryh, hole[0] + rxh, hole[1] + ryh), fill=(70, 45, 30), w=5)
    if g > 0:
        mh = 50 * g * (1 - f)
        wd.chord((560, 1790 - mh, 720, 1790 + mh), 180, 360, fill=(205, 160, 105), w=5)
    if f > 0:
        wd.chord((hole[0] - 110, 1810 - 55 * f, hole[0] + 110, 1810 + 55 * f), 180, 360, fill=(205, 160, 105), w=5)
    if t >= 6.0:
        s = min(1, (t - 6.0) / 0.3)
        wd.line([(hole[0], 1780), (hole[0], 1780 - 150 * s)], (140, 90, 40), 12)
        if s >= 1:
            wd.rect((hole[0] - 130, 1560, hole[0] + 130, 1660), fill=WHITE, r=10)
            wd.text(hole[0], 1600, 'పేమెంట్', 40, (200, 30, 30))
            wd.text(hole[0], 1648, 'ఇక్కడ ↓', 40, (30, 30, 30))
    # raju
    shocked = t >= 5.1
    raju(wd, 905, FEET, mouth='drop' if shocked else ('o' if t > 3.4 else 'grin'),
         eyes='wide' if shocked else (blink(t, 0.4) or 'sly'), look=(-1, 0.5), sweat=shocked,
         shake=math.sin(t * 70) * 5 if shocked else 0, brow=18 if shocked else 0,
         hands=(((905 - 130, 1250), (905 + 130, 1250)) if shocked else (None, None)))
    # babu
    if t < 3.4:
        p = ((t - 0.2) % 0.8) / 0.8 if t > 0.2 else 0
        dip = math.sin(p * math.pi)
        tip = (hole[0] - 10 + 30 * (1 - dip), lerp(1650, 1790, dip))
        grip = (bx + 40, FEET - 560 + dip * 60)
        shovel(wd, grip, tip)
        h1 = (lerp(grip[0], tip[0], 0.1), lerp(grip[1], tip[1], 0.1))
        h2 = (lerp(grip[0], tip[0], 0.45), lerp(grip[1], tip[1], 0.45))
        hands = (h1, h2)
        # dirt
        if t > 0.2 and p > 0.55:
            q = (p - 0.55) / 0.45
            for i in range(5):
                wd.circ(hole[0] + 60 + i * 30 * q + q * 80, 1720 - math.sin(q * math.pi) * (120 + i * 12), 10, fill=(150, 105, 65), out=None)
    else:
        shovel(wd, (560, 1560), (560, 1730))
        hands = (None, None)
    gdy = 0
    if 3.5 <= t < 4.7:
        hands = (None, (bx + 120, FEET - 830))
    shades = t >= 5.1
    mouth = talk_mouth(t, 0.3, 3.86, 'smile')
    mouth = talk_mouth(t, 5.1, 6.0, 'grin' if shades else mouth)
    babu(wd, bx, FEET, mouth=mouth, eyes=blink(t) or 'normal', look=(1, 0.5) if t < 5 else (0, 0),
         hands=hands, shades=shades, bob=bob, step=step)
    if 3.5 <= t < 4.7:
        cheque(wd, bx + 120, FEET - 880 + math.sin(t * 8) * 6)
    elif 4.7 <= t < 5.15:
        u = (t - 4.7) / 0.45
        cx = lerp(bx + 120, hole[0], u); cy = lerp(FEET - 880, hole[1] - 30, u * u)
        cheque(wd, cx, cy)
    if t >= 5.1:
        for i in range(5):
            a = t * 3 + i * 1.26
            sx = bx + math.cos(a) * 170; sy = FEET - 760 + math.sin(a) * 130
            r = 18 + 8 * math.sin(t * 10 + i)
            wd.poly([(sx, sy - r), (sx + r * 0.3, sy - r * 0.3), (sx + r, sy), (sx + r * 0.3, sy + r * 0.3),
                     (sx, sy + r), (sx - r * 0.3, sy + r * 0.3), (sx - r, sy), (sx - r * 0.3, sy - r * 0.3)],
                    fill=(255, 235, 80), w=3)
    out = finish(img); d = ImageDraw.Draw(out); header(d)
    if 0.2 <= t < 4.7: bubble(d, SC4a, 'బాబు', max(150, int(bx)))
    if t >= 5.0: bubble(d, SC4b, 'బాబు', max(150, int(bx)) if bx > 0 else 150, size=96)
    return out

_CAST = None
def cast():
    global _CAST
    if _CAST is None:
        img = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); wd = Wd(img)
        babu(wd, 330, FEET, mouth='grin', hands=(None, (330 + 150, FEET - 860)), shades=True)
        raju(wd, 760, FEET, mouth='grin', eyes='normal', hands=((760 - 220, FEET - 880), None))
        c = img.crop((0, 750 * S, W * S, (FEET + 10) * S))
        _CAST = c.resize((int(c.width * 0.33), int(c.height * 0.33)), Image.LANCZOS)
    return _CAST

def scene5(t):
    out = Image.new('RGB', (W, H)); d = ImageDraw.Draw(out)
    for yy in range(0, H, 4):
        u = yy / H
        c = tuple(int(lerp(a, b, u)) for a, b in zip((30, 25, 70), (230, 110, 40)))
        d.rectangle([0, yy, W, yy + 4], fill=c)
    random.seed(7)
    for i in range(60):
        x = random.uniform(0, W); sp = random.uniform(200, 500)
        y = (random.uniform(-H, 0) + t * sp) % H
        col = random.choice([(255, 210, 40), (255, 90, 90), (90, 200, 255), (140, 255, 140)])
        d.rectangle([x, y, x + 16, y + 26], fill=col)
    a = ease(t / 0.5)
    draw_text(d, 540, 520, 'SAIRAM', 150, (255, 210, 40), 8, OUT, center=True)
    draw_text(d, 540, 680, 'STUDIOS', 150, (255, 255, 255), 8, OUT, center=True)
    y = 880
    for ln in wrap('ప్రతి సైట్ ఇంజనీర్ ఈ కాంట్రాక్టర్‌ని కలిసే ఉంటాడు!', 72, 900):
        draw_text(d, 540, y, ln, 72, WHITE, 6, OUT, center=True); y += 105
    sign_pop(d, 540, y + 40, 'మీ ఇంజనీర్ ఫ్రెండ్‌ని ట్యాగ్ చేయండి!', 54, pop_scale(t, 0.6), bg=(255, 210, 40), fill=(30, 25, 25))
    c = cast()
    out.paste(c, ((W - c.width) // 2, H - c.height - 60), c)
    if a < 1:
        out = Image.blend(Image.new('RGB', (W, H)), out, a)
    return out

SCENES = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5}

def render(n):
    fn = SCENES[n]; dur = DUR[n]
    tmp = f'/home/claude/out/s{n}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                          '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for i in range(int(round(dur * FPS))):
        p.stdin.write(fn(i / FPS).convert('RGB').tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.rename(tmp, f'/home/claude/out/s{n}.mp4')
    return n

if __name__ == '__main__':
    os.makedirs('/home/claude/out', exist_ok=True)
    if sys.argv[1] == 'still':
        for spec in sys.argv[2:]:
            n, t = spec.split('@')
            SCENES[int(n)](float(t)).save(f'/home/claude/out/still_{n}_{t}.png')
    else:
        from multiprocessing import Pool
        with Pool(5) as pool:
            print(pool.map(render, [4, 1, 2, 3, 5]))
