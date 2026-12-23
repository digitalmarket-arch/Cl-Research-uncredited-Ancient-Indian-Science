import json
IA='https://archive.org/details/'
S=[
dict(id='स-1.178',head='"Āryabhaṭīya" परमेश्वर की टीका (भटदीपिका) सहित, सं. H. Kern, Leiden, 1874',prakar='मूल ग्रंथ, छपा संस्करण',kahan=IA+'aryabhatiyawithc00arya',sthiti='अंश पढ़ा (गणितपाद 32-33 का छपा पाठ; OCR में कई अक्षर बिगड़े)',
 kya='कुट्टक के श्लोक 32-33 का संधि वाला छपा पाठ, जो दूसरे दो छपे संस्करणों से मिलता है',upyog='क-1.12'),
dict(id='स-1.179',head='"Āryabhaṭīya of Āryabhaṭa", तीन भाग: भास्कर प्रथम और सोमेश्वर की टीका (सं. K. S. Shukla) और सूर्यदेव यज्वन् की टीका (सं. K. V. Sarma), INSA, New Delhi, 1976',prakar='मूल ग्रंथ और टीकाएँ, छपा संस्करण',kahan=IA+'Aryabhatiya1976',sthiti='अंश पढ़ा (गणितपाद 32-33 का छपा पाठ और उन पर भास्कर प्रथम और सूर्यदेव की टीका के उदाहरण)',
 kya='श्लोक 32-33 का संधि वाला पाठ; भास्कर प्रथम का चौथा उदाहरण "द्व्याद्यैः षट्पर्यन्तैरेकाग्रः …" उत्तर ३०१ के साथ; सूर्यदेव भी वही प्रश्न 301 के साथ, 2 से 6 को पहले 60 में जोड़कर',upyog='क-1.12'),
dict(id='स-1.180',head='C.-G. Bachet de Méziriac, "Problèmes plaisans et delectables, qui se font par les nombres", पहला संस्करण, Lyon, 1612',prakar='यूरोपीय मूल ग्रंथ',kahan=IA+'bub_gb_Zy0PAAAAQAAJ',sthiti='अंश पढ़ा (अंडों की टोकरी वाला प्रश्न और उसके आगे के पन्ने)',
 kya='सामान्य प्रश्न "Deux nombres premiers entre eux estant donnez, treuver un multiple …" की घोषणा, पर "la démonstration trop longue je ne la veux apporter icy"; 301 अंदाज़े से (60 × 5 + 1); 1612 में विधि छपी नहीं',
 uddharan='"la construction de ce problème est assez difficile, & la démonstration trop longue je ne la veux apporter icy"',upyog='क-1.12'),
]
json.dump(S,open('s21.json','w'),ensure_ascii=False,indent=1)
