"""Helpers the script writer uses to put one day's Shorts into queue/<date>/.

    from build import Day, R, mist
    d = Day('2026-12-09')
    d.add('te', item=..., en=..., file=..., q0=..., a0=..., topics=[...5...], jr_end=..., recap=[...5...])
    d.save()

Spoken fields (q0, a0, topic text, jr_end) must be plain words the voice can read:
no φ σ τ √, no bare acronyms like ROUNDUP – write them as words.
"""
import os, pprint

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda *r: list(r)

UI = {
    'te': dict(kicker='సివిల్ డైలీ', tag='సివిల్ డైలీ', wrong='తప్పు', mist='జూనియర్ల సాధారణ తప్పులు',
               sr_end='రోజూ ఒక కొత్త వీడియో! సబ్‌స్క్రైబ్ చేయండి!',
               title='{item} | సివిల్ ఇంజనీరింగ్ తెలుగులో #Shorts',
               desc='సీనియర్ QS బాబు జూనియర్ QS ప్రియకు నేర్పిస్తున్నారు: {item}.\n\nఈ వీడియోలో:\n',
               note='సైట్‌లో ఎప్పుడూ GFC డ్రాయింగ్, సంబంధిత IS కోడ్ మరియు మీ కాంట్రాక్ట్ ప్రకారమే పని చేయండి.',
               tags=['civil engineering telugu', 'site engineer telugu', 'quantity surveying telugu', 'estimation telugu', 'billing engineer', 'సివిల్ ఇంజనీరింగ్']),
    'hi': dict(kicker='सिविल डेली', tag='सिविल डेली', wrong='गलत', mist='जूनियर्स की आम गलतियाँ',
               sr_end='रोज़ एक नया वीडियो! सब्सक्राइब करें!',
               title='{item} | Civil Engineering in Hindi #Shorts',
               desc='सीनियर QS बाबू जूनियर QS प्रिया को सिखाते हैं: {item}।\n\nइस वीडियो में:\n',
               note='साइट पर हमेशा GFC ड्रॉइंग, संबंधित IS कोड और अपने कॉन्ट्रैक्ट के अनुसार ही काम करें।',
               tags=['civil engineering hindi', 'site engineer hindi', 'quantity surveying hindi', 'estimation hindi', 'billing engineer', 'सिविल इंजीनियरिंग']),
    'en': dict(kicker='Civil Daily', tag='Civil Daily', wrong='Wrong', mist='Common junior mistakes',
               sr_end='A new tip every day. Please subscribe!',
               title='{item} | Civil Engineering Explained #Shorts',
               desc='Senior QS Babu teaches Junior QS Priya: {item}.\n\nIn this video:\n',
               note='Always follow the GFC drawing, the relevant IS code and your contract on site.',
               tags=['civil engineering', 'site engineer', 'quantity surveying', 'estimation', 'billing engineer', 'construction']),
}
HASH = '#CivilEngineering #SiteEngineer #QuantitySurveying #Estimation #Shorts'


def mist(lang, text, wrongs):
    return dict(title=UI[lang]['mist'], ref=False, text=text, rows=[(w, UI[lang]['wrong'], 'no') for w in wrongs])


class Day:
    def __init__(self, date):
        self.date, self.items = date, []

    def add(self, lang, item, en, file, q0, a0, topics, jr_end, recap, ref='', tags=()):
        u = UI[lang]
        assert len(topics) == 5 and len(recap) == 5, item
        desc = u['desc'].format(item=item) + ''.join(f'✅ {r}\n' for r in recap) + f"\n{u['note']}\n\n{HASH}\n\n— Sairam Studios | expertsbuildpro.com"
        self.items.append({
            'lang': lang, 'n': 0, 'item': item, 'en': en, 'en_short': item, 'ref': ref or u['tag'],
            'file': file, 'col': (40, 110, 150), 'kicker': u['kicker'], 'series_tag': u['tag'],
            'q0': q0, 'a0': a0, 'topics': topics, 'jr_end': jr_end, 'sr_end': u['sr_end'], 'recap': recap,
            'title': u['title'].format(item=item)[:100], 'description': desc,
            'tags': list(u['tags']) + [en] + list(tags),
        })

    def save(self):
        d = f'{ROOT}/queue/{self.date}'
        os.makedirs(d, exist_ok=True)
        for i, S in enumerate(self.items, 1):
            open(f'{d}/{i:02d}_{S["lang"]}_{S["file"]}.py', 'w').write('SPEC = ' + pprint.pformat(S, width=200, sort_dicts=False) + '\n')
        print(self.date, len(self.items), 'specs')
