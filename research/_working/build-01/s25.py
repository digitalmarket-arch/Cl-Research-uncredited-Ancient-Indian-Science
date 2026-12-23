import json
IA='https://archive.org/details/'
S=[
dict(id='स-1.199',head='M. Chasles, "Note sur les équations indéterminées du second degré. Formules d\'Euler … Leur identité avec celles des algébristes indiens et arabes …", Journal de mathématiques pures et appliquées 2 (1837), 37-50',prakar='यूरोपीय मूल लेख',kahan=IA+'s1journaldemat02liou',
 sthiti='अंश पढ़ा (पृ. 37-39 और 44-45: यूलर के सूत्र, भारतीय पूर्वता का कथन, अरबों के रास्ते संचरण का प्रस्ताव; ज्यामितीय उपपत्ति वाला भाग नहीं पढ़ा)',
 kya='"cette solution … se trouve dans les ouvrages indiens, depuis plus de douze siècles"; संचरण का प्रस्ताव: भारत → अरब → फ़िबोनाची → पाचोली, कार्दानो, तीन तर्कों सहित',
 uddharan='"cette solution, dont aucune trace ne s\'est trouvée dans Diophante, … se trouve dans les ouvrages indiens, depuis plus de douze siècles"',upyog='ख-1.03, क-1.04'),
dict(id='स-1.200',head='R. B. McClenon, "Leonardo of Pisa and his Liber Quadratorum", American Mathematical Monthly 26 (1919), 1-8',prakar='लेख',kahan=IA+'jstor-2974039',
 sthiti='अंश पढ़ा (पृ. 4-5, प्रस्ताव VI)',kya='दो वर्गों वाले गुणनफल-प्रमेय को "Leonardo\'s Theorem" कहने का प्रस्ताव; ब्रह्मगुप्त और दिओफ़न्तस का नाम नहीं',
 uddharan='"This very important theorem should be called Leonardo\'s Theorem"',upyog='ख-1.03'),
dict(id='स-1.201',head='Leonardo Pisano, "Liber quadratorum" (1225), Scritti di Leonardo Pisano, खंड 2, सं. B. Boncompagni, Roma, 1862',prakar='यूरोपीय मूल ग्रंथ (लातीनी)',kahan=IA+'bub_gb_RUvn55EoS3AC',
 sthiti='अंश पढ़ा (दो वर्गों के गुणनफल वाला प्रस्ताव और उसकी रेखाखंडों वाली उपपत्ति का आरंभ; OCR बिगड़ा)',kya='"Si quatuor numeri non proportionales proponuntur … egredietur numerus, qui duobus modis equabitur duobus quadratis numeris"',upyog='ख-1.03'),
]
json.dump(S,open('s25.json','w'),ensure_ascii=False,indent=1)
