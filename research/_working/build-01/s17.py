import json
IA='https://archive.org/details/'
S=[
dict(id='स-1.161',head='L. E. Dickson, "History of the Theory of Numbers", खंड 2 (Diophantine Analysis), Carnegie Institution, Washington, 1920',prakar='मानक इतिहास ग्रंथ',kahan=IA+'historyoftheoryo02dick_0',sthiti='अंश पढ़ा (भूमिका पृ. v-vi; अध्याय 2, पृ. 41-45 और 57-59)',
 kya='ax + by = c के हल का इतिहास: भारतीय विधि (आर्यभट, ब्रह्मगुप्त, महावीर, भास्कर द्वितीय) पहले, फिर यूरोप में बाशे (पहला संस्करण 1612 में कथन, दूसरा संस्करण 1624 में उपपत्ति, 67 और 60 वाला उदाहरण), फिर सॉन्डरसन (1740) और लाग्रांज (1767) का सतत भिन्न वाला रूप; चीनी शेष-प्रश्न (सुन-त्सू, यी-शिंग) और यह टिप्पणी कि हैंकेल ने चीनी नियम को कुट्टक मानकर भूल की',
 uddharan='"Essentially the same method was rediscovered in Europe by Bachet de Méziriac in 1612"',upyog='क-1.12'),
dict(id='स-1.162',head='C. G. Bachet de Méziriac, "Problèmes plaisants et délectables qui se font par les nombres", पाँचवाँ संस्करण, सं. A. Labosne, Gauthier-Villars, Paris, 1884 (पहला संस्करण 1612, दूसरा 1624)',prakar='मूल ग्रंथ (बाद का संपादित संस्करण)',kahan=IA+'problmesplaisan00labogoog',sthiti='अंश पढ़ा (पृ. 34-36 का शेष वाला खेल; संपादक की टिप्पणी I, पृ. 223-225)',
 kya='बाशे का शेष-प्रश्न (3, 4, 5 के लिए 40, 45, 36 वाली संख्याएँ) मिला; पर 1624 वाला बाशे का अपना सामान्य प्रमाण इस संपादित संस्करण में नहीं मिला, इसलिए विधि के लिए डिक्सन का विवरण लिया',upyog='क-1.12'),
dict(id='स-1.163',head='SymPy, sympy/core/intfunc.py (igcdex और mod_inverse का स्रोत-कोड और दस्तावेज़)',prakar='आज का सॉफ़्टवेयर, दस्तावेज़',kahan='https://raw.githubusercontent.com/sympy/sympy/master/sympy/core/intfunc.py',sthiti='अंश पढ़ा (igcdex और mod_inverse के दस्तावेज़)',
 kya='ax + by = gcd(a, b) के x, y निकालने वाला फलन "Euclid\'s algorithm" पर आधारित बताया गया है, और मॉड्यूलर व्युत्क्रम (modular inverse) के लिए संदर्भ "Extended Euclidean algorithm" है; किसी भारतीय का नाम नहीं (23-12-2026 को देखा)',upyog='क-1.12'),
]
json.dump(S,open('s17.json','w'),ensure_ascii=False,indent=1)
