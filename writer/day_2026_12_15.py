from build import Day, R, mist
d = Day('2026-12-15')

# 1 te – Benchmark and TBM
d.add('te', 'బెంచ్‌మార్క్, టీబీఎం', 'Benchmark and Temporary Benchmark (TBM)', 'Benchmark_TBM',
 'సార్, సైట్‌లో అన్ని లెవెల్స్ ఎక్కడి నుండి మొదలవుతాయి?',
 'ప్రియా, ఒక తెలిసిన లెవెల్ పాయింట్ నుండి. దాన్ని బెంచ్‌మార్క్ అంటారు. సైట్ లోపల మనం టెంపరరీ బెంచ్‌మార్క్ పెడతాం.',
 [dict(title='బెంచ్‌మార్క్', text='బెంచ్‌మార్క్ అంటే లెవెల్ తెలిసిన స్థిరమైన పాయింట్. క్లయింట్ లేదా సర్వే డిపార్ట్‌మెంట్ ఇస్తారు.',
       rows=R(('బెంచ్‌మార్క్', 'తెలిసిన లెవెల్', 'info'), ('ఎవరు ఇస్తారు', 'క్లయింట్ / సర్వే', 'info'))),
  dict(title='టెంపరరీ బెంచ్‌మార్క్', text='బెంచ్‌మార్క్ నుండి లెవెల్ తెచ్చి సైట్‌లో స్థిరమైన చోట, ఉదాహరణకు కాంక్రీట్ పిల్లర్ మీద టెంపరరీ బెంచ్‌మార్క్ పెడతారు.',
       rows=R(('ఎక్కడ', 'కదలని కాంక్రీట్ పిల్లర్', 'ok'), ('రక్షణ', 'చుట్టూ బ్యారికేడ్', 'ok'), ('వాహనాల దారిలో', 'వద్దు', 'no'))),
  dict(title='చెకింగ్', text='టెంపరరీ బెంచ్‌మార్క్‌కు లెవెల్ తెచ్చి, మళ్ళీ అసలు బెంచ్‌మార్క్‌కు క్లోజ్ చేయాలి. తర్వాత కూడా అప్పుడప్పుడు చెక్ చేయాలి.',
       rows=R(('క్లోజింగ్', 'అసలు బెంచ్‌మార్క్‌కు', 'ok'), ('రీ చెక్', 'అప్పుడప్పుడు', 'ok'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. బెంచ్‌మార్క్ యాభై. బ్యాక్ సైట్ ఒకటి పాయింట్ మూడు రెండు. టెంపరరీ బెంచ్‌మార్క్ మీద ఫోర్ సైట్ సున్నా పాయింట్ ఎనిమిది ఏడు ఐదు. లెవెల్ యాభై పాయింట్ నాలుగు నాలుగు ఐదు.',
       rows=R(('HI = 50.000 + 1.320 = 51.320', '', 'eq'), ('TBM = 51.320 − 0.875 = 50.445', '', 'eq'), ('తిరిగి BM కు క్లోజ్ చేయండి', '', 'res'))),
  mist('te', 'ఒకటి, కదిలే చోట టెంపరరీ బెంచ్‌మార్క్ పెట్టడం. రెండు, క్లోజ్ చేయకుండా వాడడం. మూడు, దాని లెవెల్ రికార్డ్ రాయకపోవడం.',
       ['కదిలే చోట', 'క్లోజింగ్ లేదు', 'రికార్డ్ లేదు'])],
 'అర్థమైంది సార్! బెంచ్‌మార్క్ నుండి తెచ్చి, స్థిరమైన చోట పెట్టి, క్లోజ్ చేయాలి.',
 ['బెంచ్‌మార్క్ = తెలిసిన లెవెల్', 'టీబీఎం స్థిరమైన చోట', 'చుట్టూ రక్షణ', 'అసలు BM కు క్లోజ్', 'అప్పుడప్పుడు రీ చెక్'], ref='Surveying practice')

# 2 hi – Toilet waterproofing area
d.add('hi', 'वॉटरप्रूफ़िंग एरिया अपटर्न के साथ', 'Waterproofing Area with Upturns', 'Waterproofing_Area',
 'सर, टॉयलेट वॉटरप्रूफ़िंग का बिल सिर्फ़ फ़र्श का लें?',
 'नहीं प्रिया। वॉटरप्रूफ़िंग दीवार पर भी ऊपर मोड़ी जाती है। उसे अपटर्न कहते हैं।',
 [dict(title='फ़र्श', text='सनकन फ़र्श का पूरा एरिया, लंबाई गुणा चौड़ाई। ड्रेन और पाइप के आसपास ख़ास ध्यान।',
       rows=R(('फ़र्श', 'L × B', 'eq'), ('पाइप, ड्रेन', 'ख़ास ध्यान', 'warn'))),
  dict(title='अपटर्न', text='दीवारों पर ऊपर तक मोड़ी गई परत। ऊँचाई स्पेसिफ़िकेशन से लो। शावर वाली दीवार पर अक्सर ज़्यादा ऊँचाई रखते हैं।',
       rows=R(('अपटर्न', 'परिमाप × ऊँचाई', 'eq'), ('ऊँचाई', 'स्पेसिफ़िकेशन से', 'warn'), ('शावर दीवार', 'अक्सर ज़्यादा', 'info'))),
  dict(title='टेस्ट', text='वॉटरप्रूफ़िंग के बाद पानी भरकर पॉन्डिंग टेस्ट करो, और नीचे से लीकेज देखो। पास होने पर ही आगे का काम।',
       rows=R(('पॉन्डिंग टेस्ट', 'ज़रूरी', 'ok'), ('समय', 'स्पेसिफ़िकेशन के अनुसार', 'warn'))),
  dict(title='उदाहरण', text='उदाहरण। टॉयलेट दो दशमलव चार बाई एक दशमलव पाँच। फ़र्श तीन दशमलव छह वर्ग मीटर। परिमाप सात दशमलव आठ, दरवाज़ा शून्य दशमलव सात पाँच घटाकर। तीन सौ अपटर्न से दो दशमलव एक एक पाँच। कुल पाँच दशमलव सात एक पाँच वर्ग मीटर।',
       rows=R(('फ़र्श = 2.4 × 1.5 = 3.600 m²', '', 'eq'), ('अपटर्न = (7.8 − 0.75) × 0.3 = 2.115 m²', '', 'eq'), ('कुल = 5.715 m²', '', 'res'))),
  mist('hi', 'एक, अपटर्न भूल जाना। दो, पाइप के आसपास ढीला काम। तीन, पॉन्डिंग टेस्ट के बिना फ़िलिंग कर देना।',
       ['अपटर्न भूला', 'पाइप के पास ढीला', 'टेस्ट नहीं किया'])],
 'समझ गई सर! फ़र्श प्लस अपटर्न, और पॉन्डिंग टेस्ट के बाद ही फ़िलिंग।',
 ['फ़र्श = L × B', 'अपटर्न = परिमाप × ऊँचाई', 'दरवाज़ा घटाओ', 'पॉन्डिंग टेस्ट ज़रूरी', 'उदाहरण = 5.715 m²'], ref='Specification • Site practice')

# 3 en – TMT marking and MTC
d.add('en', 'TMT Bar Marking and MTC Check', 'TMT Bar Marking and Mill Test Certificate', 'TMT_MTC_Check',
 'Sir, a steel lorry has arrived with a test certificate. What exactly do I check?',
 'Priya, check the bars first, then the mill test certificate against I S seventeen eighty six.',
 [dict(title='On the bars', text='Check the rolled marking on the bar, the brand, and the grade, for example F e five hundred D. Check the diameter and the heat number on the tags.',
       rows=R(('Rolled marking', 'Brand + grade', 'ok'), ('Diameter', 'Measure', 'ok'), ('Heat number', 'Matches MTC', 'ok'))),
  dict(title='Mill test certificate', text='The certificate gives yield stress, tensile strength, elongation and chemistry. Match the heat numbers with the bars received.',
       rows=R(('Yield stress', 'Check', 'info'), ('Tensile strength', 'Check', 'info'), ('Elongation', 'Check', 'info'), ('Heat numbers', 'Match bars', 'warn'))),
  dict(title='F e five hundred D limits', text='For F e five hundred D, yield at least five hundred, tensile strength at least five hundred sixty five, tensile by yield at least one point one, and elongation at least sixteen percent.',
       rows=R(('Yield', '≥ 500 N/mm²', 'unit'), ('Tensile strength', '≥ 565 N/mm²', 'unit'), ('TS ÷ YS', '≥ 1.10', 'unit'), ('Elongation', '≥ 16%', 'unit'))),
  dict(title='Example', text='Example. Certificate shows yield five hundred forty five, tensile six hundred twenty five, elongation eighteen percent. Ratio one point one four seven. All values pass for F e five hundred D.',
       rows=R(('625 ÷ 545 = 1.147 ≥ 1.10 ✓', '', 'eq'), ('545 ≥ 500 ✓ • 625 ≥ 565 ✓', '', 'eq'), ('18% ≥ 16% ✓ → accept', '', 'res'))),
  mist('en', 'One, accepting a certificate whose heat numbers do not match. Two, checking only yield, not the ratio. Three, skipping the third party tests in the contract.',
       ['Heat numbers not matched', 'Ratio not checked', 'Lab tests skipped'])],
 'Got it, Sir! Marking, heat number, then the four limits.',
 ['Check rolled marking + grade', 'Match heat numbers', 'Fe500D: YS ≥ 500, TS ≥ 565', 'TS/YS ≥ 1.10, elongation ≥ 16%', 'Do contract lab tests'], ref='IS 1786')

# 4 te – Secured advance
d.add('te', 'సెక్యూర్డ్ అడ్వాన్స్', 'Secured Advance on Materials', 'Secured_Advance',
 'సార్, స్టీల్ సైట్‌కు వచ్చింది కానీ ఇంకా వాడలేదు. దానికి డబ్బు వస్తుందా?',
 'ప్రియా, కాంట్రాక్ట్‌లో ఉంటే సెక్యూర్డ్ అడ్వాన్స్ వస్తుంది. మెటీరియల్ విలువలో కొంత శాతం.',
 [dict(title='ఏమిటి', text='పనిలో వాడడానికి సైట్‌కు తెచ్చిన మెటీరియల్ మీద ఇచ్చే అడ్వాన్స్. మెటీరియల్ క్లయింట్ భద్రతగా ఉంటుంది.',
       rows=R(('దేనిపై', 'సైట్‌లో ఉన్న మెటీరియల్', 'info'), ('భద్రత', 'మెటీరియల్', 'info'))),
  dict(title='షరతులు', text='పాడవని మెటీరియల్ మాత్రమే, ఉదాహరణకు స్టీల్. సైట్‌లో సురక్షితంగా ఉండాలి. శాతం కాంట్రాక్ట్ ప్రకారం, ఉదాహరణకు డెబ్బై ఐదు శాతం.',
       rows=R(('మెటీరియల్', 'పాడవనిది', 'ok'), ('నిల్వ', 'సురక్షితం', 'ok'), ('శాతం', 'కాంట్రాక్ట్ ప్రకారం, ఉదా. 75%', 'warn'))),
  dict(title='రికవరీ', text='ఆ మెటీరియల్ పనిలో వాడిన తర్వాత, ఆ బిల్లు నుండి అడ్వాన్స్ తిరిగి కట్ చేస్తారు.',
       rows=R(('రికవరీ', 'వాడిన బిల్లు నుండి', 'eq'), ('రిజిస్టర్', 'మెటీరియల్ వారీగా', 'ok'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. ఇరవై టన్నుల స్టీల్, టన్నుకు అరవై వేలు. విలువ పన్నెండు లక్షలు. డెబ్బై ఐదు శాతం అంటే తొమ్మిది లక్షల అడ్వాన్స్.',
       rows=R(('20 × 60,000 = 12,00,000', '', 'eq'), ('12,00,000 × 75% = 9,00,000', '', 'eq'), ('వాడిన తర్వాత రికవరీ', '', 'res'))),
  mist('te', 'ఒకటి, పాడయ్యే మెటీరియల్‌కు అడ్వాన్స్ ఇవ్వడం. రెండు, వాడిన తర్వాత రికవరీ మర్చిపోవడం. మూడు, సైట్‌లో లేని మెటీరియల్‌కు క్లెయిమ్.',
       ['పాడయ్యే మెటీరియల్', 'రికవరీ మర్చిపోవడం', 'సైట్‌లో లేనిది'])],
 'అర్థమైంది సార్! పాడవని మెటీరియల్, కాంట్రాక్ట్ శాతం, వాడిన తర్వాత రికవరీ.',
 ['సైట్ మెటీరియల్‌పై అడ్వాన్స్', 'పాడవని మెటీరియల్ మాత్రమే', 'శాతం కాంట్రాక్ట్ ప్రకారం', 'వాడిన బిల్లులో రికవరీ', 'మెటీరియల్ రిజిస్టర్'], ref='Contract terms')

# 5 hi – Staircase concrete
d.add('hi', 'सीढ़ी का कंक्रीट', 'Staircase Concrete Quantity', 'Staircase_Concrete',
 'सर, सीढ़ी का कंक्रीट कैसे निकालें? ये तो तिरछी है।',
 'प्रिया, दो हिस्से करो। तिरछा वेस्ट स्लैब, और उसके ऊपर त्रिकोण वाले स्टेप।',
 [dict(title='वेस्ट स्लैब', text='तिरछी लंबाई निकालो, यानी हॉरिज़ॉन्टल का वर्ग प्लस वर्टिकल का वर्ग, उसका वर्गमूल। फिर गुणा वेस्ट मोटाई गुणा चौड़ाई।',
       rows=R(('तिरछी लंबाई', '√(H² + V²)', 'eq'), ('वेस्ट', 'लंबाई × t × चौड़ाई', 'eq'))),
  dict(title='स्टेप', text='हर स्टेप एक त्रिकोण है। आधा गुणा ट्रेड गुणा राइज़र गुणा चौड़ाई। फिर स्टेप की गिनती से गुणा।',
       rows=R(('एक स्टेप', '½ × T × R × चौड़ाई', 'eq'), ('कुल', '× स्टेप संख्या', 'eq'))),
  dict(title='लैंडिंग', text='लैंडिंग को सामान्य स्लैब की तरह अलग से निकालो। कुछ भी दो बार मत गिनो।',
       rows=R(('लैंडिंग', 'अलग स्लैब', 'info'), ('दो बार', 'नहीं', 'no'))),
  dict(title='उदाहरण', text='उदाहरण। दस स्टेप, ट्रेड दो सौ पचास, राइज़र एक सौ पचास, चौड़ाई एक मीटर, वेस्ट एक सौ पचास। तिरछी लंबाई दो दशमलव नौ एक पाँच। वेस्ट शून्य दशमलव चार तीन सात, स्टेप शून्य दशमलव एक आठ आठ। कुल लगभग शून्य दशमलव छह दो पाँच घन मीटर।',
       rows=R(('√(2.5² + 1.5²) = 2.915 m', '', 'eq'), ('वेस्ट = 2.915 × 0.15 × 1.0 = 0.437 m³', '', 'eq'), ('स्टेप = 10 × ½ × 0.25 × 0.15 × 1.0 = 0.188 m³', '', 'eq'), ('कुल ≈ 0.625 m³', '', 'res'))),
  mist('hi', 'एक, हॉरिज़ॉन्टल लंबाई को ही तिरछी लंबाई मानना। दो, स्टेप को आयत मानना। तीन, लैंडिंग दो बार गिनना।',
       ['तिरछी लंबाई नहीं ली', 'स्टेप को आयत माना', 'लैंडिंग दो बार'])],
 'समझ गई सर! तिरछा वेस्ट स्लैब, त्रिकोण स्टेप, लैंडिंग अलग।',
 ['तिरछी लंबाई = √(H² + V²)', 'वेस्ट = L × t × चौड़ाई', 'स्टेप = ½ × T × R × चौड़ाई', 'लैंडिंग अलग', 'उदाहरण ≈ 0.625 m³'], ref='Geometry')

# 6 en – Excavation safety
d.add('en', 'Excavation Safety', 'Excavation Safety and Shoring', 'Excavation_Safety',
 'Sir, the footing pit is getting deep and the sides look loose. What should we do?',
 'Priya, stop and protect the sides first. Trench collapse can bury a worker in seconds.',
 [dict(title='Protect the sides', text='For deeper pits, either slope the sides back or use shoring. The safe slope depends on the soil. Many companies set a depth beyond which this is compulsory.',
       rows=R(('Option 1', 'Slope the sides', 'ok'), ('Option 2', 'Shoring', 'ok'), ('Trigger depth', 'Company standard', 'warn'))),
  dict(title='Keep the edge clear', text='Keep excavated soil, materials and machines away from the edge. The extra load can make the side collapse.',
       rows=R(('Spoil heap', 'Away from edge', 'ok'), ('Machines', 'Away from edge', 'ok'))),
  dict(title='Access and barricades', text='Provide a ladder for getting in and out. Barricade the pit all around. Check the sides every morning and after rain.',
       rows=R(('Ladder', 'Yes', 'ok'), ('Barricade', 'All around', 'ok'), ('Inspect', 'Daily + after rain', 'ok'))),
  dict(title='Example', text='Example. Trench two metres deep, bottom width one metre. Company standard slope for this soil is one to one. Each side goes back two metres, so the top width is five metres.',
       rows=R(('Side set-back = 2.0 × 1 = 2.0 m', '', 'eq'), ('Top = 1.0 + 2 × 2.0 = 5.0 m', '', 'eq'), ('Slope: company standard', '', 'res'))),
  mist('en', 'One, dumping soil right at the edge. Two, no ladder, so workers climb the sides. Three, not checking the sides after rain.',
       ['Spoil at edge', 'No ladder', 'No check after rain'])],
 'Got it, Sir! Slope or shore, clear edges, ladder and barricades.',
 ['Slope or shore deep pits', 'Spoil and machines away', 'Ladder access', 'Barricade all around', 'Inspect daily + after rain'], ref='Company safety standard')

# 7 te – Aggregate size
d.add('te', 'కంకర సైజ్ ఎలా ఎంచుకోవాలి', 'Aggregate Size Selection', 'Aggregate_Size',
 'సార్, ఈ గోడకు ఇరవై మిల్లీమీటర్ల కంకర వాడవచ్చా, నలభై వాడవచ్చా?',
 'ప్రియా, కంకర సైజ్ సెక్షన్ మందం, స్టీల్ మధ్య ఖాళీపై ఆధారపడి ఉంటుంది.',
 [dict(title='సాధారణ సైజ్‌లు', text='ఆర్సీసీ పనికి సాధారణంగా ఇరవై మిల్లీమీటర్ల కంకర. పలుచని సెక్షన్లకు పది. పెద్ద పీసీసీ పనికి నలభై కూడా వాడతారు.',
       rows=R(('ఆర్సీసీ', '20 mm', 'unit'), ('పలుచని సెక్షన్లు', '10 mm', 'unit'), ('మాస్ పీసీసీ', '40 mm', 'unit'))),
  dict(title='మందం నియమం', text='ఐ ఎస్ నాలుగు వందల యాభై ఆరు ప్రకారం, కంకర గరిష్ట సైజ్ సెక్షన్ కనీస మందంలో నాలుగో వంతు కంటే ఎక్కువ ఉండకూడదు.',
       rows=R(('గరిష్ట సైజ్', '≤ కనీస మందం ÷ 4', 'eq'))),
  dict(title='స్టీల్ ఖాళీ నియమం', text='కంకర బార్ల మధ్య ఖాళీ నుండి, కవర్ నుండి సులభంగా వెళ్ళాలి. సాధారణంగా కనీస ఖాళీ కంటే ఐదు మిల్లీమీటర్లు తక్కువ సైజ్ తీసుకుంటారు.',
       rows=R(('సైజ్', '≤ కనీస ఖాళీ − 5 mm', 'eq'), ('రెండిట్లో', 'తక్కువది తీసుకోండి', 'warn'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. గోడ మందం నూట అరవై. నాలుగో వంతు నలభై. కానీ బార్ల మధ్య ఖాళీ ఇరవై ఐదు, మైనస్ ఐదు, ఇరవై. తక్కువది తీసుకోవాలి, అంటే ఇరవై మిల్లీమీటర్లు.',
       rows=R(('160 ÷ 4 = 40 mm', '', 'eq'), ('25 − 5 = 20 mm', '', 'eq'), ('ఎంపిక = 20 mm', '', 'res'))),
  mist('te', 'ఒకటి, దట్టమైన స్టీల్‌లో నలభై కంకర. రెండు, డిజైన్ మిక్స్ సైజ్ కాకుండా వేరే కంకర తేవడం. మూడు, ఫ్లేకీ కంకర చూడకపోవడం.',
       ['దట్టమైన స్టీల్‌లో 40 mm', 'మిక్స్ డిజైన్ సైజ్ మార్చడం', 'ఫ్లేకీ కంకర'])],
 'అర్థమైంది సార్! మందంలో నాలుగో వంతు, స్టీల్ ఖాళీ మైనస్ ఐదు, తక్కువది.',
 ['ఆర్సీసీ సాధారణంగా 20 mm', '≤ కనీస మందం ÷ 4', '≤ బార్ ఖాళీ − 5 mm', 'రెండిట్లో తక్కువది', 'మిక్స్ డిజైన్ సైజ్ మార్చొద్దు'], ref='IS 456')

# 8 hi – S-curve
d.add('hi', 'कैश फ़्लो S-कर्व', 'Cash Flow S-Curve', 'S_Curve',
 'सर, मीटिंग में सब S कर्व की बात कर रहे थे। ये क्या है?',
 'प्रिया, ये प्रोजेक्ट के कुल ख़र्च या प्रगति का ग्राफ़ है, समय के साथ। इसका आकार अंग्रेज़ी के S जैसा होता है।',
 [dict(title='S जैसा क्यों', text='शुरुआत में काम धीमा, बीच में तेज़, और आख़िर में फ़िनिशिंग पर फिर धीमा। इसलिए जमा ग्राफ़ S जैसा बनता है।',
       rows=R(('शुरुआत', 'धीमा', 'info'), ('बीच', 'तेज़', 'info'), ('आख़िर', 'धीमा', 'info'))),
  dict(title='कैसे बनाएँ', text='हर महीने की योजना वाली रक़म लिखो। फिर उसे जोड़ते जाओ, यानी जमा राशि। जमा राशि को समय के साथ प्लॉट करो।',
       rows=R(('हर महीना', 'योजना राशि', 'info'), ('जमा', 'जोड़ते जाओ', 'eq'), ('प्लॉट', 'जमा बनाम समय', 'ok'))),
  dict(title='उपयोग', text='असली जमा ख़र्च को उसी ग्राफ़ पर लगाओ। योजना से नीचे हो तो काम पीछे है। कैश की ज़रूरत भी पहले से पता चलती है।',
       rows=R(('असली < योजना', 'काम पीछे', 'warn'), ('कैश प्लानिंग', 'पहले से', 'ok'))),
  dict(title='उदाहरण', text='उदाहरण। छह महीने की योजना, दस, पंद्रह, पच्चीस, पच्चीस, पंद्रह, दस लाख। जमा दस, पच्चीस, पचास, पचहत्तर, नब्बे, सौ। तीसरे महीने योजना पचास, असली बयालीस। आठ लाख पीछे।',
       rows=R(('जमा: 10, 25, 50, 75, 90, 100 लाख', '', 'eq'), ('महीना 3: योजना 50, असली 42', '', 'eq'), ('50 − 42 = 8 लाख पीछे', '', 'res'))),
  mist('hi', 'एक, महीने वाली रक़म प्लॉट करना, जमा नहीं। दो, असली ग्राफ़ अपडेट न करना। तीन, बदलाव के बाद योजना वाला कर्व न बदलना।',
       ['जमा नहीं, मासिक प्लॉट', 'असली अपडेट नहीं', 'बेसलाइन नहीं बदली'])],
 'समझ गई सर! जमा राशि बनाम समय, और असली को योजना से मिलाओ।',
 ['S-कर्व = जमा राशि बनाम समय', 'शुरू धीमा, बीच तेज़, अंत धीमा', 'असली < योजना = पीछे', 'कैश प्लानिंग में मदद', 'हर महीने अपडेट'], ref='Project controls practice')

# 9 en – Plinth beam purpose
d.add('en', 'Why a Plinth Beam?', 'Purpose of a Plinth Beam', 'Plinth_Beam_Purpose',
 'Sir, why do we cast a plinth beam? The walls could sit on the foundation directly.',
 'Priya, the plinth beam does several jobs. Let us go through them.',
 [dict(title='Ties the columns', text='It connects the columns at plinth level. This reduces their unsupported length and helps the frame act together.',
       rows=R(('Connects columns', 'At plinth level', 'info'), ('Effect', 'Shorter unsupported length', 'ok'))),
  dict(title='Supports walls', text='Ground floor walls sit on the plinth beam. It spreads the wall load and reduces cracking from uneven settlement.',
       rows=R(('Carries', 'Ground floor walls', 'info'), ('Reduces', 'Differential settlement cracks', 'ok'))),
  dict(title='Other uses', text='It gives a level base for the floor and can act as a barrier against rising damp. Its size and steel come from the structural drawing.',
       rows=R(('Level base', 'Yes', 'ok'), ('Rising damp', 'Helps as barrier', 'info'), ('Size, steel', 'Structural drawing', 'warn'))),
  dict(title='Example', text='Example. Brick wall two hundred and thirty thick, three metres high. Taking twenty kilonewton per cubic metre for illustration, the wall puts thirteen point eight kilonewton per metre on the beam.',
       rows=R(('0.23 × 3.0 × 20 = 13.8 kN/m', '', 'eq'), ('Illustration only – design by engineer', '', 'res'))),
  mist('en', 'One, skipping the plinth beam to save cost. Two, poor compaction of the filling under it. Three, cutting it later for pipes without approval.',
       ['Plinth beam skipped', 'Poor filling below', 'Cut for pipes'])],
 'Got it, Sir! It ties columns, carries walls and controls cracks.',
 ['Ties columns at plinth', 'Shorter unsupported length', 'Carries ground floor walls', 'Reduces settlement cracks', 'Size from structural drawing'], ref='Structural basics')

# 10 te – Long wall short wall method
d.add('te', 'లాంగ్ వాల్ షార్ట్ వాల్ పద్ధతి', 'Long Wall – Short Wall Method', 'Long_Wall_Short_Wall',
 'సార్, గోడల లెక్కలో మూలలు రెండు సార్లు రాకుండా ఎలా?',
 'ప్రియా, లాంగ్ వాల్ షార్ట్ వాల్ పద్ధతి వాడితే మూలలు ఒక్కసారే వస్తాయి.',
 [dict(title='లాంగ్ వాల్', text='పొడవైన గోడలను బయటి నుండి బయటికి కొలుస్తాం. అంటే సెంటర్ లైన్ పొడవు ప్లస్ గోడ మందం.',
       rows=R(('లాంగ్ వాల్', 'సెంటర్ పొడవు + మందం', 'eq'))),
  dict(title='షార్ట్ వాల్', text='చిన్న గోడలను లోపలి నుండి లోపలికి కొలుస్తాం. అంటే సెంటర్ లైన్ పొడవు మైనస్ గోడ మందం.',
       rows=R(('షార్ట్ వాల్', 'సెంటర్ పొడవు − మందం', 'eq'))),
  dict(title='చెక్', text='ఫలితాన్ని సెంటర్ లైన్ పద్ధతితో పోల్చండి. ఒకే మందం ఉన్న గోడలకు రెండూ సమానంగా రావాలి.',
       rows=R(('చెక్', 'సెంటర్ లైన్ పద్ధతి', 'ok'), ('ఫలితం', 'సమానం', 'eq'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. సెంటర్ లైన్ ఐదు పాయింట్ రెండు మూడు బై నాలుగు పాయింట్ రెండు మూడు, మందం సున్నా పాయింట్ రెండు మూడు, ఎత్తు మూడు. లాంగ్ వాల్ ఐదు పాయింట్ నాలుగు ఆరు, షార్ట్ వాల్ నాలుగు. మొత్తం పదమూడు పాయింట్ సున్నా ఐదు ఐదు క్యూబిక్ మీటర్లు.',
       rows=R(('లాంగ్: 2 × 5.46 × 0.23 × 3 = 7.535', '', 'eq'), ('షార్ట్: 2 × 4.00 × 0.23 × 3 = 5.520', '', 'eq'), ('మొత్తం = 13.055 m³ (సెంటర్ లైన్ చెక్ ✓)', '', 'res'))),
  mist('te', 'ఒకటి, అన్ని గోడలకు బయటి కొలత తీసుకోవడం. రెండు, మందం మారినప్పుడు ఒకే లెక్క వాడడం. మూడు, ఓపెనింగ్స్ తీసేయకపోవడం.',
       ['అన్నీ బయటి కొలత', 'మందం మార్పు వదిలేయడం', 'ఓపెనింగ్స్ తీసేయలేదు'])],
 'అర్థమైంది సార్! లాంగ్ వాల్ బయటి నుండి, షార్ట్ వాల్ లోపలి నుండి.',
 ['లాంగ్ వాల్ = సెంటర్ + మందం', 'షార్ట్ వాల్ = సెంటర్ − మందం', 'మూలలు ఒక్కసారే', 'సెంటర్ లైన్‌తో చెక్', 'ఓపెనింగ్స్ తీసేయండి'], ref='Estimation practice')

d.save()
