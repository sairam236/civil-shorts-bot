import math, os, sys, json, subprocess, wave, importlib.util
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude')
from cartoon import S, OUT, Wd, raju, babu, draw_text, wrap, tw, ease, lerp, WHITE, GOLD, BLUE as SHIRT
import tsay

W, H, FPS = 1920, 1080, 30
NAVY = (30, 35, 75); YEL = (255, 205, 30); RED = (210, 40, 40); GRN = (40, 150, 70); BLU = (40, 100, 200); INK = (35, 30, 30)
KIND = {'ok': ((225, 245, 225), GRN), 'no': ((250, 228, 228), RED), 'unit': ((255, 236, 200), NAVY),
        'info': ((235, 244, 255), NAVY), 'warn': ((255, 245, 210), NAVY)}
GAP, PRE, POST = 0.35, 0.6, 1.0
BX0, BY0, BX1, BY1 = 30, 100, 1290, 880

def load_spec(n):
    s = importlib.util.spec_from_file_location('sp', f'/home/claude/lspecs/p{n}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.SPEC

def sentences(t):
    import re as _re
    out = [x.strip() for x in _re.split(r'(?<=[.!?])\s+', t.strip()) if x.strip()]
    res = []
    for s_ in out:
        if res and len(res[-1]) < 25: res[-1] += ' ' + s_
        else: res.append(s_)
    return res

def lines_for(S):
    L = [('raju_q0', S['q0']), ('babu_a0', S['a0'])]
    L += [(f'babu_{i+1}', tp['text']) for i, tp in enumerate(S['topics'])]
    if 'q8' in S:
        L += [('raju_q8', S['q8']), ('babu_a8', S['a8'])]
    if 'recap' in S:
        L += [('babu_r', 'సారాంశం. ' + ' '.join(r.rstrip('.') + '.' for r in S['recap']))]
    return L

# ---------------- segments ----------------
def build_segments(S, vdir):
    segs = [('title', [('raju', 'raju_q0', S['q0']), ('babu', 'babu_a0', S['a0'])], None)]
    for i, tp in enumerate(S['topics']):
        segs.append(('topic', [('babu', f'babu_{i+1}', tp['text'])], tp))
    if 'q8' in S:
        segs.append(('gag', [('raju', 'raju_q8', S['q8']), ('babu', 'babu_a8', S['a8'])], None))
    if 'recap' in S:
        segs.append(('recap', [('babu', 'babu_r', 'సారాంశం. ' + ' '.join(r.rstrip('.') + '.' for r in S['recap']))], None))
    out = []
    for kind, clips, tp in segs:
        t = PRE; lst = []
        for who, name, text in clips:
            a = load_wav(f'{vdir}/{name}.wav'); d = len(a) / 44100
            lst.append(dict(who=who, st=t, du=d, a=a, rms=rms_track(a), caps=sentences(text)))
            t += d + GAP
        dur = round((t - GAP + POST) * FPS) / FPS
        out.append(dict(kind=kind, clips=lst, tp=tp, dur=dur))
    return out

def load_wav(p):
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    return x[::2] if w.getnchannels() == 2 else x

def rms_track(x):
    hop = 44100 // FPS; n = len(x) // hop
    r = np.array([np.sqrt(np.mean(x[k * hop:(k + 1) * hop] ** 2)) for k in range(n)]) if n else np.zeros(1)
    return r / (r.max() + 1e-9)

# ---------------- background & sprites ----------------
_BG = None
def bg():
    global _BG
    if _BG is None:
        img = Image.new('RGB', (W * S, H * S)); d = ImageDraw.Draw(img); hz = 760
        for yy in range(0, hz * S, 4):
            u = yy / (hz * S); c = tuple(int(lerp(a, b, u)) for a, b in zip((95, 175, 235), (200, 232, 250)))
            d.rectangle([0, yy, W * S, yy + 4], fill=c)
        wd = Wd(img)
        wd.circ(1800, 230, 70, fill=(255, 225, 90), out=None)
        for cx, cy in ((1450, 200), (1700, 330)):
            for dx, dy, r in ((0, 0, 45), (50, -18, 55), (105, 0, 44), (50, 18, 40)):
                wd.circ(cx + dx, cy + dy, r, fill=WHITE, out=None)
        for i in range(4):
            wd.rect((1330 + i * 150, 400, 1358 + i * 150, hz), fill=(160, 160, 165), w=4)
        for j in range(4):
            wd.rect((1310, 400 + j * 95, 1920, 420 + j * 95), fill=(175, 175, 180), w=4)
        wd.rect((0, hz, W, H), fill=(226, 190, 140), out=None)
        for i in range(20):
            x = i * 100; wd.rect((x, hz - 50, x + 50, hz - 10), fill=(250, 120, 40) if i % 2 == 0 else WHITE, w=4)
        _BG = img.reduce(2)
    return _BG

SC = 0.72
_SPR = {}
def sprite(key):
    if key not in _SPR:
        who, mouth, eyes, pose, extra = key
        c = Image.new('RGBA', (600 * S, 1720 * S), (0, 0, 0, 0)); wd = Wd(c); x, y = 300, 1700
        if who == 'babu':
            hands = (None, (x - 150, y - 930)) if pose == 'point' else (None, None)
            # point left (toward board): left hand up
            if pose == 'point': hands = ((x - 160, y - 920), None)
            babu(wd, x, y, mouth=mouth, eyes=eyes, look=(-0.6, -0.5) if pose == 'point' else (1, 0), hands=hands, shades=(extra == 'shades'))
        else:
            sh = extra == 'shock'
            raju(wd, x, y, mouth=mouth, eyes=eyes, look=(-1, 0.1), sweat=sh, brow=16 if sh else 0,
                 hands=((x - 130, y - 610), (x + 130, y - 610)) if sh else (None, None))
        c = c.crop((0, 700 * S, 600 * S, 1715 * S))
        _SPR[key] = c.resize((int(600 * SC), int(1015 * SC)), Image.LANCZOS)
    return _SPR[key]

# ---------------- drawing helpers ----------------
def row(d, x, y, w, h, kind, lab, val):
    bg_, fg = KIND[kind]
    pre = '✓ ' if kind == 'ok' else ('✗ ' if kind == 'no' else '')
    size = 46 if h >= 100 else 40
    while tw(pre + lab, size) + tw(val, size) > w - 80 and size > 28: size -= 2
    d.rounded_rectangle([x, y, x + w, y + h], radius=18, fill=bg_, outline=OUT, width=4)
    draw_text(d, x + 24, y + h / 2 + size * 0.35, pre + lab, size, fg)
    if val:
        draw_text(d, x + w - 24 - tw(val, size), y + h / 2 + size * 0.35, val, size, RED if kind != 'ok' else NAVY)

def reveal(p, k, n, a=0.05, b=0.85):
    return p >= a + (b - a) * k / max(1, n)

def board(d, S, title, clause, idx, K):
    d.rounded_rectangle([BX0, BY0, BX1, BY1], radius=34, fill=(252, 252, 246), outline=OUT, width=7)
    d.rounded_rectangle([BX0, BY0, BX1, BY0 + 85], radius=34, fill=NAVY, outline=OUT, width=7)
    d.rectangle([BX0 + 7, BY0 + 50, BX1 - 7, BY0 + 80], fill=NAVY)
    size = 54
    while tw(title, size) > 1150: size -= 3
    draw_text(d, (BX0 + BX1) / 2, BY0 + 62, title, size, YEL, center=True)
    if clause:
        draw_text(d, BX1 - 25 - tw(clause, 30), BY1 - 22, clause, 30, (120, 120, 140))
    for k in range(K):
        cx = BX0 + 40 + k * 26
        d.ellipse([cx - 8, BY1 - 40, cx + 8, BY1 - 24], fill=(YEL if k + 1 == idx else (200, 200, 205)), outline=OUT, width=2)

def slide_title(d, S, p, t):
    if S.get('series'):
        draw_text(d, 660, 300, 'IS 1200', 150, (200, 90, 30), 7, OUT, center=True)
        draw_text(d, 660, 430, S['series'], 66, NAVY, center=True)
        draw_text(d, 660, 540, 'మెథడ్ ఆఫ్ మెజర్‌మెంట్ – పూర్తి వివరణ', 54, (90, 90, 110), center=True)
        draw_text(d, 660, 680, 'బాబు సార్ & రాజు గారు', 60, (40, 100, 200), center=True)
        draw_text(d, 660, 800, 'SAIRAM STUDIOS', 48, NAVY, center=True)
        return
    col = S.get('col', (200, 90, 30)); big = S['big']; size = 120
    while tw(big, size) > 1100: size -= 6
    draw_text(d, 660, 330, big, size, col, 6, OUT, center=True)
    draw_text(d, 660, 450, 'కొలత విధానం – పూర్తి వివరణ', 70, NAVY, center=True)
    d.ellipse([530, 500, 790, 760], fill=NAVY, outline=OUT, width=6)
    d.ellipse([546, 516, 774, 744], outline=YEL, width=5)
    draw_text(d, 660, 600, 'IS 1200', 48, YEL, center=True)
    draw_text(d, 660, 700, f"పార్ట్ {S['n']}", 64, WHITE, center=True)
    draw_text(d, 660, 830, f"Method of Measurement – {S['name_en']}  ({S['year']})", 34, (90, 90, 110), center=True)

def slide_topic(d, tp, p, t):
    rows = tp['rows']; note = tp.get('note'); n = len(rows) + (1 if note else 0)
    avail = 640 - (70 if note else 0); gap = 18
    h = min(120, (avail - gap * (len(rows) - 1)) / max(1, len(rows)))
    y0 = 210
    for k, r in enumerate(rows):
        if not reveal(p, k, n): continue
        kind = r[2]
        if kind == 'eq':
            size = 58
            while tw(r[0], size) > 1150: size -= 3
            draw_text(d, 660, y0 + k * (h + gap) + h / 2 + size * 0.35, r[0], size, NAVY, center=True)
        elif kind == 'res':
            d.rounded_rectangle([260, y0 + k * (h + gap), 1060, y0 + k * (h + gap) + h], radius=24, fill=RED, outline=OUT, width=6)
            size = 60
            while tw(r[0], size) > 760: size -= 3
            draw_text(d, 660, y0 + k * (h + gap) + h / 2 + size * 0.35, r[0], size, WHITE, center=True)
        else:
            row(d, 70, y0 + k * (h + gap), 1180, h, kind, r[0], r[1])
    if note and reveal(p, len(rows), n):
        draw_text(d, 660, y0 + len(rows) * (h + gap) + 45, note, 42, RED, center=True)

def slide_gag(d, S, p, t):
    l1, l2, l3 = S['out']
    s1 = 76
    while tw(l1, s1) > 1150: s1 -= 4
    draw_text(d, 660, 320, l1, s1, (200, 90, 30), center=True)
    if p > 0.3:
        draw_text(d, 660, 460, l2, 110, RED, center=True)
        s3 = 60
        while tw(l3, s3) > 1150: s3 -= 4
        draw_text(d, 660, 570, l3, s3, NAVY, center=True)
    if p > 0.75:
        s = 1 + 0.06 * math.sin(t * 7); w2, h2 = 320 * s, 66 * s
        d.rounded_rectangle([660 - w2, 720 - h2, 660 + w2, 720 + h2], radius=int(40 * s), fill=RED, outline=OUT, width=6)
        draw_text(d, 660, 720 + 24 * s, 'SUBSCRIBE', int(66 * s), WHITE, center=True)

def slide_recap(d, S, p, t):
    items = S['recap']; n = len(items)
    h = min(84, 620 / n - 10)
    for k, it in enumerate(items):
        if not reveal(p, k, n, 0.08, 0.9): continue
        y = 210 + k * (h + 10)
        d.rounded_rectangle([70, y, 1250, y + h], radius=16, fill=(235, 244, 255) if k % 2 == 0 else (255, 245, 210), outline=OUT, width=3)
        size = 38
        while tw(it, size) > 1100 and size > 26: size -= 2
        draw_text(d, 95, y + h / 2 + size * 0.35, f'{k + 1}. ' + it, size, NAVY)

def caption(d, who, txt):
    col = RED if who == 'raju' else BLUE_
    name = 'రాజు' if who == 'raju' else 'బాబు సార్'
    x0, y0, x1, y1 = 30, 905, 1290, 1068
    d.rounded_rectangle([x0, y0, x1, y1], radius=30, fill=WHITE, outline=OUT, width=6)
    d.rounded_rectangle([x0 + 24, y0 - 26, x0 + 24 + tw(name, 36) + 46, y0 + 26], radius=24, fill=col, outline=OUT, width=4)
    draw_text(d, x0 + 47, y0 + 13, name, 36, WHITE)
    size = 46; lines = wrap(txt, size, 1180)
    while len(lines) > 2 and size > 30:
        size -= 2; lines = wrap(txt, size, 1180)
    lh = int(size * 1.42)
    y = (y0 + y1) / 2 + 8 - len(lines) * lh / 2 + size * 0.95
    for ln in lines[:3]:
        draw_text(d, (x0 + x1) / 2, y, ln, size, INK, center=True); y += lh
BLUE_ = (40, 100, 200)

def header(d, S):
    draw_text(d, 30, 62, 'SAIRAM STUDIOS', 36, WHITE, 5, OUT)
    txt = f"IS 1200 పార్ట్ {S['n']} – {S['name_te']}" if S['n'] < 29 and S['n'] > 0 else 'IS 1200 – పార్ట్ 1 నుంచి 28 వరకు'
    size = 44
    while tw(txt, size) > 900: size -= 2
    w = tw(txt, size)
    d.rounded_rectangle([960 - w / 2 - 30, 14, 960 + w / 2 + 30, 82], radius=34, fill=NAVY, outline=YEL, width=4)
    draw_text(d, 960, 64, txt, size, YEL, center=True)
    draw_text(d, 1890 - tw('బాబు సార్ క్లాస్', 40), 64, 'బాబు సార్ క్లాస్', 40, YEL, 5, OUT)

def frame(S, segs, i, t):
    seg = segs[i]; clips = seg['clips']
    s0 = clips[0]['st']; s1 = clips[-1]['st'] + clips[-1]['du']
    p = max(0, min(1, (t - s0) / max(0.1, s1 - s0)))
    out = bg().copy(); d = ImageDraw.Draw(out)
    header(d, S)
    K = len(S['topics'])
    if seg['kind'] == 'title':
        board(d, S, S.get('title0') or f"IS 1200 (పార్ట్ {S['n']}) : {S['year']}", '', 0, K); slide_title(d, S, p, t)
    elif seg['kind'] == 'topic':
        tp = seg['tp']; board(d, S, f"{i}. {tp['title']}", tp.get('clause', ''), i, K); slide_topic(d, tp, p, t)
    elif seg['kind'] == 'gag':
        board(d, S, S.get('gag_title', 'రాజు గారి ఐడియా…'), '', 0, K); slide_gag(d, S, p, t)
    else:
        board(d, S, 'సారాంశం – గుర్తుంచుకోండి', '', 0, K); slide_recap(d, S, p, t)
    cur = clips[0]
    for c in clips:
        if t >= c['st'] - GAP / 2: cur = c
    fi = int((t - cur['st']) * FPS); r = cur['rms'][fi] if 0 <= fi < len(cur['rms']) else 0
    who = cur['who']
    blink = (t % 3.3) < 0.12; blink2 = ((t + 1.4) % 3.7) < 0.12
    bm = ('talk' if r > 0.35 else ('o' if r > 0.12 else 'smile')) if who == 'babu' else 'smile'
    bk = ('babu', bm, 'blink' if blink else 'normal', 'point' if who == 'babu' else 'idle', 'shades' if seg['kind'] == 'gag' and who == 'babu' else '')
    shock = seg['kind'] == 'gag' and who == 'babu'
    if who == 'raju':
        rk = ('raju', 'talk' if r > 0.35 else ('o' if r > 0.12 else 'grin'), 'blink' if blink2 else 'normal', '', '')
    elif shock:
        rk = ('raju', 'drop', 'wide', '', 'shock')
    else:
        rk = ('raju', 'smile', 'blink' if blink2 else 'normal', '', '')
    bs = sprite(bk); rs = sprite(rk)
    bob = int(abs(math.sin(t * 2.2)) * 5)
    out.paste(bs, (1235, H - bs.height - 6 - (bob if who == 'babu' else 0)), bs)
    jit = int(math.sin(t * 60) * 4) if shock else 0
    out.paste(rs, (1520 + jit, H - rs.height - 6 - (bob if who == 'raju' else 0)), rs)
    caps = cur['caps']; lens = np.cumsum([len(s_) for s_ in caps]); q = max(0, min(1, (t - cur['st']) / cur['du']))
    k = min(int(np.searchsorted(lens, q * lens[-1], side='right')), len(caps) - 1)
    caption(d, who, caps[k])
    u = ease(t / 0.35)
    if u < 1: out = Image.blend(bg(), out, u)
    return out

# ---------------- voice post-processing ----------------
def repost(ns):
    sys.path.insert(0, '/home/claude'); import make_part
    BL = make_part.B.replace('atempo=1.12', 'atempo=1.0')
    RL = make_part.R.replace('atempo=1.25', 'atempo=1.12')
    for n in ns:
        dd = f'/home/claude/lv/{n}'
        for f in os.listdir(dd):
            if f.endswith('_raw.wav'):
                nm = f[:-8]; flt = RL if nm.startswith('raju') else BL
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{dd}/{f}', '-af', flt, '-ar', '44100', f'{dd}/{nm}.wav'], check=True)
        SP = load_spec(n); segs = build_segments(SP, dd)
        print(n, 'duration', round(sum(s_['dur'] for s_ in segs), 1), flush=True)

# ---------------- render ----------------
def render_seg(args):
    n, i = args
    S = load_spec(n); segs = build_segments(S, f'/home/claude/lv/{n}')
    tmp = f'/home/claude/lo/{n}/e{i:02d}.tmp.mp4'
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for k in range(int(round(segs[i]['dur'] * FPS))):
        pr.stdin.write(frame(S, segs, i, k / FPS).tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.rename(tmp, f'/home/claude/lo/{n}/e{i:02d}.mp4')
    return (n, i)

def audio(n):
    S = load_spec(n); segs = build_segments(S, f'/home/claude/lv/{n}')
    SR = 44100; T = sum(s['dur'] for s in segs); N = int(T * SR); mix = np.zeros(N + SR)
    def add(s_, t, g=1.0):
        j = int(t * SR); s_ = s_[:len(mix) - j]; mix[j:j + len(s_)] += s_ * g
    def tt(d_): return np.arange(int(d_ * SR)) / SR
    def tone(f, d_, r):
        x = tt(d_); return np.sin(2 * np.pi * f * x) * np.exp(-x / r) * np.minimum(1, x / 0.005)
    notes = [261.63, 329.63, 392.0, 523.25, 392.0, 329.63]; beat = 0.42; t = 0; k = 0; prog = [1, 0.8909, 0.7491, 0.8409]
    while t < T - 0.5:
        bar = int(t / (beat * 8)) % 4
        add(tone(notes[k % 6] * prog[bar], 0.5, 0.15), t, 0.035)
        if k % 4 == 0: add(tone(65.41 * 2 * prog[bar], 0.8, 0.3), t, 0.06)
        t += beat; k += 1
    rng = np.random.default_rng(n); off = 0
    for sg in segs:
        nz = rng.uniform(-1, 1, int(0.35 * SR)); e = np.sin(np.pi * tt(0.35) / 0.35) ** 2
        add(np.convolve(nz, np.ones(10) / 10, 'same') * e, off, 0.2)
        for c in sg['clips']: add(c['a'], off + c['st'], 1.5)
        off += sg['dur']
    mix = mix[:N]; fo = int(0.5 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
    mix = mix / np.abs(mix).max() * 0.89
    pcm = (mix * 32767).astype(np.int16); stv = np.repeat(pcm[:, None], 2, 1)
    w = wave.open(f'/home/claude/lo/{n}/audio.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(stv.tobytes()); w.close()
    return T

def assemble(n):
    S = load_spec(n); segs = build_segments(S, f'/home/claude/lv/{n}'); o = f'/home/claude/lo/{n}'
    T = audio(n)
    open(f'{o}/list.txt', 'w').write(''.join(f"file 'e{i:02d}.mp4'\n" for i in range(len(segs))))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{o}/list.txt', '-c', 'copy', f'{o}/v.mp4'], check=True)
    name = f"IS1200_Part{n:02d}_{S['file']}_Detailed_16x9.mp4" if 0 < n < 29 else f"IS1200_{S['file']}_16x9.mp4"
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{o}/v.mp4', '-i', f'{o}/audio.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-shortest', '-movflags', '+faststart', f'{o}/{name}'], check=True)
    return name, T

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'tts':
        ns = [int(x) for x in sys.argv[2:]]; jobs = []
        for n in ns:
            SP = load_spec(n); os.makedirs(f'/home/claude/lv/{n}', exist_ok=True)
            L = [(k, tsay.say(v)) for k, v in lines_for(SP)]
            dd = f'/home/claude/lv/{n}'
            prev = dict(json.load(open(f'{dd}/lines.json'))) if os.path.exists(f'{dd}/lines.json') else {}
            todo = [(k, v) for k, v in L if prev.get(k) != v or not os.path.exists(f'{dd}/{k}_raw.wav')]
            json.dump(L, open(f'{dd}/lines.json', 'w'), ensure_ascii=False)
            json.dump(todo, open(f'{dd}/todo.json', 'w'), ensure_ascii=False)
            print(n, 'lines to voice:', len(todo), flush=True)
            if todo: jobs.append(f'{dd}/todo.json:{dd}')
        if jobs: subprocess.run(['python3', '/home/claude/voices_gen.py'] + jobs, check=True, stderr=subprocess.DEVNULL)
        repost(ns)
    elif cmd == 'repost':
        repost([int(x) for x in sys.argv[2:]])
    elif cmd == 'DUMMY':
        for n in []:
            dd = f'/home/claude/lv/{n}'
            for f in os.listdir(dd):
                if f.endswith('_raw.wav'):
                    nm = f[:-8]; flt = make_part.R if nm.startswith('raju') else make_part.B
                    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{dd}/{f}', '-af', flt, '-ar', '44100', f'{dd}/{nm}.wav'], check=True)
            SP = load_spec(n); segs = build_segments(SP, dd)
            print(n, 'duration', round(sum(s['dur'] for s in segs), 1), flush=True)
    elif cmd == 'render':
        ns = [int(x) for x in sys.argv[2:]]; jobs = []
        for n in ns:
            os.makedirs(f'/home/claude/lo/{n}', exist_ok=True)
            SP = load_spec(n); segs = build_segments(SP, f'/home/claude/lv/{n}')
            jobs += [(n, i) for i in range(len(segs)) if not os.path.exists(f'/home/claude/lo/{n}/e{i:02d}.mp4')]
        jobs.sort(key=lambda j: -1)
        from multiprocessing import Pool
        with Pool(6) as pool:
            for r in pool.imap_unordered(render_seg, jobs): pass
        for n in ns: print(assemble(n), flush=True)
    elif cmd == 'still':
        n = int(sys.argv[2]); SP = load_spec(n); segs = build_segments(SP, f'/home/claude/lv/{n}')
        os.makedirs(f'/home/claude/lo/{n}', exist_ok=True)
        for spec in sys.argv[3:]:
            i, t = spec.split('@'); frame(SP, segs, int(i), float(t)).save(f'/home/claude/lo/{n}/st_{i}_{t}.png')
