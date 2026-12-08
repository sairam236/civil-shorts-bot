from build import Day, R, mist
d = Day('2026-12-13')

# 1 te – Trapezoidal footing
d.add('te', 'ట్రాపెజాయిడల్ ఫుటింగ్ కాంక్రీట్', 'Trapezoidal Footing Concrete Quantity', 'Trapezoidal_Footing',
 'సార్, వాలు ఉన్న ఫుటింగ్ కాంక్రీట్ ఎలా లెక్కించాలి?',
 'ప్రియా, రెండు భాగాలుగా చూడాలి. కింద దీర్ఘచతురస్ర భాగం, పైన వాలు భాగం.',
 [dict(title='కింది భాగం', text='కింది భాగం ఒక సాధారణ బ్లాక్. పొడవు ఇంటూ వెడల్పు ఇంటూ మందం.',
       rows=R(('కింది భాగం', 'L × B × d₁', 'eq'))),
  dict(title='వాలు భాగం', text='వాలు భాగానికి ప్రిస్మాయిడల్ ఫార్ములా. ఎత్తు భాగం మూడు, గుణం కింది ఏరియా ప్లస్ పై ఏరియా ప్లస్ రెండింటి గుణకారానికి వర్గమూలం.',
       rows=R(('వాలు భాగం', 'h ÷ 3 × (A₁ + A₂ + √(A₁ × A₂))', 'eq'), ('A₁', 'కింది ఏరియా', 'info'), ('A₂', 'పై ఏరియా', 'info'))),
  dict(title='జాగ్రత్తలు', text='పై ఏరియా అంటే కాలమ్ చుట్టూ ఉండే ఫ్లాట్ భాగం సైజ్. డ్రాయింగ్‌లో సైజ్‌లు సరిగ్గా చూడండి. కాలమ్ కాంక్రీట్ విడిగా లెక్కిస్తారు.',
       rows=R(('పై ఏరియా', 'డ్రాయింగ్ ప్రకారం', 'warn'), ('కాలమ్', 'విడిగా', 'info'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. కింద ఒకటి పాయింట్ ఎనిమిది చదరపు, మందం మూడు వందలు, సున్నా పాయింట్ తొమ్మిది ఏడు రెండు. వాలు భాగం ఎత్తు మూడు వందలు, పైన అర మీటర్ చదరపు. సున్నా పాయింట్ నాలుగు మూడు తొమ్మిది. మొత్తం ఒకటి పాయింట్ నాలుగు ఒకటి ఒకటి క్యూబిక్ మీటర్లు.',
       rows=R(('1.8 × 1.8 × 0.3 = 0.972 m³', '', 'eq'), ('0.3 ÷ 3 × (3.24 + 0.25 + 0.9) = 0.439 m³', '', 'eq'), ('మొత్తం = 1.411 m³', '', 'res'))),
  mist('te', 'ఒకటి, వాలు భాగాన్ని సగటు ఏరియాతో లెక్కించడం. రెండు, కాలమ్ భాగాన్ని రెండు సార్లు తీసుకోవడం. మూడు, వర్గమూలం పదం మర్చిపోవడం.',
       ['సగటు ఏరియా మాత్రమే', 'కాలమ్ రెండు సార్లు', 'వర్గమూలం మర్చిపోవడం'])],
 'అర్థమైంది సార్! కింద బ్లాక్, పైన ప్రిస్మాయిడల్ ఫార్ములా.',
 ['కింద: L × B × d₁', 'వాలు: h/3 × (A₁ + A₂ + √A₁A₂)', 'పై ఏరియా డ్రాయింగ్ ప్రకారం', 'కాలమ్ విడిగా', 'ఉదాహరణ = 1.411 m³'], ref='Prismoidal formula')

# 2 hi – Cement field tests
d.add('hi', 'सीमेंट के फ़ील्ड टेस्ट', 'Field Tests for Cement', 'Cement_Field_Tests',
 'सर, लैब रिपोर्ट आने में समय लगेगा। साइट पर सीमेंट कैसे जाँचें?',
 'प्रिया, कुछ आसान फ़ील्ड टेस्ट हैं। ये लैब टेस्ट की जगह नहीं, पर ख़राब माल तुरंत पकड़ लेते हैं।',
 [dict(title='तारीख और बैग', text='बैग पर तारीख, ग्रेड और ब्रांड देखो। बैग फटा या गीला न हो। कुछ बैग तौलकर वज़न भी जाँचो।',
       rows=R(('तारीख, ग्रेड', 'बैग पर देखो', 'ok'), ('फटा / गीला', 'रिजेक्ट', 'no'), ('वज़न', 'कुछ बैग तौलो', 'info'))),
  dict(title='हाथ से जाँच', text='सीमेंट में हाथ डालो तो ठंडा लगना चाहिए। उंगलियों में मसलो तो चिकना लगे, दानेदार नहीं। गांठें नहीं होनी चाहिए।',
       rows=R(('हाथ डालो', 'ठंडा लगे', 'ok'), ('मसलो', 'चिकना', 'ok'), ('गांठें', 'नहीं होनी चाहिए', 'no'))),
  dict(title='रंग और पानी', text='रंग एक जैसा हरा भूरा होना चाहिए। थोड़ा सीमेंट पानी में डालो, तो वो कुछ देर तैरकर फिर डूबना चाहिए।',
       rows=R(('रंग', 'एक जैसा, हरा-भूरा', 'ok'), ('पानी में', 'तैरकर डूबे', 'ok'))),
  dict(title='उदाहरण', text='उदाहरण। दस बैग तौले, कुल चार सौ अट्ठानवे दशमलव पाँच किलो। औसत उनचास दशमलव आठ पाँच किलो। इसे सप्लाई की शर्तों से मिलाओ, और रिकॉर्ड में लिखो।',
       rows=R(('कुल वज़न = 498.5 kg', '', 'eq'), ('498.5 ÷ 10 = 49.85 kg', '', 'eq'), ('सप्लाई शर्तों से मिलाओ', '', 'res'))),
  mist('hi', 'एक, सिर्फ़ फ़ील्ड टेस्ट पर भरोसा करना। दो, तारीख न देखना। तीन, गांठ वाले बैग को छानकर इस्तेमाल करना।',
       ['सिर्फ़ फ़ील्ड टेस्ट', 'तारीख नहीं देखी', 'गांठ वाला सीमेंट'])],
 'समझ गई सर! तारीख, हाथ, रंग, पानी, और फिर भी लैब टेस्ट।',
 ['बैग पर तारीख और ग्रेड', 'हाथ में ठंडा और चिकना', 'गांठें नहीं', 'पानी में तैरकर डूबे', 'लैब टेस्ट ज़रूरी'], ref='Site practice')

# 3 en – Liquidated damages
d.add('en', 'Liquidated Damages', 'Liquidated Damages in Contracts', 'Liquidated_Damages',
 'Sir, the client letter says L D will be deducted for delay. What does that mean?',
 'Priya, L D means liquidated damages. It is a fixed amount for delay, agreed in the contract.',
 [dict(title='What it is', text='Liquidated damages is a pre agreed rate the contractor pays for each period of delay beyond the completion date.',
       rows=R(('Basis', 'Rate per day or week', 'info'), ('Source', 'Contract clause', 'warn'))),
  dict(title='The cap', text='Most contracts put a maximum limit on total damages, as a percentage of the contract value. The rate and the cap are both in the contract.',
       rows=R(('Rate', 'As per contract', 'warn'), ('Maximum', 'As per contract', 'warn'))),
  dict(title='Protect yourself', text='Record every delay caused by the client, like late drawings or late payments. Ask for extension of time in writing, within the time the contract allows.',
       rows=R(('Client delays', 'Record daily', 'ok'), ('Extension of time', 'Apply in writing, on time', 'ok'))),
  dict(title='Example', text='Example. Contract two crore. Rate zero point five percent per week, cap ten percent. Six weeks delay gives three percent, that is six lakh. The cap is twenty lakh, so six lakh applies.',
       rows=R(('0.5% × 6 = 3%', '', 'eq'), ('2,00,00,000 × 3% = 6,00,000', '', 'eq'), ('Cap 10% = 20,00,000 → 6,00,000 applies', '', 'res'))),
  mist('en', 'One, not recording client delays. Two, missing the notice period for extension of time. Three, assuming there is no cap without reading the clause.',
       ['Client delays not recorded', 'Late extension request', 'Clause not read'])],
 'Got it, Sir! Rate times delay, limited by the cap, and record every hindrance.',
 ['LD = pre-agreed rate × delay', 'Cap as per contract', 'Record client delays', 'Apply for extension on time', 'Read the clause'], ref='Contract terms')

# 4 te – Plaster thickness and coats
d.add('te', 'ప్లాస్టర్ మందం, కోట్లు', 'Plaster Thickness and Coats', 'Plaster_Thickness',
 'సార్, బయటి గోడకు ఇరవై మిల్లీమీటర్ల ప్లాస్టర్ ఒకేసారి వేయవచ్చా?',
 'ప్రియా, మందమైన ప్లాస్టర్ రెండు కోట్లలో వేయడం మంచిది. స్పెసిఫికేషన్ ఏమి చెప్తుందో చూద్దాం.',
 [dict(title='సాధారణ మందాలు', text='లోపలి గోడలకు పన్నెండు మిల్లీమీటర్లు, బయటి గోడలకు పదిహేను లేదా ఇరవై, సీలింగ్‌కు ఆరు మిల్లీమీటర్లు సాధారణంగా స్పెసిఫికేషన్లలో ఉంటాయి.',
       rows=R(('లోపలి గోడలు', '12 mm', 'unit'), ('బయటి గోడలు', '15 / 20 mm', 'unit'), ('సీలింగ్', '6 mm', 'unit'), ('ఆధారం', 'మీ స్పెసిఫికేషన్', 'warn'))),
  dict(title='రెండు కోట్లు', text='బయటి ప్లాస్టర్ రెండు కోట్లు. మొదటి కోట్ గరుకుగా వదిలి, తేమగా ఉంచాలి. తర్వాత ఫినిషింగ్ కోట్ వేయాలి.',
       rows=R(('బేస్ కోట్', 'గరుకుగా వదలండి', 'info'), ('ఫినిష్ కోట్', 'తర్వాత', 'info'))),
  dict(title='జాగ్రత్తలు', text='ప్లాస్టర్ ముందు గోడను తడపాలి. లెవెల్ కోసం డాట్స్, స్క్రీడ్స్ పెట్టాలి. ప్లాస్టర్ తర్వాత క్యూరింగ్ చేయాలి.',
       rows=R(('గోడ తడపడం', 'ముందు', 'ok'), ('డాట్స్, స్క్రీడ్స్', 'లెవెల్ కోసం', 'ok'), ('క్యూరింగ్', 'తర్వాత', 'ok'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. బయటి గోడ నాలుగు బై మూడు మీటర్లు, ఇరవై మిల్లీమీటర్లు. బేస్ కోట్ పన్నెండు, ఫినిష్ ఎనిమిది. తడి మోర్టార్ సున్నా పాయింట్ రెండు నాలుగు క్యూబిక్ మీటర్లు.',
       rows=R(('బేస్: 12 × 0.012 = 0.144 m³', '', 'eq'), ('ఫినిష్: 12 × 0.008 = 0.096 m³', '', 'eq'), ('మొత్తం తడి = 0.24 m³', '', 'res'))),
  mist('te', 'ఒకటి, మందమైన ప్లాస్టర్ ఒకేసారి వేయడం. రెండు, పొడి గోడ మీద ప్లాస్టర్. మూడు, క్యూరింగ్ వదిలేయడం.',
       ['ఒకేసారి మందం', 'పొడి గోడ', 'క్యూరింగ్ లేదు'])],
 'అర్థమైంది సార్! లోపల పన్నెండు, బయట రెండు కోట్లు, క్యూరింగ్ తప్పనిసరి.',
 ['లోపల 12 mm • సీలింగ్ 6 mm', 'బయట 15 / 20 mm, రెండు కోట్లు', 'బేస్ కోట్ గరుకుగా', 'ముందు గోడ తడపండి', 'తర్వాత క్యూరింగ్'], ref='Typical specification')

# 5 hi – Beam shuttering area
d.add('hi', 'बीम की शटरिंग एरिया', 'Shuttering Area of a Beam', 'Beam_Shuttering',
 'सर, बीम की शटरिंग में कौन कौन सी सतह गिनते हैं?',
 'प्रिया, बीम की दोनों साइड और नीचे की सतह। पर साइड की ऊँचाई स्लैब के नीचे तक।',
 [dict(title='कौन सी सतह', text='बीम की दो साइड और एक बॉटम। ऊपर स्लैब होता है, इसलिए ऊपर की शटरिंग नहीं।',
       rows=R(('साइड', '2', 'unit'), ('बॉटम', '1', 'unit'), ('ऊपर', 'स्लैब, नहीं गिनते', 'no'))),
  dict(title='साइड की ऊँचाई', text='ड्रॉइंग में बीम की गहराई में स्लैब भी शामिल होता है। साइड की ऊँचाई बीम गहराई में से स्लैब मोटाई घटाकर लो।',
       rows=R(('साइड ऊँचाई', 'D − स्लैब मोटाई', 'eq'))),
  dict(title='लंबाई', text='लंबाई कॉलम के फ़ेस से फ़ेस तक, यानी क्लियर स्पैन। कॉलम में घुसा हिस्सा दोबारा मत गिनो।',
       rows=R(('लंबाई', 'क्लियर स्पैन', 'eq'), ('फ़ॉर्मूला', '(2 × (D − t) + b) × L', 'eq'))),
  dict(title='उदाहरण', text='उदाहरण। बीम दो सौ तीस बाई चार सौ पचास, स्लैब एक सौ पचास, क्लियर स्पैन चार मीटर। साइड दो दशमलव चार, बॉटम शून्य दशमलव नौ दो। कुल तीन दशमलव तीन दो वर्ग मीटर।',
       rows=R(('साइड = 2 × 0.30 × 4 = 2.40 m²', '', 'eq'), ('बॉटम = 0.23 × 4 = 0.92 m²', '', 'eq'), ('कुल = 3.32 m²', '', 'res'))),
  mist('hi', 'एक, साइड में पूरी गहराई लेना। दो, सेंटर टू सेंटर लंबाई लेना। तीन, स्लैब की शटरिंग में बीम बॉटम दोबारा गिनना।',
       ['पूरी गहराई ली', 'सेंटर टू सेंटर लंबाई', 'बॉटम दो बार'])],
 'समझ गई सर! दो साइड स्लैब के नीचे तक, एक बॉटम, क्लियर स्पैन पर।',
 ['2 साइड + 1 बॉटम', 'साइड = D − स्लैब', 'लंबाई = क्लियर स्पैन', '230 × 450, 4 m = 3.32 m²', 'कुछ भी दो बार नहीं'], ref='Contract method of measurement')

# 6 en – Working at height
d.add('en', 'Working at Height', 'Working at Height Safety', 'Working_at_Height',
 'Sir, the slab edge has no railing and workers are fixing shuttering there. Is that okay?',
 'No Priya. Falls from height are one of the biggest killers on site. Stop the work first.',
 [dict(title='Edge protection first', text='Collective protection comes first. Put guardrails with a top rail, a mid rail and a toe board along every open edge.',
       rows=R(('Top rail', 'Yes', 'ok'), ('Mid rail', 'Yes', 'ok'), ('Toe board', 'Yes', 'ok'))),
  dict(title='Harness', text='Where edges cannot be closed, workers wear a full body harness. It must be hooked to a strong anchor point, not just worn.',
       rows=R(('Full body harness', 'Hooked always', 'ok'), ('Anchor', 'Strong, approved', 'warn'), ('Worn but not hooked', 'Useless', 'no'))),
  dict(title='Permit and openings', text='Use a work at height permit. Cover or barricade every floor opening and shaft. Check the harness before each use.',
       rows=R(('Permit', 'Before work', 'ok'), ('Floor openings', 'Covered or barricaded', 'ok'), ('Harness check', 'Before use', 'ok'))),
  dict(title='Example', text='Example. Slab twenty by fifteen metres. Edge length seventy metres. With railing posts every two metres as per company standard, you need thirty five posts.',
       rows=R(('Edge = 2 × (20 + 15) = 70 m', '', 'eq'), ('70 ÷ 2 = 35 posts', '', 'eq'), ('Spacing: company standard', '', 'res'))),
  mist('en', 'One, harness worn but not hooked. Two, open shafts without covers. Three, removing edge railing for work and not putting it back.',
       ['Harness not hooked', 'Open shafts', 'Railing not restored'])],
 'Got it, Sir! Railings first, harness hooked, and openings covered.',
 ['Guardrail: top, mid, toe board', 'Harness always hooked', 'Strong anchor point', 'Cover every opening', 'Permit before work'], ref='Company safety standard')

# 7 te – Auto level and HI method
d.add('te', 'ఆటో లెవెల్ – స్టాఫ్ రీడింగ్', 'Auto Level – Reading the Staff', 'Auto_Level_Staff',
 'సార్, ఆటో లెవెల్‌లో స్టాఫ్ రీడింగ్ ఎలా తీసుకోవాలి? ప్లింత్ లెవెల్ ఎలా ఇవ్వాలి?',
 'ప్రియా, స్టాఫ్ చదవడం నేర్చుకుంటే, ఇన్స్ట్రుమెంట్ ఎత్తు పద్ధతితో లెవెల్ సులభం.',
 [dict(title='స్టాఫ్ చదవడం', text='స్టాఫ్ మీద ప్రతి ఇ ఆకారం ఐదు సెంటీమీటర్లు. ఒక్కో చిన్న బ్లాక్ ఒక సెంటీమీటర్. మిల్లీమీటర్లు కంటితో అంచనా వేయాలి.',
       rows=R(('ఒక E ఆకారం', '5 cm', 'unit'), ('చిన్న బ్లాక్', '1 cm', 'unit'), ('మిల్లీమీటర్', 'అంచనా', 'info'))),
  dict(title='ఇన్స్ట్రుమెంట్ ఎత్తు', text='బెంచ్‌మార్క్ లెవెల్‌కు బ్యాక్ సైట్ కలిపితే ఇన్స్ట్రుమెంట్ ఎత్తు. దాని నుండి ఫోర్ సైట్ తీసేస్తే కొత్త పాయింట్ లెవెల్.',
       rows=R(('HI', 'RL of BM + BS', 'eq'), ('కొత్త RL', 'HI − FS', 'eq'))),
  dict(title='జాగ్రత్తలు', text='స్టాఫ్ నిలువుగా ఉండాలి. లెవెల్ బబుల్ మధ్యలో ఉండాలి. చివరికి మళ్ళీ బెంచ్‌మార్క్‌కు క్లోజ్ చేసి చెక్ చేయాలి.',
       rows=R(('స్టాఫ్', 'నిలువుగా', 'ok'), ('బబుల్', 'మధ్యలో', 'ok'), ('క్లోజింగ్', 'బెంచ్‌మార్క్‌కు', 'ok'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. బెంచ్‌మార్క్ వంద, బ్యాక్ సైట్ ఒకటి పాయింట్ నాలుగు ఆరు ఐదు. ఇన్స్ట్రుమెంట్ ఎత్తు నూట ఒకటి పాయింట్ నాలుగు ఆరు ఐదు. ప్లింత్ వంద పాయింట్ ఐదు కావాలంటే, స్టాఫ్ రీడింగ్ సున్నా పాయింట్ తొమ్మిది ఆరు ఐదు రావాలి.',
       rows=R(('HI = 100.000 + 1.465 = 101.465', '', 'eq'), ('అవసరమైన రీడింగ్ = 101.465 − 100.500', '', 'eq'), ('= 0.965 m', '', 'res'))),
  mist('te', 'ఒకటి, స్టాఫ్ ముందుకు వెనక్కు వంగడం. రెండు, బబుల్ చూడకుండా రీడింగ్. మూడు, బెంచ్‌మార్క్‌కు క్లోజ్ చేయకపోవడం.',
       ['స్టాఫ్ వంగడం', 'బబుల్ చూడలేదు', 'క్లోజింగ్ లేదు'])],
 'అర్థమైంది సార్! బెంచ్‌మార్క్ ప్లస్ బ్యాక్ సైట్, మైనస్ ఫోర్ సైట్.',
 ['E ఆకారం = 5 cm, బ్లాక్ = 1 cm', 'HI = BM + BS', 'RL = HI − FS', 'స్టాఫ్ నిలువుగా, బబుల్ మధ్యలో', 'బెంచ్‌మార్క్‌కు క్లోజ్ చేయండి'], ref='Surveying practice')

# 8 hi – Sump capacity
d.add('hi', 'संप की क्षमता', 'Sump / Water Tank Capacity', 'Sump_Capacity',
 'सर, संप कितने लीटर का है, ये कैसे निकालें?',
 'प्रिया, अंदर की लंबाई, चौड़ाई और पानी की असली गहराई से। एक घन मीटर में हज़ार लीटर।',
 [dict(title='फ़ॉर्मूला', text='क्षमता बराबर अंदर की लंबाई गुणा चौड़ाई गुणा पानी की गहराई। घन मीटर को हज़ार से गुणा करो तो लीटर।',
       rows=R(('क्षमता', 'L × B × पानी की गहराई', 'eq'), ('1 m³', '1000 लीटर', 'unit'))),
  dict(title='फ़्री बोर्ड', text='ऊपर कुछ हिस्सा ख़ाली रखते हैं, जिसे फ़्री बोर्ड कहते हैं। इसलिए पूरी गहराई नहीं, पानी की असली गहराई लो।',
       rows=R(('फ़्री बोर्ड', 'ड्रॉइंग के अनुसार', 'warn'), ('गहराई', 'पानी की असली गहराई', 'eq'))),
  dict(title='ज़रूरत', text='IS 1172 के अनुसार पूरे फ़्लशिंग सिस्टम वाले घर में एक व्यक्ति के लिए रोज़ एक सौ पैंतीस लीटर।',
       rows=R(('घरेलू ज़रूरत', '135 लीटर / व्यक्ति / दिन', 'unit'), ('आधार', 'IS 1172', 'info'))),
  dict(title='उदाहरण', text='उदाहरण। संप तीन बाई ढाई बाई दो मीटर, फ़्री बोर्ड तीन सौ मिलीमीटर। पानी की गहराई एक दशमलव सात। क्षमता बारह हज़ार सात सौ पचास लीटर। बीस लोगों को रोज़ सत्ताईस सौ लीटर, यानी लगभग चार दशमलव सात दिन।',
       rows=R(('3 × 2.5 × 1.7 = 12.75 m³ = 12,750 L', '', 'eq'), ('20 × 135 = 2,700 L/दिन', '', 'eq'), ('12,750 ÷ 2,700 ≈ 4.7 दिन', '', 'res'))),
  mist('hi', 'एक, बाहर के साइज़ से क्षमता निकालना। दो, फ़्री बोर्ड न घटाना। तीन, घन मीटर को लीटर में बदलना भूलना।',
       ['बाहर का साइज़', 'फ़्री बोर्ड नहीं घटाया', 'यूनिट नहीं बदली'])],
 'समझ गई सर! अंदर का साइज़, पानी की गहराई, और हज़ार से गुणा।',
 ['क्षमता = L × B × पानी गहराई', '1 m³ = 1000 लीटर', 'फ़्री बोर्ड घटाओ', 'घरेलू: 135 L/व्यक्ति/दिन', 'अंदर का साइज़ लो'], ref='IS 1172')

# 9 en – Theoretical vs actual cement
d.add('en', 'Cement Reconciliation', 'Theoretical vs Actual Cement Consumption', 'Cement_Reconciliation',
 'Sir, the store shows one thousand bags issued, but my quantities need less. What do I do?',
 'Priya, that is cement reconciliation. Compare theoretical need with actual issue.',
 [dict(title='Theoretical consumption', text='Take the work done in each item and multiply by the cement constant for that item, from the mix design or the contract.',
       rows=R(('Theoretical', 'Σ quantity × constant', 'eq'), ('Constants from', 'Mix design or contract', 'warn'))),
  dict(title='Allowed wastage', text='The contract usually allows a small wastage percentage. Add it to the theoretical figure to get the allowed consumption.',
       rows=R(('Allowed', 'Theoretical × (1 + wastage)', 'eq'), ('Wastage %', 'As per contract', 'warn'))),
  dict(title='Compare', text='Actual issue minus allowed consumption is the excess. The contract says how excess is recovered, often at a penal rate.',
       rows=R(('Excess', 'Issued − allowed', 'eq'), ('Recovery', 'As per contract', 'warn'))),
  dict(title='Example', text='Example. Theoretical need nine hundred and fifty bags. Allowed wastage two percent, so nine hundred and sixty nine. Issued one thousand. Excess thirty one bags to be recovered as per contract.',
       rows=R(('950 × 1.02 = 969 bags', '', 'eq'), ('1000 − 969 = 31 bags', '', 'eq'), ('Recover 31 bags as per contract', '', 'res'))),
  mist('en', 'One, using nominal mix constants for design mix concrete. Two, forgetting cement in mortar and plaster items. Three, not counting stock still in the store.',
       ['Wrong constants', 'Mortar items missed', 'Store stock ignored'])],
 'Got it, Sir! Work done times constant, plus allowed wastage, then compare with issue.',
 ['Theoretical = quantity × constant', 'Allowed = theoretical + wastage %', 'Excess = issued − allowed', 'Subtract closing stock', 'Recovery as per contract'], ref='Contract terms')

# 10 te – Plumb check for columns
d.add('te', 'కాలమ్ ప్లంబ్ చెక్', 'Plumb Check for Columns', 'Column_Plumb_Check',
 'సార్, కాలమ్ షట్టరింగ్ నిలువుగా ఉందో ఎలా చెక్ చేయాలి?',
 'ప్రియా, ప్లంబ్ బాబ్‌తో రెండు పక్కల నుండి చెక్ చేయాలి. పోర్ ముందు, పోర్ తర్వాత కూడా.',
 [dict(title='ఎలా చెక్ చేయాలి', text='ప్లంబ్ బాబ్‌ను పైన ఒక స్పేసర్ నుండి వేలాడదీయండి. కింద, పైన షట్టరింగ్ నుండి దూరం కొలవండి. రెండూ సమానంగా ఉంటే నిలువుగా ఉంది.',
       rows=R(('పైన దూరం', 'కింద దూరానికి సమానం', 'eq'), ('ఫలితం', 'నిలువు', 'ok'))),
  dict(title='రెండు దిశలు', text='ఒక పక్క సరిగ్గా ఉంటే సరిపోదు. పక్కనున్న రెండు ముఖాల నుండి, అంటే రెండు దిశల్లో చెక్ చేయాలి.',
       rows=R(('చెక్', 'రెండు ముఖాలు', 'ok'), ('ఒకే ముఖం', 'సరిపోదు', 'no'))),
  dict(title='పోర్ సమయంలో', text='కాంక్రీట్ పోసేటప్పుడు ప్రాప్స్ కదలవచ్చు. పోర్ మధ్యలో, పోర్ తర్వాత మళ్ళీ చెక్ చేసి సరిచేయాలి. అనుమతించిన తేడా స్పెసిఫికేషన్‌లో చూడండి.',
       rows=R(('పోర్ మధ్యలో', 'మళ్ళీ చెక్', 'ok'), ('అనుమతి తేడా', 'స్పెసిఫికేషన్ ప్రకారం', 'warn'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. కాలమ్ ఎత్తు మూడు మీటర్లు. పైన ఆరు మిల్లీమీటర్లు ఎక్కువ దూరం వచ్చింది. అంటే ప్రతి మీటర్‌కు రెండు మిల్లీమీటర్ల వంపు. స్పెసిఫికేషన్‌తో పోల్చి, ఎక్కువైతే పోర్ ముందే సరిచేయాలి.',
       rows=R(('తేడా = 6 mm, ఎత్తు = 3 m', '', 'eq'), ('6 ÷ 3 = 2 mm / m', '', 'eq'), ('స్పెసిఫికేషన్‌తో పోల్చండి', '', 'res'))),
  mist('te', 'ఒకటి, ఒకే దిశలో చెక్ చేయడం. రెండు, గాలికి ఊగుతున్న ప్లంబ్ బాబ్‌తో రీడింగ్. మూడు, పోర్ తర్వాత చెక్ చేయకపోవడం.',
       ['ఒకే దిశ', 'ఊగుతున్న బాబ్', 'పోర్ తర్వాత చెక్ లేదు'])],
 'అర్థమైంది సార్! రెండు దిశలు, పోర్ ముందు, మధ్యలో, తర్వాత.',
 ['పైన దూరం = కింద దూరం', 'రెండు ముఖాల నుండి చెక్', 'పోర్ మధ్యలో మళ్ళీ చెక్', 'వంపు = తేడా ÷ ఎత్తు', 'అనుమతి: స్పెసిఫికేషన్'], ref='Site practice')

d.save()
