import json
IA='https://archive.org/details/'
S=[
dict(id='स-1.138',head='L. E. Dickson, "History of the Theory of Numbers", खंड 1, Carnegie Institution, Washington, 1919',prakar='शोध ग्रंथ (संख्या-सिद्धांत का मानक इतिहास)',kahan=IA+'historyoftheoryo01dick_1',sthiti='अंश पढ़ा (अध्याय XIV "Methods of factoring" का आरंभ)',
 kya='गुणनखण्ड की विधियों का इतिहास फ़र्मा के लगभग 1643 के अंश से शुरू होता है; 1638 के पत्र के समय फ़र्मा के पास यह विधि नहीं थी। भारत का नाम नहीं।',
 uddharan='"Instead of 11 additions, the ordinary method of factoring would require the division by all the numbers from 7 to 44021."',upyog='क-1.10'),
dict(id='स-1.139',head='W. Stein, "Elementary Number Theory: Primes, Congruences, and Secrets" (Springer 2009 की पुस्तक का मुक्त पाठ, GitHub)',prakar='पाठ्यपुस्तक (विश्वविद्यालय)',kahan='https://github.com/williamstein/ent',sthiti='अंश पढ़ा (RSA वाला भाग "When p and q are Close")',
 kya='"Fermat Factorization Method": यदि RSA की दो अभाज्य संख्याएँ पास-पास हों तो कुंजी इसी विधि से टूटती है। भारत का नाम नहीं।',
 uddharan='"it is easy to factor n using a factorization method of Fermat called the Fermat Factorization Method"',upyog='क-1.10, क-1.12'),
]
json.dump(S,open('s11.json','w'),ensure_ascii=False,indent=1)
