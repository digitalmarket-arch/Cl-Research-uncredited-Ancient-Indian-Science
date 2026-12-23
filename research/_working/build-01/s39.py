import json
L=[]
def a(i,head,prakar,kahan,sthiti,kya,upyog,uddharan=None):
    d=dict(id=i,head=head,prakar=prakar,kahan=kahan,sthiti=sthiti,kya=kya)
    if uddharan: d['uddharan']=uddharan
    d['upyog']=upyog; L.append(d)
AO='https://archive.org/details/'
a('स-1.230','नारायण पण्डित, "गणितकौमुदी", भाग 1, सं. पद्माकर द्विवेदी, सरस्वती भवन ग्रंथमाला 57, बनारस, 1936','मूल ग्रंथ का संस्करण (वासना सहित)',
 AO+'in.ernet.dli.2015.326561 ; दूसरी स्कैन: '+AO+'the-ganita-kaumudi-sarasvati-bhavana-granthmala-no.-57-part-1-year-1936-sampurna',
 'अंश पढ़ा (अध्याय 3, श्रेढीव्यवहार: सूत्र 19-21, उदाहरण और गायों वाला प्रश्न, पृ. 122-127; दोनों स्कैनों का OCR मिलाकर)',
 'सूत्र 19: बार-बार जोड़ (वारसङ्कलित) का सामान्य नियम, जितनी बार चाहो; उदाहरण पद 6, वार 3 → 126। सूत्र 20-21: वही किसी भी समांतर श्रेढी के लिए (आदि 5, चय 3, गच्छ 7, वार 4 → 1806)। गायों वाला प्रश्न: 20 वर्ष में 2745 गायें, उसी नियम से।',
 'क-1.22','"एकाधिकवारमिताः पदादिरूपोत्तराः पृथक् तेंऽशाः । एकाद्येकचयहरास्तद्घातो वारसङ्कलितम् ॥" (3.19, पृ. 123)')
a('स-1.231','A. K. Bag, "Mathematics in Ancient and Medieval India", Chaukhambha Orientalia, Varanasi, 1979','शोध पुस्तक',
 AO+'culture-and-history-of-mathematics-k.-v.-sarma-k.-ramasubramanian-m.-d.-srinivas (एक ही स्कैन में कई पुस्तकें; इनमें यह भी)',
 'अंश पढ़ा (पृ. 183-185, श्रेढी और वारसङ्कलित)',
 'आर्यभट का नियम दूसरे क्रम तक का है; "Narayana proceeded further" और r-वें क्रम का सूत्र n(n+1)…(n+r)/(r+1)! दिया।','क-1.22','"Narayana proceeded further" (पृ. 184 के आसपास)')
a('स-1.232','J. J. Bravo, P. Das, S. Guzmán, "Repdigits in Narayana\'s cows sequence and their consequences", arXiv:2007.12797 (2020)','शोध-लेख (arXiv)',
 'https://arxiv.org/abs/2007.12797','अंश पढ़ा (भूमिका, पृ. 1-2)',
 'गायों वाले प्रश्न से निकला अनुक्रम N(n) = N(n−1) + N(n−3) आज "Narayana\'s cows sequence" (OEIS A000930) कहलाता है; पुस्तक का वर्ष 1356 दिया है।','क-1.22',
 '"In 1356, the Indian mathematician Narayana Pandit wrote his famous book" (पृ. 1)')
a('स-1.233','Joseph Ray, "Ray\'s Algebra, Part Second", Cincinnati, 1852','पाठ्यपुस्तक (अमेरिका, 19वीं शताब्दी)',AO+'cu31924031223302',
 'अंश पढ़ा (अनुच्छेद 232, पृ. 188-189; विषय-सूची)','विधि का नाम ही "Hindoo method of solving quadratics" है: दोनों पक्षों को x² के गुणक के चार गुने से गुणा करो, x के गुणक का वर्ग जोड़ो।','क-1.23',
 '"Hindoo method of solving quadratics" (अनु. 232)')
a('स-1.234','J. F. Stoddard, W. D. Henkle, "An Algebra", New York, 1857 (वही पाठ "University Algebra", 1859/1866 में भी)','पाठ्यपुस्तक (अमेरिका, 19वीं शताब्दी)',
 AO+'algebradesignedf00stodrich ; '+AO+'universityalgeb01henkgoog','अंश पढ़ा (अनुच्छेद 318, पृ. 285)',
 'विधि के नीचे स्रोत लिखा है: बीजगणित, जिसका कोलब्रुक ने अनुवाद किया। भारत से पाठ्यपुस्तक तक की कड़ी लेखकों ने स्वयं लिखी।','क-1.23',
 '"This mode of solution is found in the Bija Ganita, a Hindoo Treatise on Algebra, which has been translated by Mr. Colebrooke" (पृ. 285)')
a('स-1.235','Charles S. Venable, "An Elementary Algebra", New York, 1872','पाठ्यपुस्तक (अमेरिका, 19वीं शताब्दी)',AO+'elementaryalgebr00venarich',
 'अंश पढ़ा (अनुच्छेद 233, पृ. 208)','विधि का नाम "Hindoo method", और पाद-टिप्पणी में बीजगणित का नाम।','क-1.23',
 '"This method is given in the Bija Ganita, a Hindoo treatise on Algebra" (पृ. 208, टिप्पणी)')
a('स-1.236','Benjamin Greenleaf, "New Higher Algebra", Boston, 1864','पाठ्यपुस्तक (अमेरिका, 19वीं शताब्दी)',AO+'newhigheralgebr01greegoog',
 'अंश पढ़ा (अनुच्छेद 278, पृ. 210-211)','वर्ग पूरा करने का दूसरा ढंग "Hindoo method" के नाम से।','क-1.23','"known as the \'Hindoo method\'" (पृ. 210)')
a('स-1.237','Aaron Schuyler, "A Complete Algebra", Cincinnati और New York, 1870','पाठ्यपुस्तक (अमेरिका, 19वीं शताब्दी)',AO+'cu31924063723393',
 'अंश पढ़ा (अनुच्छेद 281, पृ. 195)','शीर्षक ही "Hindoo Formula for Solving Quadratics" है।','क-1.23','"Hindoo Formula for Solving Quadratics" (अनु. 281)')
a('स-1.238','James B. Thomson, "New Practical Algebra", New York, 1878','पाठ्यपुस्तक (अमेरिका, 19वीं शताब्दी)',AO+'newpracticalalg03thomgoog',
 'अंश पढ़ा (अनुच्छेद 336, पृ. 181)','विधि "हिंदुओं की कही जाती है"।','क-1.23','"This method of completing the square is ascribed to the Hindoos." (पृ. 181)')
a('स-1.239','Edward A. Bowser, "Academic Algebra", Boston, 1894','पाठ्यपुस्तक (अमेरिका, 19वीं शताब्दी)',AO+'academicalgebraf00bowsrich',
 'अंश पढ़ा (अनुच्छेद 134, पृ. 257-258)','शीर्षक "Hindoo Method of Completing the Square"; कारण यह बताया कि भिन्न नहीं आती।','क-1.23','"Hindoo Method of Completing the Square" (पृ. 257)')
a('स-1.240','William J. Milne, "Advanced Algebra for Colleges and Schools", New York, 1902','पाठ्यपुस्तक (अमेरिका)',AO+'advancedalgebraf00milnrich',
 'अंश पढ़ा (द्विघात अध्याय में वर्ग पूरा करने के ढंग)','20वीं शताब्दी के आरंभ में भी नाम बना हुआ है।','क-1.23','"This is called the Hindoo method of completing the square."')
a('स-1.241','Webster Wells, "Advanced Course in Algebra", Boston, 1904','पाठ्यपुस्तक (अमेरिका)',AO+'advancedcoursein00wellrich',
 'अंश पढ़ा (अनुच्छेद 449, पृ. 266-267)','4a से गुणा वाली विधि "Hindoo Method" के नाम से।','क-1.23','"is called the Hindoo Method" (पृ. 266)')
a('स-1.242','Jeremiah Day, "An Introduction to Algebra", 9वाँ संस्करण, New Haven, 1832','पाठ्यपुस्तक (अमेरिका, 19वीं शताब्दी)',AO+'anintroductiont13daygoog',
 'अंश पढ़ा (अनुच्छेद 311, पृ. 142-143; पूरी फ़ाइल में "Hindoo" की खोज)','4a से गुणा करने वाली वही चाल है, पर किसी का नाम नहीं; भारत का भी नहीं। यह लिखा नहीं कि लेखक को कहाँ से मिली।','क-1.23')
a('स-1.243','Thomas Simpson, "A Treatise of Algebra", London, 1775 की छपाई','यूरोपीय मूल पाठ्यपुस्तक (18वीं शताब्दी)',AO+'bim_eighteenth-century_a-treatise-of-algebra-w_simpson-thomas-frs_1775',
 'अंश पढ़ा (द्विघात समीकरण, पृ. 99-100)','गुणक से भाग देकर आधे का वर्ग जोड़ने वाली विधि; 4a से गुणा नहीं।','क-1.23')
a('स-1.244','Colin Maclaurin, "A Treatise of Algebra", London (पहली छपाई 1748; यह स्कैन 1796 की छपाई)','यूरोपीय मूल पाठ्यपुस्तक (18वीं शताब्दी)',AO+'atreatisealgebr00lawsgoog',
 'अंश पढ़ा (§88, पृ. 85-86)','गुणक से भाग देकर आधे का वर्ग जोड़ने वाली विधि; 4a से गुणा नहीं।','क-1.23')
a('स-1.245','Nicholas Saunderson, "Select Parts of Professor Saunderson\'s Elements of Algebra", London, 1792 (मूल 1740)','यूरोपीय मूल पाठ्यपुस्तक (18वीं शताब्दी)',AO+'selectpartsofsau00saun',
 'अंश पढ़ा (अनुच्छेद 103, पृ. 175-176)','A से भाग देकर चलते हैं, पर अंत में बंद सूत्र वही निकलता है जिसमें B² + 4AC के नीचे 4A² है। यानी "सूत्र" यूरोप में था; "पहले 4a से गुणा" वाली चाल इन पन्नों में नहीं।','क-1.23')
a('स-1.246','19वीं शताब्दी की और पाठ्यपुस्तकें (शब्द-खोज): Bland (1824 की छपाई), Bonnycastle (New York 1822), Colenso (1862), Todhunter (1873), Hackley (1850), Robinson (1848, 1859), Loomis (1850), Wentworth (1881), Hall और Knight (1942 की छपाई)','पाठ्यपुस्तकें (शब्द-खोज)',
 AO+'algebraicalprob01blangoog ; '+AO+'introductiontoal00bonnrich ; '+AO+'elementsofalgebr00colerich ; '+AO+'india.history.resource.111821 ; '+AO+'treatiseonalgebr00hackuoft ; '+AO+'atheoreticaland01robigoog ; '+AO+'abv0230.0001.001.umich.edu ; '+AO+'elementsofalgebr00wentrich ; '+AO+'in.ernet.dli.2015.502381',
 'शब्द-खोज ("Hindoo", "Hindu"); Bland पृ. 59-60 और Todhunter अनु. 315, पृ. 169-170 पढ़े','इनमें विधि के साथ भारत का नाम नहीं मिला। Bland और Todhunter भाग देकर वर्ग पूरा करते हैं; Robinson में 4a वाली विधि बिना नाम के है।','क-1.23')
a('स-1.247','OpenStax, "College Algebra 2e"','आज की पाठ्यपुस्तक (अमेरिका)','https://github.com/openstax/osbooks-college-algebra-bundle , फ़ाइल modules/m51256/index.cnxml ("Quadratic Equations")',
 'अंश पढ़ा (द्विघात समीकरण वाला मॉड्यूल; उसमें नामों की खोज)','"quadratic formula" 23 बार आता है; ब्रह्मगुप्त, श्रीधर या भारत का नाम नहीं।','क-1.23')
a('स-1.248','D. L. Renfro, "The Hindu method for completing the square", The Mathematical Gazette 91(521), 2007, 198-201','शोध-लेख','https://doi.org/10.1017/s0025557200181525',
 'नहीं खुला (केवल सार: Crossref में मौजूदगी जाँची)','शीर्षक से विषय यही है; पुरानी पाठ्यपुस्तकों की इसकी सूची हमारी सूची से मिलानी चाहिए। इस पर कोई निर्णय नहीं टिका।','क-1.23')
a('स-1.249','M. Chasles, "Aperçu historique sur l\'origine et le développement des méthodes en géométrie", तीसरा संस्करण, Gauthier-Villars, Paris, 1889 (पहला 1837)','विज्ञान-इतिहास (मूल फ़्रांसीसी)',AO+'aperuhistoriqu00chasuoft',
 'अंश पढ़ा (टिप्पणी XII में "Sur la géométrie de Brahmegupta", पृ. 418-422, 428-433, 442-447)',
 'चक्रीय चतुर्भुज के क्षेत्रफल का सूत्र "निर्विवाद रूप से" ब्रह्मगुप्त का बताते हैं; लिखते हैं कि श्लोक 27-28 से चतुर्भुज के बाहरी वृत्त का व्यास निकल आता था; यूरोप में इसी प्रश्न का इतिहास (बेनेदेत्ती, स्कालिजे, विएत, प्रेटोरियस 1598) भी देते हैं; प्रेटोरियस के उदाहरण में वही संख्याएँ 60, 52, 25, 39। पृ. 446-447: पोयरबाख़ (15वीं शताब्दी) √10 को भारतीयों का बताते हैं। पृ. 420: अपने समय के भारतीय विद्वानों पर कठोर टिप्पणी।',
 'क-1.24, क-1.05','"qui lui appartient incontestablement, comme ne s\'étant trouvée dans aucun ouvrage antérieur" (पृ. 432)')
a('स-1.250','R. E. Schwartz, "Conway\'s Nightmare: Brahmagupta and Butterflies", arXiv:2201.07743 (2022)','शोध-लेख (arXiv)','https://arxiv.org/abs/2201.07743','पूरा पढ़ा',
 'क्षेत्रफल का सूत्र आज "Brahmagupta\'s formula" कहलाता है और उसकी नई उपपत्तियाँ लिखी जा रही हैं। परित्रिज्या के सूत्र के साथ किसी भारतीय का नाम नहीं।','क-1.24')
a('स-1.251','S. L\'Huilier (Lhuilier), "Polygonométrie", Genève और Paris, 1789','यूरोपीय मूल ग्रंथ (फ़्रांसीसी)',AO+'bub_gb_jXmK4tugsA0C','शब्द-खोज ("circonscrit", "inscrit", "quadrilatère")',
 'लुइलिए की यह पुस्तक बाद की है; इसमें चक्रीय चतुर्भुज की परित्रिज्या का सूत्र शब्द-खोज से नहीं मिला। 1782 वाला मूल हमें खुले रूप में नहीं मिला।','क-1.24')
a('स-1.252','R. C. Gupta, "Parameśvara\'s rule for the circumradius of a cyclic quadrilateral", Historia Mathematica 4(1), 1977, 67-74','समीक्षित लेख','https://doi.org/10.1016/0315-0860(77)90038-6',
 'नहीं खुला (केवल सार: Crossref में मौजूदगी जाँची; [स-1.206] और [स-1.253] इसे उद्धृत करते हैं)','इसी श्लोक पर सबसे सीधा लेख। इस पर कोई निर्णय नहीं टिका।','क-1.24')
a('स-1.253','A. Mukhopadhyay, M. R. Adhikari, "The Concept of Cyclic Quadrilaterals: Its Origin and Development in India", Indian Journal of History of Science 32(1), 1997, 53-68','समीक्षित लेख',
 'https://insa.nic.in/writereaddata/UpLoadedFiles/IJHS/Vol32_1_4_AMukhopadhyay.pdf','पूरा पढ़ा',
 '60, 52, 25, 39 भुजाओं वाला चतुर्भुज सबसे पहले भास्कर प्रथम (629) के भाष्य में; महावीर (लगभग 850) ने इसी का बाहरी वृत्त पूछा। ब्रह्मगुप्त का परित्रिज्या-नियम उनके बनाए खास चतुर्भुजों के लिए है। लेख की शुल्ब और ब्राह्मण ग्रंथों की तिथियाँ (जैसे शतपथ 2000 ई.पू.) आम मत से पुरानी हैं, इसलिए उन्हें नहीं लिया।',
 'क-1.24','"The term vahirvrtta for the circle circumscribing a rectilinear figure … was common to Brahmagupta" (पृ. 53)')
json.dump(L,open('s39.json','w',encoding='utf-8'),ensure_ascii=False)
print(len(L))
