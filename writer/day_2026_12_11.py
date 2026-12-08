from build import Day, R, mist
d = Day('2026-12-11')

# 1 te – Needle vibrator
d.add('te', 'నీడిల్ వైబ్రేటర్ కంపాక్షన్', 'Compaction with Needle Vibrator', 'Needle_Vibrator',
 'సార్, వైబ్రేటర్ ఎంతసేపు పెట్టాలి? ఎక్కడెక్కడ పెట్టాలి?',
 'ప్రియా, సరైన కంపాక్షన్ లేకపోతే హనీకోంబ్, బలహీనమైన కాంక్రీట్ వస్తుంది. నియమాలు చూద్దాం.',
 [dict(title='ఎలా పెట్టాలి', text='నీడిల్‌ను నిలువుగా లోపలికి దించాలి. కింద లేయర్‌లోకి కూడా కొంచెం వెళ్ళాలి, అప్పుడు రెండు లేయర్లు కలుస్తాయి. నెమ్మదిగా పైకి తీయాలి.',
       rows=R(('దించడం', 'నిలువుగా, వేగంగా', 'ok'), ('కింద లేయర్‌లోకి', '100 – 150 mm', 'info'), ('తీయడం', 'నెమ్మదిగా', 'ok'))),
  dict(title='ఎంతసేపు', text='ఒక చోట సుమారు ఐదు నుండి పదిహేను సెకన్లు. పైన సిమెంట్ పేస్ట్ మెరుస్తూ, గాలి బుడగలు ఆగిపోతే చాలు. ఎక్కువసేపు పెడితే సెగ్రిగేషన్ వస్తుంది.',
       rows=R(('ఒక చోట', '5 – 15 సెకన్లు', 'unit'), ('ఆపే సూచన', 'బుడగలు ఆగడం, పేస్ట్ పైకి రావడం', 'info'), ('అతిగా', 'సెగ్రిగేషన్', 'warn'))),
  dict(title='జాగ్రత్తలు', text='నీడిల్‌తో కాంక్రీట్‌ను పక్కకు నెట్టకూడదు. స్టీల్‌ను, షట్టరింగ్‌ను తాకకూడదు. ఒక స్టాండ్‌బై వైబ్రేటర్ ఎప్పుడూ సైట్‌లో ఉంచాలి.',
       rows=R(('కాంక్రీట్ నెట్టడం', 'వద్దు', 'no'), ('స్టీల్ / షట్టరింగ్ తాకడం', 'వద్దు', 'no'), ('స్టాండ్‌బై వైబ్రేటర్', 'తప్పనిసరి', 'ok'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. స్లాబ్ ఆరు బై నాలుగు మీటర్లు. కంపెనీ స్టాండర్డ్ ప్రకారం అర మీటర్ గ్రిడ్. పదమూడు ఇంటూ తొమ్మిది, నూట పదిహేడు పాయింట్లు. ఒక్కోదానికి పది సెకన్లు అంటే సుమారు ఇరవై నిమిషాలు.',
       rows=R(('(6 ÷ 0.5 + 1) × (4 ÷ 0.5 + 1) = 13 × 9 = 117', '', 'eq'), ('117 × 10 s = 1170 s ≈ 19.5 నిమిషాలు', '', 'eq'), ('గ్రిడ్: కంపెనీ స్టాండర్డ్', '', 'res'))),
  mist('te', 'ఒకటి, వైబ్రేటర్‌తో కాంక్రీట్‌ను దూరం నెట్టడం. రెండు, చాలా ఎత్తు నుండి కాంక్రీట్ పోయడం. మూడు, స్టాండ్‌బై వైబ్రేటర్ లేకుండా పోర్ మొదలుపెట్టడం.',
       ['వైబ్రేటర్‌తో నెట్టడం', 'ఎక్కువ ఎత్తు నుండి పోయడం', 'స్టాండ్‌బై లేదు'])],
 'అర్థమైంది సార్! నిలువుగా దించాలి, ఐదు నుండి పదిహేను సెకన్లు, నెమ్మదిగా తీయాలి.',
 ['నిలువుగా దించి, నెమ్మదిగా తీయండి', 'కింద లేయర్‌లోకి 100–150 mm', 'ఒక చోట 5–15 సెకన్లు', 'స్టీల్ / షట్టరింగ్ తాకొద్దు', 'స్టాండ్‌బై వైబ్రేటర్ ఉంచండి'], ref='Site practice')

# 2 hi – OPC vs PPC vs PSC
d.add('hi', 'OPC, PPC और PSC में फ़र्क', 'OPC vs PPC vs PSC Cement', 'OPC_PPC_PSC',
 'सर, साइट पर OPC, PPC और PSC तीनों आते हैं। फ़र्क क्या है?',
 'प्रिया, तीनों में क्लिंकर है। फ़र्क उसमें मिलाए गए फ़्लाई ऐश या स्लैग का है।',
 [dict(title='OPC', text='ऑर्डिनरी पोर्टलैंड सीमेंट, IS 269 के अनुसार। तैंतीस, तैंतालीस और तिरपन ग्रेड आते हैं। शुरुआती ताक़त जल्दी आती है।',
       rows=R(('कोड', 'IS 269', 'unit'), ('ग्रेड', '33 / 43 / 53', 'unit'), ('ख़ासियत', 'जल्दी शुरुआती ताक़त', 'info'))),
  dict(title='PPC', text='पोर्टलैंड पोज़ोलाना सीमेंट में फ़्लाई ऐश मिलाते हैं, पंद्रह से पैंतीस प्रतिशत। गर्मी कम निकलती है, ताक़त धीरे बढ़ती है।',
       rows=R(('कोड', 'IS 1489 पार्ट 1', 'unit'), ('फ़्लाई ऐश', '15 – 35%', 'unit'), ('ख़ासियत', 'कम हीट, धीमी ताक़त', 'info'))),
  dict(title='PSC', text='पोर्टलैंड स्लैग सीमेंट में स्टील प्लांट का ग्रैन्युलेटेड स्लैग मिलाते हैं। मास कंक्रीट और समुद्र के पास के काम में अच्छा माना जाता है।',
       rows=R(('कोड', 'IS 455', 'unit'), ('मिलावट', 'ग्रैन्युलेटेड स्लैग', 'info'), ('उपयोग', 'मास कंक्रीट, समुद्री इलाका', 'info'))),
  dict(title='उदाहरण', text='उदाहरण। पचास किलो PPC बैग में तीस प्रतिशत फ़्लाई ऐश है, तो पंद्रह किलो फ़्लाई ऐश। इसलिए IS 456 के अनुसार क्योरिंग OPC के सात दिन की जगह कम से कम दस दिन।',
       rows=R(('50 × 30% = 15 kg फ़्लाई ऐश', '', 'eq'), ('OPC क्योरिंग ≥ 7 दिन', '', 'eq'), ('PPC / PSC क्योरिंग ≥ 10 दिन', '', 'res'))),
  mist('hi', 'एक, PPC में OPC जैसी जल्दी शटरिंग खोलना। दो, क्योरिंग सात दिन पर रोकना। तीन, स्पेसिफ़िकेशन देखे बिना सीमेंट बदल देना।',
       ['जल्दी शटरिंग खोलना', '7 दिन पर क्योरिंग बंद', 'बिना मंज़ूरी सीमेंट बदलना'])],
 'समझ गई सर! OPC जल्दी ताक़त, PPC फ़्लाई ऐश, PSC स्लैग, और ब्लेंडेड को ज़्यादा क्योरिंग।',
 ['OPC: IS 269, 33/43/53', 'PPC: फ़्लाई ऐश 15–35%', 'PSC: ग्रैन्युलेटेड स्लैग', 'ब्लेंडेड: क्योरिंग ≥ 10 दिन', 'स्पेसिफ़िकेशन के बिना न बदलें'], ref='IS 269 • IS 1489 • IS 455')

# 3 en – Column concrete quantity
d.add('en', 'Column Concrete Quantity', 'Column Concrete Quantity', 'Column_Concrete',
 'Sir, how do I take off concrete for columns? Floor height or clear height?',
 'Priya, the column height depends on your contract method of measurement. Let us see the common way.',
 [dict(title='Basic formula', text='Column volume is width times depth times height. Take the sizes from the column schedule, not from the architectural plan.',
       rows=R(('Volume', 'b × D × h', 'eq'), ('Sizes from', 'Column schedule', 'ok'))),
  dict(title='Which height', text='A common practice is to measure the column up to the slab bottom, because the slab portion is taken in the slab quantity. Check what your contract says.',
       rows=R(('Common practice', 'Up to slab bottom', 'info'), ('Junction portion', 'Counted once only', 'warn'), ('Final rule', 'As per contract', 'warn'))),
  dict(title='Group by size', text='Group columns of the same size and same height. Then multiply by the number. It makes checking much faster.',
       rows=R(('Group', 'Same size + height', 'ok'), ('Then', 'Multiply by number', 'eq'))),
  dict(title='Example', text='Example. Twelve columns of three hundred by six hundred. Floor height three point two metres, slab one fifty. Height three point zero five. One column zero point five four nine cubic metres. Twelve columns six point five eight eight.',
       rows=R(('h = 3.2 − 0.15 = 3.05 m', '', 'eq'), ('0.3 × 0.6 × 3.05 = 0.549 m³', '', 'eq'), ('12 × 0.549 = 6.588 m³', '', 'res'))),
  mist('en', 'One, taking floor height and also counting the slab. Two, using sizes from the architectural plan. Three, missing a change in column size at upper floors.',
       ['Junction counted twice', 'Sizes from architecture plan', 'Size change missed'])],
 'Got it, Sir! Schedule sizes, height as per contract, and group the columns.',
 ['Volume = b × D × h', 'Sizes from column schedule', 'Height: usually up to slab bottom', 'Junction counted once', 'Check size change per floor'], ref='Contract method of measurement')

# 4 te – Retention money
d.add('te', 'రిటెన్షన్ మనీ', 'Retention Money', 'Retention_Money',
 'సార్, బిల్లులో రిటెన్షన్ అని కొంత డబ్బు కట్ చేశారు. అది ఎందుకు?',
 'ప్రియా, రిటెన్షన్ అంటే పని నాణ్యతకు భద్రతగా క్లయింట్ కొంత డబ్బు ఆపి ఉంచడం.',
 [dict(title='ఎందుకు', text='పని పూర్తయిన తర్వాత లోపాలు వస్తే సరిచేయడానికి ఇది భద్రత. కాంట్రాక్టర్ సరిచేయకపోతే ఈ డబ్బుతో సరిచేస్తారు.',
       rows=R(('ఉద్దేశం', 'లోపాల భద్రత', 'info'), ('సరిచేయకపోతే', 'ఈ డబ్బు వాడతారు', 'warn'))),
  dict(title='ఎంత కట్ చేస్తారు', text='ప్రతి బిల్లు నుండి ఒక శాతం కట్ చేస్తారు, ఉదాహరణకు ఐదు శాతం. మొత్తం మీద ఒక గరిష్ట పరిమితి కూడా ఉంటుంది. ఇవన్నీ కాంట్రాక్ట్‌లో రాసి ఉంటాయి.',
       rows=R(('ప్రతి బిల్లు', 'ఉదా. 5%', 'info'), ('గరిష్ట పరిమితి', 'కాంట్రాక్ట్ ప్రకారం', 'warn'))),
  dict(title='ఎప్పుడు తిరిగి ఇస్తారు', text='సాధారణంగా డిఫెక్ట్ లయబిలిటీ పీరియడ్ పూర్తయిన తర్వాత ఇస్తారు. కొన్ని కాంట్రాక్ట్‌లలో బ్యాంక్ గ్యారంటీ ఇస్తే ముందే విడుదల చేస్తారు.',
       rows=R(('విడుదల', 'డిఫెక్ట్ లయబిలిటీ తర్వాత', 'info'), ('ముందే కావాలంటే', 'బ్యాంక్ గ్యారంటీ (కాంట్రాక్ట్ ఉంటే)', 'info'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. ఈ బిల్లు ఇరవై లక్షలు, రిటెన్షన్ ఐదు శాతం, అంటే ఒక లక్ష. కాంట్రాక్ట్ విలువ రెండు కోట్లు, పరిమితి ఐదు శాతం అయితే మొత్తం రిటెన్షన్ పది లక్షలు దాటకూడదు.',
       rows=R(('20,00,000 × 5% = 1,00,000', '', 'eq'), ('పరిమితి: 2,00,00,000 × 5% = 10,00,000', '', 'eq'), ('మొత్తం కట్ ≤ 10 లక్షలు', '', 'res'))),
  mist('te', 'ఒకటి, పరిమితి దాటిన తర్వాత కూడా కట్ చేయడం. రెండు, రిటెన్షన్ రిజిస్టర్ పెట్టకపోవడం. మూడు, విడుదల తేదీ గుర్తు పెట్టుకోకపోవడం.',
       ['పరిమితి దాటి కట్', 'రిజిస్టర్ లేదు', 'విడుదల తేదీ మర్చిపోవడం'])],
 'అర్థమైంది సార్! ప్రతి బిల్లు నుండి శాతం, మొత్తం పరిమితి, డిఫెక్ట్ పీరియడ్ తర్వాత విడుదల.',
 ['లోపాల కోసం భద్రత', 'ప్రతి బిల్లు నుండి % (ఉదా. 5%)', 'మొత్తం పరిమితి కాంట్రాక్ట్ ప్రకారం', 'డిఫెక్ట్ లయబిలిటీ తర్వాత విడుదల', 'రిటెన్షన్ రిజిస్టర్ ఉంచండి'], ref='Contract terms')

# 5 hi – 3-4-5 diagonal check
d.add('hi', '3-4-5 से स्क्वेयर चेक', 'Diagonal Check for Squareness (3-4-5)', 'Diagonal_Check',
 'सर, बिल्डिंग की लेआउट लाइन सही नब्बे डिग्री पर है, ये कैसे चेक करें?',
 'प्रिया, दो तरीके हैं। तीन चार पाँच का नियम, और दोनों डायगोनल बराबर हों।',
 [dict(title='3-4-5 नियम', text='एक लाइन पर तीन मीटर, दूसरी पर चार मीटर नापो। दोनों सिरों के बीच ठीक पाँच मीटर हो, तो कोना नब्बे डिग्री है।',
       rows=R(('भुजाएँ', '3 m और 4 m', 'unit'), ('बीच की दूरी', '5 m = 90°', 'ok'))),
  dict(title='बड़ा करके नापो', text='बड़े लेआउट में छह, आठ, दस या नौ, बारह, पंद्रह लो। जितना बड़ा त्रिकोण, गलती उतनी कम।',
       rows=R(('6 – 8 – 10', 'बेहतर', 'ok'), ('9 – 12 – 15', 'और बेहतर', 'ok'))),
  dict(title='डायगोनल चेक', text='आयताकार लेआउट में दोनों डायगोनल बराबर होने चाहिए। अगर अलग हैं, तो लेआउट तिरछा है।',
       rows=R(('दोनों डायगोनल', 'बराबर', 'eq'), ('अलग हों तो', 'लेआउट तिरछा', 'warn'))),
  dict(title='उदाहरण', text='उदाहरण। बिल्डिंग बारह बाई नौ मीटर। डायगोनल, बारह का वर्ग प्लस नौ का वर्ग, यानी दो सौ पच्चीस का वर्गमूल, पंद्रह मीटर। दोनों डायगोनल पंद्रह मीटर आने चाहिए।',
       rows=R(('√(12² + 9²) = √225', '', 'eq'), ('डायगोनल = 15.0 m', '', 'eq'), ('दोनों = 15.0 m तो सही', '', 'res'))),
  mist('hi', 'एक, टेप ढीला रखकर नापना। दो, सिर्फ़ एक कोना चेक करना। तीन, छोटे त्रिकोण से बड़ी बिल्डिंग का लेआउट।',
       ['ढीला टेप', 'सिर्फ़ एक कोना', 'छोटा त्रिकोण'])],
 'समझ गई सर! तीन चार पाँच, और दोनों डायगोनल बराबर।',
 ['3 – 4 – 5 = 90°', 'बड़ा त्रिकोण: 6–8–10, 9–12–15', 'दोनों डायगोनल बराबर', '12 × 9 → डायगोनल 15 m', 'टेप टाइट रखें'], ref='Site practice')

# 6 en – PPE on site
d.add('en', 'PPE on Site', 'Personal Protective Equipment on Site', 'PPE_on_Site',
 'Sir, the labour say helmets are uncomfortable. Is P P E really needed for everyone?',
 'Priya, yes. P P E is the last line of protection. No helmet and shoes, no entry.',
 [dict(title='Basic PPE for all', text='Everyone on site needs a helmet, safety shoes and a reflective jacket. This includes engineers and visitors.',
       rows=R(('Helmet', 'Everyone', 'ok'), ('Safety shoes', 'Everyone', 'ok'), ('Reflective jacket', 'Everyone', 'ok'))),
  dict(title='Task based PPE', text='Add PPE by task. Goggles for grinding and chipping. Gloves for steel and cement. Ear protection near loud machines. Full body harness for work at height.',
       rows=R(('Grinding, chipping', 'Goggles', 'info'), ('Steel, cement', 'Gloves', 'info'), ('Loud machines', 'Ear protection', 'info'), ('Height', 'Full body harness', 'warn'))),
  dict(title='Check and replace', text='Check PPE at the gate every morning. Replace cracked helmets and torn harnesses at once. Damaged PPE gives false safety.',
       rows=R(('Gate check', 'Daily', 'ok'), ('Cracked or torn', 'Replace now', 'no'))),
  dict(title='Example', text='Example. Twenty five workers and two visitors, so twenty seven people. Company standard keeps ten percent spare. Twenty nine point seven, so keep thirty helmets on site.',
       rows=R(('25 + 2 = 27 people', '', 'eq'), ('27 × 1.10 = 29.7', '', 'eq'), ('Keep 30 helmets', '', 'res'))),
  mist('en', 'One, letting visitors in without helmets. Two, harness worn but not hooked. Three, no spare stock, so new workers start without P P E.',
       ['Visitors without PPE', 'Harness not hooked', 'No spare stock'])],
 'Got it, Sir! Basic P P E for all, task P P E on top, and check daily.',
 ['Helmet, shoes, jacket for all', 'Task PPE: goggles, gloves, ear', 'Harness for height – hooked', 'Daily gate check', 'Keep spare stock'], ref='Company safety standard')

# 7 te – Unit weight of steel
d.add('te', 'స్టీల్ బరువు డి స్క్వేర్ బై 162', 'Unit Weight of Steel Bars (D²/162)', 'Steel_Unit_Weight',
 'సార్, ఒక మీటర్ స్టీల్ బార్ బరువు ఎలా తెలుసుకోవాలి?',
 'ప్రియా, సులభమైన ఫార్ములా ఉంది. డయామీటర్ స్క్వేర్ భాగం నూట అరవై రెండు.',
 [dict(title='ఫార్ములా', text='బార్ డయామీటర్‌ను మిల్లీమీటర్లలో తీసుకోండి. దాని వర్గాన్ని నూట అరవై రెండుతో భాగిస్తే, ఒక మీటర్ బరువు కిలోలలో వస్తుంది.',
       rows=R(('బరువు', 'D² ÷ 162 kg/m', 'eq'), ('D', 'mm లో', 'unit'))),
  dict(title='ఎక్కడి నుండి వచ్చింది', text='స్టీల్ డెన్సిటీ ఏడు వేల ఎనిమిది వందల యాభై కిలోలు ప్రతి క్యూబిక్ మీటర్. బార్ క్రాస్ సెక్షన్ ఏరియాను దీనితో గుణిస్తే ఇదే వస్తుంది.',
       rows=R(('స్టీల్ డెన్సిటీ', '7850 kg/m³', 'unit'), ('π/4 × D² × 7850 ÷ 10⁶', '≈ D² ÷ 162', 'eq'))),
  dict(title='గుర్తుంచుకోండి', text='ఎనిమిది మిల్లీమీటర్లు సున్నా పాయింట్ మూడు తొమ్మిది ఐదు. పన్నెండు సున్నా పాయింట్ ఎనిమిది ఎనిమిది తొమ్మిది. పదహారు ఒకటి పాయింట్ ఐదు ఎనిమిది. ఇరవై ఐదు మూడు పాయింట్ ఎనిమిది ఆరు.',
       rows=R(('8 mm', '0.395 kg/m', 'unit'), ('10 mm', '0.617 kg/m', 'unit'), ('12 mm', '0.889 kg/m', 'unit'), ('16 mm', '1.580 kg/m', 'unit'), ('20 / 25 mm', '2.469 / 3.858 kg/m', 'unit'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. పన్నెండు మిల్లీమీటర్ల బార్, పన్నెండు మీటర్ల పొడవు. సున్నా పాయింట్ ఎనిమిది ఎనిమిది తొమ్మిది ఇంటూ పన్నెండు, పది పాయింట్ ఆరు ఏడు కిలోలు. వంద బార్లు అంటే సుమారు ఒకటి పాయింట్ సున్నా ఆరు ఏడు టన్నులు.',
       rows=R(('12² ÷ 162 = 0.889 kg/m', '', 'eq'), ('0.889 × 12 = 10.67 kg', '', 'eq'), ('100 బార్లు ≈ 1,067 kg', '', 'res'))),
  mist('te', 'ఒకటి, డయామీటర్‌ను సెంటీమీటర్లలో తీసుకోవడం. రెండు, ల్యాప్, హుక్ పొడవులు వదిలేయడం. మూడు, అసలు బరువు తూకం వేసి చెక్ చేయకపోవడం.',
       ['డయామీటర్ సెంటీమీటర్లలో', 'ల్యాప్ పొడవు వదిలేయడం', 'తూకం చెక్ లేదు'])],
 'అర్థమైంది సార్! డి స్క్వేర్ భాగం నూట అరవై రెండు, కిలో పర్ మీటర్.',
 ['బరువు = D² ÷ 162 kg/m', 'డెన్సిటీ 7850 kg/m³', '12 mm = 0.889 kg/m', '16 mm = 1.58 kg/m', 'అసలు తూకంతో సరిపోల్చండి'], ref='Steel density 7850 kg/m³')

# 8 hi – Brickwork with deductions
d.add('hi', 'ब्रिकवर्क में ओपनिंग की कटौती', 'Brickwork Quantity with Openings', 'Brickwork_Deductions',
 'सर, दीवार में दरवाज़ा और खिड़की है। ब्रिकवर्क की मात्रा कैसे निकालें?',
 'प्रिया, पहले पूरी दीवार का वॉल्यूम, फिर ओपनिंग घटाओ। नियम कॉन्ट्रैक्ट से देखो।',
 [dict(title='ग्रॉस वॉल्यूम', text='दीवार की लंबाई गुणा ऊँचाई गुणा मोटाई। ऊँचाई फ़्लोर से बीम या स्लैब के नीचे तक लो।',
       rows=R(('ग्रॉस', 'L × H × t', 'eq'), ('ऊँचाई', 'बीम / स्लैब के नीचे तक', 'info'))),
  dict(title='कटौती', text='दरवाज़े, खिड़की और वेंटिलेटर की ओपनिंग घटाओ। लिंटल और सिल बैंड का कंक्रीट भी घटाओ, क्योंकि वो अलग आइटम में नापा जाता है।',
       rows=R(('दरवाज़ा, खिड़की', 'घटाओ', 'eq'), ('लिंटल, सिल बैंड', 'घटाओ', 'eq'))),
  dict(title='छोटी ओपनिंग', text='बहुत छोटी ओपनिंग की कटौती होगी या नहीं, ये मेज़रमेंट नियम और कॉन्ट्रैक्ट तय करता है। पहले वो पढ़ो।',
       rows=R(('छोटी ओपनिंग', 'कॉन्ट्रैक्ट नियम देखें', 'warn'))),
  dict(title='उदाहरण', text='उदाहरण। दीवार पाँच मीटर, ऊँचाई तीन, मोटाई दो सौ तीस। ग्रॉस तीन दशमलव चार पाँच। दरवाज़ा शून्य दशमलव चार आठ तीन, खिड़की शून्य दशमलव चार एक चार। नेट दो दशमलव पाँच पाँच तीन घन मीटर, लिंटल अलग से घटाना है।',
       rows=R(('5 × 3 × 0.23 = 3.450 m³', '', 'eq'), ('दरवाज़ा 1.0 × 2.1 × 0.23 = 0.483', '', 'eq'), ('खिड़की 1.5 × 1.2 × 0.23 = 0.414', '', 'eq'), ('नेट = 2.553 m³ (लिंटल अलग)', '', 'res'))),
  mist('hi', 'एक, ओपनिंग घटाना भूल जाना। दो, लिंटल को ब्रिकवर्क में भी गिनना। तीन, हाफ़ ब्रिक दीवार को फ़ुल ब्रिक आइटम में लेना।',
       ['ओपनिंग नहीं घटाई', 'लिंटल दो बार', 'हाफ़ ब्रिक गलत आइटम'])],
 'समझ गई सर! ग्रॉस, फिर ओपनिंग और लिंटल की कटौती।',
 ['ग्रॉस = L × H × t', 'दरवाज़ा, खिड़की घटाओ', 'लिंटल, सिल बैंड घटाओ', 'छोटी ओपनिंग: कॉन्ट्रैक्ट नियम', 'उदाहरण नेट = 2.553 m³'], ref='Contract method of measurement')

# 9 en – One-way vs two-way slab
d.add('en', 'One-way vs Two-way Slab', 'One-way vs Two-way Slab', 'One_Way_Two_Way_Slab',
 'Sir, how do I know if a slab is one way or two way?',
 'Priya, for a slab supported on all four sides, divide the longer span by the shorter span.',
 [dict(title='The ratio', text='Take long span divided by short span. If the ratio is more than two, it is a one way slab. If it is two or less, it is a two way slab.',
       rows=R(('Ly ÷ Lx > 2', 'One-way', 'info'), ('Ly ÷ Lx ≤ 2', 'Two-way', 'info'))),
  dict(title='How load travels', text='In a one way slab, load goes mainly along the short span. In a two way slab, load goes both ways to all four beams.',
       rows=R(('One-way', 'Mainly short span', 'info'), ('Two-way', 'Both directions', 'info'))),
  dict(title='Site meaning', text='This decides which bars are main bars. In a one way slab, main bars run along the short span. Always place bars exactly as per the drawing.',
       rows=R(('One-way main bars', 'Along short span', 'ok'), ('Final authority', 'Structural drawing', 'warn'))),
  dict(title='Example', text='Example. Slab six by two point five metres. Ratio two point four, so one way. Another slab five by four. Ratio one point two five, so two way.',
       rows=R(('6 ÷ 2.5 = 2.4 > 2 → one-way', '', 'eq'), ('5 ÷ 4 = 1.25 ≤ 2 → two-way', '', 'res'))),
  mist('en', 'One, swapping main and distribution bars. Two, using the ratio for a cantilever slab. Three, ignoring the drawing because of the thumb rule.',
       ['Main bars swapped', 'Ratio used for cantilever', 'Drawing ignored'])],
 'Got it, Sir! Long by short. More than two is one way.',
 ['Ratio = long ÷ short span', '> 2 → one-way', '≤ 2 → two-way', 'One-way main bars: short span', 'Drawing is final'], ref='IS 456')

# 10 te – Cement storage
d.add('te', 'సిమెంట్ స్టోరేజ్', 'Cement Storage on Site', 'Cement_Storage',
 'సార్, ఐదు వందల సిమెంట్ బ్యాగులు వస్తున్నాయి. ఎలా స్టోర్ చేయాలి?',
 'ప్రియా, సిమెంట్‌కు శత్రువు తేమ. పొడిగా ఉంచితే నాణ్యత నిలుస్తుంది.',
 [dict(title='గోడౌన్', text='వర్షం నీరు రాని, మూసి ఉన్న గోడౌన్ కావాలి. బ్యాగులను నేల మీద కాకుండా చెక్క పలకలు లేదా ప్లాట్‌ఫారమ్ మీద పెట్టాలి. గోడలకు దూరంగా ఉంచాలి.',
       rows=R(('గోడౌన్', 'మూసి, పొడిగా', 'ok'), ('నేల నుండి', 'పలకల మీద', 'ok'), ('గోడలకు', 'దూరంగా', 'ok'))),
  dict(title='స్టాక్ ఎత్తు', text='ఒక స్టాక్‌లో పది బ్యాగుల కంటే ఎక్కువ ఎత్తు పెట్టకూడదు. ఎక్కువైతే కింది బ్యాగులు గట్టిపడతాయి.',
       rows=R(('గరిష్ట ఎత్తు', '10 బ్యాగులు', 'unit'), ('ఎక్కువైతే', 'కింది బ్యాగులు గట్టిపడతాయి', 'warn'))),
  dict(title='ముందు వచ్చింది ముందు', text='ముందు వచ్చిన బ్యాగులను ముందు వాడాలి. ప్రతి లాట్‌కు తయారీ తేదీ రాయాలి. పాత సిమెంట్ అయితే టెస్ట్ చేసి వాడాలి, ఇది సైట్ ప్రాక్టీస్.',
       rows=R(('వాడకం', 'ముందు వచ్చింది ముందు', 'ok'), ('లాట్ లేబుల్', 'తయారీ తేదీ', 'ok'), ('పాత సిమెంట్', 'టెస్ట్ చేసి వాడండి', 'warn'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. వెయ్యి బ్యాగులు, పది ఎత్తు, అంటే వంద స్థానాలు. ఒక్కో స్థానం సున్నా పాయింట్ మూడు ఒకటి ఐదు చదరపు మీటర్లు అనుకుంటే ముప్పై ఒకటిన్నర. దారి కోసం ముప్పై శాతం కలిపితే సుమారు నలభై ఒక్క చదరపు మీటర్లు.',
       rows=R(('1000 ÷ 10 = 100 స్థానాలు', '', 'eq'), ('100 × 0.315 = 31.5 m²', '', 'eq'), ('31.5 × 1.3 = 40.95 ≈ 41 m²', '', 'res'))),
  mist('te', 'ఒకటి, బ్యాగులను నేరుగా నేల మీద పెట్టడం. రెండు, పది కంటే ఎత్తుగా స్టాక్ చేయడం. మూడు, కొత్త బ్యాగులను ముందు వాడడం.',
       ['నేల మీద బ్యాగులు', '10 కంటే ఎత్తు', 'కొత్తవి ముందు వాడడం'])],
 'అర్థమైంది సార్! పొడి గోడౌన్, పది బ్యాగుల ఎత్తు, ముందు వచ్చింది ముందు వాడాలి.',
 ['మూసి, పొడి గోడౌన్', 'పలకల మీద, గోడలకు దూరం', 'స్టాక్ ≤ 10 బ్యాగులు', 'ముందు వచ్చింది ముందు', 'పాత సిమెంట్ టెస్ట్ చేయండి'], ref='Site practice')

d.save()
