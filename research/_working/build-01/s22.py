import json
IA='https://archive.org/details/'
S=[
dict(id='स-1.181',head='F. Rudio, "Archimedes, Huygens, Lambert, Legendre. Vier Abhandlungen über die Kreismessung", Leipzig, 1892',prakar='इतिहास और मूल लेखों का जर्मन अनुवाद',kahan=IA+'archimedeshuygen00rudiuoft',
 sthiti='अंश पढ़ा (भूमिका का इतिहास-भाग पृ. 18, 22, 52-56 और लैम्बर्ट के लेख का § 10 पृ. 145-146 टिप्पणियों सहित)',
 kya='लैम्बर्ट की अपनी भूमिका: निबंध "im Jahre 1766" लिखा, अकादमी का लेख "lu 1767"; 1761 वाला वर्ष लेजांड्र से चली भूल; Sturm की Mathesis enucleata (1689) Prop. XLIII "Area circuli est quadrato diametri incommensurabilis", और लैम्बर्ट: "sein Beweis ist mangelhaft"; सत्रहवीं शताब्दी के अंत से बड़े गणितज्ञ π को अपरिमेय मानते थे (ऑयलर 1748, Introductio I, पृ. 93); पृ. 22 पर भारतीय अंक-प्रणाली के बिना Ludolph की π-गणना की कल्पना नहीं',
 uddharan='"Wie wollte man sich etwa die Ludolf\'sche Berechnung der Zahl π ohne das indische Ziffersystem vorstellen!"',upyog='ख-1.02, क-1.02'),
dict(id='स-1.182',head='E. W. Hobson, "Squaring the circle: a history of the problem", Cambridge, 1913',prakar='इतिहास की पुस्तक',kahan=IA+'squaringcirclehi00hobsuoft',
 sthiti='अंश पढ़ा (पृ. 43-48: Stifel, लैम्बर्ट, लेजांड्र)',
 kya='लैम्बर्ट का लेख अकादमी के 1761 वाले खंड में, 1768 में छपा; 1766 का जर्मन निबंध; लेजांड्र (1794) ने उपपत्ति फिर दी और π² को अपरिमेय सिद्ध किया; Pringsheim (1898) के अनुसार लैम्बर्ट की उपपत्ति मूल रूप से कठोर थी; Stifel (1544) वृत्त के वर्ग को असंभव मानते थे',upyog='ख-1.02'),
dict(id='स-1.183',head='मैमोनिडीज़ (मोशे बेन मैमोन), मिश्ना पर टीका, सेदेर मोएद (Erubin सहित), लातीनी अनुवाद: G. Surenhusius, "Mischna … Ordo Festorum", Amsterdam, 1699',prakar='मूल ग्रंथ का लातीनी अनुवाद (मूल अरबी)',kahan=IA+'india.history.resource.75086',
 sthiti='अंश पढ़ा (Erubin 1:5 और 2:5 पर टीका)',
 kya='व्यास और परिधि का अनुपात "incognita", ठीक कहा ही नहीं जा सकता, कमी "non est ex parte nostri … sed est ex natura ipsius rei"; पास का मान 3 1/7; 5000 के वर्गमूल पर: "non propter defectum scientiae nostrae, sed propter naturam hujus numeri"',
 uddharan='"proportio diametri Circuli ad circumferentiam sit incognita; nec fieri possit, ut loquamur de hac unquam accurate"',upyog='ख-1.02'),
dict(id='स-1.184',head='मैमोनिडीज़, मिश्ना पर टीका, Erubin, हिब्रू अनुवाद (Vilna संस्करण), Sefaria का सार्वजनिक पाठ-निर्यात',prakar='मूल ग्रंथ का मध्यकालीन हिब्रू अनुवाद',kahan='https://storage.googleapis.com/sefaria-export/txt/Mishnah/Rishonim%20on%20Mishnah/Rambam/Seder%20Moed/Rambam%20on%20Mishnah%20Eruvin/Hebrew/Vilna%20Edition.txt',
 sthiti='अंश पढ़ा (Erubin 1:5 और 2:5)',
 kya='Erubin 1:5: "יחוס אלכסון העגולה אל המסבב אותה בלי ידוע … וחסרון זו ההשגה אינה מאתנו … אבל הוא בטבעי זה הדבר" (अनुपात अज्ञात; कमी हमारी नहीं, वस्तु के स्वभाव में); लातीनी अनुवाद संभवतः इसी हिब्रू से बना, इसलिए स्वतंत्र गवाह नहीं',upyog='ख-1.02'),
dict(id='स-1.185',head='J. C. Sturm, "Mathesis enucleata: or, the elements of the mathematicks", अंग्रेज़ी अनुवाद, London, 1700 (लातीनी मूल Nürnberg 1689)',prakar='यूरोपीय मूल ग्रंथ (अनुवाद)',kahan=IA+'bim_early-english-books-1641-1700_mathesis-enucleata-or-_sturm-johann-christoph_1700',
 sthiti='अंश पढ़ा (Prop. XLIII और उसका परिणाम, पृ. 127-128)',
 kya='"The Area of a Circle is Incommensurable to the Square of the Diameter", अविभाज्यों (indivisibles) से एक उपपत्ति, जो दोषपूर्ण है; आगे परिधि और व्यास के लिए भी यही',upyog='ख-1.02'),
dict(id='स-1.186',head='D. E. Smith, "History of Mathematics", खंड 1, Boston, 1923',prakar='इतिहास की पुस्तक',kahan=IA+'historyofmathema01smit',
 sthiti='अंश पढ़ा (पृ. 208 के आसपास, बारहवीं शताब्दी के यहूदी विद्वान)',
 kya='मैमोनिडीज़ (1135-1204), कोर्डोबा के, सुल्तान के चिकित्सक और खगोलविद',upyog='ख-1.02'),
dict(id='स-1.187',head='B. Tsaban और D. Garber, "On the rabbinical approximation of π", Historia Mathematica 25 (1998), 75-84',prakar='समीक्षित लेख',kahan='https://doi.org/10.1006/hmat.1997.2185',
 sthiti='नहीं खुला',kya='मैमोनिडीज़ और तल्मूद के π-मान पर आधुनिक अध्ययन; प्रकाशक की साइट हमारे नेटवर्क से नहीं खुलती',upyog='ख-1.02'),
]
json.dump(S,open('s22.json','w'),ensure_ascii=False,indent=1)
