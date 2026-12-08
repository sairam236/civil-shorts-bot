from build import Day, R, mist
d = Day('2026-12-14')

# 1 te – Beam concrete deductions
d.add('te', 'బీమ్ కాంక్రీట్ – జంక్షన్ కటింగ్', 'Beam Concrete – Deductions at Junctions', 'Beam_Concrete',
 'సార్, బీమ్ కాంక్రీట్‌కు సెంటర్ టు సెంటర్ పొడవు తీసుకోవచ్చా?',
 'లేదు ప్రియా! కాలమ్ లోపలి భాగం, స్లాబ్ భాగం ఇప్పటికే లెక్కలో ఉంటాయి. రెండు సార్లు లెక్కించకూడదు.',
 [dict(title='పొడవు', text='బీమ్ పొడవు కాలమ్ ముఖం నుండి కాలమ్ ముఖం వరకు, అంటే క్లియర్ స్పాన్. కాలమ్ లోపల భాగం కాలమ్ లెక్కలో వస్తుంది.',
       rows=R(('పొడవు', 'క్లియర్ స్పాన్', 'eq'), ('కాలమ్ లోపల', 'కాలమ్ లెక్కలో', 'info'))),
  dict(title='లోతు', text='డ్రాయింగ్‌లో బీమ్ లోతులో స్లాబ్ మందం కూడా ఉంటుంది. స్లాబ్‌ను పూర్తిగా లెక్కిస్తే, బీమ్‌ను స్లాబ్ కింద భాగం మాత్రమే తీసుకోవాలి.',
       rows=R(('బీమ్ లోతు', 'D − స్లాబ్ మందం', 'eq'), ('పద్ధతి', 'కాంట్రాక్ట్ ప్రకారం', 'warn'))),
  dict(title='ఫార్ములా', text='బీమ్ కాంక్రీట్ సమానం వెడల్పు ఇంటూ, లోతు మైనస్ స్లాబ్, ఇంటూ క్లియర్ స్పాన్.',
       rows=R(('వాల్యూమ్', 'b × (D − t) × క్లియర్ స్పాన్', 'eq'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. బీమ్ రెండు వందల ముప్పై బై నాలుగు వందల యాభై, స్లాబ్ నూట యాభై. సెంటర్ టు సెంటర్ ఐదు మీటర్లు, కాలమ్ మూడు వందలు. క్లియర్ స్పాన్ నాలుగు పాయింట్ ఏడు. వాల్యూమ్ సున్నా పాయింట్ మూడు రెండు నాలుగు మూడు క్యూబిక్ మీటర్లు.',
       rows=R(('క్లియర్ = 5.0 − 0.3 = 4.7 m', '', 'eq'), ('0.23 × (0.45 − 0.15) × 4.7', '', 'eq'), ('= 0.3243 m³', '', 'res'))),
  mist('te', 'ఒకటి, సెంటర్ టు సెంటర్ పొడవు తీసుకోవడం. రెండు, స్లాబ్ భాగాన్ని బీమ్‌లో కూడా లెక్కించడం. మూడు, బీమ్ సైజ్ మారిన చోట పాత సైజ్ వాడడం.',
       ['సెంటర్ టు సెంటర్', 'స్లాబ్ రెండు సార్లు', 'పాత సైజ్'])],
 'అర్థమైంది సార్! క్లియర్ స్పాన్, స్లాబ్ కింద లోతు మాత్రమే.',
 ['పొడవు = క్లియర్ స్పాన్', 'లోతు = D − స్లాబ్', 'b × (D − t) × L', 'ఉదాహరణ = 0.3243 m³', 'కాంట్రాక్ట్ పద్ధతి చూడండి'], ref='Contract method of measurement')

# 2 hi – DPR
d.add('hi', 'डेली प्रोग्रेस रिपोर्ट', 'Daily Progress Report (DPR)', 'Daily_Progress_Report',
 'सर, PM ने रोज़ DPR भेजने को कहा है। उसमें क्या लिखूँ?',
 'प्रिया, DPR साइट का रोज़ का आईना है। बाद में बिल और क्लेम में यही काम आता है।',
 [dict(title='क्या लिखें', text='आज का काम मात्रा के साथ, लेबर कितनी, मशीनें कितनी, और कौन सा मटीरियल आया और लगा।',
       rows=R(('काम', 'आइटम + मात्रा', 'ok'), ('लेबर', 'ट्रेड के हिसाब से', 'ok'), ('मशीन', 'चली / ख़राब', 'ok'), ('मटीरियल', 'आया / लगा', 'ok'))),
  dict(title='रुकावटें', text='ड्रॉइंग की कमी, बारिश, मटीरियल की कमी, या क्लाइंट का कोई निर्देश, सब तारीख के साथ लिखो।',
       rows=R(('ड्रॉइंग की कमी', 'लिखो', 'warn'), ('बारिश / मौसम', 'लिखो', 'warn'), ('क्लाइंट निर्देश', 'लिखो', 'warn'))),
  dict(title='सुरक्षा और फ़ोटो', text='कोई सुरक्षा घटना हुई तो लिखो। तारीख वाली फ़ोटो लगाओ। रिपोर्ट रोज़ एक ही समय पर भेजो।',
       rows=R(('सुरक्षा घटना', 'ज़रूर लिखो', 'warn'), ('फ़ोटो', 'तारीख के साथ', 'ok'), ('समय', 'रोज़ एक ही समय', 'ok'))),
  dict(title='उदाहरण', text='उदाहरण। इस हफ़्ते योजना एक सौ बीस घन मीटर कंक्रीट की थी, हुआ छियानवे। प्रगति अस्सी प्रतिशत। DPR में कारण लिखो, जैसे दो दिन बारिश।',
       rows=R(('96 ÷ 120 = 0.80', '', 'eq'), ('प्रगति = 80%', '', 'eq'), ('कारण लिखो', '', 'res'))),
  mist('hi', 'एक, सिर्फ़ काम लिखना, रुकावट नहीं। दो, शाम की जगह अगले दिन भरना। तीन, मात्रा की जगह सिर्फ़ प्रतिशत लिखना।',
       ['रुकावट नहीं लिखी', 'देर से भरना', 'मात्रा नहीं'])],
 'समझ गई सर! काम, लेबर, मशीन, मटीरियल, रुकावट, और फ़ोटो।',
 ['काम मात्रा के साथ', 'लेबर, मशीन, मटीरियल', 'रुकावटें तारीख के साथ', 'सुरक्षा घटना, फ़ोटो', 'प्रगति % = किया ÷ योजना'], ref='Company standard')

# 3 en – M-sand vs river sand
d.add('en', 'M-sand vs River Sand', 'Manufactured Sand vs River Sand', 'Msand_vs_River_Sand',
 'Sir, the project is switching from river sand to M sand. What should I check?',
 'Priya, manufactured sand is crushed stone sand. IS 383 allows it, but quality checks are important.',
 [dict(title='What is M-sand', text='M sand is made by crushing hard stone and shaping it in a crusher. Particles are more angular than river sand.',
       rows=R(('Source', 'Crushed hard stone', 'info'), ('Particle shape', 'More angular', 'info'), ('Code', 'IS 383', 'unit'))),
  dict(title='Checks', text='Check the grading zone by sieve analysis. Check the very fine dust passing seventy five micron against your specification. Avoid flaky particles.',
       rows=R(('Sieve analysis', 'Grading zone', 'ok'), ('Passing 75 micron', 'Within spec limit', 'warn'), ('Flaky particles', 'Avoid', 'no'))),
  dict(title='Site effects', text='Angular sand may need slightly more water or a plasticiser for the same workability. Do not add extra water on site. Adjust the mix design.',
       rows=R(('Workability', 'Adjust mix design', 'warn'), ('Extra water on site', 'No', 'no'))),
  dict(title='Example', text='Example. One thousand gram sample. One hundred and twenty grams pass the seventy five micron sieve. That is twelve percent. Compare it with the limit in your specification before approving.',
       rows=R(('120 ÷ 1000 × 100 = 12%', '', 'eq'), ('Compare with spec limit', '', 'res'))),
  mist('en', 'One, accepting M sand without a sieve test. Two, adding water to fix workability. Three, mixing two sand sources without a new trial.',
       ['No sieve test', 'Water added on site', 'Sources mixed'])],
 'Got it, Sir! Grading, fines, shape, and adjust the mix, not the water.',
 ['M-sand = crushed stone sand', 'Allowed by IS 383', 'Check grading zone', 'Check fines vs spec', 'Adjust mix, never add water'], ref='IS 383')

# 4 te – Lap location
d.add('te', 'ల్యాప్ ఎక్కడ ఇవ్వాలి', 'Lap Location in Beams and Columns', 'Lap_Location',
 'సార్, స్టీల్ ల్యాప్ ఎక్కడైనా ఇవ్వవచ్చా?',
 'లేదు ప్రియా! ఎక్కువ ఒత్తిడి ఉన్న చోట ల్యాప్ వద్దు. భూకంప డిటైలింగ్ కోడ్ ఐ ఎస్ పదమూడు వేల తొమ్మిది వందల ఇరవై స్పష్టంగా చెప్తుంది.',
 [dict(title='కాలమ్‌లో', text='కాలమ్‌లో ల్యాప్ మధ్యలో సగం పొడవులో మాత్రమే ఇవ్వాలి. కింద, పైన జాయింట్ దగ్గర వద్దు.',
       rows=R(('కాలమ్', 'మధ్య సగం పొడవులో', 'ok'), ('జాయింట్ దగ్గర', 'వద్దు', 'no'))),
  dict(title='బీమ్‌లో', text='బీమ్‌లో ల్యాప్ జాయింట్ లోపల వద్దు. జాయింట్ ముఖం నుండి రెండు రెట్లు ఎఫెక్టివ్ డెప్త్ లోపల కూడా వద్దు.',
       rows=R(('జాయింట్ లోపల', 'వద్దు', 'no'), ('జాయింట్ నుండి 2d లోపల', 'వద్దు', 'no'))),
  dict(title='ఇతర నియమాలు', text='ల్యాప్ పొడవులో స్టిరప్స్ దగ్గరగా పెట్టాలి. ఒకే చోట అన్ని బార్లకు ల్యాప్ ఇవ్వకూడదు, మార్చి మార్చి ఇవ్వాలి. డ్రాయింగ్‌లో ఉన్నదే అంతిమం.',
       rows=R(('ల్యాప్ పొడవులో', 'దగ్గర స్టిరప్స్', 'ok'), ('ల్యాప్స్', 'మార్చి మార్చి', 'ok'), ('అంతిమం', 'డ్రాయింగ్', 'warn'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. కాలమ్ ఎత్తు మూడు మీటర్లు. మధ్య సగం అంటే సున్నా పాయింట్ ఏడు ఐదు నుండి రెండు పాయింట్ రెండు ఐదు మీటర్ల మధ్య. ల్యాప్ ఈ భాగంలోనే ఉండాలి.',
       rows=R(('3.0 ÷ 4 = 0.75 m', '', 'eq'), ('ల్యాప్ జోన్: 0.75 m → 2.25 m', '', 'res'))),
  mist('te', 'ఒకటి, కాలమ్‌లో స్లాబ్ లెవెల్ దగ్గరే ల్యాప్ ఇవ్వడం. రెండు, అన్ని బార్లకు ఒకే చోట ల్యాప్. మూడు, ల్యాప్ దగ్గర స్టిరప్స్ దూరంగా పెట్టడం.',
       ['స్లాబ్ లెవెల్ దగ్గర ల్యాప్', 'అన్నీ ఒకే చోట', 'దూర స్టిరప్స్'])],
 'అర్థమైంది సార్! కాలమ్ మధ్య సగంలో, బీమ్ జాయింట్‌కు దూరంగా, మార్చి మార్చి.',
 ['కాలమ్: మధ్య సగం పొడవులో', 'బీమ్: జాయింట్‌లో వద్దు', 'జాయింట్ నుండి 2d లోపల వద్దు', 'ల్యాప్స్ మార్చి మార్చి', 'డ్రాయింగ్ అంతిమం'], ref='IS 13920')

# 5 hi – Backfilling quantity
d.add('hi', 'बैकफ़िलिंग की मात्रा', 'Earthwork Backfilling Quantity', 'Backfilling_Quantity',
 'सर, फ़ुटिंग के बाद कितनी मिट्टी वापस भरेंगे, ये कैसे निकालें?',
 'प्रिया, खुदाई के वॉल्यूम में से ज़मीन के नीचे बना सारा काम घटा दो।',
 [dict(title='फ़ॉर्मूला', text='बैकफ़िल बराबर खुदाई का वॉल्यूम, माइनस PCC, फ़ुटिंग, और ज़मीन के नीचे कॉलम या पेडस्टल का वॉल्यूम।',
       rows=R(('बैकफ़िल', 'खुदाई − नीचे का सारा काम', 'eq'))),
  dict(title='क्या घटाएँ', text='PCC, फ़ुटिंग, ज़मीन स्तर तक कॉलम, और प्लिंथ बीम का नीचे वाला हिस्सा। ड्रॉइंग से हर साइज़ लो।',
       rows=R(('PCC', 'घटाओ', 'eq'), ('फ़ुटिंग', 'घटाओ', 'eq'), ('कॉलम ज़मीन तक', 'घटाओ', 'eq'))),
  dict(title='कॉम्पैक्शन', text='भराई परतों में करो, हर परत को पानी देकर दबाओ। परत की मोटाई स्पेसिफ़िकेशन से लो।',
       rows=R(('परतें', 'स्पेसिफ़िकेशन के अनुसार', 'warn'), ('हर परत', 'पानी + कॉम्पैक्शन', 'ok'))),
  dict(title='उदाहरण', text='उदाहरण। खुदाई छह दशमलव छह एक पाँच घन मीटर। PCC शून्य दशमलव दो आठ नौ, फ़ुटिंग शून्य दशमलव नौ, कॉलम शून्य दशमलव एक तीन पाँच। बैकफ़िल पाँच दशमलव दो नौ एक घन मीटर।',
       rows=R(('खुदाई 2.1 × 2.1 × 1.5 = 6.615', '', 'eq'), ('PCC 0.289 + फ़ुटिंग 0.900 + कॉलम 0.135 = 1.324', '', 'eq'), ('बैकफ़िल = 6.615 − 1.324 = 5.291 m³', '', 'res'))),
  mist('hi', 'एक, कॉलम का हिस्सा घटाना भूलना। दो, एक ही बार में पूरी मिट्टी भर देना। तीन, कचरा और मलबा भराई में डालना।',
       ['कॉलम नहीं घटाया', 'एक बार में भराई', 'मलबा भरा'])],
 'समझ गई सर! खुदाई में से नीचे का सारा काम घटाओ, फिर परतों में भराई।',
 ['बैकफ़िल = खुदाई − नीचे का काम', 'PCC, फ़ुटिंग, कॉलम घटाओ', 'परतों में भराई', 'हर परत कॉम्पैक्ट', 'उदाहरण = 5.291 m³'], ref='Contract method of measurement')

# 6 en – Scaffolding checks
d.add('en', 'Scaffolding Checks', 'Scaffolding Safety Checks', 'Scaffolding_Checks',
 'Sir, the scaffold for external plaster is ready. What should I check before workers climb?',
 'Priya, check it from the bottom to the top. Then tag it.',
 [dict(title='Base', text='Standards must sit on base plates and sole boards on firm ground. No bricks or loose blocks under the legs.',
       rows=R(('Base plates + sole boards', 'Yes', 'ok'), ('Bricks under legs', 'No', 'no'))),
  dict(title='Frame and ties', text='Check bracing, couplers and ties to the building. A scaffold that is not tied can tip over.',
       rows=R(('Bracing', 'Complete', 'ok'), ('Couplers', 'Tight', 'ok'), ('Ties to building', 'As per design', 'warn'))),
  dict(title='Platform', text='Working platforms must be fully boarded with no gaps, with guardrails, mid rails and toe boards. Then put a green tag if safe, or red if not.',
       rows=R(('Platform', 'Fully boarded', 'ok'), ('Guardrails + toe boards', 'Yes', 'ok'), ('Tag', 'Green safe / red unsafe', 'info'))),
  dict(title='Example', text='Example. Platform width zero point nine metres. Boards are two hundred and twenty five millimetres wide. You need four boards side by side, with no gaps.',
       rows=R(('0.900 ÷ 0.225 = 4 boards', '', 'eq'), ('Width as per company standard', '', 'res'))),
  mist('en', 'One, legs resting on loose bricks. Two, removing ties to finish plaster and not replacing them. Three, workers climbing the frame instead of a ladder.',
       ['Legs on bricks', 'Ties removed', 'Climbing the frame'])],
 'Got it, Sir! Base, frame, ties, platform, then tag.',
 ['Base plates + sole boards', 'Bracing, couplers, ties', 'Fully boarded platform', 'Guardrails + toe boards', 'Green or red tag'], ref='Company safety standard')

# 7 te – Soaking bricks
d.add('te', 'ఇటుకలు నానబెట్టడం', 'Soaking Bricks Before Laying', 'Soaking_Bricks',
 'సార్, ఇటుకలను ఎందుకు నీళ్ళలో నానబెట్టాలి?',
 'ప్రియా, పొడి ఎర్ర ఇటుక మోర్టార్‌లోని నీటిని పీల్చేస్తుంది. అప్పుడు మోర్టార్ బలంగా అతుక్కోదు.',
 [dict(title='ఎందుకు', text='మోర్టార్ గట్టిపడడానికి నీరు కావాలి. పొడి ఇటుక ఆ నీటిని లాగేస్తే, జాయింట్ బలహీనంగా, పొడిగా అవుతుంది.',
       rows=R(('పొడి ఇటుక', 'మోర్టార్ నీరు పీలుస్తుంది', 'warn'), ('ఫలితం', 'బలహీన జాయింట్', 'no'))),
  dict(title='ఎలా', text='కాల్చిన మట్టి ఇటుకలను వాడే ముందు నీటిలో నానబెట్టాలి. పైన ఉపరితలం కొంచెం ఆరిన తర్వాత వేయాలి. ఎంతసేపు అనేది సైట్ ప్రాక్టీస్.',
       rows=R(('మట్టి ఇటుకలు', 'నానబెట్టండి', 'ok'), ('వేసే ముందు', 'ఉపరితలం కొంచెం ఆరాలి', 'info'), ('బ్లాక్స్', 'తయారీదారు సూచన', 'warn'))),
  dict(title='నీటి శోషణ టెస్ట్', text='ఇటుకను ఆరబెట్టి తూకం వేయాలి. ఇరవై నాలుగు గంటలు నీటిలో ఉంచి మళ్ళీ తూకం వేయాలి. పెరిగిన బరువు శాతం శోషణ.',
       rows=R(('శోషణ %', '(తడి − పొడి) ÷ పొడి × 100', 'eq'), ('నానబెట్టడం', '24 గంటలు', 'unit'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. పొడి ఇటుక మూడు కిలోలు, తడి ఇటుక మూడు పాయింట్ నాలుగు ఐదు కిలోలు. పెరిగింది సున్నా పాయింట్ నాలుగు ఐదు. శోషణ పదిహేను శాతం. స్పెసిఫికేషన్ పరిమితితో పోల్చండి.',
       rows=R(('3.45 − 3.00 = 0.45 kg', '', 'eq'), ('0.45 ÷ 3.00 × 100 = 15%', '', 'eq'), ('స్పెసిఫికేషన్‌తో పోల్చండి', '', 'res'))),
  mist('te', 'ఒకటి, పొడి ఇటుకలతో నేరుగా కట్టడం. రెండు, నీరు కారుతున్న ఇటుకలు వెంటనే వేయడం. మూడు, అన్ని రకాల బ్లాక్స్‌కు ఒకే నియమం వాడడం.',
       ['పొడి ఇటుకలు', 'నీరు కారే ఇటుకలు', 'అన్ని బ్లాక్స్‌కు ఒకే నియమం'])],
 'అర్థమైంది సార్! మట్టి ఇటుకలు నానబెట్టాలి, ఉపరితలం కొంచెం ఆరిన తర్వాత వేయాలి.',
 ['పొడి ఇటుక మోర్టార్ నీరు పీలుస్తుంది', 'మట్టి ఇటుకలు నానబెట్టండి', 'ఉపరితలం కొంచెం ఆరాక వేయండి', 'శోషణ = (తడి − పొడి) ÷ పొడి', 'బ్లాక్స్: తయారీదారు సూచన'], ref='Site practice • IS 3495')

# 8 hi – Load path
d.add('hi', 'बिल्डिंग में लोड पाथ', 'Load Path in a Building', 'Load_Path',
 'सर, स्लैब का वज़न आख़िर जाता कहाँ है?',
 'प्रिया, लोड एक रास्ते से नीचे ज़मीन तक जाता है। इसे लोड पाथ कहते हैं।',
 [dict(title='रास्ता', text='स्लैब से बीम, बीम से कॉलम, कॉलम से फ़ुटिंग, और फ़ुटिंग से मिट्टी। हर कड़ी मज़बूत होनी चाहिए।',
       rows=R(('स्लैब', '→ बीम', 'info'), ('बीम', '→ कॉलम', 'info'), ('कॉलम', '→ फ़ुटिंग → मिट्टी', 'info'))),
  dict(title='साइट पर मतलब', text='इसीलिए कॉलम और फ़ुटिंग में कोई समझौता नहीं। बिना इंजीनियर की मंज़ूरी के कोई दीवार, कॉलम या बीम नहीं काटनी।',
       rows=R(('कॉलम, फ़ुटिंग', 'कोई समझौता नहीं', 'warn'), ('बिना मंज़ूरी काटना', 'मना', 'no'))),
  dict(title='ट्रिब्यूटरी एरिया', text='एक कॉलम लगभग अपने आसपास के आधे आधे पैनल का लोड लेता है। इसे ट्रिब्यूटरी एरिया कहते हैं। असली डिज़ाइन इंजीनियर करते हैं।',
       rows=R(('ट्रिब्यूटरी एरिया', 'आसपास के आधे पैनल', 'info'), ('डिज़ाइन', 'स्ट्रक्चरल इंजीनियर', 'warn'))),
  dict(title='उदाहरण', text='उदाहरण। कॉलम ग्रिड चार बाई पाँच मीटर, यानी बीस वर्ग मीटर। समझाने के लिए दस किलो न्यूटन प्रति वर्ग मीटर मान लो, तीन मंज़िल। कॉलम पर लगभग छह सौ किलो न्यूटन।',
       rows=R(('4 × 5 = 20 m²', '', 'eq'), ('20 × 10 × 3 = 600 kN', '', 'eq'), ('मान लिया हुआ लोड, डिज़ाइन नहीं', '', 'res'))),
  mist('hi', 'एक, बाद में दीवार या कॉलम में बड़ा छेद करना। दो, फ़्लोर पर ज़्यादा मटीरियल जमा करना। तीन, बिना मंज़ूरी के एक और मंज़िल जोड़ना।',
       ['कॉलम में छेद', 'ज़्यादा स्टैकिंग', 'बिना मंज़ूरी मंज़िल'])],
 'समझ गई सर! स्लैब, बीम, कॉलम, फ़ुटिंग, मिट्टी। हर कड़ी ज़रूरी।',
 ['स्लैब → बीम → कॉलम', 'कॉलम → फ़ुटिंग → मिट्टी', 'ट्रिब्यूटरी एरिया', 'बिना मंज़ूरी कुछ न काटें', 'डिज़ाइन इंजीनियर का'], ref='Structural basics')

# 9 en – Deviation and variation
d.add('en', 'Deviation and Variation Orders', 'Deviation and Variation Orders', 'Deviation_Variation',
 'Sir, the B O Q said one thousand square metres, but we did one thousand four hundred. Same rate?',
 'Priya, that depends on the deviation limit in your contract. Let us work it out.',
 [dict(title='Variation order', text='A variation order is the client written instruction to change the work. Always get it in writing before doing the changed work.',
       rows=R(('Variation order', 'Written instruction', 'ok'), ('Verbal only', 'Risky', 'no'))),
  dict(title='Deviation limit', text='Many contracts allow quantities to go up to a set percentage at the B O Q rate. Beyond that limit, a revised rate may apply, as the contract says.',
       rows=R(('Within limit', 'BOQ rate', 'info'), ('Beyond limit', 'Rate as per contract', 'warn'))),
  dict(title='Records', text='Keep a deviation statement for every item, with B O Q quantity, executed quantity and the difference. Get it approved before the final bill.',
       rows=R(('Deviation statement', 'Item-wise', 'ok'), ('Approval', 'Before final bill', 'warn'))),
  dict(title='Example', text='Example. B O Q quantity one thousand square metres. Suppose the contract limit is twenty five percent. Up to one thousand two hundred and fifty at the B O Q rate. The extra one hundred and fifty go at the rate the contract defines.',
       rows=R(('1000 × 1.25 = 1250 m² at BOQ rate', '', 'eq'), ('1400 − 1250 = 150 m²', '', 'eq'), ('150 m² at contract-defined rate', '', 'res'))),
  mist('en', 'One, doing changed work on verbal orders. Two, billing everything at B O Q rate without checking the limit. Three, no deviation statement until the final bill.',
       ['Verbal orders', 'Limit not checked', 'No deviation statement'])],
 'Got it, Sir! Written orders, check the limit, and keep a deviation statement.',
 ['Variation order in writing', 'Deviation limit as per contract', 'Within limit: BOQ rate', 'Beyond: contract rate', 'Item-wise deviation statement'], ref='Contract terms')

# 10 te – Skirting length
d.add('te', 'స్కర్టింగ్ పొడవు', 'Skirting Length and Area', 'Skirting_Length',
 'సార్, గదికి స్కర్టింగ్ ఎంత వస్తుంది? డోర్ ఓపెనింగ్ తీసేయాలా?',
 'అవును ప్రియా. గది చుట్టుకొలత నుండి డోర్ వెడల్పు తీసేయాలి.',
 [dict(title='పొడవు', text='గది లోపలి చుట్టుకొలత తీసుకోండి. డోర్ ఓపెనింగ్ వెడల్పు తీసేయండి. డోర్ జాంబ్ పక్కలు కలపాలా అనేది కాంట్రాక్ట్ ప్రకారం.',
       rows=R(('పొడవు', 'లోపలి చుట్టుకొలత − డోర్లు', 'eq'), ('జాంబ్ పక్కలు', 'కాంట్రాక్ట్ ప్రకారం', 'warn'))),
  dict(title='కొలత యూనిట్', text='కొన్ని బీఓక్యూలు స్కర్టింగ్‌ను రన్నింగ్ మీటర్లలో, కొన్ని చదరపు మీటర్లలో కొలుస్తాయి. ముందు బీఓక్యూ చూడండి.',
       rows=R(('యూనిట్', 'రన్నింగ్ మీటర్ లేదా m²', 'unit'), ('ఆధారం', 'బీఓక్యూ', 'warn'))),
  dict(title='టైల్ లెక్క', text='చదరపు మీటర్ కావాలంటే పొడవును స్కర్టింగ్ ఎత్తుతో గుణించండి. టైల్స్ ఆర్డర్‌కు వేస్టేజ్ కలపండి.',
       rows=R(('ఏరియా', 'పొడవు × ఎత్తు', 'eq'), ('ఆర్డర్', '+ వేస్టేజ్', 'info'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. గది నాలుగు బై మూడున్నర మీటర్లు. చుట్టుకొలత పదిహేను మీటర్లు. డోర్ సున్నా పాయింట్ తొమ్మిది తీసేస్తే పద్నాలుగు పాయింట్ ఒకటి. వంద మిల్లీమీటర్ల ఎత్తుతో ఒకటి పాయింట్ నాలుగు ఒకటి చదరపు మీటర్లు.',
       rows=R(('2 × (4 + 3.5) = 15.0 m', '', 'eq'), ('15.0 − 0.9 = 14.1 m', '', 'eq'), ('14.1 × 0.1 = 1.41 m²', '', 'res'))),
  mist('te', 'ఒకటి, డోర్ ఓపెనింగ్ తీసేయకపోవడం. రెండు, రన్నింగ్ మీటర్ ఐటమ్‌ను చదరపు మీటర్లలో బిల్ చేయడం. మూడు, అల్మారా వెనుక భాగం కూడా లెక్కించడం.',
       ['డోర్ తీసేయలేదు', 'తప్పు యూనిట్', 'కనిపించని భాగం లెక్కించడం'])],
 'అర్థమైంది సార్! చుట్టుకొలత మైనస్ డోర్లు, యూనిట్ బీఓక్యూ ప్రకారం.',
 ['పొడవు = చుట్టుకొలత − డోర్లు', 'యూనిట్: బీఓక్యూ ప్రకారం', 'ఏరియా = పొడవు × ఎత్తు', '4 × 3.5 గది = 14.1 m', 'ఆర్డర్‌కు వేస్టేజ్'], ref='Contract method of measurement')

d.save()
