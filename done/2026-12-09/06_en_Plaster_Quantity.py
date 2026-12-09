SPEC = {'lang': 'en',
 'n': 0,
 'item': 'Plaster Material Quantity',
 'en': 'Plaster Material Quantity',
 'en_short': 'Plaster Material Quantity',
 'ref': 'Site practice',
 'file': 'Plaster_Quantity',
 'col': (40, 110, 150),
 'kicker': 'Civil Daily',
 'series_tag': 'Civil Daily',
 'q0': 'Sir, how much cement do I need for twelve millimetre plaster on ten square metres?',
 'a0': 'Priya, find wet mortar volume, convert to dry volume, then split by the mix ratio.',
 'topics': [{'title': 'Wet volume',
             'text': 'Wet mortar volume is area times thickness. Twelve millimetre plaster on ten square metres is zero point one two cubic metres.',
             'rows': [('Wet volume', 'Area × thickness', 'eq')]},
            {'title': 'Dry volume',
             'text': 'Dry materials shrink when water is added. Site practice multiplies wet volume by about one point two seven for plaster mortar. Some firms also add a margin for uneven surfaces.',
             'rows': [('Dry volume', 'Wet × 1.27 (site practice)', 'warn'), ('Uneven walls', 'Company margin', 'info')]},
            {'title': 'Split by ratio',
             'text': 'For one to six mortar, total parts are seven. Cement is one seventh of the dry volume, sand six sevenths. Cement density is fourteen hundred and forty kilograms per cubic '
                     'metre.',
             'rows': [('1 : 6', '7 parts', 'eq'), ('Cement', 'dry ÷ 7 × 1440 kg', 'eq')]},
            {'title': 'Example',
             'text': 'Example. Wet zero point one two. Dry zero point one five two four cubic metres. Cement thirty one point three five kilograms, about zero point six three bag. Sand zero point '
                     'one three cubic metres.',
             'rows': [('Wet = 10 × 0.012 = 0.12 m³', '', 'eq'),
                      ('Dry = 0.12 × 1.27 = 0.1524 m³', '', 'eq'),
                      ('Cement = 0.1524 ÷ 7 × 1440 = 31.35 kg', '', 'eq'),
                      ('≈ 0.63 bag • sand 0.13 m³', '', 'res')]},
            {'title': 'Common junior mistakes',
             'ref': False,
             'text': 'One, using wet volume directly. Two, forgetting the ratio total of seven. Three, ignoring extra thickness on uneven brickwork.',
             'rows': [('Wet volume used', 'Wrong', 'no'), ('Ratio total wrong', 'Wrong', 'no'), ('Uneven walls ignored', 'Wrong', 'no')]}],
 'jr_end': 'Got it, Sir! Wet, then dry, then split by seven.',
 'sr_end': 'A new tip every day. Please subscribe!',
 'recap': ['Wet = area × thickness', 'Dry ≈ wet × 1.27 (site practice)', '1:6 → 7 parts', 'Cement = dry ÷ 7 × 1440 kg', 'Add margin for uneven walls'],
 'title': 'Plaster Material Quantity | Civil Engineering Explained #Shorts',
 'description': 'Senior QS Babu teaches Junior QS Priya: Plaster Material Quantity.\n'
                '\n'
                'In this video:\n'
                '✅ Wet = area × thickness\n'
                '✅ Dry ≈ wet × 1.27 (site practice)\n'
                '✅ 1:6 → 7 parts\n'
                '✅ Cement = dry ÷ 7 × 1440 kg\n'
                '✅ Add margin for uneven walls\n'
                '\n'
                'Always follow the GFC drawing, the relevant IS code and your contract on site.\n'
                '\n'
                '#CivilEngineering #SiteEngineer #QuantitySurveying #Estimation #Shorts\n'
                '\n'
                '— Sairam Studios | expertsbuildpro.com',
 'tags': ['civil engineering', 'site engineer', 'quantity surveying', 'estimation', 'billing engineer', 'construction', 'Plaster Material Quantity']}
