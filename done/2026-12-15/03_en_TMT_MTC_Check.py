SPEC = {'lang': 'en',
 'n': 0,
 'item': 'TMT Bar Marking and MTC Check',
 'en': 'TMT Bar Marking and Mill Test Certificate',
 'en_short': 'TMT Bar Marking and MTC Check',
 'ref': 'IS 1786',
 'file': 'TMT_MTC_Check',
 'col': (40, 110, 150),
 'kicker': 'Civil Daily',
 'series_tag': 'Civil Daily',
 'q0': 'Sir, a steel lorry has arrived with a test certificate. What exactly do I check?',
 'a0': 'Priya, check the bars first, then the mill test certificate against I S seventeen eighty six.',
 'topics': [{'title': 'On the bars',
             'text': 'Check the rolled marking on the bar, the brand, and the grade, for example F e five hundred D. Check the diameter and the heat number on the tags.',
             'rows': [('Rolled marking', 'Brand + grade', 'ok'), ('Diameter', 'Measure', 'ok'), ('Heat number', 'Matches MTC', 'ok')]},
            {'title': 'Mill test certificate',
             'text': 'The certificate gives yield stress, tensile strength, elongation and chemistry. Match the heat numbers with the bars received.',
             'rows': [('Yield stress', 'Check', 'info'), ('Tensile strength', 'Check', 'info'), ('Elongation', 'Check', 'info'), ('Heat numbers', 'Match bars', 'warn')]},
            {'title': 'F e five hundred D limits',
             'text': 'For F e five hundred D, yield at least five hundred, tensile strength at least five hundred sixty five, tensile by yield at least one point one, and elongation at least sixteen '
                     'percent.',
             'rows': [('Yield', '≥ 500 N/mm²', 'unit'), ('Tensile strength', '≥ 565 N/mm²', 'unit'), ('TS ÷ YS', '≥ 1.10', 'unit'), ('Elongation', '≥ 16%', 'unit')]},
            {'title': 'Example',
             'text': 'Example. Certificate shows yield five hundred forty five, tensile six hundred twenty five, elongation eighteen percent. Ratio one point one four seven. All values pass for F e '
                     'five hundred D.',
             'rows': [('625 ÷ 545 = 1.147 ≥ 1.10 ✓', '', 'eq'), ('545 ≥ 500 ✓ • 625 ≥ 565 ✓', '', 'eq'), ('18% ≥ 16% ✓ → accept', '', 'res')]},
            {'title': 'Common junior mistakes',
             'ref': False,
             'text': 'One, accepting a certificate whose heat numbers do not match. Two, checking only yield, not the ratio. Three, skipping the third party tests in the contract.',
             'rows': [('Heat numbers not matched', 'Wrong', 'no'), ('Ratio not checked', 'Wrong', 'no'), ('Lab tests skipped', 'Wrong', 'no')]}],
 'jr_end': 'Got it, Sir! Marking, heat number, then the four limits.',
 'sr_end': 'A new tip every day. Please subscribe!',
 'recap': ['Check rolled marking + grade', 'Match heat numbers', 'Fe500D: YS ≥ 500, TS ≥ 565', 'TS/YS ≥ 1.10, elongation ≥ 16%', 'Do contract lab tests'],
 'title': 'TMT Bar Marking and MTC Check | Civil Engineering Explained #Shorts',
 'description': 'Senior QS Babu teaches Junior QS Priya: TMT Bar Marking and MTC Check.\n'
                '\n'
                'In this video:\n'
                '✅ Check rolled marking + grade\n'
                '✅ Match heat numbers\n'
                '✅ Fe500D: YS ≥ 500, TS ≥ 565\n'
                '✅ TS/YS ≥ 1.10, elongation ≥ 16%\n'
                '✅ Do contract lab tests\n'
                '\n'
                'Always follow the GFC drawing, the relevant IS code and your contract on site.\n'
                '\n'
                '#CivilEngineering #SiteEngineer #QuantitySurveying #Estimation #Shorts\n'
                '\n'
                '— Sairam Studios | expertsbuildpro.com',
 'tags': ['civil engineering', 'site engineer', 'quantity surveying', 'estimation', 'billing engineer', 'construction', 'TMT Bar Marking and Mill Test Certificate']}
