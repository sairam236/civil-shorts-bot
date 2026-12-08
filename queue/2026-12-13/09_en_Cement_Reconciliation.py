SPEC = {'lang': 'en',
 'n': 0,
 'item': 'Cement Reconciliation',
 'en': 'Theoretical vs Actual Cement Consumption',
 'en_short': 'Cement Reconciliation',
 'ref': 'Contract terms',
 'file': 'Cement_Reconciliation',
 'col': (40, 110, 150),
 'kicker': 'Civil Daily',
 'series_tag': 'Civil Daily',
 'q0': 'Sir, the store shows one thousand bags issued, but my quantities need less. What do I do?',
 'a0': 'Priya, that is cement reconciliation. Compare theoretical need with actual issue.',
 'topics': [{'title': 'Theoretical consumption',
             'text': 'Take the work done in each item and multiply by the cement constant for that item, from the mix design or the contract.',
             'rows': [('Theoretical', 'Σ quantity × constant', 'eq'), ('Constants from', 'Mix design or contract', 'warn')]},
            {'title': 'Allowed wastage',
             'text': 'The contract usually allows a small wastage percentage. Add it to the theoretical figure to get the allowed consumption.',
             'rows': [('Allowed', 'Theoretical × (1 + wastage)', 'eq'), ('Wastage %', 'As per contract', 'warn')]},
            {'title': 'Compare',
             'text': 'Actual issue minus allowed consumption is the excess. The contract says how excess is recovered, often at a penal rate.',
             'rows': [('Excess', 'Issued − allowed', 'eq'), ('Recovery', 'As per contract', 'warn')]},
            {'title': 'Example',
             'text': 'Example. Theoretical need nine hundred and fifty bags. Allowed wastage two percent, so nine hundred and sixty nine. Issued one thousand. Excess thirty one bags to be recovered '
                     'as per contract.',
             'rows': [('950 × 1.02 = 969 bags', '', 'eq'), ('1000 − 969 = 31 bags', '', 'eq'), ('Recover 31 bags as per contract', '', 'res')]},
            {'title': 'Common junior mistakes',
             'ref': False,
             'text': 'One, using nominal mix constants for design mix concrete. Two, forgetting cement in mortar and plaster items. Three, not counting stock still in the store.',
             'rows': [('Wrong constants', 'Wrong', 'no'), ('Mortar items missed', 'Wrong', 'no'), ('Store stock ignored', 'Wrong', 'no')]}],
 'jr_end': 'Got it, Sir! Work done times constant, plus allowed wastage, then compare with issue.',
 'sr_end': 'A new tip every day. Please subscribe!',
 'recap': ['Theoretical = quantity × constant', 'Allowed = theoretical + wastage %', 'Excess = issued − allowed', 'Subtract closing stock', 'Recovery as per contract'],
 'title': 'Cement Reconciliation | Civil Engineering Explained #Shorts',
 'description': 'Senior QS Babu teaches Junior QS Priya: Cement Reconciliation.\n'
                '\n'
                'In this video:\n'
                '✅ Theoretical = quantity × constant\n'
                '✅ Allowed = theoretical + wastage %\n'
                '✅ Excess = issued − allowed\n'
                '✅ Subtract closing stock\n'
                '✅ Recovery as per contract\n'
                '\n'
                'Always follow the GFC drawing, the relevant IS code and your contract on site.\n'
                '\n'
                '#CivilEngineering #SiteEngineer #QuantitySurveying #Estimation #Shorts\n'
                '\n'
                '— Sairam Studios | expertsbuildpro.com',
 'tags': ['civil engineering', 'site engineer', 'quantity surveying', 'estimation', 'billing engineer', 'construction', 'Theoretical vs Actual Cement Consumption']}
