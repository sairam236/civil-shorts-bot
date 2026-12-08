import sys, json, os, subprocess, importlib.util
B = "asetrate=22050*1.13,aresample=44100,atempo=1.12,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16"
R = "asetrate=22050*0.87,aresample=44100,atempo=1.25,bass=g=4,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16"
def spec(n):
    s = importlib.util.spec_from_file_location('sp', f'/home/claude/specs/p{n}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.SPEC
def lines(n):
    S = spec(n)
    L = [('raju_q0', S['q0'][0]), ('babu_a0', f"రాజు గారు, ఇది ఐ ఎస్ పన్నెండు వందలు, పార్ట్ {S['n_say']}. {S['name_say']} కొలతలు. వినండి.")]
    L += [(f'babu_{i+1}', tp['say']) for i, tp in enumerate(S['topics'])]
    L += [('raju_q8', S['q8'][0]), ('babu_a8', S['a8'][0])]
    os.makedirs(f'/home/claude/v/{n}', exist_ok=True)
    json.dump(L, open(f'/home/claude/v/{n}/lines.json', 'w'), ensure_ascii=False)
    return f'/home/claude/v/{n}/lines.json:/home/claude/v/{n}'
def post(n):
    d = f'/home/claude/v/{n}'
    for f in os.listdir(d):
        if f.endswith('_raw.wav'):
            name = f[:-8]; flt = R if name.startswith('raju') else B
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{d}/{f}', '-af', flt, '-ar', '44100', f'{d}/{name}.wav'], check=True)
def build(n):
    s = open('/home/claude/part2.py').read()
    a = s.index("E.TITLES = ["); b = s.index("SLIDES = [p_s0"); b = s.index("\n", b) + 1
    inj = f"import importlib.util as _iu\n_s=_iu.spec_from_file_location('sp','/home/claude/specs/p{n}.py');_m=_iu.module_from_spec(_s);_s.loader.exec_module(_m);SPEC=_m.SPEC\n" + open('/home/claude/gen_slides.py').read()
    s = s[:a] + inj + s[b:]
    s = s.replace('/home/claude/vo4', f'/home/claude/v/{n}').replace('/home/claude/out4', f'/home/claude/o/{n}')
    open(f'/home/claude/gp{n}.py', 'w').write(s); os.makedirs(f'/home/claude/o/{n}', exist_ok=True)
def render(n):
    S = spec(n)
    subprocess.run(['python3', f'/home/claude/gp{n}.py', 'all'], check=True, stdout=subprocess.DEVNULL)
    o = f'/home/claude/o/{n}'
    open(f'{o}/list.txt', 'w').write(''.join(f"file 'e{i}.mp4'\n" for i in range(9)))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{o}/list.txt', '-c', 'copy', f'{o}/v.mp4'], check=True)
    out = f"{o}/IS1200_Part{n}_{S['file']}_Babu_Raju.mp4"
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{o}/v.mp4', '-i', f'{o}/audio.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
    print(out)
if __name__ == '__main__':
    cmd = sys.argv[1]; ns = [int(x) for x in sys.argv[2:]]
    if cmd == 'tts':
        jobs = [lines(n) for n in ns]
        subprocess.run(['python3', '/home/claude/voices_gen.py'] + jobs, check=True, stderr=subprocess.DEVNULL)
        for n in ns: post(n)
    elif cmd == 'build':
        for n in ns: build(n)
    elif cmd == 'render':
        for n in ns: render(n)
    elif cmd == 'still':
        for n in ns:
            build(n); subprocess.run(['python3', f'/home/claude/gp{n}.py', 'still'] + [f'{i}@{t}' for i, t in [(0, 6), (1, 7), (3, 7), (5, 7), (7, 7), (8, 6)]], check=True)
