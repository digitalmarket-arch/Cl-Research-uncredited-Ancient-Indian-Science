import json
IA='https://archive.org/details/'
S=[
dict(id='स-1.188',head='J. Ozanam और J. E. Montucla, "Recreations in Mathematics and Natural Philosophy", अनु. और सं. C. Hutton, खंड 1, London, 1803',prakar='यूरोपीय पुस्तक (अनुवाद)',kahan=IA+'recreationsinma08montgoog',
 sthiti='अंश पढ़ा (जादुई वर्गों वाला भाग; OCR बिगड़ा है)',kya='विधि "according to M. de la Loubere" सूरत के लोगों की; दूसरी विधि "somewhat more complex than the Indian method"',upyog='क-1.01'),
dict(id='स-1.189',head='W. Ahrens, "Mathematische Unterhaltungen und Spiele", Leipzig, 1901',prakar='यूरोपीय पुस्तक',kahan=IA+'mathunterhaltung00ahrerich',
 sthiti='अंश पढ़ा (जादुई वर्गों का अध्याय, "Eine Methode der Inder")',kya='"im Besitz der Inder von Surate gewesen sein soll", स्रोत ला लूबेर 1691, खंड 2, पृ. 237; सम संख्या वाले वर्गों की भारतीय विधि ला लूबेर के सूचक को ज्ञात नहीं थी',upyog='क-1.01'),
dict(id='स-1.190',head='W. Ahrens, "Mathematische Unterhaltungen und Spiele", खंड 2, दूसरा संस्करण, Leipzig, 1918',prakar='यूरोपीय पुस्तक',kahan=IA+'mathematischeun00ahregoog',
 sthiti='अंश पढ़ा (मॉस्कोपुलोस और "Methode der Inder" की तुलना)',kya='भारतीय नियम और मॉस्कोपुलोस की दूसरी विधि एक ही खाने से आरंभ; अंतर: मॉस्कोपुलोस "Springerzug" (घोड़े की चाल)',upyog='क-1.01'),
dict(id='स-1.191',head='瞿曇悉達 (गौतम सिद्धार्थ), 唐開元占經 (लगभग 718-729), अध्याय 104: 九執曆 (नवग्रह पंचांग का चीनी अनुवाद, 718), सिकु (文淵閣) प्रति, Kanseki Repository KR3g0018',prakar='मूल ग्रंथ (चीनी)',kahan='https://github.com/kanripo/KR3g0018',
 sthiti='अंश पढ़ा (अध्याय 104 की पंक्तियाँ 10-27, 80-113, 217-236; पूरा अध्याय लगभग 360 पंक्ति)',kya='"右天竺筭法用上件九箇字乗除 … 凡數至十進入前位毎空位處恒安一㸃": भारतीय गणना, नौ चिह्न, स्थानमान, हर ख़ाली स्थान पर बिंदु; सूर्य और चंद्र की सारणियाँ (35, 32, 27, 22, 13, 5 और 77, 71, 61, 47, 30, 10) और बीच का मान सीधे अनुपात से; आर्यभट के 24 ज्या-अंतर (जोड़ 3438), लिपिक की छह भूलों सहित; दूसरे अंतर का नियम नहीं',
 uddharan='"凡數至十進入前位毎空位處恒安一㸃"',upyog='क-1.02, क-1.05, क-1.19'),
dict(id='स-1.192',head='隋書 (सुई वंश का इतिहास), अध्याय 34 (經籍志, ग्रंथ-सूची), सिकु प्रति, Kanseki Repository KR2a0023',prakar='मूल ग्रंथ (चीनी)',kahan='https://github.com/kanripo/KR2a0023',
 sthiti='अंश पढ़ा (खगोल और गणित की पुस्तकों की सूची वाली पंक्तियाँ)',kya='"婆羅門天文經二十一卷", "婆羅門竭伽仙人天文説三十卷", "婆羅門筭法三卷", "婆羅門陰陽筭歴一卷", "婆羅門筭經三卷": ब्राह्मण गणित और खगोल की पुस्तकें; सब खोई, केवल नाम',upyog='क-1.02'),
dict(id='स-1.193',head='新唐書 (नया तांग इतिहास, 1060), अध्याय 28下 (पंचांग), सिकु प्रति, Kanseki Repository KR2a0027',prakar='मूल ग्रंथ (चीनी)',kahan='https://github.com/kanripo/KR2a0027',
 sthiti='अंश पढ़ा (九執曆 वाला अनुच्छेद)',kya='718 में गौतम सिद्धार्थ को अनुवाद का आदेश; "其算皆以字書不用籌策其術繁碎或幸而中不可以為法名數詭異初莫之辯也": लिखी गणना, छड़ें नहीं; विधि को नियम बनाने लायक नहीं माना',upyog='क-1.02'),
dict(id='स-1.194',head='M. Z. van Boxhorn, "Antwoord … op de Vraegen", Leiden, 1647 (डच)',prakar='यूरोपीय मूल ग्रंथ',kahan=IA+'boxhorn-1647',
 sthiti='अंश पढ़ा (अंकों की उत्पत्ति वाला अनुच्छेद)',kya='"Men gelooft tot noch toe … dat de Arabiers die hebben van de Oost-Indianen"; बॉक्सहॉर्न इसे "verkeerde wech" कहते हैं और अंकों को सीथियन या फ़ारसी अक्षर मानते हैं',upyog='क-1.02'),
dict(id='स-1.195',head='P.-S. Laplace, "Exposition du système du monde", दूसरा संस्करण, Paris, 1799',prakar='यूरोपीय मूल ग्रंथ',kahan=IA+'b28760165',
 sthiti='अंश पढ़ा (भारतीय खगोल वाला अनुच्छेद; साथ में पहले संस्करण 1796, खंड 2, https://archive.org/details/bnf-bpt6k1050382f, में यही अनुच्छेद देखा: दस अंकों वाला वाक्य वहाँ नहीं)',
 kya='"C\'est de l\'Inde, que nous vient l\'ingénieuse méthode d\'exprimer tous les nombres, avec dix chiffres"; आर्किमिडीज़ के पास विचार था, पर इतने सरल रूप में नहीं',upyog='क-1.02'),
dict(id='स-1.196',head='P.-S. Laplace, "Exposition du système du monde", तीसरा संस्करण, Paris, 1808',prakar='यूरोपीय मूल ग्रंथ',kahan=IA+'india.history.resource.100031',
 sthiti='अंश पढ़ा (भारतीय खगोल वाला अनुच्छेद)',kya='"idée fine et importante, qui nous paraît maintenant si simple, que nous en sentons à peine, le mérite"; यह विचार आर्किमिडीज़ और अपोलोनियस से "छूट गया"',upyog='क-1.02'),
]
json.dump(S,open('s23.json','w'),ensure_ascii=False,indent=1)
