"""Upload the next N old Shorts from backlog.json (files live on the `media` branch)."""
import os, sys, json, urllib.request, datetime as dt
import upload

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW = 'https://raw.githubusercontent.com/sairam236/civil-shorts-bot/media/backlog/'


def publish_time():
    """Next 14:30 IST (09:00 UTC), so old Shorts go live in the afternoon."""
    now = dt.datetime.now(dt.timezone.utc)
    t = now.replace(hour=9, minute=0, second=0, microsecond=0)
    if t - now < dt.timedelta(minutes=15):
        t += dt.timedelta(days=1)
    return t.strftime('%Y-%m-%dT%H:%M:%SZ')


def main(n):
    items = json.load(open(f'{ROOT}/backlog.json'))
    logp = f'{ROOT}/done/backlog.json'
    log = json.load(open(logp)) if os.path.exists(logp) else []
    have = {x['key'] for x in log}
    todo = [o for o in items if o['key'] not in have][:n]
    os.makedirs(f'{ROOT}/done', exist_ok=True)
    pub = publish_time()
    for o in todo:
        path = f'/tmp/{o["key"]}'
        urllib.request.urlretrieve(RAW + o['key'], path)
        try:
            vid = upload.upload(path, o, pub)
        except Exception as e:
            if upload.is_quota(e):
                print('backlog stopped (daily limit):', e, flush=True)
                break
            print('skipped one video:', e, flush=True)
            continue
        log.append(dict(key=o['key'], id=vid, lang=o['lang'], title=o['title'], publish=pub,
                        uploaded=dt.datetime.utcnow().isoformat() + 'Z'))
        json.dump(log, open(logp, 'w'), ensure_ascii=False, indent=1)
        os.remove(path)
        print('backlog uploaded', vid, o['title'], flush=True)
    print(f'backlog: {len(log)} of {len(items)} done')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10)
