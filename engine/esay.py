import re
from num2words import num2words

KEEP_WORDS = {'IS', 'A', 'I', 'OK', 'AND', 'OR', 'TO', 'NO'}

def num(s):
    s = s.replace(',', '')
    if re.fullmatch(r'\d+\.\d+', s):
        a, b = s.split('.')
        return num2words(int(a)) + ' point ' + ' '.join(num2words(int(c)) for c in b)
    v = int(s)
    if 1100 <= v <= 1999 and v % 100 == 0:
        return num2words(v // 100) + ' hundred'
    return num2words(v)

UNITS = [
    (r'm³', 'cubic metres'), (r'm²', 'square metres'), (r'cm²', 'square centimetres'), (r'mm²', 'square millimetres'),
    (r'kg/m³', 'kilograms per cubic metre'), (r'kg/m', 'kilograms per metre'), (r'kg', 'kilograms'),
    (r'mm', 'millimetres'), (r'cm', 'centimetres'), (r'km', 'kilometres'), (r'Rm', 'running metres'), (r'rm', 'running metres'),
    (r'MT', 'metric tonnes'), (r't', 'tonnes'), (r'm', 'metres'), (r'%', 'percent'), (r'°', 'degrees'),
]

def units(t):
    for u, w in UNITS:
        uu = re.escape(u)
        t = re.sub(r'(\d(?:[\d.,]*\d)?)\s*' + uu + r'(?![A-Za-z²³])', lambda m, w=w: m.group(1) + ' ' + w, t)
    t = re.sub(r'(?<![A-Za-z])m³', 'cubic metres', t)
    t = re.sub(r'(?<![A-Za-z])m²', 'square metres', t)
    t = re.sub(r'\b1 (metres|millimetres|kilometres|square metres|cubic metres|running metres|kilograms|tonnes)\b',
               lambda m: '1 ' + {'metres': 'metre', 'millimetres': 'millimetre', 'kilometres': 'kilometre', 'square metres': 'square metre',
                                 'cubic metres': 'cubic metre', 'running metres': 'running metre', 'kilograms': 'kilogram', 'tonnes': 'tonne'}[m.group(1)], t)
    return t

def say(text):
    t = text
    t = re.sub(r'(\d(?:[\d.]*)\s*(?:cm²|mm|cm|km|m²|m³|m|%)?)\s*–\s*(?=\d)', r'\1 to ', t)
    t = t.replace('–', ',').replace('—', ', ').replace('→', ' to ').replace('−', ' minus ')
    t = re.sub(r'(?<=\d)\s*×\s*(?=\d)', ' into ', t)
    t = t.replace('×', ' times ').replace('=', ' equals ')
    t = re.sub(r'(?<![\d\s])\s*%|(?<=\s)%', ' percent', t)
    t = t.replace('≤', ' up to ').replace('≥', ' at least ').replace('>', ' more than ').replace('<', ' less than ')
    t = t.replace('&', ' and ').replace('+', ' plus ').replace('½', 'half').replace('…', '.').replace('•', ',')
    FR = {'1/2': 'one half', '1/3': 'one third', '2/3': 'two thirds', '1/4': 'one quarter', '3/4': 'three quarters', '1/6': 'one sixth'}
    t = re.sub(r'\b(\d)/(\d)\b', lambda m: FR.get(m.group(0), m.group(1) + ' by ' + m.group(2)), t)

    t = re.sub(r'/\s*m\b(?![²³])', ' per metre ', t)
    t = re.sub(r'\b(19|20)(\d\d)\b(?![.\d])', lambda m: num2words(int(m.group(0)), to='year'), t)
    t = units(t)
    t = re.sub(r'\s*/\s*metres\b', ' per metre', t)
    t = re.sub(r'\s*/\s*', ' or ', t)
    t = re.sub(r'\bIS\b', 'I S', t)
    t = re.sub(r'\bi\.e\.', 'that is', t)
    t = re.sub(r'\be\.g\.', 'for example', t)
    t = re.sub(r'\bNos\b', 'numbers', t)
    t = re.sub(r'\bRm\b', 'running metres', t)
    t = re.sub(r'\bNo\.\s*(?=\d)', 'number ', t)

    def caps(m):
        w = m.group(0)
        if w in KEEP_WORDS: return w.lower() if w not in ('I', 'A') else w
        return ' '.join(w)
    t = re.sub(r'\b[A-Z]{2,6}\b', caps, t)
    t = re.sub(r'\d+(?:,\d{3})*(?:\.\d+)?', lambda m: ' ' + num(m.group(0)) + ' ', t)
    t = re.sub(r'[()\[\]"\'‘’“”]', ' ', t)
    t = re.sub(r'\s+([,.!?;:])', r'\1', t)
    t = re.sub(r'\s+', ' ', t).strip().replace('X', 'ex')
    return t

if __name__ == '__main__':
    for s in ['Footing 1.2 m square, excavation 2.4 × 2.4 × 2.0 = 11.52 m³.', 'Lift 0 – 1.5 m, extra 50 mm / m depth.',
              'IS 1200 Part 3 (1976): walls ≤ 1 brick in m², 7.5% deduction.', 'BOQ and CPWD DSR rates, 1/3 of depth, 230 mm wall.']:
        print(say(s))
