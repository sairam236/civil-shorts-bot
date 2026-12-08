import sys
sys.path.insert(0, '/home/claude')
from cartoon import OUT, WHITE, GOLD, draw_eye, mouth_draw, elbow

SKIN_P = (214, 160, 120); HAIR = (30, 22, 20); KURTA = (50, 150, 110); TROU_P = (40, 50, 85)

def priya(wd, x, y, mouth='smile', eyes='normal', look=(0, 0), pose='idle', bob=0):
    y = y - bob
    # legs + shoes
    wd.rect((x - 46, y - 320, x - 8, y - 35), fill=TROU_P)
    wd.rect((x + 8, y - 320, x + 46, y - 35), fill=TROU_P)
    wd.ell((x - 70, y - 48, x - 4, y + 2), fill=(110, 60, 40))
    wd.ell((x + 4, y - 48, x + 70, y + 2), fill=(110, 60, 40))
    # ponytail + back hair (behind body)
    wd.ell((x + 40, y - 800, x + 112, y - 600), fill=HAIR)
    wd.ell((x - 90, y - 870, x + 90, y - 680), fill=HAIR)
    # kurta
    wd.poly([(x - 76, y - 640), (x + 76, y - 640), (x + 98, y - 285), (x - 98, y - 285)], fill=KURTA)
    wd.poly([(x - 28, y - 640), (x, y - 596), (x + 28, y - 640)], fill=WHITE, w=4)
    for k in range(3):
        wd.circ(x, y - 570 + k * 55, 6, fill=WHITE, w=3)
    # reflective vest stripes
    wd.rect((x - 84, y - 430, x + 84, y - 412), fill=(255, 150, 40), out=None)
    # ID card
    wd.line([(x - 26, y - 640), (x - 44, y - 560)], (40, 90, 200), 5, caps=False)
    wd.rect((x - 64, y - 562, x - 24, y - 508), fill=WHITE, w=4, r=4)
    wd.rect((x - 58, y - 555, x - 30, y - 538), fill=KURTA, out=None)
    # neck + head
    wd.rect((x - 20, y - 680, x + 20, y - 636), fill=SKIN_P, w=5)
    wd.ell((x - 92, y - 785, x - 66, y - 738), fill=SKIN_P)
    wd.ell((x + 66, y - 785, x + 92, y - 738), fill=SKIN_P)
    wd.circ(x - 82, y - 730, 7, fill=GOLD, w=2); wd.circ(x + 82, y - 730, 7, fill=GOLD, w=2)
    wd.ell((x - 80, y - 855, x + 80, y - 662), fill=SKIN_P)
    # side hair under helmet
    wd.chord((x - 84, y - 845, x - 40, y - 735), 90, 270, fill=HAIR, out=None)
    wd.chord((x + 40, y - 845, x + 84, y - 735), 270, 450, fill=HAIR, out=None)
    # white helmet
    wd.chord((x - 92, y - 920, x + 92, y - 740), 180, 360, fill=(250, 250, 250))
    wd.rect((x - 108, y - 836, x + 108, y - 816), fill=(250, 250, 250), r=10)
    wd.line([(x, y - 917), (x, y - 838)], (200, 200, 200), 8, caps=False)
    # brows, eyes, lashes, bindi, nose, mouth
    for sx in (-1, 1):
        wd.arc((x + sx * 34 - 22, y - 808, x + sx * 34 + 22, y - 786), 200, 340, OUT, 5)
        draw_eye(wd, x + sx * 34, y - 760, eyes, look, 19, SKIN_P)
        if eyes != 'blink':
            wd.line([(x + sx * 50, y - 776), (x + sx * 58, y - 784)], OUT, 4, caps=False)
    wd.circ(x, y - 800, 6, fill=(210, 30, 50), out=None)
    wd.arc((x - 10, y - 742, x + 10, y - 720), 20, 200, OUT, 4)
    mouth_draw(wd, x, y - 698, mouth, 0.85)
    # arms + notebook
    sl, sr = (x - 68, y - 620), (x + 68, y - 620)
    if pose == 'ask':
        hl, hr = (x - 40, y - 470), (x + 120, y - 760)
    else:
        hl, hr = (x - 40, y - 470), (x + 60, y - 450)
    for sh, hd, b in ((sl, hl, -30), (sr, hr, 30)):
        e = elbow(sh, hd, b)
        wd.limb([sh, e], 28, KURTA)
        wd.limb([e, hd], 20, SKIN_P)
    wd.rect((hl[0] - 50, hl[1] - 90, hl[0] + 50, hl[1] + 40), fill=WHITE, w=5, r=6)
    for k in range(4):
        wd.line([(hl[0] - 36, hl[1] - 62 + k * 24), (hl[0] + 36, hl[1] - 62 + k * 24)], (150, 170, 210), 3, caps=False)
    wd.circ(hl[0], hl[1], 19, fill=SKIN_P)
    wd.circ(hr[0], hr[1], 19, fill=SKIN_P)
    if pose != 'ask':
        wd.line([(hr[0] - 6, hr[1] - 6), (hr[0] - 40, hr[1] - 50)], (30, 60, 160), 7, caps=False)
