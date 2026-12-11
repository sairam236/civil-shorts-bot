SPEC = {'lang': 'en',
 'n': 0,
 'item': 'Column Concrete Quantity',
 'en': 'Column Concrete Quantity',
 'en_short': 'Column Concrete Quantity',
 'ref': 'Contract method of measurement',
 'file': 'Column_Concrete',
 'col': (40, 110, 150),
 'kicker': 'Civil Daily',
 'series_tag': 'Civil Daily',
 'q0': 'Sir, how do I take off concrete for columns? Floor height or clear height?',
 'a0': 'Priya, the column height depends on your contract method of measurement. Let us see the common way.',
 'topics': [{'title': 'Basic formula',
             'text': 'Column volume is width times depth times height. Take the sizes from the column schedule, not from the architectural plan.',
             'rows': [('Volume', 'b × D × h', 'eq'), ('Sizes from', 'Column schedule', 'ok')]},
            {'title': 'Which height',
             'text': 'A common practice is to measure the column up to the slab bottom, because the slab portion is taken in the slab quantity. Check what your contract says.',
             'rows': [('Common practice', 'Up to slab bottom', 'info'), ('Junction portion', 'Counted once only', 'warn'), ('Final rule', 'As per contract', 'warn')]},
            {'title': 'Group by size',
             'text': 'Group columns of the same size and same height. Then multiply by the number. It makes checking much faster.',
             'rows': [('Group', 'Same size + height', 'ok'), ('Then', 'Multiply by number', 'eq')]},
            {'title': 'Example',
             'text': 'Example. Twelve columns of three hundred by six hundred. Floor height three point two metres, slab one fifty. Height three point zero five. One column zero point five four nine '
                     'cubic metres. Twelve columns six point five eight eight.',
             'rows': [('h = 3.2 − 0.15 = 3.05 m', '', 'eq'), ('0.3 × 0.6 × 3.05 = 0.549 m³', '', 'eq'), ('12 × 0.549 = 6.588 m³', '', 'res')]},
            {'title': 'Common junior mistakes',
             'ref': False,
             'text': 'One, taking floor height and also counting the slab. Two, using sizes from the architectural plan. Three, missing a change in column size at upper floors.',
             'rows': [('Junction counted twice', 'Wrong', 'no'), ('Sizes from architecture plan', 'Wrong', 'no'), ('Size change missed', 'Wrong', 'no')]}],
 'jr_end': 'Got it, Sir! Schedule sizes, height as per contract, and group the columns.',
 'sr_end': 'A new tip every day. Please subscribe!',
 'recap': ['Volume = b × D × h', 'Sizes from column schedule', 'Height: usually up to slab bottom', 'Junction counted once', 'Check size change per floor'],
 'title': 'Column Concrete Quantity | Civil Engineering Explained #Shorts',
 'description': 'Senior QS Babu teaches Junior QS Priya: Column Concrete Quantity.\n'
                '\n'
                'In this video:\n'
                '✅ Volume = b × D × h\n'
                '✅ Sizes from column schedule\n'
                '✅ Height: usually up to slab bottom\n'
                '✅ Junction counted once\n'
                '✅ Check size change per floor\n'
                '\n'
                'Always follow the GFC drawing, the relevant IS code and your contract on site.\n'
                '\n'
                '#CivilEngineering #SiteEngineer #QuantitySurveying #Estimation #Shorts\n'
                '\n'
                '— Sairam Studios | expertsbuildpro.com',
 'tags': ['civil engineering', 'site engineer', 'quantity surveying', 'estimation', 'billing engineer', 'construction', 'Column Concrete Quantity']}
