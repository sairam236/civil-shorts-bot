import math, os, sys, json, subprocess, importlib.util
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude')
from cartoon import S, OUT, Wd, babu, draw_text, wrap, tw, ease, WHITE, background
from chars2 import priya
import hsay as tsay
def sentences(t):
    import re as _re
    out = [x.strip() for x in _re.split(r'(?<=[.!?।])\s+', t.strip()) if x.strip()]
    res = []
    for s_ in out:
        if res and len(res[-1]) < 25: res[-1] += ' ' + s_
        else: res.append(s_)
    return res
from long_render import load_wav, rms_track, KIND, NAVY, YEL, RED, GRN, BLU, INK

W, H, FPS = 1080, 1920, 30
GAP, PRE, POST = 0.35, 0.5, 0.9
TEAL = (20, 130, 110)

def load_spec(n):
    s = importlib.util.spec_from_file_location('sp', f'/home/claude/qspecs_hi/q{n}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.SPEC

def lines_for(S):
    L = [('jr_q0', S['q0']), ('sr_a0', S['a0'])]
    L += [(f'sr_{i+1}', tp['text']) for i, tp in enumerate(S['topics'])]
    L += [('jr_end', S['jr_end']), ('sr_end', S['sr_end'])]
    return L

def build_segments(S, vdir):
    segs = [('title', [('jr', 'jr_q0', S['q0']), ('sr', 'sr_a0', S['a0'])], None)]
    for i, tp in enumerate(S['topics']):
        segs.append(('topic', [('sr', f'sr_{i+1}', tp['text'])], tp))
    segs.append(('end', [('jr', 'jr_end', S['jr_end']), ('sr', 'sr_end', S['sr_end'])], None))
    out = []
    for kind, clips, tp in segs:
        t = PRE; lst = []
        for who, name, text in clips:
            a = load_wav(f'{vdir}/{name}.wav'); d = len(a) / 44100
            lst.append(dict(who=who, st=t, du=d, a=a, rms=rms_track(a), caps=sentences(text)))
            t += d + GAP
        out.append(dict(kind=kind, clips=lst, tp=tp, dur=round((t - GAP + POST) * FPS) / FPS))
    return out

_BG = None
def bg():
    global _BG
    if _BG is None: _BG = background(False).reduce(2)
    return _BG

SC = 0.66
_SPR = {}
def sprite(key):
    if key not in _SPR:
        who, mouth, eyes, pose = key
        c = Image.new('RGBA', (600 * S, 1720 * S), (0, 0, 0, 0)); wd = Wd(c); x, y = 300, 1700
        if who == 'sr':
            hands = (None, (x + 150, y - 930)) if pose == 'point' else (None, None)
            babu(wd, x, y, mouth=mouth, eyes=eyes, look=(0.5, -0.6) if pose == 'point' else (1, 0), hands=hands)
        else:
            priya(wd, x, y, mouth=mouth, eyes=eyes, look=(-1, 0), pose=pose)
        c = c.crop((0, 700 * S, 600 * S, 1715 * S))
        _SPR[key] = c.resize((int(600 * SC), int(1015 * SC)), Image.LANCZOS)
    return _SPR[key]

BX0, BY0, BX1, BY1 = 25, 105, 1055, 1010

def row(d, x, y, w, h, kind, lab, val):
    bg_, fg = KIND[kind]
    pre = '✓ ' if kind == 'ok' else ('✗ ' if kind == 'no' else '')
    size = 44 if h >= 110 else 38
    if val:
        while (tw(pre + lab, size) + tw(val, size) > w - 60) and size > 26: size -= 2
        if tw(pre + lab, size) + tw(val, size) > w - 60:
            # two-line row
            d.rounded_rectangle([x, y, x + w, y + h], radius=18, fill=bg_, outline=OUT, width=4)
            draw_text(d, x + 22, y + h * 0.42, pre + lab, size, fg)
            draw_text(d, x + w - 22 - tw(val, size), y + h * 0.85, val, size, RED if kind != 'ok' else NAVY)
            return
    else:
        while tw(pre + lab, size) > w - 50 and size > 26: size -= 2
    d.rounded_rectangle([x, y, x + w, y + h], radius=18, fill=bg_, outline=OUT, width=4)
    draw_text(d, x + 22, y + h / 2 + size * 0.35, pre + lab, size, fg)
    if val:
        draw_text(d, x + w - 22 - tw(val, size), y + h / 2 + size * 0.35, val, size, RED if kind != 'ok' else NAVY)

def reveal(p, k, n, a=0.05, b=0.85):
    return p >= a + (b - a) * k / max(1, n)

def board(d, title, idx, K, ref=''):
    d.rounded_rectangle([BX0, BY0, BX1, BY1], radius=34, fill=(252, 252, 246), outline=OUT, width=7)
    d.rounded_rectangle([BX0, BY0, BX1, BY0 + 92], radius=34, fill=NAVY, outline=OUT, width=7)
    d.rectangle([BX0 + 7, BY0 + 55, BX1 - 7, BY0 + 87], fill=NAVY)
    size = 54
    while tw(title, size) > 960: size -= 3
    draw_text(d, 540, BY0 + 66, title, size, YEL, center=True)
    if ref: draw_text(d, BX1 - 25 - tw(ref, 30), BY1 - 22, ref, 30, (120, 120, 140))
    for k in range(K):
        cx = BX0 + 40 + k * 30
        d.ellipse([cx - 9, BY1 - 42, cx + 9, BY1 - 24], fill=(YEL if k + 1 == idx else (200, 200, 205)), outline=OUT, width=2)

def slide_title(d, S, p, t):
    draw_text(d, 540, 290, S.get('kicker', f"BOQ ఐటమ్ #{S['n']}"), 56, TEAL, center=True)
    it = S['item']; size = 104
    lines = wrap(it, size, 960)
    while len(lines) > 2 and size > 60: size -= 6; lines = wrap(it, size, 960)
    y = 440
    for ln in lines:
        draw_text(d, 540, y, ln, size, S.get('col', (200, 90, 30)), 6, OUT, center=True); y += size * 1.25
    en = S['en']; s2 = 42
    while tw(en, s2) > 960: s2 -= 2
    draw_text(d, 540, y + 20, en, s2, (90, 90, 110), center=True)
    d.rounded_rectangle([250, y + 70, 830, y + 160], radius=45, fill=NAVY, outline=YEL, width=5)
    draw_text(d, 540, y + 133, S['ref'], 46, YEL, center=True)
    d.rounded_rectangle([170, y + 200, 910, y + 300], radius=24, fill=(225, 245, 238), outline=OUT, width=4)
    draw_text(d, 540, y + 268, 'सीनियर QS → जूनियर QS गाइड', 48, TEAL, center=True)

def slide_topic(d, tp, p, t):
    rows = tp['rows']; n = len(rows) + (1 if tp.get('note') else 0)
    avail = 720 - (90 if tp.get('note') else 0); gap = 20
    h = min(135, (avail - gap * (len(rows) - 1)) / max(1, len(rows)))
    y0 = 225
    for k, r in enumerate(rows):
        if not reveal(p, k, n): continue
        yy = y0 + k * (h + gap); kind = r[2]
        if kind in ('eq', 'res') and r[1]:
            r = (f"{r[0]}: {r[1]}", '', kind)
        if kind == 'eq':
            size = 54
            while tw(r[0], size) > 960: size -= 3
            draw_text(d, 540, yy + h / 2 + size * 0.35, r[0], size, NAVY, center=True)
        elif kind == 'res':
            d.rounded_rectangle([120, yy, 960, yy + h], radius=24, fill=RED, outline=OUT, width=6)
            size = 58
            while tw(r[0], size) > 800: size -= 3
            draw_text(d, 540, yy + h / 2 + size * 0.35, r[0], size, WHITE, center=True)
        else:
            row(d, 55, yy, 970, h, kind, r[0], r[1])
    if tp.get('note') and reveal(p, len(rows), n):
        lines = wrap(tp['note'], 40, 960)
        yy = y0 + len(rows) * (h + gap) + 40
        for ln in lines[:2]:
            draw_text(d, 540, yy, ln, 40, RED, center=True); yy += 54

def slide_end(d, S, p, t):
    items = S['recap']; n = len(items)
    draw_text(d, 540, 262, 'याद रखें', 56, TEAL, center=True)
    for k, it in enumerate(items):
        if not reveal(p, k, n, 0.03, 0.5): continue
        y = 300 + k * 112
        d.rounded_rectangle([55, y, 1025, y + 98], radius=18, fill=(235, 244, 255) if k % 2 == 0 else (255, 245, 210), outline=OUT, width=4)
        size = 42
        while tw(it, size) > 900 and size > 28: size -= 2
        draw_text(d, 80, y + 49 + size * 0.35, f'{k + 1}. ' + it, size, NAVY)
    if p > 0.65:
        s = 1 + 0.06 * math.sin(t * 7); w2, h2 = 300 * s, 62 * s; cy = 300 + n * 112 + 60
        d.rounded_rectangle([540 - w2, cy - h2, 540 + w2, cy + h2], radius=int(40 * s), fill=RED, outline=OUT, width=6)
        draw_text(d, 540, cy + 22 * s, 'SUBSCRIBE', int(62 * s), WHITE, center=True)

def caption(d, who, txt):
    col = BLU if who == 'sr' else TEAL
    name = 'सीनियर QS बाबू' if who == 'sr' else 'जूनियर QS प्रिया'
    x0, y0, x1, y1 = 25, 1040, 1055, 1225
    tx = 220 if who == 'sr' else 830
    d.polygon([(tx - 36, y1 - 6), (tx + 36, y1 - 6), (tx, y1 + 60)], fill=WHITE, outline=OUT)
    d.rounded_rectangle([x0, y0, x1, y1], radius=32, fill=WHITE, outline=OUT, width=6)
    d.polygon([(tx - 30, y1 - 4), (tx + 30, y1 - 4), (tx, y1 + 52)], fill=WHITE)
    d.line([(tx - 34, y1), (tx, y1 + 58), (tx + 34, y1)], fill=OUT, width=6)
    d.rounded_rectangle([x0 + 24, y0 - 28, x0 + 24 + tw(name, 36) + 46, y0 + 26], radius=26, fill=col, outline=OUT, width=4)
    draw_text(d, x0 + 47, y0 + 12, name, 36, WHITE)
    size = 46; lines = wrap(txt, size, 960)
    while len(lines) > 3 and size > 30: size -= 2; lines = wrap(txt, size, 960)
    lh = int(size * 1.4)
    y = (y0 + y1) / 2 + 10 - len(lines) * lh / 2 + size * 0.95
    for ln in lines[:3]:
        draw_text(d, 540, y, ln, size, INK, center=True); y += lh

def header(d, S):
    draw_text(d, 25, 62, 'SAIRAM STUDIOS', 36, WHITE, 5, OUT)
    txt = S.get('series_tag', 'QS गाइड')
    draw_text(d, 1055 - tw(txt, 46), 66, txt, 46, YEL, 5, OUT)

def frame(S, segs, i, t):
    seg = segs[i]; clips = seg['clips']
    s0 = clips[0]['st']; s1 = clips[-1]['st'] + clips[-1]['du']
    p = max(0, min(1, (t - s0) / max(0.1, s1 - s0)))
    out = bg().copy(); d = ImageDraw.Draw(out); header(d, S)
    K = len(S['topics'])
    if seg['kind'] == 'title':
        board(d, S['en_short'], 0, K); slide_title(d, S, p, t)
    elif seg['kind'] == 'topic':
        tp = seg['tp']; board(d, f"{i}. {tp['title']}", i, K, S['ref'] if tp.get('ref', True) else ''); slide_topic(d, tp, p, t)
    else:
        board(d, 'सारांश', 0, K); slide_end(d, S, p, t)
    cur = clips[0]
    for c in clips:
        if t >= c['st'] - GAP / 2: cur = c
    fi = int((t - cur['st']) * FPS); r = cur['rms'][fi] if 0 <= fi < len(cur['rms']) else 0
    who = cur['who']
    talk = 'talk' if r > 0.35 else ('o' if r > 0.12 else None)
    blink = (t % 3.3) < 0.12; blink2 = ((t + 1.4) % 3.7) < 0.12
    sk = ('sr', (talk or 'smile') if who == 'sr' else 'smile', 'blink' if blink else 'normal', 'point' if who == 'sr' else 'idle')
    jk = ('jr', (talk or 'smile') if who == 'jr' else 'smile', 'blink' if blink2 else 'normal', 'ask' if (who == 'jr' and seg['kind'] == 'title') else 'idle')
    ss = sprite(sk); js = sprite(jk)
    bob = int(abs(math.sin(t * 2.2)) * 5)
    out.paste(ss, (20, H - ss.height - 6 - (bob if who == 'sr' else 0)), ss)
    out.paste(js, (W - js.width - 10, H - js.height - 6 - (bob if who == 'jr' else 0)), js)
    caps = cur['caps']; lens = np.cumsum([len(s_) for s_ in caps]); q = max(0, min(1, (t - cur['st']) / cur['du']))
    k = min(int(np.searchsorted(lens, q * lens[-1], side='right')), len(caps) - 1)
    caption(d, who, caps[k])
    u = ease(t / 0.3)
    if u < 1: out = Image.blend(bg(), out, u)
    return out

def render_seg(args):
    n, i = args
    S = load_spec(n); segs = build_segments(S, f'/home/claude/qv_hi/{n}')
    tmp = f'/home/claude/qo_hi/{n}/e{i:02d}.tmp.mp4'
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for k in range(int(round(segs[i]['dur'] * FPS))):
        pr.stdin.write(frame(S, segs, i, k / FPS).tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.rename(tmp, f'/home/claude/qo_hi/{n}/e{i:02d}.mp4')
    return (n, i)

def audio(n):
    import wave
    S = load_spec(n); segs = build_segments(S, f'/home/claude/qv_hi/{n}')
    SR = 44100; T = sum(s['dur'] for s in segs); N = int(T * SR); mix = np.zeros(N + SR)
    def add(s_, t, g=1.0):
        j = int(t * SR); s_ = s_[:len(mix) - j]; mix[j:j + len(s_)] += s_ * g
    def tt(d_): return np.arange(int(d_ * SR)) / SR
    def tone(f, d_, r):
        x = tt(d_); return np.sin(2 * np.pi * f * x) * np.exp(-x / r) * np.minimum(1, x / 0.005)
    notes = [293.66, 369.99, 440.0, 587.33, 440.0, 369.99]; beat = 0.4; t = 0; k = 0; prog = [1, 0.8909, 0.7491, 0.8409]
    while t < T - 0.5:
        bar = int(t / (beat * 8)) % 4
        add(tone(notes[k % 6] * prog[bar], 0.5, 0.15), t, 0.035)
        if k % 4 == 0: add(tone(73.42 * 2 * prog[bar], 0.8, 0.3), t, 0.06)
        t += beat; k += 1
    rng = np.random.default_rng(n); off = 0
    for sg in segs:
        nz = rng.uniform(-1, 1, int(0.3 * SR)); e = np.sin(np.pi * tt(0.3) / 0.3) ** 2
        add(np.convolve(nz, np.ones(10) / 10, 'same') * e, off, 0.2)
        for c in sg['clips']: add(c['a'], off + c['st'], 1.5)
        off += sg['dur']
    mix = mix[:N]; fo = int(0.5 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
    mix = mix / np.abs(mix).max() * 0.89
    pcm = (mix * 32767).astype(np.int16); stv = np.repeat(pcm[:, None], 2, 1)
    w = wave.open(f'/home/claude/qo_hi/{n}/audio.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(stv.tobytes()); w.close()
    return T

def assemble(n):
    S = load_spec(n); segs = build_segments(S, f'/home/claude/qv_hi/{n}'); o = f'/home/claude/qo_hi/{n}'
    T = audio(n)
    open(f'{o}/list.txt', 'w').write(''.join(f"file 'e{i:02d}.mp4'\n" for i in range(len(segs))))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{o}/list.txt', '-c', 'copy', f'{o}/v.mp4'], check=True)
    name = S.get('outname') or f"QS_Guide_{n:02d}_{S['file']}.mp4"
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{o}/v.mp4', '-i', f'{o}/audio.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{o}/{name}'], check=True)
    return name, round(T, 1)

def repost(ns):
    import make_part
    BL = make_part.B.replace('atempo=1.12', 'atempo=1.0')
    JL = "atempo=1.04,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16"
    for n in ns:
        dd = f'/home/claude/qv_hi/{n}'
        for f in os.listdir(dd):
            if f.endswith('_raw.wav'):
                nm = f[:-8]; flt = JL if nm.startswith('jr') else BL
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{dd}/{f}', '-af', flt, '-ar', '44100', f'{dd}/{nm}.wav'], check=True)
        SP = load_spec(n); segs = build_segments(SP, dd)
        print(n, 'duration', round(sum(s_['dur'] for s_ in segs), 1), flush=True)

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'tts':
        ns = [int(x) for x in sys.argv[2:]]; jobs = []
        for n in ns:
            SP = load_spec(n); dd = f'/home/claude/qv_hi/{n}'; os.makedirs(dd, exist_ok=True)
            L = [(k, tsay.say(v)) for k, v in lines_for(SP)]
            prev = dict(json.load(open(f'{dd}/lines.json'))) if os.path.exists(f'{dd}/lines.json') else {}
            todo = [(k, v) for k, v in L if prev.get(k) != v or not os.path.exists(f'{dd}/{k}_raw.wav')]
            json.dump(L, open(f'{dd}/lines.json', 'w'), ensure_ascii=False); json.dump(todo, open(f'{dd}/todo.json', 'w'), ensure_ascii=False)
            if todo: jobs.append(f'{dd}/todo.json:{dd}')
        if jobs: subprocess.run(['python3', '/home/claude/voices_gen_hi.py'] + jobs, check=True, stderr=subprocess.DEVNULL)
        repost(ns)
    elif cmd == 'render':
        ns = [int(x) for x in sys.argv[2:]]; jobs = []
        for n in ns:
            os.makedirs(f'/home/claude/qo_hi/{n}', exist_ok=True)
            SP = load_spec(n); segs = build_segments(SP, f'/home/claude/qv_hi/{n}')
            jobs += [(n, i) for i in range(len(segs)) if not os.path.exists(f'/home/claude/qo_hi/{n}/e{i:02d}.mp4')]
        from multiprocessing import Pool
        with Pool(2) as pool:
            for r in pool.imap_unordered(render_seg, jobs): pass
        for n in ns: print(assemble(n), flush=True)
    elif cmd == 'still':
        n = int(sys.argv[2]); SP = load_spec(n); segs = build_segments(SP, f'/home/claude/qv_hi/{n}')
        os.makedirs(f'/home/claude/qo_hi/{n}', exist_ok=True)
        for spec in sys.argv[3:]:
            i, t = spec.split('@'); frame(SP, segs, int(i), float(t)).save(f'/home/claude/qo_hi/{n}/st_{i}_{t}.png')
