import json
S=[
dict(id='स-1.197',head='D. E. Knuth, "Johann Faulhaber and Sums of Powers", Mathematics of Computation 61 (1993), 277-294 (arXiv: math/9207222)',prakar='समीक्षित लेख',kahan='https://arxiv.org/abs/math/9207222',
 sthiti='अंश पढ़ा (पृ. 1-3: फ़ाउलहाबर के 1631 के सूत्र और उनका सामान्य कथन)',kya='Academia Algebrae (Augsburg 1631) में Σn¹ से Σn¹⁷ तक विषम घातों के सूत्र; "he states only that the leading coefficient in Σn^(2m−1) will be 2^(m−1)/m"; उपपत्ति नहीं',
 uddharan='"Other mathematicians had studied Σn1, Σn2, …, Σn7 and he had previously gotten as far as Σn12"',upyog='क-1.03'),
dict(id='स-1.198',head='T. L. Heath (सं. और अनु.), "The Works of Archimedes", Cambridge, 1897',prakar='मूल ग्रंथ का अनुवाद, भूमिका सहित',kahan='https://archive.org/details/worksofarchimede00arch',
 sthiti='अंश पढ़ा (भूमिका में On Spirals 10-11 और 24 का सार)',kya='h² + (2h)² + … + (nh)² > ⅓ n (nh)² > h² + … + ((n−1)h)²; इससे सर्पिल का क्षेत्रफल वृत्त का एक-तिहाई',upyog='क-1.03'),
]
json.dump(S,open('s24.json','w'),ensure_ascii=False,indent=1)
