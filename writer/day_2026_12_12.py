from build import Day, R, mist
d = Day('2026-12-12')

# 1 te – Column shuttering area
d.add('te', 'కాలమ్ షట్టరింగ్ ఏరియా', 'Shuttering Area of a Column', 'Column_Shuttering',
 'సార్, కాలమ్ షట్టరింగ్ బిల్లు ఎలా లెక్కించాలి?',
 'ప్రియా, షట్టరింగ్ అంటే కాంక్రీట్‌ను తాకే ఉపరితల వైశాల్యం. కాలమ్‌కు అది చుట్టుకొలత ఇంటూ ఎత్తు.',
 [dict(title='ఫార్ములా', text='కాలమ్ చుట్టుకొలత అంటే రెండు ఇంటూ, వెడల్పు ప్లస్ లోతు. దాన్ని ఎత్తుతో గుణిస్తే షట్టరింగ్ ఏరియా వస్తుంది.',
       rows=R(('చుట్టుకొలత', '2 × (b + D)', 'eq'), ('ఏరియా', '2 × (b + D) × h', 'eq'))),
  dict(title='ఎత్తు', text='కాంక్రీట్‌ను తాకే ఎత్తు మాత్రమే తీసుకోవాలి. బీమ్, స్లాబ్ షట్టరింగ్ కలిసే చోట రెండు సార్లు లెక్కించకూడదు.',
       rows=R(('ఎత్తు', 'కాంక్రీట్ తాకే భాగం', 'info'), ('బీమ్ జంక్షన్', 'రెండు సార్లు వద్దు', 'warn'))),
  dict(title='కాంట్రాక్ట్ నియమం', text='షట్టరింగ్ విడిగా చెల్లిస్తారా, లేదా కాంక్రీట్ రేటులోనే ఉందా అని ముందు బీఓక్యూ చూడాలి.',
       rows=R(('విడి ఐటమ్?', 'బీఓక్యూ చూడండి', 'warn'), ('కొలత', 'చదరపు మీటర్లలో', 'unit'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. కాలమ్ మూడు వందలు బై నాలుగు వందల యాభై, ఎత్తు మూడు మీటర్లు. రెండు ఇంటూ సున్నా పాయింట్ ఏడు ఐదు ఇంటూ మూడు, నాలుగున్నర చదరపు మీటర్లు. పది కాలమ్‌లకు నలభై ఐదు.',
       rows=R(('2 × (0.3 + 0.45) = 1.5 m', '', 'eq'), ('1.5 × 3.0 = 4.5 m²', '', 'eq'), ('10 కాలమ్‌లు = 45 m²', '', 'res'))),
  mist('te', 'ఒకటి, బీమ్ జంక్షన్ భాగాన్ని రెండు సార్లు లెక్కించడం. రెండు, కాంక్రీట్ రేటులో షట్టరింగ్ ఉన్నా విడిగా బిల్ చేయడం. మూడు, సెంటీమీటర్లు మీటర్లు కలిపేయడం.',
       ['జంక్షన్ రెండు సార్లు', 'రేటులో ఉన్నా విడి బిల్', 'యూనిట్లు కలపడం'])],
 'అర్థమైంది సార్! చుట్టుకొలత ఇంటూ ఎత్తు, జంక్షన్ ఒక్కసారే.',
 ['ఏరియా = 2 × (b + D) × h', 'కాంక్రీట్ తాకే ఉపరితలం మాత్రమే', 'జంక్షన్ ఒక్కసారే', 'బీఓక్యూ: విడి ఐటమా?', '300 × 450, 3 m = 4.5 m²'], ref='Contract method of measurement')

# 2 hi – Honeycombing
d.add('hi', 'हनीकॉम्बिंग – कारण और रिपेयर', 'Honeycombing in Concrete', 'Honeycombing',
 'सर, कॉलम का शटरिंग खोला तो नीचे गिट्टी दिख रही है। ये क्या है?',
 'प्रिया, इसे हनीकॉम्बिंग कहते हैं। सीमेंट मोर्टार गिट्टी के बीच नहीं भरा।',
 [dict(title='कारण', text='कम वाइब्रेशन, शटरिंग से स्लरी का रिसना, बहुत ज़्यादा ऊँचाई से कंक्रीट गिराना, और सरियों की भीड़। सूखा या ख़राब मिक्स भी कारण है।',
       rows=R(('कम वाइब्रेशन', 'मुख्य कारण', 'warn'), ('शटरिंग लीकेज', 'स्लरी बह गई', 'warn'), ('ऊँचाई से गिराना', 'सेग्रीगेशन', 'warn'))),
  dict(title='छोटा हनीकॉम्ब', text='ढीली गिट्टी को छेनी से निकालो, साफ़ करो, गीला करो। फिर बॉन्डिंग एजेंट लगाकर पॉलिमर मोडिफ़ाइड मोर्टार भरो, और क्योरिंग करो।',
       rows=R(('1', 'ढीला हिस्सा निकालो', 'info'), ('2', 'साफ़ करो, गीला करो', 'info'), ('3', 'बॉन्डिंग एजेंट + रिपेयर मोर्टार', 'info'), ('4', 'क्योरिंग', 'ok'))),
  dict(title='बड़ा हनीकॉम्ब', text='अगर सरिया दिख रहा है या गहराई ज़्यादा है, तो ख़ुद प्लास्टर से मत ढको। स्ट्रक्चरल इंजीनियर को बुलाओ। ग्राउटिंग या माइक्रो कंक्रीट वो तय करेंगे।',
       rows=R(('सरिया दिखे', 'इंजीनियर को बुलाओ', 'warn'), ('प्लास्टर से छिपाना', 'मना', 'no'))),
  dict(title='उदाहरण', text='उदाहरण। हनीकॉम्ब तीन सौ बाई चार सौ मिलीमीटर, पच्चीस मिलीमीटर गहरा। वॉल्यूम शून्य दशमलव शून्य शून्य तीन घन मीटर, यानी तीन लीटर। दस प्रतिशत ज़्यादा, तीन दशमलव तीन लीटर रिपेयर मोर्टार।',
       rows=R(('0.3 × 0.4 × 0.025 = 0.003 m³', '', 'eq'), ('= 3 लीटर', '', 'eq'), ('3 × 1.1 = 3.3 लीटर मोर्टार', '', 'res'))),
  mist('hi', 'एक, हनीकॉम्ब को सीमेंट प्लास्टर से छिपा देना। दो, ढीली गिट्टी निकाले बिना भरना। तीन, फ़ोटो और रिकॉर्ड न रखना।',
       ['प्लास्टर से छिपाना', 'ढीली गिट्टी नहीं निकाली', 'रिकॉर्ड नहीं'])],
 'समझ गई सर! छोटा हो तो साफ़ करके रिपेयर, बड़ा हो तो इंजीनियर।',
 ['कारण: कम वाइब्रेशन, लीकेज', 'ढीला हिस्सा निकालो', 'बॉन्डिंग एजेंट + रिपेयर मोर्टार', 'सरिया दिखे तो इंजीनियर', 'फ़ोटो और रिकॉर्ड रखो'], ref='Site practice')

# 3 en – Rise and fall
d.add('en', 'Reduced Level – Rise and Fall', 'Reduced Level by Rise and Fall Method', 'Rise_and_Fall',
 'Sir, I took level readings today. How do I convert them to reduced levels?',
 'Priya, use the rise and fall method. Compare each reading with the one before it.',
 [dict(title='The rule', text='If the new staff reading is smaller than the previous, the ground has risen. If it is bigger, the ground has fallen.',
       rows=R(('Smaller reading', 'Rise', 'info'), ('Bigger reading', 'Fall', 'info'))),
  dict(title='New reduced level', text='Add the rise to the previous reduced level, or subtract the fall. Start from a benchmark with a known level.',
       rows=R(('RL', 'Previous RL + rise', 'eq'), ('RL', 'Previous RL − fall', 'eq'))),
  dict(title='Arithmetic check', text='Sum of back sights minus sum of fore sights must equal sum of rises minus sum of falls. It must also equal last level minus first level.',
       rows=R(('ΣBS − ΣFS', '= ΣRise − ΣFall', 'eq'), ('Also', '= Last RL − First RL', 'eq'))),
  dict(title='Example', text='Example. Benchmark one hundred, back sight one point two five. Next reading one point eight five, a fall of zero point six, level ninety nine point four. Fore sight zero point nine five, a rise of zero point nine, level one hundred point three.',
       rows=R(('1.250 → 1.850: fall 0.600 → RL 99.400', '', 'eq'), ('1.850 → 0.950: rise 0.900 → RL 100.300', '', 'eq'), ('Check: 1.250 − 0.950 = 0.300 ✓', '', 'res'))),
  mist('en', 'One, mixing up rise and fall. Two, skipping the arithmetic check. Three, reading the staff when it is not held vertical.',
       ['Rise and fall swapped', 'No arithmetic check', 'Staff not vertical'])],
 'Got it, Sir! Smaller is rise, bigger is fall, and always do the check.',
 ['Smaller reading = rise', 'Bigger reading = fall', 'RL = previous ± change', 'ΣBS − ΣFS = ΣRise − ΣFall', 'Hold staff vertical'], ref='Surveying practice')

# 4 te – Mobilisation advance
d.add('te', 'మొబిలైజేషన్ అడ్వాన్స్', 'Mobilisation Advance and Recovery', 'Mobilisation_Advance',
 'సార్, పని మొదలు కాకముందే కాంట్రాక్టర్‌కు డబ్బు ఇస్తారా?',
 'అవును ప్రియా, కాంట్రాక్ట్‌లో ఉంటే మొబిలైజేషన్ అడ్వాన్స్ ఇస్తారు. తర్వాత బిల్లుల నుండి తిరిగి వసూలు చేస్తారు.',
 [dict(title='ఎందుకు', text='లేబర్ క్యాంప్, మెషినరీ, ఆఫీస్ ఏర్పాటు కోసం మొదట్లో డబ్బు కావాలి. అందుకే కాంట్రాక్ట్ విలువలో కొంత శాతం ముందే ఇస్తారు.',
       rows=R(('ఉపయోగం', 'క్యాంప్, మెషినరీ, ఆఫీస్', 'info'), ('ఎంత', 'కాంట్రాక్ట్ ప్రకారం %', 'warn'))),
  dict(title='భద్రత', text='సాధారణంగా అడ్వాన్స్ కోసం కాంట్రాక్టర్ బ్యాంక్ గ్యారంటీ ఇవ్వాలి. కొన్ని కాంట్రాక్ట్‌లలో దీనిపై వడ్డీ కూడా ఉంటుంది.',
       rows=R(('బ్యాంక్ గ్యారంటీ', 'సాధారణంగా అవసరం', 'ok'), ('వడ్డీ', 'కాంట్రాక్ట్ ప్రకారం', 'info'))),
  dict(title='రికవరీ', text='ప్రతి రన్నింగ్ బిల్లు నుండి ఒక శాతం కట్ చేసి వసూలు చేస్తారు. పని కొంత పూర్తయ్యేలోపు మొత్తం తిరిగి రావాలి.',
       rows=R(('రికవరీ', 'ప్రతి బిల్లు నుండి %', 'eq'), ('పూర్తి రికవరీ', 'కాంట్రాక్ట్ గడువులోపు', 'warn'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. కాంట్రాక్ట్ ఒక కోటి, అడ్వాన్స్ పది శాతం, పది లక్షలు. ప్రతి బిల్లు నుండి పన్నెండున్నర శాతం రికవరీ. పదహారు లక్షల బిల్లులో రెండు లక్షలు కట్.',
       rows=R(('1,00,00,000 × 10% = 10,00,000', '', 'eq'), ('16,00,000 × 12.5% = 2,00,000', '', 'eq'), ('బ్యాలెన్స్ అడ్వాన్స్ = 8,00,000', '', 'res'))),
  mist('te', 'ఒకటి, రికవరీ ఒక బిల్లులో మర్చిపోవడం. రెండు, బ్యాంక్ గ్యారంటీ గడువు చూడకపోవడం. మూడు, బ్యాలెన్స్ రిజిస్టర్ పెట్టకపోవడం.',
       ['రికవరీ మర్చిపోవడం', 'గ్యారంటీ గడువు చూడలేదు', 'బ్యాలెన్స్ రిజిస్టర్ లేదు'])],
 'అర్థమైంది సార్! ముందు అడ్వాన్స్, గ్యారంటీ, తర్వాత ప్రతి బిల్లు నుండి రికవరీ.',
 ['ఆరంభ ఖర్చుల కోసం అడ్వాన్స్', 'శాతం కాంట్రాక్ట్ ప్రకారం', 'బ్యాంక్ గ్యారంటీ, గడువు చూడండి', 'ప్రతి బిల్లు నుండి రికవరీ', 'బ్యాలెన్స్ రిజిస్టర్ ఉంచండి'], ref='Contract terms')

# 5 hi – Silt content test
d.add('hi', 'रेत में सिल्ट टेस्ट', 'Silt Content Test of Sand', 'Silt_Content_Test',
 'सर, आज की रेत बहुत मिट्टी वाली लग रही है। साइट पर कैसे चेक करें?',
 'प्रिया, मेज़रिंग सिलेंडर से फ़ील्ड सिल्ट टेस्ट करो। दस मिनट का काम है, फिर कुछ घंटे इंतज़ार।',
 [dict(title='टेस्ट का तरीका', text='सिलेंडर में नमक वाला पानी डालो। रेत डालकर अच्छे से हिलाओ। फिर कुछ घंटे रख दो, ताकि सिल्ट रेत के ऊपर अलग परत में बैठ जाए।',
       rows=R(('पानी', 'थोड़ा नमक मिला', 'info'), ('हिलाओ', 'अच्छे से', 'info'), ('रखो', 'कुछ घंटे', 'info'))),
  dict(title='फ़ॉर्मूला', text='सिल्ट प्रतिशत बराबर सिल्ट परत की ऊँचाई भाग रेत परत की ऊँचाई, गुणा सौ।',
       rows=R(('सिल्ट %', 'सिल्ट ÷ रेत × 100', 'eq'))),
  dict(title='सीमा', text='फ़ील्ड टेस्ट में आम तौर पर आठ प्रतिशत तक माना जाता है। ये साइट प्रैक्टिस है, आपके स्पेसिफ़िकेशन की सीमा देखो।',
       rows=R(('आम सीमा', '≤ 8% (साइट प्रैक्टिस)', 'warn'), ('ज़्यादा हो', 'रेत धुलवाओ या रिजेक्ट', 'no'))),
  dict(title='उदाहरण', text='उदाहरण। रेत की परत बानवे मिलीलीटर, सिल्ट की परत छह मिलीलीटर। छह भाग बानवे गुणा सौ, छह दशमलव पाँच दो प्रतिशत। आठ से कम, तो रेत चलेगी।',
       rows=R(('6 ÷ 92 × 100 = 6.52%', '', 'eq'), ('6.52% < 8%', '', 'eq'), ('स्वीकार', '', 'res'))),
  mist('hi', 'एक, हिलाने के तुरंत बाद पढ़ लेना। दो, सिल्ट को कुल ऊँचाई से भाग देना। तीन, टेस्ट रिकॉर्ड न रखना।',
       ['तुरंत पढ़ना', 'गलत भाजक', 'रिकॉर्ड नहीं'])],
 'समझ गई सर! सिल्ट भाग रेत, गुणा सौ, आठ से कम।',
 ['नमक वाला पानी + रेत', 'हिलाओ, कुछ घंटे रखो', 'सिल्ट % = सिल्ट ÷ रेत × 100', 'आम सीमा ≤ 8% (साइट प्रैक्टिस)', 'ज़्यादा हो तो धुलवाओ'], ref='Site practice')

# 6 en – Slab concrete quantity
d.add('en', 'Slab Concrete Quantity', 'Slab Concrete Quantity', 'Slab_Concrete',
 'Sir, how do I take off slab concrete? Do I deduct the duct openings?',
 'Priya, slab volume is length times width times thickness, then deduct openings as per the contract rules.',
 [dict(title='Basic formula', text='Take the slab panel length, width and thickness from the structural drawing. Multiply them for the volume.',
       rows=R(('Volume', 'L × B × t', 'eq'), ('Sizes from', 'Structural drawing', 'ok'))),
  dict(title='Beams and slab', text='Decide where the beam stops and the slab starts. A common practice takes the beam only below the slab, so the slab runs over the beams. Never count the overlap twice.',
       rows=R(('Common practice', 'Beam below slab only', 'info'), ('Overlap', 'Count once', 'warn'))),
  dict(title='Openings', text='Deduct ducts and openings. Whether very small openings are deducted depends on your method of measurement. Check it first.',
       rows=R(('Ducts, cut-outs', 'Deduct', 'eq'), ('Small openings', 'As per contract', 'warn'))),
  dict(title='Example', text='Example. Slab six by four point five metres, one fifty thick. Four point zero five cubic metres. Deduct a one metre by zero point six duct, zero point zero nine. Net three point nine six cubic metres.',
       rows=R(('6 × 4.5 × 0.15 = 4.05 m³', '', 'eq'), ('Duct 1.0 × 0.6 × 0.15 = 0.09 m³', '', 'eq'), ('Net = 3.96 m³', '', 'res'))),
  mist('en', 'One, counting the slab over the beam and also the full beam depth. Two, forgetting sunken slab portions. Three, ignoring a thickness change between panels.',
       ['Overlap counted twice', 'Sunken portion missed', 'Thickness change ignored'])],
 'Got it, Sir! Length, width, thickness, then openings, and overlap only once.',
 ['Volume = L × B × t', 'Beam below slab (common)', 'Overlap counted once', 'Deduct ducts as per contract', 'Watch sunken slabs'], ref='Contract method of measurement')

# 7 te – Cover blocks
d.add('te', 'కవర్ బ్లాక్స్', 'Cover Blocks – Types and Spacing', 'Cover_Blocks',
 'సార్, స్లాబ్‌కు కవర్ బ్లాక్స్ ఎన్ని కావాలి? ఏ రకం వాడాలి?',
 'ప్రియా, కవర్ బ్లాక్ స్టీల్‌ను సరైన ఎత్తులో ఉంచుతుంది. లేకపోతే తుప్పు, పగుళ్లు వస్తాయి.',
 [dict(title='రకాలు', text='సిమెంట్ మోర్టార్ లేదా కాంక్రీట్ కవర్ బ్లాక్స్ ఎక్కువగా వాడతారు. ప్లాస్టిక్ స్పేసర్లు కూడా ఉన్నాయి. రాళ్ళు, ఇటుక ముక్కలు వాడకూడదు.',
       rows=R(('కాంక్రీట్ / మోర్టార్', 'సరైనవి', 'ok'), ('ప్లాస్టిక్ స్పేసర్', 'స్పెసిఫికేషన్ ఒప్పుకుంటే', 'info'), ('రాళ్ళు, ఇటుక ముక్కలు', 'వద్దు', 'no'))),
  dict(title='సైజ్ మరియు బలం', text='బ్లాక్ మందం డ్రాయింగ్‌లో ఉన్న కవర్‌కు సమానంగా ఉండాలి. దాని బలం కాంక్రీట్ కంటే తక్కువ ఉండకూడదు.',
       rows=R(('మందం', 'డ్రాయింగ్ కవర్', 'eq'), ('బలం', 'కాంక్రీట్ కంటే తక్కువ కాదు', 'warn'))),
  dict(title='దూరం', text='సైట్ ప్రాక్టీస్‌లో సుమారు ఒక మీటర్ దూరంలో గ్రిడ్‌గా పెడతారు. బార్లు కుంగితే దూరం తగ్గించాలి.',
       rows=R(('దూరం', '≈ 1 m (సైట్ ప్రాక్టీస్)', 'warn'), ('బార్లు కుంగితే', 'దగ్గరగా పెట్టండి', 'info'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. స్లాబ్ ఆరు బై నాలుగు మీటర్లు, ఒక మీటర్ గ్రిడ్. ఏడు ఇంటూ ఐదు, ముప్పై ఐదు బ్లాక్స్. బ్రేకేజ్ కోసం కొన్ని అదనంగా ఉంచండి.',
       rows=R(('(6 ÷ 1 + 1) × (4 ÷ 1 + 1)', '', 'eq'), ('7 × 5 = 35 బ్లాక్స్', '', 'eq'), ('కొన్ని అదనంగా', '', 'res'))),
  mist('te', 'ఒకటి, రాళ్ళ ముక్కలను కవర్ బ్లాక్‌గా వాడడం. రెండు, పోర్ ముందు కవర్ చెక్ చేయకపోవడం. మూడు, సైడ్ కవర్ మర్చిపోవడం.',
       ['రాళ్ళ ముక్కలు', 'పోర్ ముందు చెక్ లేదు', 'సైడ్ కవర్ మర్చిపోవడం'])],
 'అర్థమైంది సార్! సరైన మందం, సరైన బలం, సుమారు ఒక మీటర్ గ్రిడ్.',
 ['కాంక్రీట్ / మోర్టార్ బ్లాక్స్', 'మందం = డ్రాయింగ్ కవర్', 'బలం కాంక్రీట్ కంటే తక్కువ కాదు', '≈ 1 m గ్రిడ్ (సైట్ ప్రాక్టీస్)', '6 × 4 m స్లాబ్ = 35 బ్లాక్స్'], ref='Site practice')

# 8 hi – Extra vs substituted items
d.add('hi', 'एक्स्ट्रा आइटम और सब्स्टिट्यूटेड आइटम', 'Extra Items vs Substituted Items', 'Extra_vs_Substituted',
 'सर, क्लाइंट ने टाइल का साइज़ बदल दिया। ये एक्स्ट्रा आइटम है या सब्स्टिट्यूटेड?',
 'प्रिया, ये फ़र्क समझना बिलिंग के लिए बहुत ज़रूरी है।',
 [dict(title='एक्स्ट्रा आइटम', text='ऐसा नया काम जो BOQ में बिल्कुल नहीं है। जैसे बाद में जोड़ा गया नया रैंप।',
       rows=R(('एक्स्ट्रा', 'BOQ में नहीं', 'info'), ('उदाहरण', 'नया रैंप', 'info'))),
  dict(title='सब्स्टिट्यूटेड आइटम', text='जब BOQ का कोई आइटम बदलकर दूसरे स्पेसिफ़िकेशन से किया जाए। जैसे छह सौ की टाइल की जगह आठ सौ की टाइल।',
       rows=R(('सब्स्टिट्यूटेड', 'BOQ आइटम की जगह', 'info'), ('उदाहरण', '600 की जगह 800 टाइल', 'info'))),
  dict(title='रेट कैसे तय हो', text='रेट कॉन्ट्रैक्ट में दिए तरीके से तय होता है, जैसे रेट एनालिसिस या मार्केट रेट। काम शुरू करने से पहले लिखित मंज़ूरी लो।',
       rows=R(('रेट', 'कॉन्ट्रैक्ट के तरीके से', 'warn'), ('पहले', 'लिखित मंज़ूरी', 'ok'))),
  dict(title='उदाहरण', text='उदाहरण। BOQ टाइल रेट बारह सौ रुपये प्रति वर्ग मीटर। नई टाइल का मंज़ूर रेट चौदह सौ पचास। तीन सौ वर्ग मीटर पर फ़र्क पचहत्तर हज़ार रुपये।',
       rows=R(('1450 − 1200 = 250 ₹/m²', '', 'eq'), ('300 × 250 = 75,000 ₹', '', 'res'))),
  mist('hi', 'एक, बिना लिखित ऑर्डर के बदला हुआ काम कर देना। दो, सब्स्टिट्यूटेड आइटम में पुराना आइटम भी बिल करना। तीन, रेट एनालिसिस का रिकॉर्ड न रखना।',
       ['लिखित ऑर्डर नहीं', 'पुराना आइटम भी बिल', 'रेट का रिकॉर्ड नहीं'])],
 'समझ गई सर! BOQ में नहीं तो एक्स्ट्रा, BOQ आइटम बदला तो सब्स्टिट्यूटेड।',
 ['एक्स्ट्रा = BOQ में नहीं', 'सब्स्टिट्यूटेड = BOQ आइटम बदला', 'रेट कॉन्ट्रैक्ट के तरीके से', 'काम से पहले लिखित मंज़ूरी', 'पुराना आइटम दोबारा बिल नहीं'], ref='Contract terms')

# 9 en – Cantilever tension
d.add('en', 'Cantilever – Where is Tension?', 'Cantilever Tension Zone', 'Cantilever_Tension',
 'Sir, in the balcony slab the main bars are at the top. Is that a mistake?',
 'No Priya, that is correct. In a cantilever, tension is at the top.',
 [dict(title='Why top', text='A cantilever bends downward like a diving board. The top face stretches, so it is in tension. Concrete is weak in tension, so steel goes on top.',
       rows=R(('Top face', 'Tension → main steel', 'warn'), ('Bottom face', 'Compression', 'info'))),
  dict(title='Anchorage', text='Top bars must continue well into the back span or the supporting beam, as shown in the drawing. Without anchorage the cantilever can fail.',
       rows=R(('Top bars', 'Into back span', 'ok'), ('Length', 'As per drawing', 'warn'))),
  dict(title='Site checks', text='Use strong chairs so the top bars do not get pressed down by workers. Remove props only after the engineer allows it.',
       rows=R(('Chairs', 'Strong, close spacing', 'ok'), ('Walking on bars', 'Avoid', 'no'), ('Props', 'Engineer approval', 'warn'))),
  dict(title='Example', text='Example. Slab one twenty five thick, cover twenty, ten millimetre bars. Effective depth one hundred. If workers push the bars down by thirty, depth drops to seventy. That is only seventy percent, a big loss of strength.',
       rows=R(('d = 125 − 20 − 5 = 100 mm', '', 'eq'), ('Pushed down 30 mm → d = 70 mm', '', 'eq'), ('70 ÷ 100 = 70% of depth', '', 'res'))),
  mist('en', 'One, placing main bars at the bottom like a normal slab. Two, weak chairs that collapse under foot traffic. Three, removing props early.',
       ['Main bars at bottom', 'Weak chairs', 'Early prop removal'])],
 'Got it, Sir! Cantilever means top steel, good chairs and late props.',
 ['Cantilever tension at top', 'Main bars at top', 'Anchor into back span', 'Strong chairs', 'Props out only with approval'], ref='Structural basics')

# 10 te – Plinth / carpet / built-up area
d.add('te', 'కార్పెట్, బిల్ట్ అప్, ప్లింత్ ఏరియా', 'Carpet vs Built-up vs Plinth Area', 'Carpet_Builtup_Area',
 'సార్, ఫ్లాట్ బ్రోచర్‌లో మూడు రకాల ఏరియాలు ఉన్నాయి. తేడా ఏంటి?',
 'ప్రియా, ఎక్కడ కొలుస్తామో దానిపై తేడా వస్తుంది. ఒక్కొక్కటి చూద్దాం.',
 [dict(title='కార్పెట్ ఏరియా', text='రెరా ప్రకారం, బయటి గోడల లోపల వాడుకునే నేల వైశాల్యం. లోపలి పార్టిషన్ గోడలు కలుస్తాయి. బాల్కనీ, బయటి గోడలు కలవవు.',
       rows=R(('కలుస్తాయి', 'గదులు + లోపలి గోడలు', 'ok'), ('కలవవు', 'బయటి గోడలు, బాల్కనీ', 'no'))),
  dict(title='బిల్ట్ అప్ ఏరియా', text='కార్పెట్ ఏరియాకు బయటి గోడల మందం, బాల్కనీ వంటివి కలిపితే బిల్ట్ అప్ ఏరియా. ఏమేమి కలపాలో కంపెనీ నిర్వచనం చూడాలి.',
       rows=R(('బిల్ట్ అప్', 'కార్పెట్ + గోడలు + బాల్కనీ', 'eq'), ('నిర్వచనం', 'కంపెనీ / ఒప్పందం ప్రకారం', 'warn'))),
  dict(title='ప్లింత్ ఏరియా', text='ప్లింత్ స్థాయిలో బయటి గోడల బయటి అంచు వరకు కొలిచిన కవర్డ్ ఏరియా. రఫ్ కాస్ట్ అంచనాలకు దీన్ని వాడతారు.',
       rows=R(('ప్లింత్', 'బయటి గోడ బయటి అంచు వరకు', 'info'), ('ఉపయోగం', 'రఫ్ కాస్ట్ అంచనా', 'info'))),
  dict(title='ఉదాహరణ', text='ఉదాహరణ. గదులు, లోపలి గోడలు కలిపి తొమ్మిది వందల చదరపు అడుగులు, ఇది కార్పెట్. బయటి గోడలు ఎనభై, బాల్కనీ అరవై. బిల్ట్ అప్ వెయ్యి నలభై చదరపు అడుగులు.',
       rows=R(('కార్పెట్ = 900 sq ft', '', 'eq'), ('900 + 80 + 60 = 1040 sq ft', '', 'eq'), ('బిల్ట్ అప్ = 1040 sq ft', '', 'res'))),
  mist('te', 'ఒకటి, బాల్కనీని కార్పెట్ ఏరియాలో కలపడం. రెండు, మూడు ఏరియాలను ఒకటే అనుకోవడం. మూడు, ఒప్పందంలో నిర్వచనం చదవకపోవడం.',
       ['బాల్కనీ కార్పెట్‌లో', 'మూడూ ఒకటే అనుకోవడం', 'నిర్వచనం చదవలేదు'])],
 'అర్థమైంది సార్! కార్పెట్ లోపల, బిల్ట్ అప్‌లో గోడలు, బాల్కనీ, ప్లింత్ బయటి అంచు వరకు.',
 ['కార్పెట్: లోపలి వాడుకునే నేల (రెరా)', 'లోపలి గోడలు కార్పెట్‌లో', 'బిల్ట్ అప్ = కార్పెట్ + గోడలు + బాల్కనీ', 'ప్లింత్: బయటి అంచు వరకు', 'ఒప్పందం నిర్వచనం చూడండి'], ref='RERA 2016 • Company definition')

d.save()
