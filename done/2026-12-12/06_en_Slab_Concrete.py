SPEC = {'lang': 'en',
 'n': 0,
 'item': 'Slab Concrete Quantity',
 'en': 'Slab Concrete Quantity',
 'en_short': 'Slab Concrete Quantity',
 'ref': 'Contract method of measurement',
 'file': 'Slab_Concrete',
 'col': (40, 110, 150),
 'kicker': 'Civil Daily',
 'series_tag': 'Civil Daily',
 'q0': 'Sir, how do I take off slab concrete? Do I deduct the duct openings?',
 'a0': 'Priya, slab volume is length times width times thickness, then deduct openings as per the contract rules.',
 'topics': [{'title': 'Basic formula',
             'text': 'Take the slab panel length, width and thickness from the structural drawing. Multiply them for the volume.',
             'rows': [('Volume', 'L × B × t', 'eq'), ('Sizes from', 'Structural drawing', 'ok')]},
            {'title': 'Beams and slab',
             'text': 'Decide where the beam stops and the slab starts. A common practice takes the beam only below the slab, so the slab runs over the beams. Never count the overlap twice.',
             'rows': [('Common practice', 'Beam below slab only', 'info'), ('Overlap', 'Count once', 'warn')]},
            {'title': 'Openings',
             'text': 'Deduct ducts and openings. Whether very small openings are deducted depends on your method of measurement. Check it first.',
             'rows': [('Ducts, cut-outs', 'Deduct', 'eq'), ('Small openings', 'As per contract', 'warn')]},
            {'title': 'Example',
             'text': 'Example. Slab six by four point five metres, one fifty thick. Four point zero five cubic metres. Deduct a one metre by zero point six duct, zero point zero nine. Net three '
                     'point nine six cubic metres.',
             'rows': [('6 × 4.5 × 0.15 = 4.05 m³', '', 'eq'), ('Duct 1.0 × 0.6 × 0.15 = 0.09 m³', '', 'eq'), ('Net = 3.96 m³', '', 'res')]},
            {'title': 'Common junior mistakes',
             'ref': False,
             'text': 'One, counting the slab over the beam and also the full beam depth. Two, forgetting sunken slab portions. Three, ignoring a thickness change between panels.',
             'rows': [('Overlap counted twice', 'Wrong', 'no'), ('Sunken portion missed', 'Wrong', 'no'), ('Thickness change ignored', 'Wrong', 'no')]}],
 'jr_end': 'Got it, Sir! Length, width, thickness, then openings, and overlap only once.',
 'sr_end': 'A new tip every day. Please subscribe!',
 'recap': ['Volume = L × B × t', 'Beam below slab (common)', 'Overlap counted once', 'Deduct ducts as per contract', 'Watch sunken slabs'],
 'title': 'Slab Concrete Quantity | Civil Engineering Explained #Shorts',
 'description': 'Senior QS Babu teaches Junior QS Priya: Slab Concrete Quantity.\n'
                '\n'
                'In this video:\n'
                '✅ Volume = L × B × t\n'
                '✅ Beam below slab (common)\n'
                '✅ Overlap counted once\n'
                '✅ Deduct ducts as per contract\n'
                '✅ Watch sunken slabs\n'
                '\n'
                'Always follow the GFC drawing, the relevant IS code and your contract on site.\n'
                '\n'
                '#CivilEngineering #SiteEngineer #QuantitySurveying #Estimation #Shorts\n'
                '\n'
                '— Sairam Studios | expertsbuildpro.com',
 'tags': ['civil engineering', 'site engineer', 'quantity surveying', 'estimation', 'billing engineer', 'construction', 'Slab Concrete Quantity']}
