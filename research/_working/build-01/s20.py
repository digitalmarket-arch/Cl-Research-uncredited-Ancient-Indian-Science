import json
IA='https://archive.org/details/'
S=[
dict(id='स-1.173',head='Nicolas Chuquet, "Le Triparty en la science des nombres" (ल्यों, 1484 की पांडुलिपि), सं. A. Marre, Rome, 1881',prakar='यूरोपीय मूल ग्रंथ',kahan=IA+'TripartyEnLaScienceDesNombres',sthiti='अंश पढ़ा (धन-ऋण के जोड़, घटाव, गुणा के नियम और विषय-सूची में भाग का नियम)',
 kya='चारों क्रियाओं के चिह्न-नियम: "Plus et plus, moins et moins, adioustons. Plus et moins soustrayons"; "Qui multiplie plus par plus et moins par moins Il en vient plus. Et qui multiplie plus par moins … Il en vient tousiours moins"; भाग का वैसा ही नियम; अकेली ऋण संख्याओं के उदाहरण (−9 में से −12 घटाने पर +3); पांडुलिपि 1881 तक छपी नहीं',upyog='क-1.15'),
dict(id='स-1.174',head='Simon Stevin, "Les œuvres mathématiques" (सं. A. Girard), Leiden, 1634 (L\'Arithmétique मूल 1585)',prakar='यूरोपीय मूल ग्रंथ',kahan=IA+'yuvresmathemati00stev',sthiti='अंश पढ़ा (गुणा के चिह्न वाला प्रमेय और उसकी दोनों उपपत्तियाँ)',
 kya='"Plus multiplié par plus, donne produit plus, & moins multiplié par moins, donne produit plus …" को प्रमेय कहकर (8 − 5) × (9 − 7) = 6 से सिद्ध किया, फिर एक ज्यामितीय उपपत्ति ("Autre démonstration géométrique")',upyog='क-1.15'),
dict(id='स-1.175',head='François Viète, "In artem analyticem isagoge", Tours, 1591',prakar='यूरोपीय मूल ग्रंथ',kahan=IA+'bub_gb_BWTyywN39KEC',sthiti='अंश पढ़ा (बहुपदों के गुणन और चिह्नों वाला अनुच्छेद)',
 kya='(A − B) × (D − G) में दो ऋण पदों का गुणा "in compensationem" धन होता है, क्योंकि पहले अधिक घटा दिया गया था; OCR ख़राब, अर्थ साफ़',upyog='क-1.15'),
dict(id='स-1.176',head='Albert Girard, "Invention nouvelle en l\'algèbre", Amsterdam, 1629',prakar='यूरोपीय मूल ग्रंथ',kahan=IA+'bub_gb_JMQoAAAAcAAJ',sthiti='अंश पढ़ा (ऋण हलों की ज्यामितीय व्याख्या वाला अंश)',
 kya='"La solution par moins s\'explique en Géométrie en rétrogradant, & le moins recule, là où le + avance"; उसके बाद एक चित्र जिसमें दो ऋण हल रेखा पर पीछे की ओर नापे गए हैं',upyog='क-1.15'),
dict(id='स-1.177',head='"九章算術" (नौ अध्याय), अध्याय 8 (方程), लियू हुई (263) की टीका सहित, Sibu congkan पाठ, Kanseki Repository KR3f0032',prakar='मूल ग्रंथ (चीनी)',kahan='https://github.com/kanripo/KR3f0032',sthiti='अंश पढ़ा (अध्याय 8 का 正負術, धन-ऋण का नियम, टीका सहित)',
 kya='"同名相除，異名相益，正無入負之，負無入正之 …"; टीका: "無入爲無對也" (सामने कुछ न हो); लाल छड़ धन, काली ऋण। ख़ाली स्थान सहित धन-ऋण का जोड़-घटाव; गुणा-भाग का नियम नहीं',upyog='क-1.15'),
]
json.dump(S,open('s20.json','w'),ensure_ascii=False,indent=1)
