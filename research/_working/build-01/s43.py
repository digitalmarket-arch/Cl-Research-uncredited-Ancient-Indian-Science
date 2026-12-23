# -*- coding: utf-8 -*-
import json
A='https://archive.org/details/'
L=[]
def s(i,head,prakar,kahan,sthiti,kya,upyog,uddharan=None):
    d=dict(id=i,head=head,prakar=prakar,kahan=kahan,sthiti=sthiti,kya=kya,upyog=upyog)
    if uddharan: d['uddharan']=uddharan
    L.append(d)
s('स-1.278','भास्कर द्वितीय, "सिद्धान्तशिरोमणि", गणिताध्याय, अपनी टीका वासना समेत: सं. बापूदेव शास्त्री, बनारस 1891; सं. गिरिजाप्रसाद द्विवेदी; सं. दत्तात्रेय आपटे (आनन्दाश्रम 110); सं. मुरलीधर ठक्कुर (चौखम्बा)',
 'मूल ग्रंथ',
 A+'iecl-siddhanta-shiromani-vasana-bhashya-by-bhaskarachar (बापूदेव); '+A+'siddhanta-shiromani-of-bhaskaracharya-ganitadhyaya-girija-prasad-dwivedi; '+A+'grahaganitaadhyayabhaskaravasanabhashyashiromaniprakasadattatreyaed.balavantraia_687_F; '+A+'siddhantasiromanibhaskaracharyavasanabhashyaprabhavasanabhashyaofmualidharthakurchowkambha_711_',
 'अंश पढ़ा (स्पष्टाधिकार 36-40 और उन पर पूरी वासना, चारों संस्करणों का OCR मिलाकर; बापूदेव के पृ. 52-57, गिरिजाप्रसाद के 178-184, आपटे के 104-105 और 108-109, मुरलीधर के 151-157)',
 'दिन भर की गति (दो दिनों की स्थितियों का अंतर, "स्थूल") और तात्कालिकी गति (कोटिफल वाला नियम, "सूक्ष्म") में साफ़ भेद। वासना में "तात्कालिक भोग्यखण्ड" त्रैराशिक से निकाला गया है: कोटिज्या त्रिज्या के बराबर हो तो अंतर 225, तो इष्ट कोटिज्या पर कितना। श्लोक 39 शीघ्र-फल के बाद की गति देता है; आज के अवकलन से मिलाने पर यह पास का नहीं, पूरा ठीक सूत्र निकला (अपनी जाँच)। उसकी वासना में छोटे अंतर का एक तर्क है: ज्या छोटी है ("अल्पत्वात्"), इसलिए चाप सीधे अनुपात से मिल जाता है। पर अंतर को शून्य की ओर ले जाने की बात, "त्रुटि" शब्द या स्पर्शरेखा वाला तर्क इन श्लोकों और उनकी वासना में नहीं है; अवकलन वाली समझाइश आधुनिक टीकाकार मुरलीधर ठक्कुर की है, और वे भास्कर की अपनी उपपत्ति को पूरी नहीं मानते। बापूदेव की टिप्पणी: श्लोक 37 का फल थोड़ा स्थूल है; पूरा ठीक मान पाने के लिए फल की कोटिज्या से भाग देना होगा।',
 'क-1.29','"प्रतिक्षणं सा न समा महत्त्वतः" (श्लोक 38)')
s('स-1.279','भास्कर द्वितीय, "सिद्धान्तशिरोमणि", गोलाध्याय, वासना और मुनीश्वर की मरीचि समेत, सं. केदारदत्त जोशी, मोतीलाल बनारसीदास; और सं. गिरिजाप्रसाद द्विवेदी',
 'मूल ग्रंथ',
 A+'siddhanta-siromani-goladhyaya-with-marichi-bhashya-bhaskaracharya-kedar-dutta-joshi; '+A+'BwnL_siddhanta-shiromani-goladhyaya-of-bhaskaracharya-with-marichi-sanskrit-and-josho; '+A+'siddhantasiromanibhaskaracharyavasanabhashyagolaadhyayatikagirijaprasaddvivedi_113_y',
 'अंश पढ़ा (छेद्यकाधिकार 37-39 और वासना, पृ. 192-193; ग्रहणवासना 69-74, उसकी वासना और मरीचि का संबंधित भाग, पृ. 355-357 और 374-375)',
 'दो बातें। (1) छेद्यक 39: ग्रह का फल जहाँ सबसे बड़ा होता है, वहीं गति-फल शून्य होता है; लल्ल का "दोनों वृत्तों के मिलने की जगह" वाला कथन ग़लत बताया। (2) ग्रहणवासना 70-73: वही कोटिज्या वाला नियम सूर्य-बिम्ब के आधे भाग (लगभग 16 कला) पर, क्रांति के अंतर के लिए लगाया; फिर उसी आधे बिम्ब से भाग देने पर वह गुणक और भाजक दोनों जगह होने से कट जाता है और क्रांतिवृत्त का तिरछापन (वलन) बचता है।',
 'क-1.29','"गुणहारकबिम्बार्धत्रिज्यानाशे कृते सति" (ग्रहणवासना 72)')
s('स-1.280','D. Arkasomayaji, "Siddhanta Siromani of Bhaskaracarya: English Exposition and Annotation in the light and language of modern Astronomy", Kendriya Sanskrit Vidyapeetha, Tirupati, 1980',
 'प्रकाशित अनुवाद और आधुनिक व्याख्या',A+'SiddhantaSiromaniGanitadhyaya',
 'अंश पढ़ा (पृ. 110-112 और 155-161)',
 'श्लोक 36-38 का अनुवाद, और ज्या के अंतर वाले नियम की आधुनिक व्याख्या। लेखक भास्कर को न्यूटन और लाइब्निज़ से 500 वर्ष पहले यह अवकल-सूत्र देखने वाला पहला गणितज्ञ कहते हैं; मुञ्जाल (932) का नाम उस वाक्य में नहीं लेते, इसलिए यह दावा उसी परंपरा के पुराने ग्रंथ से कट जाता है।',
 'क-1.29','"Bhaskara is thus the first mathematician to have perceived this differential formula 500 years before Newton and Leibnitz." (पृ. 111)')
s('स-1.281','मुञ्जाल, "लघुमानस" (शक 854, यानी 932), परमेश्वर की टीका समेत, सं. बलवन्त दत्तात्रेय आपटे, आनन्दाश्रम ग्रंथावली 123, दूसरी आवृत्ति, पूना, 1952',
 'मूल ग्रंथ',A+'laghumanasawithparamesvaravyakhyabalvantdattatreyaapteanandashram_762_o',
 'अंश पढ़ा (स्फुटगत्यधिकार 1-4 और उन पर परमेश्वर की टीका, पृ. 8-10; समय वाला श्लोक; भूमिका)',
 'श्लोक 4: कोटि को (केन्द्र की) गति से गुणा करके छेद से भाग दो, फल गति में उलटे चिह्न से जोड़ो-घटाओ। परमेश्वर की टीका इसे मध्यगति × कोटिज्या ÷ स्फुटच्छेद समझाती है। ग्रंथ अपना समय स्वयं बताता है: "कृतशरवसुमितशाके", यानी शक 854। गति के लिए "तात्कालिक" शब्द या दिन भर की गति से भेद इस ग्रंथ में नहीं मिला।',
 'क-1.29','"कोटिर्गतिघ्ना च्छेदाप्तं व्यस्तं गतिकलाः फलम्" (श्लोक 4)')
s('स-1.282','भास्कर प्रथम, "लघुभास्करीय": सं. और अंग्रेज़ी अनु. K. S. Shukla, लखनऊ, 1963; और शङ्करनारायण (869) के विवरण समेत, त्रिवेन्द्रम संस्कृत ग्रंथावली 162, 1949 (पुनर्मुद्रण 1974)',
 'मूल ग्रंथ, टीका और प्रकाशित अनुवाद',
 A+'laghubhaskariyakripashankarshukla_202003_161_I; '+A+'LaghuBhaskariya (अनुवाद वाला साफ़ पाठ); '+A+'laghubhaskariyabhaskaracharyavivarnashankarnaraynaed.narayanapillaip.k.universit_123_',
 'अंश पढ़ा (2.8-15: मूल, अनुवाद और टिप्पणियाँ, पृ. 20-24; विवरण के पृ. 31-32; भूमिका में दोनों का समय)',
 'चन्द्र-सूर्य की गति के तीन नियम: कर्ण से (त्रिज्या × मध्यगति ÷ दूरी), ज्या-सारणी के अंतर से, और दो दिनों का अंतर। 2.14-15 में सारणी वाले नियम की कमी बताई गई है: एक ही खंड में गति नहीं बदलती, जबकि बदलनी चाहिए। शङ्करनारायण (869): गणित जानने वाले इसे नहीं मानते, क्योंकि गति हर दिन घटती-बढ़ती है। शुक्ल के अनुसार परमेश्वर कर्ण वाली गति को तात्कालिक मानते हैं।',
 'क-1.29','"when viewed in this way, this jīvābhukti is defective" (शुक्ल का अनुवाद, पृ. 24)')
s('स-1.283','Venketeswara Pai R. और M. S. Sriram, "Use of the concept of derivative in the computation of vyatīpāta in two Kerala texts", Indian Journal of History of Science 58, 2023, 157-170',
 'समीक्षित लेख','https://insa.nic.in (DOI 10.1007/s43539-023-00090-4)',
 'पूरा पढ़ा',
 'लघुमानस (932) से केरल तक तात्कालिक गति की परंपरा: मुञ्जाल, आर्यभट द्वितीय, भास्कर, नीलकण्ठ (उलटी ज्या का भी ठीक अंतर), और करणोत्तम तथा दृक्करण (1608) में सूर्य-चन्द्र की क्रांति के बदलने की दर। पक्ष में सबसे नया समीक्षित अध्ययन।',
 'क-1.29','"Clearly it is recognised that the derivative of sin M is cos M"')
s('स-1.284','A. B. Padmanabha Rao, "Ideas of Infinitesimals of Bhāskarācārya in Līlāvatī and Siddhāntaśiromaṇi", Indian Journal of History of Science 52(1), 2017, 17-27',
 'समीक्षित लेख','https://insa.nic.in (DOI 10.16943/ijhs/2017v52i1/41297)',
 'पूरा पढ़ा',
 'शून्य से गुणा-भाग वाले नियम और तात्कालिक ज्या-अंतर को छोटे से छोटे अंतर के विचार से जोड़ते हैं; साथ ही मानते हैं कि भास्कर ने सामान्य अवकलज की परिभाषा नहीं दी और calculus का विकास वहाँ नहीं है।',
 'क-1.29','"no development of Calculus, as such"')
s('स-1.285','B. Datta और A. N. Singh (संशोधन K. S. Shukla), "Use of Calculus in Hindu Mathematics", Indian Journal of History of Science 19(2), 1984, 95-104',
 'समीक्षित लेख (समर्थक पक्ष)','https://insa.nic.in/writereaddata/UpLoadedFiles/IJHS/Vol19_2_1_BDatta.pdf',
 'पूरा पढ़ा',
 'मुञ्जाल (932) को sin w′ − sin w = (w′ − w) cos w कहने वाला पहला भारतीय बताते हैं; भास्कर में तात्कालिक गति, चरम पर अंतर का शून्य होना और Rolle जैसे कथन पढ़ते हैं। बापूदेव के दावे को स्वयं भूल कहते हैं। ध्यान रहे: "जो गति उस क्षण की चाल बनी रहने पर होती" और स्पर्शरेखा वाला तर्क, जो वे भास्कर के नाम से देते हैं, हमें उन श्लोकों और उनकी वासना में नहीं मिला; वह व्याख्या है। टिप्पणी 12 में वे मानते हैं कि भास्कर 225 कला का खंड ही लेते हैं।',
 'क-1.29, क-1.03','"the Pandit made the mistake of asserting … that Bhāskara was fully acquainted with the principles of the differential calculus" (पृ. 95)')
s('स-1.286','K. Ramasubramanian और M. D. Srinivas, "Development of Calculus in India", C. S. Seshadri (सं.), "Studies in the History of Indian Mathematics", Hindustan Book Agency, New Delhi, 2010, 201-286',
 'विद्वत् लेख (समर्थक पक्ष)',A+'jzXE_studies-in-the-history-of-indian-mathematics-edited-by-c.-s.-seshadri-2010-new-d',
 'अंश पढ़ा (पृ. 201-204 और 222-229, खंड 6 पूरा)',
 'कोटिज्या वाला सही नियम पहली बार मुञ्जाल (लगभग 932) में "जान पड़ता है", फिर आर्यभट द्वितीय (लगभग 950) में; लघुभास्करीय 2.14-15 में पुराने नियम की कमी; भास्कर द्वितीय दिन भर की गति और तात्कालिक गति को साफ़ अलग करते हैं, पर उनकी उपपत्ति कुछ धुँधली है। बताते हैं कि Boyer ने 1949 के कैलकुलस-इतिहास (पृ. 61-62) में भारत का योगदान एकदम नकार दिया था (वह पुस्तक हमें नहीं खुली)।',
 'क-1.29','"his derivation of the instantaneous velocity is somewhat obscure" (पृ. 226)')
s('स-1.287','Bapu Deva Sastri, "Bhāskara\'s knowledge of the Differential Calculus", Journal of the Asiatic Society of Bengal 27, 1858, 213-216',
 'मूल लेख (पहला दावा)',A+'journalofasiatic27asia',
 'पूरा पढ़ा',
 'आधुनिक समय में यह दावा यहीं से चला: भास्कर तात्कालिक गति में ज्या का अवकल काम में लेते हैं। स्पर्शरेखा वाली समझाइश लेखक की अपनी है।',
 'क-1.29','"Bhaskaracharya was fully acquainted with the principle of the Differential Calculus."')
s('स-1.288','W. Spottiswoode, "Note on the supposed Discovery of the Principle of the Differential Calculus by an Indian Astronomer", Journal of the Royal Asiatic Society 17, 1860, 221-222',
 'मूल लेख (विरोधी पक्ष)',A+'dli.bengal.10689.20323',
 'पूरा पढ़ा',
 'बापूदेव ने बात बढ़ाकर कही: न अंतर के बहुत छोटा होने की बात है, न यह कि नियम पास का है। फिर भी मानते हैं कि विधि आधुनिक गणना से बहुत मिलती-जुलती है। मूल संस्कृत उन्होंने स्वयं नहीं देखी थी (यह आपत्ति स-1.285 की है)।',
 'क-1.29','"has overstated the case"')
s('स-1.289','Brajendranath Seal, "The Positive Sciences of the Ancient Hindus", Longmans, London, 1915',
 'विद्वत् पुस्तक (समर्थक पक्ष)',A+'positivesciences00seal',
 'अंश पढ़ा (पृ. 77-80)',
 'तात्कालिक गति को कलन का विचार मानते हैं और कहते हैं कि भास्कर का समय-अंतर ज़्यादा से ज़्यादा एक त्रुटि (सेकंड का 33750वाँ भाग) था। हमने श्लोक 36-38 और पूरी वासना पढ़ी: वहाँ त्रुटि का नाम नहीं; त्रुटि कालमान वाले अध्याय में समय की इकाई है। यह जोड़ बाद की पुस्तकों (स-1.206 समेत) में दोहराया गया है।',
 'क-1.29')
s('स-1.290','टॉलेमी, "Ptolemy\'s Almagest" (लगभग 150), अनु. G. J. Toomer, Duckworth, London, 1984',
 'मूल ग्रंथ (अंग्रेज़ी अनुवाद)',A+'ptolemys-almagest-toomer',
 'अंश पढ़ा (VI.4 का संबंधित भाग, पृ. 282, टिप्पणी 15-16; परिशिष्ट के दो हल उदाहरण)',
 'चन्द्रमा की "सच्ची घंटे भर की गति" किसी भी दी हुई जगह पर: सारणी से एक अंश पर फल की बढ़त लो, उसे केन्द्र की घंटे भर की गति से गुणा करो, सबसे बड़े फल से पहले घटाओ और बाद में जोड़ो। यानी किसी जगह की गति सारणी के अंतर से, मुञ्जाल से लगभग 800 वर्ष पहले; और यह भी कि सुधार का चिह्न सबसे बड़े फल पर पलटता है। कोटिज्या (cosine) का नियम नहीं।',
 'क-1.29','"The method of finding the moon\'s true hourly motion at the syzygy for any given position is as follows." (पृ. 282)')
s('स-1.291','Régis Morelon, "Eastern Arabic astronomy between the eighth and the eleventh centuries", R. Rashed (सं.), "Encyclopedia of the History of Arabic Science", खंड 1, Routledge, London, 1996',
 'विद्वत् अध्याय',A+'encyclopedia-of-the-history-of-arabic-science-volume-1',
 'अंश पढ़ा (साबित इब्न क़ुर्रा वाला भाग, पृ. 36-38)',
 'साबित (मृत्यु 901) सिद्ध करते हैं कि उत्केन्द्र वृत्त पर दिखने वाली गति सबसे धीमी उच्च पर और सबसे तेज़ नीच पर होती है, और बीच के दो बिंदुओं के पास आते-आते मध्यगति के बराबर होती जाती है। लेखक के अनुसार किसी बिंदु पर गति की बात इतिहास में, जहाँ तक ज्ञात है, पहली बार यहीं है।',
 'क-1.29','"As far as we know, this is the first reference in history to the notion of speed at a point." (पृ. 36)')
s('स-1.292','Erwan Penchèvre, "Un lemme d\'analyse dont use Ibn al-Haytham en gnomonique, dioptrique et cinématique céleste", arXiv 1902.03301, 2019 (Arabic Sciences and Philosophy 29(1), 133-156)',
 'समीक्षित लेख (फ़्रेंच)','https://arxiv.org/abs/1902.03301',
 'पूरा पढ़ा',
 'इब्न अल-हैथम (मृत्यु लगभग 1040) छोटे पर सीमित अंतरों के अनुपात से ग्रह की झुकाव-गति को नापते हैं और पाते हैं कि चरम के पास वह शून्य की ओर जाती है। लेखक मानते हैं कि अवकलज की धारणा तब नहीं थी। यह मुञ्जाल के बाद और भास्कर द्वितीय से पहले का है।',
 'क-1.29','अवकलज की धारणा "n\'existait pas encore" (पृ. 21)')
s('स-1.293','O. Neugebauer, "The Astronomical Tables of al-Khwārizmī: Translation with Commentaries of the Latin Version edited by H. Suter", Copenhagen, 1962',
 'मूल सारणियों का अनुवाद और टीका',A+'the-astronomical-tables-of-al-khwarizmi',
 'अंश पढ़ा (अध्याय 29 और उस पर टीका, पृ. 57; सारणी 61-66 पर टीका, पृ. 105-107)',
 'लैटिन पाठ में ग्रह की दिन भर की गति का नाम "elbuht" है, जो अरबी "बुह्त" से और वह संस्कृत "भुक्ति" से आया। छाया की नाप (8 × चन्द्र-गति − 25 × सूर्य-गति) ÷ 60 खण्डखाद्यक 4.2 से मिलती है। पाठ में गति निकालने का ढंग केवल दो दिनों का अंतर है; कोटिज्या वाला नियम नहीं।',
 'क-1.29','"In fact the term elbuht comes from Sanskrit bhukti" (पृ. 57)')
s('स-1.294','H. Suter (सं.), "Die astronomischen Tafeln des Muḥammed ibn Mūsā al-Khwārizmī in der Bearbeitung des Maslama ibn Aḥmed al-Madjrīṭī und der latein. Uebersetzung des Athelhard von Bath", København, 1914',
 'मूल लैटिन पाठ और जर्मन टीका',A+'b24872489',
 'अंश पढ़ा (लैटिन अध्याय 29, पृ. 22; टीका पृ. 78-80)',
 'बाथ के एडेलार्ड के लैटिन अनुवाद (1126) में "elbuht" शब्द; टीका में उसका भारतीय "भुक्ति" से आना।',
 'क-1.29','"das Wort kommt vom indischen bhukti"')
s('स-1.295','NCERT, "Physics", कक्षा 11, भाग 1 (2020-21 की छपाई)',
 'पाठ्यपुस्तक',A+'ncert-keph1',
 'अंश पढ़ा (अध्याय 5 "Laws of Motion" का बक्सा "Ideas on Motion in Ancient Indian Science", छपा पृ. 91; पूरे भाग 1 और 2 में Bhaskara और Aryabhat शब्दों की खोज)',
 'भौतिकी की किताब भास्कर को तात्कालिक गति की धारणा लाने वाला बताती है। यानी यह श्रेय स्कूल में दिया जाता है, पर मुञ्जाल का नाम, कोटिज्या का नियम, या टॉलेमी और साबित की पुरानी बात वहाँ नहीं। बाद की (2023 के बाद की) छपाई हमने नहीं देखी।',
 'क-1.29','"Bhaskara (1150 A.D.) had introduced the concept of \'instantaneous motion\' (tatkaliki gati), which anticipated the modern notion of instantaneous velocity using Differential Calculus."')
s('स-1.296','लल्ल, "शिष्यधीवृद्धिदतन्त्र", मल्लिकार्जुन सूरि की टीका समेत, सं. Bina Chatterjee, भाग 1, INSA, New Delhi, 1981',
 'मूल ग्रंथ',A+'riyu-sisyadhivrddhida-tantra-part-1-by-lalla-commentary',
 'अंश पढ़ा (अध्याय 3, कुजादिस्पष्टीकरण, श्लोक 11-14 और टीका, पृ. 46)',
 'पुराना नियम: गति × ज्या-सारणी का अंतर ÷ 225 × परिधि। कोटिज्या नहीं। भास्कर द्वितीय इसी लल्ल की एक बात सुधारते हैं।',
 'क-1.29','"ज्याखण्डकेन गुणिता मृदुकेन्द्रजेन" (3.11)')
json.dump(L,open('/tmp/claude-0/s/785700075280/scratchpad/work01/build/s43.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(L),[x['id'] for x in L][0],[x['id'] for x in L][-1], sum(x['sthiti'].startswith('पूरा') for x in L),'full')
