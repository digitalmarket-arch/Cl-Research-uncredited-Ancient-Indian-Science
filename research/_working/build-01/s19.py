import json
IA='https://archive.org/details/'
S=[
dict(id='स-1.170',head='L. E. Dickson, "History of the Theory of Numbers", खंड 3 (Quadratic and Higher Forms), Carnegie Institution of Washington, 1923',prakar='इतिहास-ग्रंथ (मानक संदर्भ)',kahan=IA+'historyoftheoryo03dick_0',sthiti='अंश पढ़ा (अध्याय 3, "Composition of binary quadratic forms", पृ. 60-61)',
 kya='द्विघात रूपों के संयोजन (composition) का इतिहास दिओफ़न्तस के दो वर्गों वाले सूत्र से शुरू होता है; फिर: "The Hindu Brahmegupta (born 598 A. D.) and L. Euler employed the composition (x² − ey²)(x′² − ey′²) = X² − eY²"; और "Gauss was the first to treat the general problem"',
 uddharan='"Gauss was the first to treat the general problem"',upyog='ख-1.03'),
dict(id='स-1.171',head='C. F. Gauss, "Disquisitiones arithmeticae", Leipzig, 1801 (लातिन मूल)',prakar='यूरोपीय मूल ग्रंथ',kahan=IA+'disquisitionesa00gaus',sthiti='अंश पढ़ा (अनुच्छेद 234-235, रूपों का संयोजन; OCR में अनुच्छेद संख्याएँ 254, 255 पढ़ी गई हैं)',
 kya='अनुच्छेद 234 से "formarum compositio" (रूपों का संयोजन) शुरू होता है; अनुच्छेद 235 की परिभाषा: जब रूप F, दो रूपों f और f′ के गुणनफल में बदल जाए (कुछ शर्तों के साथ), तो "formam F e formis f, f′ compositam vocabimus" (F को f और f′ से बना हुआ कहेंगे)',upyog='ख-1.03'),
dict(id='स-1.172',head='Gautam Chinta, Ajith Nair, "Explicit composition identities for higher composition laws", arXiv:2602.06898 (2026)',prakar='शोध पत्र (प्रीप्रिंट; समीक्षा की स्थिति ज्ञात नहीं)',kahan='https://arxiv.org/abs/2602.06898',sthiti='अंश पढ़ा (सार और भूमिका, पृ. 1-2)',
 kya='मंजुल भार्गव (2001 में सिद्ध, 2004 में छपा) के 2 × 2 × 2 घन वाले संयोजन-नियम गाउस के संयोजन को आगे बढ़ाते हैं; इस श्रेणी की सर्वसमिकाओं का "simplest and oldest example is the Brahmagupta-Fibonacci-Diophantus identity" बताया गया है',
 uddharan='"The simplest and oldest example is the Brahmagupta-Fibonacci-Diophantus identity"',upyog='ख-1.03'),
]
json.dump(S,open('s19.json','w'),ensure_ascii=False,indent=1)
