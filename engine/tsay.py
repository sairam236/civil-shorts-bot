"""Convert caption text (digits, units, abbreviations) into Telugu speech text for TTS."""
import re

ONES = ['సున్నా', 'ఒకటి', 'రెండు', 'మూడు', 'నాలుగు', 'ఐదు', 'ఆరు', 'ఏడు', 'ఎనిమిది', 'తొమ్మిది',
        'పది', 'పదకొండు', 'పన్నెండు', 'పదమూడు', 'పద్నాలుగు', 'పదిహేను', 'పదహారు', 'పదిహేడు', 'పద్దెనిమిది', 'పందొమ్మిది']
TENS = {2: 'ఇరవై', 3: 'ముప్పై', 4: 'నలభై', 5: 'యాభై', 6: 'అరవై', 7: 'డెబ్బై', 8: 'ఎనభై', 9: 'తొంభై'}
HUND = {1: 'వంద', 2: 'రెండు వందలు', 3: 'మూడు వందలు', 4: 'నాలుగు వందలు', 5: 'ఐదు వందలు', 6: 'ఆరు వందలు',
        7: 'ఏడు వందలు', 8: 'ఎనిమిది వందలు', 9: 'తొమ్మిది వందలు'}
HUNDC = {1: 'నూట', 2: 'రెండు వందల', 3: 'మూడు వందల', 4: 'నాలుగు వందల', 5: 'ఐదు వందల', 6: 'ఆరు వందల',
         7: 'ఏడు వందల', 8: 'ఎనిమిది వందల', 9: 'తొమ్మిది వందల'}

def num2w(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100:
        t, o = divmod(n, 10)
        return TENS[t] + ('' if o == 0 else ' ' + ONES[o])
    if n < 1000:
        h, r = divmod(n, 100)
        return HUND[h] if r == 0 else HUNDC[h] + ' ' + num2w(r)
    if n < 100000:
        th, r = divmod(n, 1000)
        head = 'వెయ్యి' if th == 1 else num2w(th) + ' వేలు'
        if r == 0: return head
        head = 'వెయ్యి' if th == 1 else num2w(th) + ' వేల'
        return head + ' ' + num2w(r)
    return ' '.join(ONES[int(c)] for c in str(n))

def numword(s):
    s = s.replace(',', '')
    if '.' in s:
        a, b = s.split('.')
        if b == '5' and a not in ('', '0') and int(a) < 10:
            return {1: 'ఒకటిన్నర', 2: 'రెండున్నర', 3: 'మూడున్నర', 4: 'నాలుగున్నర', 5: 'ఐదున్నర'}.get(int(a), num2w(int(a)) + ' పాయింట్ ఐదు')
        head = '' if a in ('', '0') else num2w(int(a)) + ' '
        return head + 'పాయింట్ ' + ' '.join(ONES[int(c)] for c in b)
    return num2w(int(s))

UNITS = [('cm²', 'చదరపు సెంటీమీటర్లు'), ('m²', 'చదరపు మీటర్లు'), ('m³', 'క్యూబిక్ మీటర్లు'), ('mm', 'మిల్లీమీటర్లు'),
         ('cm', 'సెంటీమీటర్లు'), ('km', 'కిలోమీటర్లు'), ('kg', 'కిలోలు'), ('kWh', 'కిలోవాట్ అవర్స్'), ('Rm', 'రన్నింగ్ మీటర్లు'),
         ('m', 'మీటర్లు'), ('t', 'టన్నులు'), ('%', 'శాతం'), ('°', 'డిగ్రీలు')]
LET = dict(A='ఏ', B='బీ', C='సి', D='డి', E='ఈ', F='ఎఫ్', G='జి', H='హెచ్', I='ఐ', J='జె', K='కె', L='ఎల్', M='ఎమ్', N='ఎన్', O='ఓ',
           P='పి', Q='క్యూ', R='ఆర్', S='ఎస్', T='టి', U='యు', V='వి', W='డబ్ల్యూ', X='ఎక్స్', Y='వై', Z='జెడ్')
UNIT_RE = '|'.join(re.escape(u) for u, _ in UNITS)

def say(text):
    t = text
    t = t.replace('IS 1200', 'ఐ ఎస్ పన్నెండు వందలు')
    t = re.sub(r'\b(\d+(?:\.\d+)?)\s*[–-]\s*(\d+(?:\.\d+)?)', r'\1 నుంచి \2', t)
    t = t.replace('×', ' ఇంటూ ').replace('=', ' సమానం ').replace('+', ' ప్లస్ ').replace('−', ' మైనస్ ')
    t = t.replace('→', ' నుంచి ').replace('…', '. ').replace(' – ', ', ').replace('–', ', ').replace('/', ', ')
    t = t.replace('≤', '').replace('≥', '').replace('>', '').replace('<', '')

    def unit_after(m):
        n, u = m.group(1), m.group(2)
        w = numword(n)
        if u:
            uw = dict(UNITS)[u]
            if u == '%': return w + ' శాతం'
            w = w.replace('వందలు', 'వందల').replace('వేలు', 'వేల')
            if w == 'ఒకటి': w = 'ఒక'
            return w + ' ' + uw
        return w
    t = re.sub(r'(\d[\d,]*(?:\.\d+)?)(?:\s*(' + UNIT_RE + r')(?![A-Za-z]))?', unit_after, t)
    t = re.sub(r'(?<![A-Za-z])(m²|m³|Rm|kg|mm|cm|km)(?![A-Za-z])', lambda m: dict(UNITS)[m.group(1)], t)
    t = re.sub(r'\b([A-Z]{1,5})\b', lambda m: ' '.join(LET[c] for c in m.group(1)), t)
    t = re.sub(r'\s+', ' ', t).strip()
    for post in ('లోపు', 'వరకు', 'పైన', 'నుంచి', 'యూనిట్లు', 'యూనిట్లలో', 'మధ్య', 'దూరం', 'కంటే', 'కి', 'లోతు', 'వెడల్పు', 'మందం', 'ఎత్తు', 'పొడవు'):
        t = re.sub(r'(మీటర్|కిలో|టన్|డిగ్రీ)లు ' + post, r'\1ల ' + post, t)
    t = re.sub(r'(మీటర్|కిలో|టన్|డిగ్రీ)లు లో\b', r'\1లలో', t)
    t = re.sub(r'ఒక ((?:చదరపు |క్యూబిక్ |రన్నింగ్ )?(?:మిల్లీ|సెంటీ|కిలో)?మీటర్|కిలో|టన్)(?:లు|ల)', r'ఒక \1', t)
    return t

if __name__ == '__main__':
    for s in ['ఓపెనింగ్ 0.1 m² లోపు అయితే తీసేయరు.', '0.5 – 3 m² ఓపెనింగ్స్', '2.4 × 2.4 × 2.0 = 11.52 m³', 'IS 1200 పార్ట్ 23',
              'RCC 0.58 m³, PCC 0.20 m³, 250 m వరకు 50 m యూనిట్లు, 1.5 m లిఫ్ట్, 7.5% తీసేయాలి', 'లోతు 300 mm, 600 mm, 1 m², 40 cm²']:
        print(say(s))
