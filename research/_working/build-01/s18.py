import json
IA='https://archive.org/details/'
S=[
dict(id='स-1.164',head='Francis Maseres, "A Dissertation on the Use of the Negative Sign in Algebra", London, 1758',prakar='यूरोपीय मूल ग्रंथ',kahan=IA+'bim_eighteenth-century_a-dissertation-on-the-us_maseres-francis_1758',sthiti='अंश पढ़ा (पृ. 1-2, §1-3; पृ. 26-44 के बीच द्विघात समीकरणों वाले भाग का अंत)',
 kya='ऋण चिह्न को केवल किसी दूसरी राशि से घटाने का निशान माना; अकेली ऋण राशि का वर्ग कहना "mere nonsense and unintelligible jargon" कहा; और लिखा कि अच्छा होता यदि ऋण मूल बीजगणित में कभी लिए ही न जाते',
 uddharan='"It were to be wished therefore that negative roots had never been admitted into algebra, or were again discarded from it"',upyog='क-1.15'),
dict(id='स-1.165',head='William Frend, "The Principles of Algebra", London, 1796',prakar='यूरोपीय मूल ग्रंथ',kahan=IA+'bim_eighteenth-century_the-principles-of-algebr_frend-william_1796',sthiti='अंश पढ़ा (भूमिका के आरंभ के पन्ने; OCR बहुत ख़राब, केवल कुछ वाक्य पढ़ने योग्य)',
 kya='ऋण संख्याओं को कर्ज़ के उदाहरण से समझाने और ऋण गुणा ऋण को धन कहने को ठुकराया; पढ़ने योग्य वाक्यांश: "This is all jargon, at which common sense recoils"',upyog='क-1.15'),
dict(id='स-1.166',head='OpenStax, "World History", खंड 1 (2022)',prakar='आज की पाठ्यपुस्तक',kahan='https://openstax.org/details/books/world-history-volume-1',sthiti='अंश पढ़ा (गुप्त काल के विज्ञान वाला अनुच्छेद; पाठ S/lib/textbooks/openstax-world-history-volume-1.txt से)',
 kya='ब्रह्मगुप्त के बारे में लिखा है कि उन्होंने सातवीं शताब्दी में "pioneered the use of multiplication and division and the idea of negative numbers"; गुणा-भाग इससे बहुत पुराने हैं और ऋण संख्याएँ चीन में पहले थीं, इसलिए यह वाक्य बढ़ा-चढ़ाकर है',upyog='क-1.15'),
dict(id='स-1.167',head='NCERT, "Mathematics", कक्षा 7 (पुरानी पाठ्यपुस्तक)',prakar='आज की पाठ्यपुस्तक',kahan=IA+'ncert-gemh1',sthiti='अंश पढ़ा (अध्याय 1, पूर्णांक: गुणा और भाग के चिह्न-नियम, यूलर वाला बक्सा)',
 kya='ऋण संख्याओं के गुणा-भाग के नियम बिना किसी के नाम के सिखाए गए; एक बक्से में लिखा है कि यूलर (1770) "was one of the first mathematicians to attempt to prove (−1)×(−1)=1"; किसी भारतीय का नाम नहीं',upyog='क-1.15'),
dict(id='स-1.168',head='L. Euler, "Elements of Algebra", अनु. J. Hewlett, तीसरा संस्करण, London, 1822 (मूल जर्मन 1770)',prakar='यूरोपीय मूल ग्रंथ (अनुवाद)',kahan=IA+'elementsofalgebr00euleuoft',sthiti='अंश पढ़ा (भाग 1, खंड 1, §16-33, पृ. 4-8)',
 kya='ऋण को कर्ज़ मानकर −a × 3 = −3a; फिर तर्क कि −a × −b का फल −a × +b से उलटा होना चाहिए, इसलिए +ab; पाद-टिप्पणी में बाँटने वाले नियम (distributive law) से वही बात',
 uddharan='"−a by −b cannot produce the same result as −a by +b; but must produce a contrary result"',upyog='क-1.15'),
dict(id='स-1.169',head='Lalitha Sarma R, Nagendra Pavana R. N., K. Ramasubramanian, "The conception of negative numbers: A study of Kṛṣṇa Daivajña\'s Bījapallava", Indian Journal of History of Science 59 (2024) 245-258',prakar='शोध पत्र (समीक्षित)',kahan='https://insa.nic.in/writereaddata/UpLoadedFiles/IJHS/IJHS_59_3_2.pdf (DOI 10.1007/s43539-024-00136-1)',sthiti='पूरा पढ़ा',
 kya='ब्राह्मस्फुटसिद्धान्त 18.30-35 के नियम, लेखकों के अनुसार शून्य ÷ शून्य को छोड़कर, आज के नियमों जैसे हैं; लीलावती 168 की "ऋणगता आबाधा दिग्वैपरीत्येन" और उस पर डेविड मम्फ़र्ड (2010) की टिप्पणी कि यूरोप में यह विचार वालिस से पहले नहीं मिलता; कृष्ण दैवज्ञ के बीजपल्लव (16वीं शताब्दी का अंत) में ऋण के तीन प्रकार (स्थान, काल, स्वामित्व), "वैपरीत्य" की परिभाषा, एक रेखा पर पूर्व-पश्चिम का उदाहरण और 15 − (−8) = 23',
 uddharan='"with the sole exception of zero divided by zero being zero, these are identical to their counterparts in modern algebra"',upyog='क-1.15'),
]
json.dump(S,open('s18.json','w'),ensure_ascii=False,indent=1)
