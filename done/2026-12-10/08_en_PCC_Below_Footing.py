SPEC = {'lang': 'en',
 'n': 0,
 'item': 'PCC Below Footings',
 'en': 'PCC Quantity Below Footings',
 'en_short': 'PCC Below Footings',
 'ref': 'IS 1200 Part 2',
 'file': 'PCC_Below_Footing',
 'col': (40, 110, 150),
 'kicker': 'Civil Daily',
 'series_tag': 'Civil Daily',
 'q0': 'Sir, the footing is one point five metres square. Is the lean concrete the same size?',
 'a0': 'No Priya. PCC usually projects beyond the footing. Check the projection on the drawing.',
 'topics': [{'title': 'Why PCC?',
             'text': 'Plain cement concrete gives a clean, level base for the footing steel and shuttering. It is not structural.',
             'rows': [('Purpose', 'Clean level base', 'info'), ('Typical grade', 'As per drawing', 'warn')]},
            {'title': 'Size',
             'text': 'PCC length equals footing length plus two projections. Width the same way. Projection and thickness come from the drawing.',
             'rows': [('Length', 'L + 2p', 'eq'), ('Width', 'B + 2p', 'eq'), ('Thickness', 'As per drawing', 'warn')]},
            {'title': 'Quantity', 'text': 'Volume is length times width times thickness, times the number of footings of that type.', 'rows': [('Volume', '(L + 2p) × (B + 2p) × t × Nos', 'eq')]},
            {'title': 'Example',
             'text': 'Example. Footing one point five square, projection one hundred and fifty, thickness one hundred. One point eight by one point eight by zero point one is zero point three two '
                     'four cubic metres. Ten footings, three point two four.',
             'rows': [('1.5 + 2 × 0.15 = 1.8 m', '', 'eq'), ('1.8 × 1.8 × 0.1 = 0.324 m³', '', 'eq'), ('× 10 = 3.24 m³', '', 'res')]},
            {'title': 'Common junior mistakes',
             'ref': False,
             'text': 'One, taking the footing size for PCC. Two, forgetting the number of footings. Three, adding PCC into the RCC quantity.',
             'rows': [('Footing size used', 'Wrong', 'no'), ('Nos forgotten', 'Wrong', 'no'), ('Mixed with RCC', 'Wrong', 'no')]}],
 'jr_end': 'Got it, Sir! Add projections, multiply by number, keep PCC separate.',
 'sr_end': 'A new tip every day. Please subscribe!',
 'recap': ['PCC = clean level base', 'Size = footing + 2 projections', 'Thickness from drawing', 'Multiply by Nos', 'Separate item from RCC'],
 'title': 'PCC Below Footings | Civil Engineering Explained #Shorts',
 'description': 'Senior QS Babu teaches Junior QS Priya: PCC Below Footings.\n'
                '\n'
                'In this video:\n'
                '✅ PCC = clean level base\n'
                '✅ Size = footing + 2 projections\n'
                '✅ Thickness from drawing\n'
                '✅ Multiply by Nos\n'
                '✅ Separate item from RCC\n'
                '\n'
                'Always follow the GFC drawing, the relevant IS code and your contract on site.\n'
                '\n'
                '#CivilEngineering #SiteEngineer #QuantitySurveying #Estimation #Shorts\n'
                '\n'
                '— Sairam Studios | expertsbuildpro.com',
 'tags': ['civil engineering', 'site engineer', 'quantity surveying', 'estimation', 'billing engineer', 'construction', 'PCC Quantity Below Footings']}
