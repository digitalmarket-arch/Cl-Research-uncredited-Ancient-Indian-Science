import json
IA='https://archive.org/details/'
S=[
dict(id='स-1.150',head='Peter Koymans, Carlo Pagano, "On Stevenhagen\'s conjecture", arXiv:2201.13424, 2022',prakar='शोध लेख (प्रीप्रिंट)',kahan='https://arxiv.org/abs/2201.13424',sthiti='अंश पढ़ा (भूमिका, पृ. 1-3)',
 kya='ऋण-एक वाले वर्ग-प्रकृति समीकरण x² − dy² = −1 का आधुनिक शोध: पहला चरण यह कि परिमेय हल तभी और तभी है जब d का हर अभाज्य गुणनखंड 4 से भाग देने पर 1 या 2 बचाए (वर्ग-रहित d के लिए यही "दो वर्गों का जोड़" है); फिर Stevenhagen का अनुमान कि ऐसे d में से लगभग 58% में पूर्णांक हल होता है, जिसे यह लेख सिद्ध करता है। ब्रह्मगुप्त और भास्कर द्वितीय को साधारण वर्ग-प्रकृति का श्रेय।',
 uddharan='"This equation was extensively studied by the Indian mathematicians Brahmagupta and Bhaskara II, who gave an algorithm to find a non-trivial solution"',upyog='ख-1.06'),
dict(id='स-1.151',head='B. Datta, A. N. Singh, "History of Hindu Mathematics: A Source Book", भाग 2 (बीजगणित), Asia Publishing House, 1938 (पुनर्मुद्रण)',prakar='शोध ग्रंथ',kahan=IA+'history-of-hindu-mathematics-2-bibhutibhushan-datta-avadesh-narayan-singh',sthiti='अंश पढ़ा (पृ. 178-180)',
 kya='भास्कर द्वितीय और नारायण का नियम कि ऋण-एक वाले प्रश्न में गुणक दो वर्गों का जोड़ न हो तो हल असंभव; लेखक इसे परिमेय (भिन्न वाले) हल की शर्त मानकर उपपत्ति देते हैं; 13 वाला उदाहरण।',
 uddharan='"When unity is the subtractive the solution of the problem is impossible unless the multiplier is the sum of two squares."',upyog='ख-1.06'),
]
json.dump(S,open('s15.json','w'),ensure_ascii=False,indent=1)
