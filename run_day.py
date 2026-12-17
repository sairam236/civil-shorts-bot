"""Render the oldest pending day in queue/ (10 Shorts) and upload them.

Usage: python run_day.py [--no-upload] [--day YYYY-MM-DD]
The engine lives in /home/claude (the workflow copies engine/ there), because
the renderers use absolute paths.
"""
import os, sys, json, glob, shutil, subprocess, importlib.util, datetime as dt

ROOT = os.path.dirname(os.path.abspath(__file__))
ENG = '/home/claude'
LANG = {  # lang -> (renderer, spec dir, out dir)
    'te': ('short_render.py', 'qspecs', 'qo'),
    'en': ('short_render_en.py', 'qspecs_en', 'qo_en'),
    'hi': ('short_render_hi.py', 'qspecs_hi', 'qo_hi'),
}


def load(path):
    s = importlib.util.spec_from_file_location('sp', path)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m.SPEC


def pending_day(day=None):
    days = sorted(d for d in os.listdir(f'{ROOT}/queue') if os.path.isdir(f'{ROOT}/queue/{d}'))
    if day:
        return day if day in days else None
    return days[0] if days else None


def render(day, one=False, limit=10):
    files = sorted(glob.glob(f'{ROOT}/queue/{day}/*.py'))
    files = files[:1] if one else files[:limit]
    jobs = {}
    items = []
    for i, f in enumerate(files, 1):
        S = load(f)
        lang = S['lang']
        n = 1000 + (dt.date.fromisoformat(day) - dt.date(2026, 12, 1)).days * 20 + i
        S['n'] = n
        S['outname'] = f"{day}_{i:02d}_{S['file']}.mp4"
        r, sd, od = LANG[lang]
        os.makedirs(f'{ENG}/{sd}', exist_ok=True)
        open(f'{ENG}/{sd}/q{n}.py', 'w').write('SPEC = ' + repr(S) + '\n')
        jobs.setdefault(lang, []).append(n)
        items.append((S, f'{ENG}/{od}/{n}/{S["outname"]}'))
        S['_src'] = f
    for lang, ns in jobs.items():
        r = LANG[lang][0]
        nums = [str(n) for n in ns]
        subprocess.run(['python3', f'{ENG}/{r}', 'tts'] + nums, check=True, cwd=ENG)
        subprocess.run(['python3', f'{ENG}/{r}', 'render'] + nums, check=True, cwd=ENG)
    out = f'{ROOT}/out/{day}'
    os.makedirs(out, exist_ok=True)
    res = []
    for S, path in items:
        if not os.path.exists(path):
            raise SystemExit(f'missing render: {path}')
        dst = f'{out}/{os.path.basename(path)}'
        shutil.copy(path, dst)
        res.append((S, dst))
    return res


def main():
    args = sys.argv[1:]
    if '--day' in args:
        days = [pending_day(args[args.index('--day') + 1])]
    else:
        days = sorted(d for d in os.listdir(f'{ROOT}/queue') if os.path.isdir(f'{ROOT}/queue/{d}'))
    days = [d for d in days if d]
    if not days:
        print('queue empty – nothing to do')
        return
    one = '--one' in args
    target = 1 if one else int(os.environ.get('SHORTS_PER_DAY', '10'))
    done_count = 0
    for day in days:
        left = target - done_count
        if left <= 0:
            break
        print('day', day, flush=True)
        done_count += run_one_day(day, args, one, left)


def run_one_day(day, args, one, limit):
    vids = render(day, one, limit)
    if '--no-upload' in args:
        print('rendered', len(vids), 'videos (upload skipped)')
        return len(vids)
    import upload
    publish = None if one else upload.publish_time()
    os.makedirs(f'{ROOT}/done/{day}', exist_ok=True)
    log = f'{ROOT}/done/{day}/uploaded.json'
    done = json.load(open(log)) if os.path.exists(log) else []
    n = 0
    for S, path in vids:
        src = S.pop('_src')
        try:
            vid = upload.upload(path, S, publish)
        except Exception as e:  # quota: stop; anything else: skip this one
            if upload.is_quota(e):
                print('upload stopped (daily limit):', e, flush=True)
                break
            print('skipped one video:', e, flush=True)
            continue
        done.append(dict(id=vid, lang=S['lang'], file=S['file'], title=S['title'],
                         publish=publish, uploaded=dt.datetime.utcnow().isoformat() + 'Z'))
        shutil.move(src, f'{ROOT}/done/{day}/' + os.path.basename(src))
        json.dump(done, open(log, 'w'), ensure_ascii=False, indent=1)
        n += 1
        print('uploaded', vid, S['title'], flush=True)
    if os.path.isdir(f'{ROOT}/queue/{day}') and not os.listdir(f'{ROOT}/queue/{day}'):
        os.rmdir(f'{ROOT}/queue/{day}')
    return n

if __name__ == '__main__':
    main()
