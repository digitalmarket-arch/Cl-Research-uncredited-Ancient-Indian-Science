# -*- coding: utf-8 -*-
import json
L=[]
def a(i,head,prakar,kahan,sthiti,kya,upyog,udd=None):
    d=dict(id='स-1.%d'%i,head=head,prakar=prakar,kahan=kahan,sthiti=sthiti,kya=kya,upyog=upyog)
    if udd: d['uddharan']=udd
    L.append(d)
a(256,'Thomas Simpson, "A Letter … on the Advantage of Taking the Mean of a Number of Observations, in Practical Astronomy", Philosophical Transactions 49 (1755), 82-93',
 'मूल लेख (शोध-पत्र)','https://archive.org/details/jstor-104912','पूरा पढ़ा (पृ. 82-93)',
 'प्रेक्षणों का औसत लेने का गणितीय बचाव। सिम्पसन बताते हैं कि कुछ जाने-माने लोग तब भी एक सावधान प्रेक्षण को बहुतों के औसत के बराबर मानते थे; फिर प्रायिकता से दिखाते हैं कि छह प्रेक्षणों का औसत बड़ी भूल की संभावना घटाता है। किसी गड्ढे या खेत के नाप की बात नहीं, भारत का नाम नहीं।',
 'क-1.25','"the more observations or experiments there are made, the less will the conclusion be liable to err" (पृ. 93)')
a(257,'Sanatan Koley, "Geometry in the Gaṇita-sāra-saṅgraha of Mahāvīrācārya", Indian Journal of History of Science 60 (2025), 12-26',
 'शोध-पत्र','https://doi.org/10.1007/s43539-025-00151-w ; https://insa.nic.in/writereaddata/UpLoadedFiles/IJHS/IJHS_60_1_2.pdf','पूरा पढ़ा',
 'गणितसारसंग्रह की ज्यामिति का नया सर्वेक्षण। आयतवृत्त को ellipse मानकर दोनों सूत्र (7.21 और 7.63) देते हैं और उन्हें ग़लत कहते हैं; पर जिसे वे "सही" परिधि कहते हैं, 2π√((a²+b²)/2), वह भी केवल पास का मान है (हमारी जाँच: चपटी आकृति पर 11% तक अधिक)। खात वाले 8.4 की चर्चा है, कई गहराइयों के औसत वाले 8.23½ की नहीं।',
 'क-1.28, क-1.25')
a(258,'श्रीधर, "त्रिशतिका", सं. सुधाकर द्विवेदी, बनारस, 1899 (तुलना: हिंदी अनुवाद सहित सं. सुद्युम्न आचार्य, राष्ट्रिय संस्कृत संस्थान)',
 'मूल ग्रंथ (छपा संस्करण)','https://archive.org/details/india.history.resource.110785 ; https://archive.org/details/trisatikasridharahinditrsudyumnacharyarastriyasanskritsansathanaganita_502_F','अंश पढ़ा (खातव्यवहार, सूत्र 52-53 और उदाहरण 87-90, दोनों संस्करणों में; हिंदी संस्करण पृ. 137-140)',
 'सूत्र 52: मुख, तल या मध्य में चौड़ाई, लंबाई या गहराई असमान हो, तो असमान नापों के जोड़ को असमान जगहों की गिनती से भाग दो। उदाहरण: गहराई 2, 3, 4 (औसत 3) और चौड़ाई 3, 4, 5 (औसत 4)। द्विवेदी की टिप्पणी में है कि लीलावती का नियम इसी जैसा है। हिंदी संपादक स्वयं लिखते हैं कि इस औसत से मिला घनफल स्थूल है।',
 'क-1.25','मुखतलमध्ये पृथुता दैर्घ्ये वा चेत् प्रजायते विषमम् । वेधे वा विषमयुतिं साम्याय भजेत विषमपदैः ॥ ५२ ॥')
a(259,'महावीर, "गणितसारसंग्रह", संस्कृत पाठ और हिंदी अनुवाद, L. C. Jain, जैन संस्कृति संरक्षक संघ, सोलापुर, 1963',
 'मूल ग्रंथ (छपा संस्करण)','https://archive.org/details/in.ernet.dli.2015.538497 (तुलना के लिए और स्कैन: ganitasarasangrahamahaviracharyahinditranslationjainl.c._656_b, in.ernet.dli.2015.314188; और 1912 के संस्करण का संस्कृत भाग: ganitasarasangrahamahaviracharyarangacharyam._326_)',
 'अंश पढ़ा (6.268½-272½, पृ. 159-160; 7.6, 7.21-22, 7.63-64; 8.4, 8.23½-24½; चार स्कैनों का OCR मिलाकर)',
 'मुर्गों की लड़ाई का नियम और उदाहरण; आयतवृत्त के दोनों नियम; कई जगह की गहराई का औसत। 7.63 में "मूल लो" वाला शब्द (पदं) कोष्ठक में संपादक का जोड़ा है: उसके बिना ही श्लोक का छंद पूरा होता है।',
 'क-1.25, क-1.27, क-1.28','व्यासकृतिः षड्गुणिता द्विसङ्गुणायामकृतियुता (पदं) परिधिः ।')
a(260,'"五曹算經" (पाँच विभागों का गणित), अध्याय 1 (田曹), सिकु प्रति, Kanseki Repository KR3f0036',
 'मूल ग्रंथ (डिजिटल पाठ)','https://github.com/kanripo/KR3f0036','अंश पढ़ा (संपादकों की भूमिका; अध्याय 1 पूरा)',
 'ढोल और साँप के आकार के खेतों में तीन जगह की चौड़ाई जोड़कर 3 से भाग, फिर लंबाई से गुणा। उदाहरण: 30, 12, 30 से 24; 40, 52, 40 से 44; 33, 57, 18 से 36। संपादक टिप्पणी में इस नियम को मोटा कहते हैं (बीच की चौड़ाई दुगुनी करके 4 से भाग देना चाहिए)। भूमिका के अनुसार ग्रंथ उत्तरी छी (550-577) से पहले का है। चार असमान भुजाओं के खेत (35, 45, 25, 15) का क्षेत्रफल आमने-सामने की भुजाओं के औसत का गुणनफल, 800।',
 'क-1.25, क-1.24','并三廣得七十二步以三除之得二十四步')
a(261,'Charles Hutton, "The Compendious Measurer; being a brief, yet comprehensive, Treatise on Mensuration and Practical Geometry", London, 1786',
 'पाठ्यपुस्तक (18वीं शताब्दी)','https://archive.org/details/bim_eighteenth-century_the-compendious-measurer_hutton-charles_1786','अंश पढ़ा (प्रश्न XVI, पृ. 120)',
 'टेढ़ी-मेढ़ी लंबी आकृति का क्षेत्रफल: बराबर दूरी पर कई जगह चौड़ाई नापो, जोड़ो, नापों की गिनती से भाग दो, लंबाई से गुणा करो। लीलावती 214 का लगभग शब्दशः वही नियम, बिना किसी नाम के, कोलब्रुक के अनुवाद (1817) से पहले।',
 'क-1.25','"Take the breadth in several places at equal distances, Add all the breadths together, and divide the sum by the number of them, for the mean breadth"')
a(262,'John Bonnycastle, "An Introduction to Mensuration and Practical Geometry", London, 1798',
 'पाठ्यपुस्तक (18वीं शताब्दी)','https://archive.org/details/b28768504','अंश पढ़ा (पृ. 84 और उसकी टिप्पणी)',
 'टेढ़ी आकृति के लिए वही औसत-चौड़ाई वाला नियम, यानी 18वीं शताब्दी के अंत तक यह अंग्रेज़ी नाप की पुस्तकों का आम नियम था।','क-1.25')
a(263,'J. L. E. Dreyer, "Tycho Brahe: A Picture of Scientific Life and Work in the Sixteenth Century", Edinburgh, 1890',
 'पुस्तक (जीवनी)','https://archive.org/details/tychobrahepictur00dreyuoft','अंश पढ़ा (पृ. 350-351)',
 'टाइको ब्राहे ने 1582-88 के प्रेक्षणों से एक तारे (α Arietis) का स्थान निकाला: तीन अकेले परिणाम और बारह ऐसे, जिनमें हर एक दो परिणामों का औसत है; अंत में सबका औसत अपनाया।','क-1.25','"the final mean adopted by Tycho" (पृ. 351)')
a(264,'"Heronis Alexandrini Geometricorum et Stereometricorum reliquiae", सं. F. Hultsch, Berlin, 1864',
 'मूल ग्रंथ (यूनानी, छपा संस्करण)','https://archive.org/details/heronisalexandr00hultgoog','अंश पढ़ा (Mensurae 18, पृ. 193)',
 'हेरॉन के नाम से चले बाद के संग्रह में जहाज़ का नाप: अगला सिरा 6, पिछला 6, पेट 8, ऊँचाई 4, लंबाई 40; 6 और 8 का जोड़ आधा करके 7 लेते हैं, उत्तर 1120। यानी दो नापों का औसत, एक ही उदाहरण में; "कई जगह" का सामान्य नियम नहीं।','क-1.25')
a(265,'Roger Cotes, "Aestimatio errorum in mixta mathesi", Harmonia mensurarum के साथ छपे Opera miscellanea में, सं. R. Smith, Cambridge, 1722',
 'मूल ग्रंथ (लैटिन)','https://archive.org/details/10525453bsb','अंश पढ़ा (अंतिम भाग, पृ. 22)',
 'एक ही वस्तु के कई प्रेक्षण हों तो हर एक पर उसकी शुद्धता के अनुपात में भार रखो और उनका गुरुत्व-केंद्र लो: यह भारित औसत है, सिम्पसन (1755) से पहले।','क-1.25','"dico punctum Z fore Locum Objecti maxime probabilem"')
a(266,'Franco von Lüttich (फ़्रांको, लियेज), "De quadratura circuli", सं. Winterberg, Abhandlungen zur Geschichte der Mathematik 4, Leipzig, 1882, 135-190',
 'मूल ग्रंथ (लैटिन, छपा संस्करण)','https://archive.org/details/acd4263.0002.001.umich.edu','अंश पढ़ा (संपादक की भूमिका पृ. 137-141; दूसरी पुस्तक का वह भाग जिसमें वृत्त काटा जाता है, पृ. 149-153; तीसरी पुस्तक का आरंभ)',
 'व्यास 14 का वृत्त 44 फाँकों में काटकर, हर फाँक की नोक अगली के चौड़े सिरे की ओर रखकर, 11 × 14 का आयत बनाया जाता है (क्षेत्रफल 154)। लेखक यह भी बताते हैं कि यह चमड़े या झिल्ली के टुकड़ों से ही करके दिखाया जा सकता है। संपादक के अनुसार वैटिकन की प्रति 12वीं शताब्दी की है।',
 'क-1.26','"Facta autem resolutione XI partes. XI partibus intermiscendo compono versis aliarum extremitatibus ad capita aliarum" (पृ. 152)')
a(267,'J.-P. Migne (सं.), "Patrologia Latina", खंड 143: फ़्रांको के ग्रंथ का अंश और सिगेबर्ट (Sigebertus) तथा Mai की टिप्पणी',
 'मूल ग्रंथ-संग्रह (लैटिन)','https://archive.org/details/patrologiaecursu0143mign','अंश पढ़ा (फ़्रांको वाला भाग: जीवन-टिप्पणी और प्रस्तावना)',
 'फ़्रांको ने यह ग्रंथ कोलोन के आर्चबिशप हरमन (द्वितीय, 1036-1055) को भेजा था; इसलिए ग्रंथ इसी बीच का है।','क-1.26','"unde satis liquet Franconis opus intra hoc temporis spatium fuisse conscriptum"')
a(268,'Johannes Kepler, "Nova stereometria doliorum vinariorum", Linz, 1615',
 'मूल ग्रंथ (लैटिन)','https://archive.org/details/kepler-1615-nova-stereometria-doliorum-vinariorum-in','अंश पढ़ा (प्रमेय I, Episagma और प्रमेय II)',
 'प्रमेय II: वृत्त में असंख्य त्रिभुज, जिनके आधार सीधी की हुई परिधि पर एक के बाद एक रखे हैं, मिलकर एक त्रिभुज और फिर आधी परिधि का आयत; फाँकों को आपस में फँसाने की बात नहीं। Episagma: ellipse की परिधि दोनों व्यासों के औसत वाले वृत्त की परिधि के लगभग बराबर, जैसा मंगल वाली पुस्तक (1609) में दिखाया।',
 'क-1.26, क-1.28')
a(269,'Edward MacCurdy (अनु.), "The Notebooks of Leonardo da Vinci", खंड 1, 1938',
 'मूल का अनुवाद','https://archive.org/details/in.ernet.dli.2015.283547','अंश पढ़ा (पृ. 633-634, Ms. G 96r)',
 'लियोनार्डो आर्किमिडीज़ का नाम लेकर लिखते हैं कि आधे व्यास और आधी परिधि से बना आयत वृत्त के बराबर है। फाँकें फँसाने का चित्र इन पन्नों में नहीं मिला।','क-1.26')
a(270,'D. E. Smith और Y. Mikami, "A History of Japanese Mathematics", Open Court, Chicago, 1914',
 'पुस्तक (इतिहास)','https://archive.org/details/historyofjapanes00smituoft','अंश पढ़ा (पृ. 130-132)',
 'सातो मोशुन (1698) की पुस्तक में वृत्त की फाँकों को फँसाकर आयत बनाने का चित्र। लेखक इसे पश्चिमी ढंग का कहते हैं, पर यह भी कि विधि इतनी सरल है कि किसी एक देश की नहीं कही जा सकती।','क-1.26')
a(271,'W. A. Whitworth, "Choice and Chance", चौथा संस्करण, Cambridge, 1886',
 'पाठ्यपुस्तक (19वीं शताब्दी)','https://archive.org/details/choiceandchance00whitgoog','अंश पढ़ा (पृ. 214-216, शीर्षक "HEDGING")',
 'घुड़दौड़ में हर घोड़े के विरुद्ध ठीक अनुपात में दाँव लगाने वाला व्यक्ति हर नतीजे में बराबर रकम जीतता है। उनका सूत्र दो पक्षियों पर लगाने से महावीर के ही उत्तर (42 और 40) आते हैं (हमारी गणना)। 1870 के संस्करण में यह अंश शब्द-खोज से नहीं मिला।',
 'क-1.27','"he gains the same sum whatever horse wins" (पृ. 216)')
a(272,'F. P. Ramsey, "Truth and Probability" (1926), "The Foundations of Mathematics and other Logical Essays" में, London, 1931',
 'मूल लेख','https://archive.org/details/in.ernet.dli.2015.221553','अंश पढ़ा (पृ. 180-183)',
 'जिसके विश्वास प्रायिकता के नियम तोड़ें, उसके विरुद्ध चतुर दाँव लगाने वाला ऐसी "book" बना सकता है कि वह हर हाल में हारे। आज का "Dutch book" तर्क यहीं से है (यह नाम रैमज़ी का नहीं)।','क-1.27','"He could have a book made against him by a cunning better and would then stand to lose in any event." (पृ. 182)')
a(273,'Amartya Kumar Dutta, "Weighted Arithmetic Mean in Ancient India", Bhāvanā (गणित की पत्रिका)',
 'लेख','https://bhavana.org.in/ (साइट इस कंप्यूटर से नहीं खुली)','केवल सार (खोज-परिणाम का सार; लेख स्वयं नहीं खुला)',
 'सार के अनुसार लेख ब्रह्मगुप्त, श्रीधर, महावीर, पृथूदक और भास्कर के औसत-नियम एक साथ रखता है। यानी यह संबंध नया नहीं है; इस पर कोई निष्कर्ष नहीं टिकाया गया।','क-1.25')
a(274,'NCERT, "Ganita Prakash", कक्षा 7, भाग 2 (2025-26), अध्याय 5 "Connecting the Dots"',
 'पाठ्यपुस्तक','https://ncert.nic.in/ (नहीं खुला)','केवल सार (खोज-परिणाम का सार)',
 'सार के अनुसार नई पुस्तक औसत के अध्याय में ब्रह्मगुप्त का "समरज्जु" और बाद के "समीकरण" और "सममिति" शब्द बताती है। मूल पन्ना हमने नहीं देखा।','क-1.25')
a(275,'R. L. Plackett, "Studies in the History of Probability and Statistics VII: The Principle of the Arithmetic Mean", Biometrika 45 (1958), 130-135',
 'शोध-पत्र','https://doi.org/10.1093/biomet/45.1-2.130','नहीं खुला (केवल Crossref पर जानकारी)',
 'औसत के सिद्धांत के इतिहास का मूल अध्ययन; पढ़ना बाकी।','क-1.25 (किसी निष्कर्ष का आधार नहीं)')
a(276,'M. Folkerts और A. J. E. M. Smeur, "A Treatise on the Squaring of the Circle by Franco of Liège, of about 1050", Archives internationales d\'histoire des sciences 26 (1976), 59-105, 225-253 (पुनर्मुद्रण: Folkerts, Essays on Early Medieval Mathematics)',
 'शोध-पत्र और आलोचनात्मक संस्करण','https://doi.org/10.4324/9781003418436-10','नहीं खुला (केवल Crossref पर जानकारी; शीर्षक में ही "of about 1050")',
 'फ़्रांको के ग्रंथ का नया संस्करण और अनुवाद; हमने 1882 का संस्करण पढ़ा।','क-1.26 (केवल तिथि के लिए, शीर्षक से)')
a(277,'Roberto Marcolongo, "Leonardo da Vinci artista-scienziato", Milano, 1939',
 'पुस्तक (इतालवी)','https://archive.org/details/marcolongo-leonardo-da-vinci-artista-scienziato','अंश पढ़ा (पृ. 157-160, लियोनार्डो की ज्यामिति)',
 'लियोनार्डो ने Codex Atlanticus में ellipse का *क्षेत्रफल* वृत्त को बारीक समांतर पट्टियों में काटकर निकाला; परिधि का कोई नियम यहाँ नहीं बताया गया।','क-1.28, क-1.26')
json.dump(L,open('s42.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(L))
