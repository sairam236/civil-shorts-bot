from build import Day, R, mist
d = Day('2026-12-09')

# 1 te – Slump test
d.add('te', 'స్లంప్ టెస్ట్', 'Concrete Slump Test', 'Slump_Test',
 'సార్, రెడీ మిక్స్ ట్రక్ వచ్చింది. కాంక్రీట్ సరిగ్గా ఉందో లేదో ఎలా చెక్ చేయాలి?',
 'ప్రియా, ముందు స్లంప్ టెస్ట్ చేయాలి. ఇది కాంక్రీట్ వర్కబిలిటీ చూపిస్తుంది.',
 [dict(title='స్లంప్ కోన్', text='స్లంప్ కోన్ ఎత్తు మూడు వందల మిల్లీమీటర్లు. కింద వ్యాసం రెండు వందలు, పైన వంద మిల్లీమీటర్లు. పదహారు మిల్లీమీటర్ల టాంపింగ్ రాడ్ కూడా కావాలి.',
       rows=R(('ఎత్తు', '300 mm', 'unit'), ('కింద / పైన', '200 / 100 mm', 'unit'), ('రాడ్', '16 mm, 600 mm పొడవు', 'unit'))),
  dict(title='టెస్ట్ విధానం', text='కోన్‌ను నాలుగు లేయర్లలో నింపాలి. ప్రతి లేయర్‌కు ఇరవై ఐదు స్ట్రోక్స్. పైన లెవెల్ చేసి, కోన్‌ను నిలువుగా నెమ్మదిగా పైకి లేపాలి. కాంక్రీట్ ఎంత కిందకు దిగిందో కొలవాలి.',
       rows=R(('లేయర్లు', '4', 'unit'), ('స్ట్రోక్స్', 'ప్రతి లేయర్‌కు 25', 'unit'), ('కొలత', 'కోన్ ఎత్తు − కాంక్రీట్ ఎత్తు', 'eq'))),
  dict(title='IS 456 స్లంప్ విలువలు', text='తక్కువ రీఇన్‌ఫోర్స్‌మెంట్ ఉన్న స్లాబ్, బీమ్, కాలమ్‌కు ఇరవై ఐదు నుండి డెబ్బై ఐదు. ఎక్కువ స్టీల్ ఉన్న సెక్షన్లకు యాభై నుండి వంద. పంప్ కాంక్రీట్‌కు డెబ్బై ఐదు నుండి వంద మిల్లీమీటర్లు.',
       rows=R(('తక్కువ స్టీల్ సెక్షన్లు', '25 – 75 mm', 'info'), ('ఎక్కువ స్టీల్ సెక్షన్లు', '50 – 100 mm', 'info'), ('పంప్ కాంక్రీట్', '75 – 100 mm', 'info'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. కోన్ ఎత్తు మూడు వందలు. తీసిన తర్వాత కాంక్రీట్ ఎత్తు రెండు వందల ముప్పై. స్లంప్ డెబ్బై మిల్లీమీటర్లు. డిజైన్ స్లంప్‌తో సరిపోల్చి నిర్ణయం తీసుకోవాలి.',
       rows=R(('స్లంప్ = 300 − 230 = 70 mm', '', 'eq'), ('డిజైన్ స్లంప్‌తో పోల్చండి', '', 'res'))),
  mist('te', 'ఒకటి, స్లంప్ తక్కువగా ఉందని సైట్‌లో నీళ్లు కలపడం. రెండు, కోన్‌ను వంకరగా లేపడం. మూడు, టెస్ట్ రికార్డ్ రాయకపోవడం.',
       ['సైట్‌లో నీళ్లు కలపడం', 'కోన్ వంకరగా లేపడం', 'రికార్డ్ లేదు'])],
 'అర్థమైంది సార్! నాలుగు లేయర్లు, ఇరవై ఐదు స్ట్రోక్స్, సైట్‌లో నీళ్లు కలపకూడదు.',
 ['కోన్ 300 × 200 × 100 mm', '4 లేయర్లు × 25 స్ట్రోక్స్', 'స్లంప్ = 300 − కాంక్రీట్ ఎత్తు', 'IS 456: 25–75 / 50–100', 'సైట్‌లో నీళ్లు కలపొద్దు'], ref='IS 1199 • IS 456')

# 2 hi – Cube test
d.add('hi', 'क्यूब टेस्ट', 'Concrete Cube Test', 'Cube_Test',
 'सर, क्यूब टेस्ट रिपोर्ट आई है। उसमें पास और फ़ेल कैसे तय करते हैं?',
 'प्रिया, क्यूब टेस्ट कंक्रीट की असली ताक़त बताता है। आज नियम समझते हैं।',
 [dict(title='क्यूब कैसे बनते हैं', text='एक सौ पचास मिलीमीटर के क्यूब बनाते हैं। हर सैंपल से तीन क्यूब। चौबीस घंटे बाद मोल्ड खोलकर पानी में क्योरिंग। फिर सात और अट्ठाईस दिन पर टेस्ट।',
       rows=R(('क्यूब साइज़', '150 × 150 × 150 mm', 'unit'), ('हर सैंपल', '3 क्यूब', 'unit'), ('टेस्ट', '7 और 28 दिन', 'info'))),
  dict(title='स्ट्रेंथ का फ़ॉर्मूला', text='स्ट्रेंथ बराबर फ़ेल होने का लोड भाग क्यूब का एरिया। एक सौ पचास के क्यूब का एरिया बाईस हज़ार पाँच सौ वर्ग मिलीमीटर। तीन क्यूब का औसत एक टेस्ट रिज़ल्ट है।',
       rows=R(('स्ट्रेंथ', 'लोड ÷ एरिया', 'eq'), ('एरिया', '22,500 mm²', 'unit'), ('एक रिज़ल्ट', '3 क्यूब का औसत', 'info'))),
  dict(title='IS 456 स्वीकृति', text='M20 और उससे ऊपर के लिए, हर रिज़ल्ट ग्रेड से चार कम से ज़्यादा होना चाहिए। चार लगातार रिज़ल्ट का औसत, ग्रेड प्लस शून्य दशमलव आठ दो पाँच गुणा स्टैंडर्ड डेविएशन, या ग्रेड प्लस तीन, जो ज़्यादा हो।',
       rows=R(('हर रिज़ल्ट', '≥ fck − 4', 'eq'), ('4 का औसत', '≥ fck + 0.825 s या fck + 3', 'eq'), ('ज़्यादा वाला लें', '', 'warn'))),
  dict(title='उदाहरण', text='उदाहरण। M25 क्यूब छह सौ तीस किलो न्यूटन पर टूटा। स्ट्रेंथ अट्ठाईस न्यूटन प्रति वर्ग मिलीमीटर। M25 के लिए मानी गई डेविएशन चार। चार का औसत कम से कम अट्ठाईस दशमलव तीन चाहिए, हर रिज़ल्ट कम से कम इक्कीस।',
       rows=R(('630,000 ÷ 22,500 = 28.0 N/mm²', '', 'eq'), ('औसत ≥ 25 + 0.825 × 4 = 28.3', '', 'eq'), ('हर रिज़ल्ट ≥ 25 − 4 = 21', '', 'res'))),
  mist('hi', 'एक, सिर्फ़ सात दिन का रिज़ल्ट देखकर फ़ैसला करना। दो, एक क्यूब को रिज़ल्ट मानना, तीन का औसत नहीं। तीन, क्यूब पर तारीख और लोकेशन न लिखना।',
       ['सिर्फ़ 7 दिन पर फ़ैसला', 'एक क्यूब = रिज़ल्ट', 'क्यूब पर मार्किंग नहीं'])],
 'समझ गई सर! तीन क्यूब का औसत, और चार रिज़ल्ट का नियम।',
 ['150 mm क्यूब, हर सैंपल 3', 'स्ट्रेंथ = लोड ÷ 22,500 mm²', 'हर रिज़ल्ट ≥ fck − 4', 'औसत ≥ fck + 0.825 s या fck + 3', 'फ़ैसला 28 दिन पर'], ref='IS 516 • IS 456 Cl. 16')

# 3 en – Formwork removal
d.add('en', 'Formwork Removal Time', 'Formwork Stripping Time', 'Formwork_Removal',
 'Sir, the contractor wants to remove slab shuttering after five days. Is that allowed?',
 'Priya, IS 456 gives minimum stripping times for ordinary Portland cement. Let us check.',
 [dict(title='Vertical faces', text='Vertical formwork of columns, walls and beam sides can be removed after sixteen to twenty four hours. They carry no load.',
       rows=R(('Columns, walls, beam sides', '16 – 24 hours', 'unit'))),
  dict(title='Soffits with props left', text='Slab soffit sheeting can come off after three days, and beam soffits after seven days, but only if the props are left in place below.',
       rows=R(('Slab soffit (props stay)', '3 days', 'unit'), ('Beam soffit (props stay)', '7 days', 'unit'))),
  dict(title='Removing props', text='Props under slabs spanning up to four point five metres stay seven days, longer spans fourteen days. Props under beams up to six metres stay fourteen days, longer spans twenty one days.',
       rows=R(('Slab props ≤ 4.5 m', '7 days', 'unit'), ('Slab props > 4.5 m', '14 days', 'unit'), ('Beam props ≤ 6 m', '14 days', 'unit'), ('Beam props > 6 m', '21 days', 'unit'))),
  dict(title='Example', text='Example. Slab span five metres. Sheeting may come off at day three if props stay. But span is more than four point five metres, so props must stay fourteen days. Five days for props is not allowed.',
       rows=R(('Span 5.0 m > 4.5 m', '', 'eq'), ('Props: 14 days minimum', '', 'eq'), ('Day 5 removal: not allowed', '', 'res'))),
  mist('en', 'One, removing props together with the sheeting. Two, using these times for other cements without the engineer. Three, loading a young slab with material stacks.',
       ['Props removed with sheeting', 'Same times for all cements', 'Stacking on young slab'])],
 'Got it, Sir! Sheeting early only if props stay, and props by span.',
 ['Vertical faces: 16–24 h', 'Slab soffit 3 d, beam soffit 7 d (props stay)', 'Slab props: 7 d / 14 d', 'Beam props: 14 d / 21 d', 'OPC values – check others'], ref='IS 456 Cl. 11.3')

# 4 te – Cement bags for M20
d.add('te', 'M20 కి సిమెంట్ బ్యాగులు', 'Cement Bags for 1 m³ of M20', 'Cement_Bags_M20',
 'సార్, ఒక క్యూబిక్ మీటర్ ఎం ఇరవై కాంక్రీట్‌కు ఎన్ని సిమెంట్ బ్యాగులు కావాలి?',
 'ప్రియా, నామినల్ మిక్స్ ఒకటి, ఒకటిన్నర, మూడు అయితే డ్రై వాల్యూమ్ పద్ధతిలో లెక్కిద్దాం.',
 [dict(title='డ్రై వాల్యూమ్', text='తడి కాంక్రీట్ ఒక క్యూబిక్ మీటర్‌కు, డ్రై మెటీరియల్ సుమారు ఒకటి పాయింట్ ఐదు నాలుగు క్యూబిక్ మీటర్లు. ఇది సైట్ ప్రాక్టీస్ ఫ్యాక్టర్.',
       rows=R(('డ్రై వాల్యూమ్', '1.54 × తడి వాల్యూమ్', 'eq'), ('ఆధారం', 'సైట్ ప్రాక్టీస్', 'warn'))),
  dict(title='నిష్పత్తి', text='ఒకటి ప్లస్ ఒకటిన్నర ప్లస్ మూడు, మొత్తం ఐదున్నర భాగాలు. సిమెంట్ ఒక భాగం, ఇసుక ఒకటిన్నర, కంకర మూడు భాగాలు.',
       rows=R(('M20 నామినల్', '1 : 1.5 : 3', 'unit'), ('మొత్తం భాగాలు', '5.5', 'eq'))),
  dict(title='బ్యాగులుగా మార్చడం', text='సిమెంట్ డెన్సిటీ పద్నాలుగు వందల నలభై కిలోలు ప్రతి క్యూబిక్ మీటర్. ఒక బ్యాగ్ యాభై కిలోలు.',
       rows=R(('సిమెంట్ డెన్సిటీ', '1440 kg/m³', 'unit'), ('ఒక బ్యాగ్', '50 kg', 'unit'))),
  dict(title='ఉదాహరణ', text='సిమెంట్ ఒకటి పాయింట్ ఐదు నాలుగు భాగం ఐదున్నర, సున్నా పాయింట్ రెండు ఎనిమిది క్యూబిక్ మీటర్లు. గుణం పద్నాలుగు వందల నలభై, నాలుగు వందల మూడు కిలోలు. అంటే సుమారు ఎనిమిది బ్యాగులు. ఇసుక సున్నా పాయింట్ నాలుగు రెండు, కంకర సున్నా పాయింట్ ఎనిమిది నాలుగు.',
       rows=R(('సిమెంట్ = 1.54 ÷ 5.5 = 0.28 m³', '', 'eq'), ('0.28 × 1440 = 403.2 kg ÷ 50 = 8.06 బ్యాగులు', '', 'eq'), ('ఇసుక 0.42 m³ • కంకర 0.84 m³', '', 'res'))),
  mist('te', 'ఒకటి, డ్రై వాల్యూమ్ ఫ్యాక్టర్ లేకుండా లెక్కించడం. రెండు, డిజైన్ మిక్స్ ఉన్నా నామినల్ లెక్క వాడడం. మూడు, వేస్టేజ్ వదిలేయడం.',
       ['డ్రై ఫ్యాక్టర్ లేదు', 'డిజైన్ మిక్స్‌కు నామినల్ లెక్క', 'వేస్టేజ్ వదిలేయడం'])],
 'అర్థమైంది సార్! ఒక క్యూబిక్ మీటర్ ఎం ఇరవై కి సుమారు ఎనిమిది బ్యాగులు.',
 ['డ్రై వాల్యూమ్ = 1.54 × తడి', 'M20 = 1 : 1.5 : 3 (5.5 భాగాలు)', 'సిమెంట్ 0.28 m³ = 8.06 బ్యాగులు', 'ఇసుక 0.42 • కంకర 0.84 m³', 'డిజైన్ మిక్స్ అయితే మిక్స్ డిజైన్ ప్రకారం'], ref='IS 456 Table 9')

# 5 hi – Bricks per m³
d.add('hi', 'एक घन मीटर में ईंटें', 'Bricks per Cubic Metre', 'Bricks_per_m3',
 'सर, एक घन मीटर ब्रिकवर्क में कितनी ईंटें लगती हैं?',
 'प्रिया, मॉड्यूलर ईंट और दस मिलीमीटर जॉइंट से आसानी से निकलता है।',
 [dict(title='मॉड्यूलर ईंट', text='मॉड्यूलर ईंट का साइज़ एक सौ नब्बे, नब्बे, नब्बे मिलीमीटर। दस मिलीमीटर मोर्टार जॉइंट जोड़ने पर दो सौ, सौ, सौ मिलीमीटर।',
       rows=R(('ईंट', '190 × 90 × 90 mm', 'unit'), ('जॉइंट के साथ', '200 × 100 × 100 mm', 'unit'))),
  dict(title='ईंटों की संख्या', text='जॉइंट के साथ एक ईंट का वॉल्यूम शून्य दशमलव शून्य शून्य दो घन मीटर। एक भाग इससे, यानी पाँच सौ ईंटें।',
       rows=R(('एक ईंट', '0.2 × 0.1 × 0.1 = 0.002 m³', 'eq'), ('ईंटें', '1 ÷ 0.002 = 500', 'eq'))),
  dict(title='मोर्टार', text='ईंटों का असली वॉल्यूम घटाने पर गीला मोर्टार लगभग शून्य दशमलव दो तीन घन मीटर। सूखा मोर्टार, साइट प्रैक्टिस में एक दशमलव तीन तीन गुणा।',
       rows=R(('गीला मोर्टार', '1 − 500 × 0.19 × 0.09 × 0.09 = 0.23 m³', 'eq'), ('सूखा', '× 1.33 (साइट प्रैक्टिस)', 'warn'))),
  dict(title='उदाहरण', text='उदाहरण। पाँच सौ ईंटें, पाँच प्रतिशत वेस्टेज के साथ पाँच सौ पच्चीस। सूखा मोर्टार शून्य दशमलव तीन एक घन मीटर।',
       rows=R(('500 × 1.05 = 525 ईंटें', '', 'eq'), ('0.2305 × 1.33 = 0.31 m³ सूखा मोर्टार', '', 'res'))),
  mist('hi', 'एक, जॉइंट के बिना ईंट का साइज़ लेना। दो, वेस्टेज भूलना। तीन, लोकल ईंट का असली साइज़ नापे बिना मॉड्यूलर संख्या लेना।',
       ['बिना जॉइंट साइज़', 'वेस्टेज भूलना', 'लोकल ईंट नहीं नापी'])],
 'समझ गई सर! जॉइंट के साथ साइज़, पाँच सौ ईंटें, फिर वेस्टेज।',
 ['मॉड्यूलर ईंट 190 × 90 × 90', 'जॉइंट के साथ 200 × 100 × 100', '1 m³ = 500 ईंटें', 'गीला मोर्टार ≈ 0.23 m³', 'वेस्टेज कंपनी स्टैंडर्ड से'], ref='IS 1077')

# 6 en – Plaster quantity
d.add('en', 'Plaster Material Quantity', 'Plaster Material Quantity', 'Plaster_Quantity',
 'Sir, how much cement do I need for twelve millimetre plaster on ten square metres?',
 'Priya, find wet mortar volume, convert to dry volume, then split by the mix ratio.',
 [dict(title='Wet volume', text='Wet mortar volume is area times thickness. Twelve millimetre plaster on ten square metres is zero point one two cubic metres.',
       rows=R(('Wet volume', 'Area × thickness', 'eq'))),
  dict(title='Dry volume', text='Dry materials shrink when water is added. Site practice multiplies wet volume by about one point two seven for plaster mortar. Some firms also add a margin for uneven surfaces.',
       rows=R(('Dry volume', 'Wet × 1.27 (site practice)', 'warn'), ('Uneven walls', 'Company margin', 'info'))),
  dict(title='Split by ratio', text='For one to six mortar, total parts are seven. Cement is one seventh of the dry volume, sand six sevenths. Cement density is fourteen hundred and forty kilograms per cubic metre.',
       rows=R(('1 : 6', '7 parts', 'eq'), ('Cement', 'dry ÷ 7 × 1440 kg', 'eq'))),
  dict(title='Example', text='Example. Wet zero point one two. Dry zero point one five two four cubic metres. Cement thirty one point three five kilograms, about zero point six three bag. Sand zero point one three cubic metres.',
       rows=R(('Wet = 10 × 0.012 = 0.12 m³', '', 'eq'), ('Dry = 0.12 × 1.27 = 0.1524 m³', '', 'eq'), ('Cement = 0.1524 ÷ 7 × 1440 = 31.35 kg', '', 'eq'), ('≈ 0.63 bag • sand 0.13 m³', '', 'res'))),
  mist('en', 'One, using wet volume directly. Two, forgetting the ratio total of seven. Three, ignoring extra thickness on uneven brickwork.',
       ['Wet volume used', 'Ratio total wrong', 'Uneven walls ignored'])],
 'Got it, Sir! Wet, then dry, then split by seven.',
 ['Wet = area × thickness', 'Dry ≈ wet × 1.27 (site practice)', '1:6 → 7 parts', 'Cement = dry ÷ 7 × 1440 kg', 'Add margin for uneven walls'], ref='Site practice')

# 7 te – Curing period
d.add('te', 'క్యూరింగ్ ఎన్ని రోజులు?', 'Curing Period of Concrete', 'Curing_Period',
 'సార్, స్లాబ్‌కు ఎన్ని రోజులు క్యూరింగ్ చేయాలి?',
 'ప్రియా, IS 456 ప్రకారం సిమెంట్ రకం, వాతావరణం బట్టి మారుతుంది.',
 [dict(title='క్యూరింగ్ ఎందుకు?', text='సిమెంట్ హైడ్రేషన్‌కు నీరు కావాలి. క్యూరింగ్ లేకపోతే స్ట్రెంగ్త్ తగ్గుతుంది, పగుళ్లు వస్తాయి.',
       rows=R(('అవసరం', 'హైడ్రేషన్‌కు తేమ', 'info'), ('లేకపోతే', 'స్ట్రెంగ్త్ తగ్గడం, పగుళ్లు', 'warn'))),
  dict(title='కనీస రోజులు', text='సాధారణ పోర్ట్‌ల్యాండ్ సిమెంట్‌కు కనీసం ఏడు రోజులు. మినరల్ అడ్మిక్స్చర్ లేదా బ్లెండెడ్ సిమెంట్‌కు కనీసం పది రోజులు.',
       rows=R(('OPC', 'కనీసం 7 రోజులు', 'unit'), ('PPC / బ్లెండెడ్', 'కనీసం 10 రోజులు', 'unit'))),
  dict(title='వేడి, పొడి వాతావరణం', text='వేడి, పొడి వాతావరణంలో ఈ రోజులు పెంచాలి. సాధారణ సిమెంట్‌కు పది, బ్లెండెడ్‌కు పద్నాలుగు రోజులు సిఫార్సు.',
       rows=R(('OPC', '10 రోజులు', 'unit'), ('బ్లెండెడ్', '14 రోజులు', 'unit'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. వేసవిలో PPC తో స్లాబ్ వేశాం. పద్నాలుగు రోజులు పాండింగ్ లేదా తడి గోనె సంచులతో క్యూరింగ్. రోజూ క్యూరింగ్ రిజిస్టర్‌లో రాయాలి.',
       rows=R(('PPC + వేసవి', '14 రోజులు', 'eq'), ('పద్ధతి', 'పాండింగ్ / తడి గోనె', 'info'), ('క్యూరింగ్ రిజిస్టర్', '', 'res'))),
  mist('te', 'ఒకటి, మూడు రోజుల తర్వాత ఆపేయడం. రెండు, కాలమ్‌లకు క్యూరింగ్ మర్చిపోవడం. మూడు, రాత్రి పూట ఎండిపోనివ్వడం.',
       ['మూడు రోజులకే ఆపడం', 'కాలమ్ క్యూరింగ్ మర్చిపోవడం', 'రాత్రి ఎండిపోవడం'])],
 'అర్థమైంది సార్! OPC ఏడు, బ్లెండెడ్ పది, వేసవిలో ఇంకా ఎక్కువ.',
 ['OPC: కనీసం 7 రోజులు', 'బ్లెండెడ్: కనీసం 10 రోజులు', 'వేడి వాతావరణం: 10 / 14 రోజులు', 'పాండింగ్ / తడి గోనె', 'క్యూరింగ్ రిజిస్టర్ రాయండి'], ref='IS 456 Cl. 13.5')

# 8 hi – Nominal cover
d.add('hi', 'नॉमिनल कवर', 'Nominal Cover to Reinforcement', 'Nominal_Cover',
 'सर, ड्रॉइंग में कवर नहीं लिखा। कितना कवर रखें?',
 'प्रिया, पहले डिज़ाइनर से पूछो। IS 456 एक्सपोज़र के हिसाब से कवर देता है।',
 [dict(title='एक्सपोज़र के हिसाब से', text='माइल्ड एक्सपोज़र में बीस, मॉडरेट में तीस, सीवियर में पैंतालीस, वेरी सीवियर में पचास, और एक्सट्रीम में पचहत्तर मिलीमीटर।',
       rows=R(('माइल्ड', '20 mm', 'unit'), ('मॉडरेट', '30 mm', 'unit'), ('सीवियर', '45 mm', 'unit'), ('वेरी सीवियर / एक्सट्रीम', '50 / 75 mm', 'unit'))),
  dict(title='एलिमेंट के नियम', text='कॉलम के मेन बार के लिए कम से कम चालीस मिलीमीटर। फ़ुटिंग में कम से कम पचास मिलीमीटर।',
       rows=R(('कॉलम मेन बार', '≥ 40 mm', 'unit'), ('फ़ुटिंग', '≥ 50 mm', 'unit'))),
  dict(title='कवर ब्लॉक', text='कवर ब्लॉक कंक्रीट के बने, सही साइज़ के होने चाहिए। एक मीटर के आसपास की दूरी पर लगाएँ, ताकि बार नीचे न झुके।',
       rows=R(('कवर ब्लॉक', 'कंक्रीट के, सही साइज़', 'ok'), ('दूरी', 'लगभग 1 m (साइट प्रैक्टिस)', 'warn'))),
  dict(title='उदाहरण', text='उदाहरण। शहर की बिल्डिंग, मॉडरेट एक्सपोज़र। स्लैब और बीम में तीस मिलीमीटर, कॉलम में चालीस, फ़ुटिंग में पचास। ड्रॉइंग में अलग हो तो ड्रॉइंग मानें।',
       rows=R(('स्लैब / बीम', '30 mm', 'eq'), ('कॉलम', '40 mm', 'eq'), ('फ़ुटिंग', '50 mm', 'res'))),
  mist('hi', 'एक, पत्थर के टुकड़े कवर ब्लॉक की जगह लगाना। दो, स्लैब का कवर फ़ुटिंग में लेना। तीन, कंक्रीट डालने से पहले कवर चेक न करना।',
       ['पत्थर के टुकड़े', 'गलत एलिमेंट का कवर', 'चेक नहीं किया'])],
 'समझ गई सर! एक्सपोज़र देखो, एलिमेंट का नियम देखो, फिर कवर ब्लॉक।',
 ['माइल्ड 20 • मॉडरेट 30 • सीवियर 45', 'वेरी सीवियर 50 • एक्सट्रीम 75', 'कॉलम ≥ 40 • फ़ुटिंग ≥ 50', 'कंक्रीट के कवर ब्लॉक', 'ड्रॉइंग सबसे पहले'], ref='IS 456 Table 16')

# 9 en – RA bill
d.add('en', 'RA Bill Basics', 'Running Account Bill Basics', 'RA_Bill_Basics',
 'Sir, I have to prepare my first running account bill. Where do I start?',
 'Priya, an R A bill pays for work done up to date, minus what was already paid.',
 [dict(title='Up to date minus previous', text='Measure the total work done up to date. Subtract the quantity already paid in previous bills. The balance is this bill.',
       rows=R(('This bill', 'Up to date − previous', 'eq'))),
  dict(title='Deductions', text='Then apply the deductions in the contract, such as retention money, mobilisation advance recovery and statutory taxes.',
       rows=R(('Retention', 'As per contract', 'info'), ('Advance recovery', 'As per contract', 'info'), ('Taxes', 'As per law', 'warn'))),
  dict(title='Supporting records', text='Every quantity needs a measurement record, checked and signed. Keep an abstract, the measurement sheets and the drawings used.',
       rows=R(('Measurement sheets', 'Signed', 'ok'), ('Abstract', 'Item-wise', 'ok'), ('Drawings', 'Revision used', 'ok'))),
  dict(title='Example', text='Example. Up to date value fifty lakhs, previous thirty five lakhs. This bill fifteen lakhs. Retention five percent, seventy five thousand. Advance recovery ten percent, one lakh fifty thousand. Net before taxes twelve lakh seventy five thousand.',
       rows=R(('50,00,000 − 35,00,000 = 15,00,000', '', 'eq'), ('Retention 5% = 75,000', '', 'eq'), ('Advance recovery 10% = 1,50,000', '', 'eq'), ('Net before taxes = 12,75,000', '', 'res'))),
  mist('en', 'One, billing this bill quantity again in the next bill. Two, forgetting retention or advance recovery. Three, quantities without signed measurements.',
       ['Double billing', 'Deductions missed', 'No signed measurements'])],
 'Got it, Sir! Up to date minus previous, then contract deductions.',
 ['This bill = up to date − previous', 'Retention as per contract', 'Advance recovery as per contract', 'Statutory taxes', 'Signed measurements for every item'], ref='Contract terms')

# 10 te – Excavation quantity
d.add('te', 'తవ్వకం పరిమాణం', 'Excavation Quantity with Working Space', 'Excavation_Quantity',
 'సార్, ఫుటింగ్ తవ్వకం లెక్కలో ఫుటింగ్ సైజ్ మాత్రమే తీసుకోవాలా?',
 'లేదు ప్రియా! పని చేయడానికి వర్కింగ్ స్పేస్ కూడా కావాలి. కాంట్రాక్ట్ ఏమి చెప్తుందో చూడాలి.',
 [dict(title='వర్కింగ్ స్పేస్', text='షట్టరింగ్, పని కోసం ఫుటింగ్ చుట్టూ అదనపు స్థలం తవ్వుతారు. ఎంత ఇవ్వాలో కాంట్రాక్ట్, మెజర్‌మెంట్ నియమాల్లో ఉంటుంది.',
       rows=R(('వర్కింగ్ స్పేస్', 'కాంట్రాక్ట్ ప్రకారం', 'warn'), ('ఉదాహరణ', 'ప్రతి వైపు 300 mm', 'info'))),
  dict(title='లెక్క', text='పొడవు ప్లస్ రెండు వర్కింగ్ స్పేస్, గుణం వెడల్పు ప్లస్ రెండు వర్కింగ్ స్పేస్, గుణం లోతు.',
       rows=R(('వాల్యూమ్', '(L + 2w) × (B + 2w) × D', 'eq'))),
  dict(title='లోతు', text='లోతు సహజ నేల స్థాయి నుండి పీసీసీ కింద వరకు. పీసీసీ ఫుటింగ్ కంటే పెద్దదైతే దాని సైజ్ తీసుకోవాలి.',
       rows=R(('లోతు', 'నేల స్థాయి → పీసీసీ కింద', 'eq'), ('పీసీసీ', 'పెద్దదైతే దాని సైజ్', 'warn'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. ఫుటింగ్ ఒకటిన్నర బై ఒకటిన్నర మీటర్లు, లోతు ఒకటిన్నర, వర్కింగ్ స్పేస్ మూడు వందలు. రెండు పాయింట్ ఒకటి బై రెండు పాయింట్ ఒకటి బై ఒకటిన్నర, ఆరు పాయింట్ ఆరు ఒకటి ఐదు క్యూబిక్ మీటర్లు.',
       rows=R(('1.5 + 2 × 0.3 = 2.1 m', '', 'eq'), ('2.1 × 2.1 × 1.5 = 6.615 m³', '', 'eq'), ('వర్కింగ్ స్పేస్ లేకుండా 3.375 m³', '', 'res'))),
  mist('te', 'ఒకటి, కాంట్రాక్ట్ చూడకుండా వర్కింగ్ స్పేస్ ఇవ్వడం. రెండు, లోతు నేల స్థాయి నుండి కాకుండా వేరే స్థాయి నుండి కొలవడం. మూడు, మట్టి రకాన్ని రికార్డ్ చేయకపోవడం.',
       ['కాంట్రాక్ట్ చూడలేదు', 'తప్పు లోతు', 'మట్టి రకం రికార్డ్ లేదు'])],
 'అర్థమైంది సార్! వర్కింగ్ స్పేస్ కాంట్రాక్ట్ ప్రకారం, లోతు నేల స్థాయి నుండి.',
 ['(L + 2w) × (B + 2w) × D', 'వర్కింగ్ స్పేస్ కాంట్రాక్ట్ ప్రకారం', 'లోతు నేల స్థాయి నుండి', 'పీసీసీ పెద్దదైతే దాని సైజ్', 'మట్టి రకం రికార్డ్ చేయండి'], ref='IS 1200 Part 1')

d.save()
