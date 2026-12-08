from build import Day, R, mist
d = Day('2026-12-10')

# 1 hi – Water cement ratio
d.add('hi', 'वॉटर सीमेंट रेशियो', 'Water–Cement Ratio', 'Water_Cement_Ratio',
 'सर, मज़दूर कहते हैं थोड़ा पानी और डालो, काम आसान होगा। क्या ठीक है?',
 'बिल्कुल नहीं प्रिया! ज़्यादा पानी यानी कम ताक़त। वॉटर सीमेंट रेशियो समझो।',
 [dict(title='रेशियो क्या है', text='वॉटर सीमेंट रेशियो बराबर पानी का वज़न भाग सीमेंट का वज़न। रेशियो बढ़े तो ताक़त और ड्यूरेबिलिटी दोनों घटती हैं।',
       rows=R(('w/c', 'पानी kg ÷ सीमेंट kg', 'eq'), ('ज़्यादा पानी', 'कम ताक़त, ज़्यादा पोर', 'warn'))),
  dict(title='IS 456 सीमा', text='आरसीसी में माइल्ड एक्सपोज़र पर अधिकतम शून्य दशमलव पाँच पाँच, मॉडरेट पर शून्य दशमलव पाँच, सीवियर पर शून्य दशमलव चार पाँच।',
       rows=R(('माइल्ड', '0.55', 'unit'), ('मॉडरेट', '0.50', 'unit'), ('सीवियर / वेरी सीवियर', '0.45', 'unit'), ('एक्सट्रीम', '0.40', 'unit'))),
  dict(title='न्यूनतम सीमेंट', text='उसी टेबल में न्यूनतम सीमेंट भी है। माइल्ड और मॉडरेट में तीन सौ किलो प्रति घन मीटर, सीवियर में तीन सौ बीस।',
       rows=R(('माइल्ड / मॉडरेट', '300 kg/m³', 'unit'), ('सीवियर', '320 kg/m³', 'unit'))),
  dict(title='उदाहरण', text='उदाहरण। सीमेंट तीन सौ अस्सी किलो, अधिकतम रेशियो शून्य दशमलव पाँच। अधिकतम पानी एक सौ नब्बे लीटर। अगर एक सौ सत्तर लीटर डाला, रेशियो शून्य दशमलव चार पाँच, ठीक है।',
       rows=R(('पानी ≤ 380 × 0.50 = 190 L', '', 'eq'), ('170 ÷ 380 = 0.45', '', 'eq'), ('0.45 ≤ 0.50 – ठीक', '', 'res'))),
  mist('hi', 'एक, साइट पर पानी डालकर स्लंप बढ़ाना। दो, एग्रीगेट की नमी नज़रअंदाज़ करना। तीन, वर्केबिलिटी के लिए प्लास्टिसाइज़र की जगह पानी।',
       ['साइट पर पानी', 'नमी नज़रअंदाज़', 'प्लास्टिसाइज़र की जगह पानी'])],
 'समझ गई सर! वर्केबिलिटी चाहिए तो पानी नहीं, प्लास्टिसाइज़र।',
 ['w/c = पानी ÷ सीमेंट', 'मॉडरेट: अधिकतम 0.50', 'न्यूनतम सीमेंट 300 kg/m³', 'ज़्यादा पानी = कम ताक़त', 'वर्केबिलिटी: प्लास्टिसाइज़र'], ref='IS 456 Table 5')

# 2 en – Bulking of sand
d.add('en', 'Bulking of Sand', 'Bulking of Sand', 'Bulking_of_Sand',
 'Sir, we mix mortar by volume using boxes. Does wet sand change the quantity?',
 'Yes Priya! Damp sand swells. This is called bulking, and it can make mortar weak.',
 [dict(title='What is bulking?', text='A thin film of water around sand grains pushes them apart. Damp sand takes more volume than dry sand, so a box of damp sand has less real sand.',
       rows=R(('Cause', 'Water film on grains', 'info'), ('Effect', 'Less sand per box', 'warn'))),
  dict(title='Field test', text='Fill a container with damp sand and measure its height. Then flood it with water and stir. The sand settles. Measure the new height.',
       rows=R(('Height damp', 'h1', 'unit'), ('Height after flooding', 'h2', 'unit'))),
  dict(title='Formula', text='Bulking percent equals h1 minus h2, divided by h2, times one hundred. Increase the sand volume by this percent when batching by volume.',
       rows=R(('Bulking %', '(h1 − h2) ÷ h2 × 100', 'eq'), ('Correction', 'Sand volume × (1 + bulking)', 'eq'))),
  dict(title='Example', text='Example. Damp sand two hundred millimetres. After flooding one hundred and sixty. Bulking is forty divided by one sixty, twenty five percent. One box becomes one point two five boxes.',
       rows=R(('(200 − 160) ÷ 160 = 25%', '', 'eq'), ('1 box → 1.25 boxes', '', 'res'))),
  mist('en', 'One, never testing bulking in monsoon. Two, using the same correction all day. Three, batching concrete by volume when weigh batching is specified.',
       ['No test in monsoon', 'Same correction all day', 'Volume batching when weigh batching specified'])],
 'Got it, Sir! Test the sand, then increase the sand boxes.',
 ['Damp sand bulks', 'Test: h1 damp, h2 flooded', 'Bulking = (h1 − h2) ÷ h2', 'Increase sand volume', 'Repeat when moisture changes'], ref='IS 2386 Part 3')

# 3 te – Tile quantity
d.add('te', 'టైల్స్ ఎన్ని కావాలి?', 'Floor Tile Quantity', 'Tile_Quantity',
 'సార్, ఒక గదికి ఎన్ని టైల్స్ ఆర్డర్ చేయాలి?',
 'ప్రియా, ఏరియా భాగం ఒక టైల్ ఏరియా, తర్వాత కటింగ్ వేస్టేజ్ కలపాలి.',
 [dict(title='గది ఏరియా', text='పొడవు గుణం వెడల్పు. గదిలో పెద్ద ఫిక్స్‌డ్ ఫర్నిచర్ లేదా ప్లాట్‌ఫామ్ ఉంటే ఆ ఏరియా తీసేయాలి.',
       rows=R(('ఏరియా', 'L × B', 'eq'), ('తీసేయండి', 'ఫిక్స్‌డ్ ప్లాట్‌ఫామ్', 'warn'))),
  dict(title='టైల్ ఏరియా', text='ఆరు వందల బై ఆరు వందల టైల్ ఏరియా సున్నా పాయింట్ మూడు ఆరు చదరపు మీటర్లు. జాయింట్ చాలా చిన్నది, సాధారణంగా వదిలేస్తారు.',
       rows=R(('600 × 600 టైల్', '0.36 m²', 'unit'))),
  dict(title='వేస్టేజ్', text='గోడల దగ్గర కటింగ్, విరిగే టైల్స్ కోసం వేస్టేజ్ కలపాలి. ఎంత అనేది కంపెనీ ప్రమాణం. ఐదు నుండి పది శాతం సాధారణం.',
       rows=R(('వేస్టేజ్', 'కంపెనీ ప్రమాణం (5–10%)', 'warn'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. గది నాలుగు బై మూడు, పన్నెండు చదరపు మీటర్లు. పన్నెండు భాగం సున్నా పాయింట్ మూడు ఆరు, ముప్పై మూడు పాయింట్ మూడు మూడు. ఐదు శాతం వేస్టేజ్‌తో ముప్పై ఐదు టైల్స్.',
       rows=R(('4 × 3 = 12 m²', '', 'eq'), ('12 ÷ 0.36 = 33.33', '', 'eq'), ('× 1.05 = 35 టైల్స్', '', 'res'))),
  mist('te', 'ఒకటి, వేస్టేజ్ లేకుండా ఆర్డర్ చేయడం. రెండు, ఒకే బ్యాచ్ షేడ్ చూడకపోవడం. మూడు, స్కర్టింగ్ టైల్స్ మర్చిపోవడం.',
       ['వేస్టేజ్ లేదు', 'షేడ్ బ్యాచ్ చూడలేదు', 'స్కర్టింగ్ మర్చిపోవడం'])],
 'అర్థమైంది సార్! ఏరియా భాగం టైల్ ఏరియా, తర్వాత వేస్టేజ్, ఒకే బ్యాచ్.',
 ['ఏరియా = L × B', '600 × 600 = 0.36 m²', 'టైల్స్ = ఏరియా ÷ టైల్ ఏరియా', 'వేస్టేజ్ కంపెనీ ప్రమాణం', 'స్కర్టింగ్ వేరుగా'], ref='Site practice')

# 4 hi – Paint quantity
d.add('hi', 'पेंट की मात्रा', 'Paint Quantity', 'Paint_Quantity',
 'सर, एक कमरे की दीवारों के लिए कितना पेंट मँगाना चाहिए?',
 'प्रिया, एरिया, कोट और पेंट के डिब्बे पर लिखी कवरेज से निकलता है।',
 [dict(title='एरिया', text='दीवारों का एरिया बराबर परिधि गुणा ऊँचाई। दरवाज़े और खिड़कियाँ, कॉन्ट्रैक्ट और मेज़रमेंट नियम के अनुसार घटाएँ।',
       rows=R(('दीवार एरिया', 'परिधि × ऊँचाई', 'eq'), ('ओपनिंग', 'नियम के अनुसार घटाएँ', 'warn'))),
  dict(title='कवरेज', text='हर पेंट की कवरेज अलग होती है। डिब्बे या डेटा शीट पर लिखी होती है, जैसे प्रति लीटर कितने वर्ग मीटर, एक कोट में।',
       rows=R(('कवरेज', 'डेटा शीट से', 'warn'), ('यूनिट', 'm² प्रति लीटर प्रति कोट', 'unit'))),
  dict(title='फ़ॉर्मूला', text='पेंट बराबर एरिया गुणा कोट की संख्या, भाग कवरेज। प्राइमर और पुट्टी अलग से गिनें।',
       rows=R(('पेंट', 'एरिया × कोट ÷ कवरेज', 'eq'), ('प्राइमर / पुट्टी', 'अलग', 'info'))),
  dict(title='उदाहरण', text='उदाहरण। दीवार एरिया पचास वर्ग मीटर, दो कोट, कवरेज दस वर्ग मीटर प्रति लीटर। पचास गुणा दो भाग दस, दस लीटर।',
       rows=R(('50 × 2 = 100 m²', '', 'eq'), ('100 ÷ 10 = 10 लीटर', '', 'res'))),
  mist('hi', 'एक, कोट की संख्या भूलना। दो, सब पेंट के लिए एक ही कवरेज मानना। तीन, छत का एरिया भूलना।',
       ['कोट भूलना', 'एक ही कवरेज', 'छत भूलना'])],
 'समझ गई सर! एरिया गुणा कोट भाग कवरेज।',
 ['एरिया = परिधि × ऊँचाई', 'ओपनिंग नियम से घटाएँ', 'कवरेज डेटा शीट से', 'पेंट = एरिया × कोट ÷ कवरेज', 'प्राइमर, पुट्टी अलग'], ref='IS 1200 Part 15')

# 5 en – Fe500 vs Fe500D
d.add('en', 'Fe500 vs Fe500D', 'Fe500 vs Fe500D TMT Bars', 'Fe500_vs_Fe500D',
 'Sir, the drawing says F e five hundred D, but the supplier offers F e five hundred. Both are five hundred, so it is fine?',
 'No Priya! Both have the same yield strength, but D bars are more ductile. Let us compare.',
 [dict(title='Same yield strength', text='Both grades have a minimum yield stress of five hundred newtons per square millimetre. The difference is ductility.',
       rows=R(('Yield stress', '≥ 500 N/mm² (both)', 'unit'))),
  dict(title='Strength ratio', text='Ultimate strength divided by yield strength must be at least one point zero eight for F e five hundred, and one point one zero for the D grade.',
       rows=R(('Fe500', 'UTS ÷ YS ≥ 1.08', 'unit'), ('Fe500D', 'UTS ÷ YS ≥ 1.10', 'unit'))),
  dict(title='Elongation', text='Minimum elongation is twelve percent for F e five hundred and sixteen percent for the D grade. The D grade also has tighter limits on carbon, sulphur and phosphorus.',
       rows=R(('Fe500', '≥ 12%', 'unit'), ('Fe500D', '≥ 16%', 'unit'), ('Chemistry', 'Tighter for D', 'info'))),
  dict(title='Example', text='Example. Mill test certificate shows yield five hundred and forty, ultimate five hundred and ninety, elongation fourteen percent. Ratio one point zero nine. It passes F e five hundred, but fails the D grade.',
       rows=R(('590 ÷ 540 = 1.09', '', 'eq'), ('1.09 < 1.10 and 14% < 16%', '', 'eq'), ('Fe500 yes • Fe500D no', '', 'res'))),
  mist('en', 'One, accepting the plain grade where the D grade is specified. Two, not checking the mill test certificate. Three, mixing grades in one stack.',
       ['Wrong grade accepted', 'MTC not checked', 'Mixed stacks'])],
 'Got it, Sir! Same yield, but D means more ductility. Check the certificate.',
 ['Both: yield ≥ 500', 'Ratio: 1.08 vs 1.10', 'Elongation: 12% vs 16%', 'D: tighter chemistry', 'Check MTC for every lot'], ref='IS 1786')

# 6 te – Rate analysis
d.add('te', 'రేట్ అనాలిసిస్ బేసిక్స్', 'Rate Analysis Basics', 'Rate_Analysis',
 'సార్, ఒక ఐటమ్ రేట్ ఎలా తయారు చేస్తారు?',
 'ప్రియా, మెటీరియల్, లేబర్, టూల్స్ కలిపి, తర్వాత ఓవర్‌హెడ్, ప్రాఫిట్ కలుపుతారు. సీపీడబ్ల్యూడీ పద్ధతి చూద్దాం.',
 [dict(title='నేరుగా ఖర్చు', text='ఒక యూనిట్ పనికి కావలసిన మెటీరియల్, లేబర్, టూల్స్ అండ్ ప్లాంట్ ఖర్చు కలపాలి.',
       rows=R(('మెటీరియల్', 'పరిమాణం × రేట్', 'eq'), ('లేబర్', 'మనుషులు × కూలీ', 'eq'), ('టూల్స్ & ప్లాంట్', 'అద్దె / వాడకం', 'eq'))),
  dict(title='నీటి ఛార్జీలు', text='సీపీడబ్ల్యూడీ పద్ధతిలో నీటి ఛార్జీలు ఒక శాతం కలుపుతారు.',
       rows=R(('నీటి ఛార్జీలు', '1%', 'unit'))),
  dict(title='ఓవర్‌హెడ్, ప్రాఫిట్', text='తర్వాత కాంట్రాక్టర్ ఓవర్‌హెడ్ మరియు ప్రాఫిట్ పదిహేను శాతం కలుపుతారు. ప్రైవేట్ కాంట్రాక్ట్‌లో శాతం వేరుగా ఉండవచ్చు.',
       rows=R(('ఓవర్‌హెడ్ + ప్రాఫిట్', '15% (సీపీడబ్ల్యూడీ)', 'unit'), ('ప్రైవేట్', 'కాంట్రాక్ట్ ప్రకారం', 'warn'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. మెటీరియల్ ఐదు వేలు, లేబర్ పదిహేను వందలు, టూల్స్ వంద, మొత్తం ఆరు వేల ఆరు వందలు. నీటి ఛార్జీలతో ఆరు వేల ఆరు వందల అరవై ఆరు. పదిహేను శాతం కలిపితే ఏడు వేల ఆరు వందల అరవై ఐదు పాయింట్ తొమ్మిది.',
       rows=R(('5000 + 1500 + 100 = 6600', '', 'eq'), ('× 1.01 = 6666', '', 'eq'), ('× 1.15 = 7665.90 ప్రతి యూనిట్', '', 'res'))),
  mist('te', 'ఒకటి, వేస్టేజ్ లేకుండా మెటీరియల్ పరిమాణం. రెండు, పాత మార్కెట్ రేట్లు వాడడం. మూడు, జీఎస్టీని రేట్‌లో రెండుసార్లు కలపడం.',
       ['వేస్టేజ్ లేదు', 'పాత రేట్లు', 'జీఎస్టీ రెండుసార్లు'])],
 'అర్థమైంది సార్! డైరెక్ట్ ఖర్చు, ఒక శాతం నీరు, పదిహేను శాతం ఓవర్‌హెడ్ ప్రాఫిట్.',
 ['మెటీరియల్ + లేబర్ + T&P', 'నీటి ఛార్జీలు 1%', 'ఓవర్‌హెడ్ + ప్రాఫిట్ 15%', 'ప్రస్తుత మార్కెట్ రేట్లు', 'జీఎస్టీ ఒక్కసారే'], ref='CPWD DAR')

# 7 hi – Measurement book
d.add('hi', 'मेज़रमेंट बुक', 'Measurement Book (MB)', 'Measurement_Book',
 'सर, मेज़रमेंट बुक में एंट्री कैसे लिखते हैं?',
 'प्रिया, एमबी बिल का कानूनी आधार है। इसमें गलती मत करना।',
 [dict(title='एमबी क्या है', text='मेज़रमेंट बुक में साइट पर लिए गए हर नाप लिखे जाते हैं। इसी से बिल की मात्रा आती है।',
       rows=R(('एमबी', 'नाप का रिकॉर्ड', 'info'), ('उपयोग', 'बिल का आधार', 'ok'))),
  dict(title='कॉलम', text='तारीख, आइटम नंबर, विवरण, संख्या, लंबाई, चौड़ाई, गहराई और मात्रा। हर पेज पर नंबर और साइन।',
       rows=R(('कॉलम', 'Nos • L • B • D • मात्रा', 'unit'), ('हर पेज', 'नंबर + साइन', 'ok'))),
  dict(title='नियम', text='कुछ मिटाना नहीं। गलती काटकर सही लिखें और इनिशियल करें। पेंसिल नहीं, पेन से लिखें।',
       rows=R(('मिटाना', 'मना', 'no'), ('गलती', 'काटें + इनिशियल', 'ok'), ('लिखें', 'पेन से', 'ok'))),
  dict(title='उदाहरण', text='उदाहरण। दो दीवारें, लंबाई तीन मीटर, मोटाई शून्य दशमलव दो तीन, ऊँचाई तीन मीटर। दो गुणा तीन गुणा शून्य दशमलव दो तीन गुणा तीन, चार दशमलव एक चार घन मीटर।',
       rows=R(('2 × 3.0 × 0.23 × 3.0', '', 'eq'), ('= 4.14 m³', '', 'res'))),
  mist('hi', 'एक, बाद में याद से लिखना। दो, व्हाइटनर लगाना। तीन, ड्रॉइंग रेफ़रेंस न लिखना।',
       ['याद से लिखना', 'व्हाइटनर', 'ड्रॉइंग रेफ़रेंस नहीं'])],
 'समझ गई सर! साइट पर नाप, पेन से एंट्री, कोई मिटाना नहीं।',
 ['एमबी = बिल का आधार', 'Nos • L • B • D • मात्रा', 'पेज नंबर और साइन', 'मिटाना मना, काटकर इनिशियल', 'ड्रॉइंग रेफ़रेंस लिखें'], ref='CPWD Works Manual')

# 8 en – PCC under footing
d.add('en', 'PCC Below Footings', 'PCC Quantity Below Footings', 'PCC_Below_Footing',
 'Sir, the footing is one point five metres square. Is the lean concrete the same size?',
 'No Priya. PCC usually projects beyond the footing. Check the projection on the drawing.',
 [dict(title='Why PCC?', text='Plain cement concrete gives a clean, level base for the footing steel and shuttering. It is not structural.',
       rows=R(('Purpose', 'Clean level base', 'info'), ('Typical grade', 'As per drawing', 'warn'))),
  dict(title='Size', text='PCC length equals footing length plus two projections. Width the same way. Projection and thickness come from the drawing.',
       rows=R(('Length', 'L + 2p', 'eq'), ('Width', 'B + 2p', 'eq'), ('Thickness', 'As per drawing', 'warn'))),
  dict(title='Quantity', text='Volume is length times width times thickness, times the number of footings of that type.',
       rows=R(('Volume', '(L + 2p) × (B + 2p) × t × Nos', 'eq'))),
  dict(title='Example', text='Example. Footing one point five square, projection one hundred and fifty, thickness one hundred. One point eight by one point eight by zero point one is zero point three two four cubic metres. Ten footings, three point two four.',
       rows=R(('1.5 + 2 × 0.15 = 1.8 m', '', 'eq'), ('1.8 × 1.8 × 0.1 = 0.324 m³', '', 'eq'), ('× 10 = 3.24 m³', '', 'res'))),
  mist('en', 'One, taking the footing size for PCC. Two, forgetting the number of footings. Three, adding PCC into the RCC quantity.',
       ['Footing size used', 'Nos forgotten', 'Mixed with RCC'])],
 'Got it, Sir! Add projections, multiply by number, keep PCC separate.',
 ['PCC = clean level base', 'Size = footing + 2 projections', 'Thickness from drawing', 'Multiply by Nos', 'Separate item from RCC'], ref='IS 1200 Part 2')

# 9 te – Construction joints
d.add('te', 'కన్‌స్ట్రక్షన్ జాయింట్', 'Construction Joints', 'Construction_Joints',
 'సార్, సాయంత్రం కాంక్రీట్ ఆపాలి. స్లాబ్‌లో ఎక్కడ ఆపాలి?',
 'ప్రియా, కన్‌స్ట్రక్షన్ జాయింట్ సరైన చోట ఉండాలి. లేకపోతే బలహీన భాగం అవుతుంది.',
 [dict(title='ఎక్కడ పెట్టాలి', text='షియర్ ఫోర్స్ తక్కువగా ఉన్న చోట పెట్టాలి. స్లాబ్, బీమ్‌లో సాధారణంగా స్పాన్ మధ్య భాగంలో. సపోర్ట్ దగ్గర వద్దు.',
       rows=R(('ఎక్కడ', 'షియర్ తక్కువ చోట', 'ok'), ('స్లాబ్ / బీమ్', 'స్పాన్ మధ్య భాగం', 'ok'), ('సపోర్ట్ దగ్గర', 'వద్దు', 'no'))),
  dict(title='దిశ', text='జాయింట్ మెంబర్‌కు లంబంగా, నిలువుగా ఉండాలి. వాలుగా వదిలేయకూడదు. స్టాపర్ బోర్డ్ వాడాలి.',
       rows=R(('దిశ', 'మెంబర్‌కు లంబంగా', 'ok'), ('స్టాపర్ బోర్డ్', 'వాడండి', 'ok'))),
  dict(title='మళ్లీ మొదలుపెట్టేటప్పుడు', text='పాత కాంక్రీట్ పైన ఉన్న పలుచని పొరను తీసేసి, గరుకుగా చేసి, తడిపి, సిమెంట్ స్లర్రీ లేదా బాండింగ్ ఏజెంట్ వేసి కొత్త కాంక్రీట్ పోయాలి.',
       rows=R(('పై పొర', 'తీసేయండి, గరుకు చేయండి', 'info'), ('తడపండి', 'నీరు నిల్వ లేకుండా', 'info'), ('స్లర్రీ / బాండింగ్', 'తర్వాత కాంక్రీట్', 'info'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. బీమ్ స్పాన్ ఆరు మీటర్లు. మధ్య మూడో భాగం, అంటే రెండు నుండి నాలుగు మీటర్ల మధ్యలో జాయింట్. ఇది సైట్ ప్రాక్టీస్, డిజైనర్‌తో నిర్ధారించండి.',
       rows=R(('6 ÷ 3 = 2 m', '', 'eq'), ('జాయింట్: 2 m – 4 m మధ్య', '', 'eq'), ('డిజైనర్‌తో నిర్ధారించండి', '', 'res'))),
  mist('te', 'ఒకటి, కాలమ్ దగ్గర జాయింట్ వదిలేయడం. రెండు, పాత ఉపరితలం శుభ్రం చేయకపోవడం. మూడు, వాలుగా జాయింట్.',
       ['సపోర్ట్ దగ్గర జాయింట్', 'శుభ్రం చేయలేదు', 'వాలు జాయింట్'])],
 'అర్థమైంది సార్! స్పాన్ మధ్యలో, నిలువుగా, శుభ్రం చేసి మళ్లీ మొదలు.',
 ['షియర్ తక్కువ చోట', 'స్లాబ్ / బీమ్: మధ్య మూడో భాగం', 'మెంబర్‌కు లంబంగా', 'పై పొర తీసి, తడిపి, స్లర్రీ', 'డిజైనర్‌తో నిర్ధారించండి'], ref='IS 456 Cl. 13.4')

# 10 hi – Nominal mix
d.add('hi', 'नॉमिनल मिक्स अनुपात', 'Nominal Concrete Mix Ratios', 'Nominal_Mix',
 'सर, M15 और M20 के नॉमिनल मिक्स अनुपात क्या हैं?',
 'प्रिया, IS 456 की टेबल में दिए हैं। लेकिन नॉमिनल मिक्स सिर्फ़ M20 तक ही चलता है।',
 [dict(title='अनुपात', text='M5 एक, पाँच, दस। M7.5 एक, चार, आठ। M10 एक, तीन, छह। M15 एक, दो, चार। M20 एक, डेढ़, तीन।',
       rows=R(('M5 / M7.5', '1:5:10 • 1:4:8', 'unit'), ('M10', '1:3:6', 'unit'), ('M15', '1:2:4', 'unit'), ('M20', '1:1.5:3', 'unit'))),
  dict(title='प्रति बैग एग्रीगेट', text='IS 456 पचास किलो सीमेंट पर कुल एग्रीगेट देता है। M20 के लिए दो सौ पचास किलो, M15 के लिए तीन सौ तीस किलो।',
       rows=R(('M20', '250 kg / बैग', 'unit'), ('M15', '330 kg / बैग', 'unit'), ('M10', '480 kg / बैग', 'unit'))),
  dict(title='पानी', text='पचास किलो सीमेंट पर पानी। M20 में तीस लीटर, M15 में बत्तीस, M10 में चौंतीस लीटर।',
       rows=R(('M20', '30 L', 'unit'), ('M15', '32 L', 'unit'), ('M10', '34 L', 'unit'))),
  dict(title='उदाहरण', text='उदाहरण। M20 नॉमिनल, दो बैग सीमेंट। एग्रीगेट पाँच सौ किलो, पानी साठ लीटर। M25 और उससे ऊपर के लिए डिज़ाइन मिक्स ज़रूरी है।',
       rows=R(('एग्रीगेट = 2 × 250 = 500 kg', '', 'eq'), ('पानी = 2 × 30 = 60 L', '', 'eq'), ('M25+ = डिज़ाइन मिक्स', '', 'res'))),
  mist('hi', 'एक, M25 के लिए नॉमिनल मिक्स इस्तेमाल करना। दो, पानी अंदाज़े से डालना। तीन, बिना नापे टोकरी से बैचिंग।',
       ['M25 नॉमिनल', 'अंदाज़े से पानी', 'बिना नाप बैचिंग'])],
 'समझ गई सर! नॉमिनल सिर्फ़ M20 तक, उसके ऊपर डिज़ाइन मिक्स।',
 ['M20 = 1 : 1.5 : 3', 'M15 = 1 : 2 : 4', 'M20: 250 kg एग्रीगेट, 30 L पानी / बैग', 'नॉमिनल मिक्स M20 तक', 'M25+ डिज़ाइन मिक्स'], ref='IS 456 Table 9')

d.save()
