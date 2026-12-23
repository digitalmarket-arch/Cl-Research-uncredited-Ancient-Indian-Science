import json
IA='https://archive.org/details/'
GR='https://github.com/INDOLOGY/gretil-mirror'
S=[
dict(id='स-1.140',head='आपस्तम्ब शुल्बसूत्र, कपर्दिस्वामी के भाष्य और करविन्द की व्याख्या सहित (GRETIL)',prakar='मूल संस्कृत ग्रंथ, दो टीकाओं सहित (डिजिटल पाठ)',kahan=GR,sthiti='अंश पढ़ा (1.4-1.7 और उन पर दोनों टीकाएँ)',
 kya='आयत के कर्ण का सामान्य नियम (1.4), वर्ग का कर्ण दुगुना क्षेत्र (1.5), √2 का "सविशेष" मान (1.6)। टीका: 3-4-5 का उदाहरण देकर "एवं सर्वत्र द्रष्टव्यम्"; सविशेष का अर्थ "थोड़े अधिक के साथ"।',
 uddharan='"नीवारशूकार्धमात्रमप्यतिरिक्तं भवति"',upyog='ख-1.01'),
dict(id='स-1.141',head='G. Thibaut, "On the Sulvasutras", Journal of the Asiatic Society of Bengal 44, 1875',prakar='शोध लेख (शुल्बसूत्रों का पहला आधुनिक अध्ययन)',kahan=IA+'biostor-281230',sthiti='अंश पढ़ा (कर्ण-नियम और सविशेष वाले भाग)',
 kya='बौधायन, आपस्तम्ब और कात्यायन के कर्ण-नियम का अनुवाद और पाइथागोरस से तुलना; √2 के मान की व्याख्या; 577 × 577 और 2 × 408 × 408 का अंतर 1।',
 uddharan='"The cord stretched in the diagonal of an oblong produces both (areas) which the cords forming the longer and the shorter side of an oblong produce separately."',upyog='ख-1.01'),
dict(id='स-1.142',head='NCERT, "Mathematics", कक्षा 9',prakar='पाठ्यपुस्तक (भारत)',kahan=IA+'ncert-iemh1',sthiti='अंश पढ़ा (अध्याय 1, अपरिमेय संख्याएँ; π और √2 के ऐतिहासिक वाक्य)',
 kya='शुल्बसूत्रों का √2 मान "पहले पाँच दशमलव स्थान तक" ठीक; π को अपरिमेय "लैम्बर्ट और लजांद्र ने 1700 के उत्तरार्ध में" सिद्ध किया।',
 uddharan='"it was proved to be irrational by Lambert and Legendre only in the late 1700s"',upyog='ख-1.01, ख-1.02'),
]
json.dump(S,open('s12.json','w'),ensure_ascii=False,indent=1)
