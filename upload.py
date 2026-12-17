"""YouTube upload + stats using the OAuth refresh token kept in GitHub Secrets."""
import os, json, glob, datetime as dt
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

ROOT = os.path.dirname(os.path.abspath(__file__))
SCOPES = ['https://www.googleapis.com/auth/youtube.upload',
          'https://www.googleapis.com/auth/youtube.readonly']
AUDIO = {'te': 'te', 'en': 'en', 'hi': 'hi'}


def yt():
    c = Credentials(None, refresh_token=os.environ['YT_REFRESH_TOKEN'],
                    client_id=os.environ['YT_CLIENT_ID'], client_secret=os.environ['YT_CLIENT_SECRET'],
                    token_uri='https://oauth2.googleapis.com/token', scopes=SCOPES)
    c.refresh(Request())
    return build('youtube', 'v3', credentials=c, cache_discovery=False)


def publish_time():
    """Next 02:30 IST (21:00 UTC). None = publish now (render ran late)."""
    now = dt.datetime.now(dt.timezone.utc)
    t = now.replace(hour=21, minute=0, second=0, microsecond=0)
    if t - now < dt.timedelta(minutes=15):
        return None
    return t.strftime('%Y-%m-%dT%H:%M:%SZ')


def clean(t):
    """YouTube refuses < and > in titles, descriptions and tags."""
    return t.replace('<=', '≤').replace('>=', '≥').replace('<', '‹').replace('>', '›')


def upload(path, S, publish):
    status = {'selfDeclaredMadeForKids': False, 'license': 'youtube'}
    if publish:
        status.update(privacyStatus='private', publishAt=publish)
    else:
        status.update(privacyStatus='public')
    tags, total = [], 0
    for t in S.get('tags', []):
        t = clean(t).strip()
        if t and total + len(t) + 2 <= 480:
            tags.append(t); total += len(t) + 2
    body = {'snippet': {'title': clean(S['title'])[:100], 'description': clean(S['description'])[:4900],
                        'tags': tags, 'categoryId': '27',
                        'defaultLanguage': AUDIO[S['lang']], 'defaultAudioLanguage': AUDIO[S['lang']]},
            'status': status}
    req = yt().videos().insert(part='snippet,status', body=body,
                               media_body=MediaFileUpload(path, mimetype='video/mp4', resumable=True, chunksize=8 << 20))
    resp = None
    while resp is None:
        _, resp = req.next_chunk()
    return resp['id']


def stats():
    """Write stats.json: views per uploaded video and average per language."""
    vids = []
    for f in sorted(glob.glob(f'{ROOT}/done/*/uploaded.json')):
        vids += json.load(open(f))
    if not vids:
        return
    y = yt()
    views = {}
    ids = [v['id'] for v in vids]
    for i in range(0, len(ids), 50):
        r = y.videos().list(part='statistics,status', id=','.join(ids[i:i + 50])).execute()
        for it in r.get('items', []):
            views[it['id']] = dict(views=int(it['statistics'].get('viewCount', 0)),
                                   likes=int(it['statistics'].get('likeCount', 0)),
                                   privacy=it['status']['privacyStatus'])
    per = {}
    for v in vids:
        s = views.get(v['id'])
        if s:
            v.update(s)
            per.setdefault(v['lang'], []).append(s['views'])
    summary = {k: dict(videos=len(x), avg_views=round(sum(x) / len(x), 1)) for k, x in per.items()}
    json.dump(dict(updated=dt.datetime.utcnow().isoformat() + 'Z', by_language=summary, videos=vids),
              open(f'{ROOT}/stats.json', 'w'), ensure_ascii=False, indent=1)
    print(summary)


if __name__ == '__main__':
    stats()


def is_quota(e):
    t = str(e)
    return 'quota' in t.lower() or 'uploadLimitExceeded' in t or 'rateLimitExceeded' in t
