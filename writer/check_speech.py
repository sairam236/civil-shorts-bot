"""Check that every spoken line in queue/ can be read by the voice model.

Run from the repo root with the engine on the path:  python writer/check_speech.py
Prints any character the model can't speak, with the line it came from.
"""
import sys, os, json, glob, importlib.util
ENG = '/home/claude'
sys.path.insert(0, ENG)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NORM = {'te': ('tsay', 'vo/fp_config.json'), 'en': ('esay', 'vo/fp_config_en.json'), 'hi': ('hsay', 'vo/fp_config_hi.json')}

bad = 0
for f in sorted(glob.glob(f'{ROOT}/queue/*/*.py')):
    s = importlib.util.spec_from_file_location('m', f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); S = m.SPEC
    mod, cfgp = NORM[S['lang']]
    norm = importlib.import_module(mod)
    fn = getattr(norm, 'say', None) or getattr(norm, 'norm')
    cs = json.load(open(f'{ENG}/{cfgp}'))['characters']
    ok = set(cs['characters']) | set(cs.get('punctuations') or '') | {' ', '\u200c', '\u200d'}
    lines = [S['q0'], S['a0'], S['jr_end'], S['sr_end']] + [t['text'] for t in S['topics']]
    for t in lines:
        o = fn(t)
        miss = sorted({c for c in o if c not in ok})
        if miss:
            bad += 1
            print(os.path.basename(f), miss, '→', o[:120])
print('problems:', bad)
sys.exit(1 if bad else 0)
