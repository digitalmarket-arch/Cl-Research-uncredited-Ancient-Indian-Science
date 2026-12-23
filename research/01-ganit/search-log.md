# खोज-लॉग, क्षेत्र 1: गणित

यह फ़ाइल बताती है कि क्या-क्या खोजा गया, कहाँ, और क्या मिला। खोज संस्कृत, हिंदी और अंग्रेज़ी तीनों के शब्दों से की गई; यूरोपीय मूल लेखों के लिए लैटिन और फ़्रांसीसी शब्द भी लिए।

**औज़ार (जहाँ खोजा):**
- **संस्कृत संग्रह:** GRETIL, SARIT और Digital Corpus of Sanskrit की प्रतियाँ (GitHub से उतारी गईं); इनमें शब्द और श्लोक खोजे गए।
- **INSA की सूची:** Indian Journal of History of Science के 1,364 लेखों और IGNCA की पुस्तकों की सूची में शब्द-खोज।
- **archive.org:** पुराने यूरोपीय लेख, संस्कृत के छपे संस्करण, अनुवाद (पूरा पाठ उतारकर पढ़ा)।
- **arXiv और Crossref:** आधुनिक शोध पत्र; हर DOI Crossref से मिलाया।
- **वेब-खोज:** केवल सुराग के लिए। उससे मिली बात तभी ली गई जब मूल स्रोत खुद खुला।
- **संस्थाएँ (PROMPT.md खंड 6):** iksindia.org, insa.nic.in, ignca.gov.in खुले; बाकी संस्थाओं की साइटें इस कंप्यूटर के नेटवर्क से नहीं खुलीं (सूची: `research/institutions.md`; sources.md में "देखा, नहीं मिला")।

## 1. विचार-मंथन (brainstorm): आज की शाखा × परंपरा का स्रोत

| आज की शाखा | परंपरा का स्रोत | पूछा गया प्रश्न | परिकल्पना |
|---|---|---|---|
| विश्लेषण (analysis) | युक्तिभाषा, तन्त्रसंग्रह, युक्तिदीपिका, क्रियाक्रमकरी | अनंत श्रेणियाँ, घातों का योग, अंत का सुधार, यूरोप तक मार्ग | प-1.01, 1.02, 1.33, 1.48, 1.52 |
| संख्या सिद्धांत (number theory) | ब्राह्मस्फुटसिद्धान्त 18, बीजगणित, गणितकौमुदी 11 | वर्ग-प्रकृति, चक्रवाल, भावना, ऋण-एक वाला रूप, 61, गुणनखंड, कुट्टक | प-1.03, 1.10, 1.30, 1.41, 1.14, 1.38 |
| संख्यात्मक विश्लेषण (numerical analysis) | खण्डखाद्यक, आर्यभटीय 2.12, बख्शाली, परमेश्वर | अंतर्वेशन, ज्या के दूसरे अंतर, वर्गमूल, बार-बार सुधार | प-1.04, 1.32, 1.43, 1.45, 1.35 |
| संयोजन (combinatorics) | छन्दःसूत्र 8, वृत्तजातिसमुच्चय, सङ्गीतरत्नाकर, बृहत्संहिता 76, गणितकौमुदी 13-14 | मेरु, मात्रा-गिनती, खण्डमेरु, nCr, जादुई वर्ग, अगला क्रमचय | प-1.05, 1.11-1.13, 1.16-1.21 |
| कंप्यूटर विज्ञान (algorithms) | छन्दःसूत्र 8.28-31, गणितकौमुदी 13 | द्विआधारी, तेज़ घात, क्रमचय-क्रम, de Bruijn | प-1.05, 1.19, 1.18, 1.47 |
| अंक-पद्धति और लेखन | व्यासभाष्य 3.13, वासवदत्ता, शिलालेख, अरबी और लैटिन ग्रंथ | शून्य, स्थानमान, भिन्न लिखने का ढंग, नौ निकालना | प-1.06, 1.42, 1.44, 1.55 |
| ज्यामिति | शुल्बसूत्र, आर्यभटीय 2.10, गणितसारसंग्रह 7, युक्तिभाषा 7 | √2, π का "आसन्न", आयतवृत्त, गोले की परतें, चक्रीय चतुर्भुज | प-1.08, 1.09, 1.53, 1.54, 1.40 |
| बीजगणित (algebra) | ब्राह्मस्फुटसिद्धान्त 18, पाटीगणित, बीजगणित | ऋण संख्याएँ, कई अज्ञात के चिह्न, 4a वाली चाल, त्रैराशिक | प-1.37, 1.39, 1.26, 1.36 |
| कलन (calculus) | लघुमानस, सिद्धान्तशिरोमणि | तात्कालिक गति | प-1.07 |
| तर्क और दर्शन | जैन ग्रंथ, धवला, नव्य-न्याय, बीजगणित का खहर | अनन्त के भेद, लघुगणक जैसे नियम, संख्या समूह का धर्म | प-1.27, 1.28, 1.29, 1.49 |
| सांख्यिकी और प्रायिकता | महाभारत 3.70, गणितसारसंग्रह 6, लीलावती | नमूना, उलटी शर्तें, कई माप का औसत | प-1.22, 1.23, 1.24 |
| भाषा और कूट (coding) | कटपयादि, सद्रत्नमाला, गण्डव्यूह | अंक-शब्द, बड़ी संख्याओं के नाम | प-1.25, 1.57 |
| खेल | काव्यालङ्कार (रुद्रट), मानसोल्लास | घोड़े की चाल (knight's tour) | प-1.15 |
| वास्तु और कर्मकांड | शतपथ ब्राह्मण (अग्निचयन) | 720 के भाजक | प-1.31 |
| इंजीनियरी | तमिल परंपरा | कर्ण का 7/8 + 1/2 वाला नियम | प-1.56 |
| उलटी दिशा | सभी | कौन-सा "भारतीय" गणित बाहर से आया | प-1.51 |

## 2. खोजें

| शब्द | कहाँ | क्या मिला |
|---|---|---|
| madhava, yuktibhasa, kerala | INSA/IGNCA सूची | IJHS में बाग (1976), सरमा-हरिहरन (1991), दिवाकरन (2012), सिंह-कुमार आदि लेख; पढ़े |
| infinite series, Gregory, Leibniz | INSA सूची, archive.org | IJHS लेख; Rigaud 1841, Commercium 1856, Child 1920 (मूल पत्र) पढ़े |
| Whish 1834, "Hindu quadrature" | archive.org | Transactions RAS का लेख मिला, पढ़ा |
| jesuit, Cochin, Kerala mathematics Europe | INSA सूची, archive.org, वेब-खोज | 1670 से पहले केरल गणित के किसी यूरोपीय पत्र या सूची का प्रमाण नहीं मिला |
| Madhava correction terms, Euler numbers asymptotic | वेब-खोज (सुराग), arXiv | Krishnachandran 2024 और Pouvreau 2015 (arXiv) पढ़े; Borwein 1989 का लेख नहीं खुला |
| Pi, Euler numbers, asymptotic expansions; Pi: A Source Book | archive.org, Crossref | archive.org पर 0; Crossref से DOI मिला |
| अन्त्यसंस्कार, समसंख्यादल | संस्कृत संग्रह, युक्तिदीपिका का छपा संस्करण | युक्तिदीपिका 2.271-274, 2.295-296 |
| cakravala, varga-prakriti, pell | INSA सूची | P. Singh 1984/1986, Dutta 2012, Bag 2017 |
| वर्गप्रकृति, चक्रवाल, रूपशुद्धौ, खिलोद्दिष्टं | संस्कृत संग्रह | बीजगणित 67-87 (GRETIL bijaganu); ब्राह्मस्फुटसिद्धान्त 18.64-78 |
| Pell, Fermat 1657, Brouncker, Wallis | archive.org | Fermat Œuvres II-III, Wallis 1685, Lagrange Œuvres 1 पढ़े |
| negative Pell, Stevenhagen | वेब-खोज (सुराग), arXiv | Koymans-Pagano 2022 (arXiv 2201.13424) पढ़ा |
| Legendre théorie des nombres | archive.org | Essai 1798 मिला, पृ. 65-66 और 228-230 पढ़े |
| interpolation, Brahmagupta, khandakhadyaka | INSA सूची, archive.org | खण्डखाद्यक (1941 संस्करण), Sengupta 1934, Gupta 1979, Handa-Taneja 2014 |
| गतभोग्यखण्डकान्तर | संस्कृत संग्रह | स्थानीय संग्रह में नहीं; छपे संस्करण से लिया |
| Harriot, Briggs, Stirling, Whittaker, Delambre | archive.org, वेब-खोज | Briggs 1624 (Williams का विवरण), Whittaker-Robinson; Harriot पर Pepper 2012 |
| Needham vol. 3, Mikami, Chinese interpolation | archive.org | Needham vol. 3 और Mikami 1913 पढ़े (अंश) |
| Kennedy, Rashed, Goldstine (इस्लामी अंतर्वेशन) | archive.org | नहीं खुले (बाद में Rashed और Kennedy के 1996 वाले अध्याय मिले: खंड 4) |
| pingala, chandas, meru, prastara | INSA सूची, संस्कृत संग्रह | छन्दःसूत्र (हलायुध सहित), जयदेवच्छन्दस्, वृत्तजातिसमुच्चय, Alsdorf, Sridharan |
| chandahsutra halayudha; virahanka; prakrita paingalam; jayadaman | archive.org | क्रमशः 1, 3, 12, 2 पुस्तकें; मुख्य संस्करण पढ़े |
| pingala chandah sutra; vrttajatisamuccaya | archive.org | 0 (पाठ GRETIL से लिया) |
| Leibniz 1703 binary; Pascal Traité; Lucas | archive.org | मूल लेख पढ़े |
| Zeckendorf, Lekkerkerker | archive.org, वेब-खोज | मूल लेख नहीं खुले; सॉफ़्टवेयर दस्तावेज़ और Knuth के सुराग |
| खण्डमेरु, सङ्गीतरत्नाकर, नष्ट, उद्दिष्ट | संस्कृत संग्रह | सङ्गीतरत्नाकर 1.4.62-70 |
| next permutation, Narayana | वेब-खोज (सुराग) | गणितकौमुदी 13.49-50 तक पहुँचे |
| magic square, La Loubère, La Hire, Siamese | archive.org, INSA सूची | La Loubère 1691, La Hire 1705, Ball 1917, Andrews 1908; Datta-Singh-Shukla 1992 |
| Sesiano, Cammann, Moschopoulos | archive.org | पूरा पाठ नहीं खुला |
| ganita kaumudi | archive.org | 16-19 पुस्तकें; 1936-42 का संस्कृत संस्करण पढ़ा |
| Kusuba Narayana; Fermat factorization; bhagadana | archive.org, INSA सूची | 0; Fermat के पत्र Œuvres में पढ़े |
| 1820, gandhayukti, Varahamihira | INSA सूची | Chauthaiwale 2021; बृहत्संहिता 76 |
| zero, numeral, decimal, place value | INSA सूची, archive.org | Gupta 1983, Datta-Singh भाग 1, Kaye 1915, Smith-Karpinski 1911, Woepcke 1863 |
| शून्य, शून्यबिन्दु, शतस्थाने | संस्कृत संग्रह | योगसूत्र-व्यासभाष्य 3.13; वासवदत्ता |
| Sebokht, al-Khwarizmi Latin, Liber algorismi, al-Uqlidisi | archive.org | सेबोख़्त का पत्र (Knister 2022 का अनुवाद), लैटिन पाठ पढ़े; al-Uqlīdisī का पूरा पाठ नहीं |
| Categories of nations; Khmer K-127; Codex Vigilanus; crafte of nombryng | archive.org | 0 |
| Bakhshali radiocarbon Plofker | archive.org, Crossref | Bodleian की रिपोर्ट; Plofker आदि 2017 का DOI, लेख नहीं खुला |
| Gwalior inscription; Epigraphia Indica | archive.org | Hultzsch, EI खंड 1 पढ़ा |
| casting out nines, नवशेष | INSA सूची, archive.org | al-Khwārizmī, al-Bīrūnī, Smith |
| sulba, sulvasutra, baudhayana, apastamba | INSA सूची, archive.org, संस्कृत संग्रह | आपस्तम्ब (GRETIL, तीन टीकाएँ), Thibaut 1875, Datta 1932, बौधायन (1979 संस्करण), Dani 2017/2020 |
| दीर्घचतुरश्रस्याक्ष्णयारज्जुः, सविशेषः | संस्कृत संग्रह | आपस्तम्ब 1.4-1.6; बौधायन का पाठ OCR में अधूरा |
| √2, YBC 7289, Babylonian | archive.org | Heath, Boyer, Dani |
| आसन्न, परिणाह, अयुतद्वय | संस्कृत संग्रह | आर्यभटीय 2.10 (भास्कर प्रथम सहित) |
| निरवयव, सावयव | नीलकण्ठ का भाष्य (छपा संस्करण) | आर्यभटीयभाष्य, गणितपाद 10 और 4 |
| Lambert 1761 irrational; Rudio Kreismessung; Hobson squaring circle | archive.org, Boyer | Rudio 1892 (लैम्बर्ट का जर्मन निबंध और भूमिका: 1766-67, 1761 नहीं), Hobson 1913; मूल फ़्रांसीसी लेख नहीं खोला |
| Maimonides pi; Mischna Surenhusius; Sefaria Eruvin; Sturm Mathesis enucleata | Smith खंड 1-2, archive.org, storage.googleapis.com (Sefaria निर्यात), api.crossref.org | Surenhusius 1699 (लातीनी), Vilna हिब्रू पाठ, Sturm 1700 (अंग्रेज़ी); Tsaban-Garber 1998 केवल Crossref में (नहीं खुला) |
| kuttaka, Bachet, extended Euclid | INSA सूची, archive.org | Bag 2017, Heath Diophantus 1910, Strachey 1813 |
| negative numbers, ऋणधन | संस्कृत संग्रह, archive.org | ब्राह्मस्फुटसिद्धान्त 18.30-35, गणितसारसंग्रह 1.49-52, Needham |
| knight, chess, citrakavya, Rudrata, turagapada | INSA सूची, archive.org | Reddy आदि 2024; रुद्रट का संस्करण नहीं मिला |
| katapaya, कटपयादि | INSA सूची, संस्कृत संग्रह | Smith-Karpinski (1184 का उदाहरण), युक्तिभाषा के वाक्य (पहला दौर) |
| logarithm, dhavala, jaina | INSA सूची | लेख मिले, पढ़े नहीं (समय) |
| rule of three, arab | INSA सूची | Datta-Singh; पढ़ना बाकी |
| quadrilateral, Parameswara, L'Huilier | INSA सूची, arXiv | Sarma 1972 (श्लोक), Dani 1704.02459 (पढ़ना बाकी) |
| ramchandra maxima minima | INSA सूची | 0 |
| statistics, probability, Rituparna | INSA सूची | कोई सीधा लेख नहीं |
| calculus, tatkalika | INSA सूची | Datta-Singh, Pai-Sriram 2023 (पहला पृष्ठ), Singh 2023 |
| Napier, Mersenne, Bürgi | archive.org | Napier 1617, Mersenne 1636, Folkerts आदि |
| Viète 1615 angular sections | archive.org | पढ़ा |
| Playfair 1798; Asiatick Researches | archive.org | Playfair का लेख पढ़ा |
| Bibliotheca Mathematica 1909-1914 | archive.org | सूची-पृष्ठ ही; Suter का लेख नहीं खुला |
| Ibn al-Haytham paraboloid; Levi ben Gerson | archive.org | 0 |
| al-Kashi Miftah | archive.org | अरबी पाठ और अनुवाद की सूची; पढ़ा नहीं |
| al-Biruni India, Chronology | archive.org | Sachau के अनुवाद पढ़े (अंश) |
| al-Masudi, Fihrist | archive.org | Sprenger 1841 (अंश); Fihrist उतारा, पढ़ा नहीं |
| Vedic mathematics | INSA सूची | K. C. Hari का लेख (सुराग, myths.md में) |
| Dickson History of the Theory of Numbers vol. 2, 3 | archive.org | खंड 2 (कुट्टक, इब्न अल-हैसम, वालिस 1657, ऑयलर 1753) और खंड 3 (रूपों का संयोजन) पढ़े (अंश) |
| Bachet Problèmes plaisans 1612, 1624, Labosne 1884 | archive.org | 1612 का पहला संस्करण और Labosne 1884 (1624 वाले पाठ का नया संस्करण, संपादक की टिप्पणियों सहित) पढ़े (अंश) |
| Needham Science and Civilisation vol. 3 | archive.org | अनिर्धार्य विश्लेषण, यी-शिंग, चीन से गए 14 बिंदु, ब्राह्मण पुस्तकें |
| Heath Diophantus 1910; Maseres 1758; Frend 1796; Euler Algebra 1822; Gauss 1801 | archive.org | पढ़े (अंश) |
| arXiv 2201.07743 | arXiv | उतारा; चक्रीय चतुर्भुज पर, इस काम में उपयोगी नहीं |
| Bhargava Brahmagupta composition (वेब-खोज) | WebSearch, फिर arXiv | सुराग arXiv 2602.06898 (Chinta-Nair, प्रीप्रिंट), खोला और पढ़ा |
| Bijapallava, बीजपल्लव | archive.org, INSA सूची | archive.org 0; INSA में 2024 का एक लेख और R. C. Gupta की 2014 की समीक्षा |
| 九章算術 ch. 8, 9; 開元占經 ch. 104; 隋書 ch. 34; 新唐書 ch. 28 | Kanseki Repository (GitHub) | ऋण संख्याओं का नियम, टूटा बाँस, तालाब का पौधा, 718 का भारतीय अंक-पाठ, ब्राह्मण पुस्तकों के नाम, 1061 का निर्णय |
| Laplace Exposition du système du monde 1796, 1799, 1808 | archive.org | तीनों संस्करण: दस अंकों वाला वाक्य 1799 से, प्रसिद्ध रूप 1808 से |
| Boxhorn 1647 cijfers | archive.org | अंकों की उत्पत्ति वाला अनुच्छेद |
| Hutton Recreations 1803; Ahrens 1901, 1918 | archive.org | सूरत वाली विधि का श्रेय बना रहा |
| Faulhaber Academia Algebrae; Knuth | arXiv, archive.org, api.crossref.org | Knuth 1993 पढ़ा; फ़ाउलहाबर की मूल पुस्तक का OCR पढ़ने लायक नहीं |
| Archimedes On Spirals (Heath 1897) | archive.org | वर्गों के जोड़ की असमिका |
| Newton Epistola posterior 1676 | archive.org (Commercium epistolicum) | "dimidium termini" वाला वाक्य |
| Chasles 1837 Journal de mathématiques; McClenon 1919; Liber quadratorum 1862 | archive.org | शाल का श्रेय और संचरण-प्रस्ताव; McClenon का "Leonardo's Theorem"; फ़िबोनाची की उपपत्ति |
| Chuquet Triparty; Stevin; Viète 1591; Girard 1629 | archive.org | ऋण संख्याओं के पहले यूरोपीय नियम और उपपत्तियाँ |
| Burgess Surya Siddhanta lipta | archive.org | "लिप्ता" यूनानी से |
| Tsaban Garber rabbinical pi | api.crossref.org | केवल विवरण; लेख नहीं खुला |
| NCERT गणित कक्षा 6-12; OpenStax | NCERT और OpenStax की पुस्तकें | आज क्या पढ़ाया जाता है, हर मामले में |
| iksindia.org: researchprojects, newresearchprojects, ikstextbooks | IKS Division की साइट | केवल विभागों के नाम ("गणित-भौत-ज्यौतिष विभाग"); इस क्षेत्र के मामलों पर कोई लेख नहीं |
| shodhganga, tkdl, namami, niscpr, IIT खड़गपुर/मद्रास/गुवाहाटी, CIKS | संस्थाओं की साइटें | नेटवर्क से नहीं खुलीं; institutions.md |

## 3. सुधार और गहराई के दौर की खोजें (23 दिसंबर 2026)

| खोज के शब्द | कहाँ | क्या मिला |
|---|---|---|
| Aryabhatiya, Khandakhadyaka, Ganitakaumudi, Apastamba, Baudhayana, Brhatsamhita, Mahasiddhanta, Lilavati (सबसे पुरानी प्रति) | Pingree की सूची (CESS A1-A5, archive.org) | हर ग्रंथ की तिथि वाली सबसे पुरानी सूचीबद्ध प्रति; आर्यभटीय की 1552 की |
| al-Qanun al-Masudi, maqala 3 | archive.org (अरबी, हैदराबाद संस्करण) | अध्याय 5-7 पूरे पढ़े: ज्या-सारणी, π और अंतर्वेशन का अपना नियम |
| Rashikat al-hind, al-Biruni | archive.org (अरबी) | पूरी पुस्तिका पढ़ी: त्रैराशिक का भारतीय नाम |
| Sesiano magic squares | archive.org; वेब-खोज | 2020 की पुस्तक (अंश); 2019 की पुस्तक केवल खोज-सार में |
| Vasavadatta Gray | archive.org | 1913 का अनुवाद और छपा मूल |
| Kunhan Raja Sangitaratnakara; Shringy Sharma | archive.org | खण्डमेरु के दो प्रकाशित अनुवाद |
| Natyasastra Ghosh | archive.org | 1950 का अनुवाद |
| Pacioli Summa 1494; Treviso arithmetic 1478; Recorde Ground of Artes | archive.org | तीनों का नियम वाला भाग मूल में पढ़ा (पाचोली 1494, त्रेविज़ो 1478, रिकॉर्ड 1590 की छपाई) |
| "larte de labbacho", "dvitiya smrti lilavati", "laghumanasa manjula" | archive.org | 0 |
| Høyrup rule of three | archive.org, Crossref, वेब-खोज | 2012 और 2019 (DOI 10.1007/978-3-030-19258-7_6) के विवरण; पूरा पाठ नहीं खुला |
| S. R. Sarma, Rule of Three | वेब-खोज | केवल विवरण |
| ramchundra maxima minima; Raina Habib | archive.org; INSA सूची ("amchun", "amchandra"); वेब-खोज | 1859 का लंदन संस्करण (De Morgan की भूमिका सहित) पढ़ा; INSA में 0; Raina-Habib 1990 नहीं खुला |
| bapudeva sastri siddhanta siromani | archive.org | 1; इस काम में नहीं लगा |
| Ganitakaumudi 3.19; वारसङ्कलित; Fermat 1636 triangular numbers; Bag 1979 | archive.org, arXiv | श्लोक, फ़र्मा के दो पत्र, arXiv 2007.12797 |
| ibn al-banna raf al-hijab; talkhis; "رفع الحجاب ابن البنا"; Rashed development of Arabic mathematics | archive.org | 0 (एक असंबद्ध पुस्तक) |
| Narayana's cows sequence | वेब-खोज | सुराग; मूल और लेख अलग से खोले |
| "Hindoo method", completing the square; लगभग 24 बीजगणित-पुस्तकें 1748-1904 | archive.org, वेब-खोज | नौ अमेरिकी पुस्तकों (1852-1904) में नाम; Day, Robinson, Bland, Colenso, Todhunter में नहीं; 1800 से पहले की चार में चाल नहीं (बाद में 1812-1824 की और पुस्तकें मिलीं: खंड 4) |
| Renfro 2007 (DOI 10.1017/s0025557200181525) | Crossref | विवरण; लेख नहीं खुला |
| Parameswara circumradius; "yclic", "uadrilateral", "circumradius" | INSA सूची | Mukhopadhyay-Adhikari 1997 (पूरा पढ़ा) |
| Gupta 1977 (DOI 10.1016/0315-0860(77)90038-6); Kichenassamy 2010 (DOI 10.1016/j.hm.2009.08.004) | Crossref | विवरण; लेख नहीं खुले |
| "l'huilier de relatione mutua capacitatis"; "acta helvetica lhuilier"; "kummer de quadrilateris" | archive.org | 0 |
| lhuilier polygonometrie | archive.org | 1789 की पुस्तक; सूत्र उसमें शब्द-खोज से नहीं मिला |
| kriyakramakari; lilavati kriyakramakari sarma; lilavati sankara narayana commentary | archive.org | 0 |
| geometry in ancient and medieval india sarasvati amma | archive.org | 1; पढ़ी (अंश) |
| Chasles Aperçu historique | archive.org | टिप्पणी XII (ब्रह्मगुप्त की ज्यामिति) पढ़ी |
| Hamadani-Zadeh 1985 (DOI 10.1016/0315-0860(85)90068-0); Kennedy 1978; Rashed 1991 | Crossref | विवरण; लेख नहीं खुले |
| R. C. Gupta (DOI 10.1007/978-981-13-1229-8_27) | Crossref | विवरण |
| Bachet 1624; AAskZad-1154488 | archive.org | पूरा पाठ नहीं |
| NCERT कक्षा 11 की नई छपाई (kemh107, kemh108, kemh1ps, kemh101, "reprint 2025-26", "textbook 2025") | archive.org | 0; 2020-21 की छपाई ही मिली |
| NCERT कक्षा 12 भाग 2 (lemh2); कक्षा 10 का 2026-27 वाला अध्याय 1; Ganita Prakash; Ganita Manjari | archive.org | पहले दो पढ़े; गणित प्रकाश और मंजरी की पूरी पुस्तकें नहीं |
| trisatika sridhara; ganitasarasangraha (1912, 1963); सममिति, समरज्जु, आयतवृत्त, जयापजय | archive.org, संस्कृत संग्रह | त्रिशतिका का छपा पाठ; रंगाचार्य 1912 और जैन 1963; लीलावती 214 और ब्राह्मस्फुटसिद्धान्त 12.44 GRETIL में |
| arithmetic mean history; Tycho Brahe Dreyer; Simpson 1755; Cotes 1722; Hutton Mensuration; Bonnycastle; Plackett 1958; "samamiti" Dutta | archive.org, Crossref, वेब-खोज | Dreyer 1890, Simpson 1755 (पूरा), Cotes, Hutton 1786, Bonnycastle 1798 पढ़े; Plackett बंद; Dutta का लेख केवल सार में |
| 五曹算經 (KR3f0036); Heron Hultsch | Kanseki Repository, archive.org | चीनी खेतों की तीन चौड़ाइयों का औसत; हेरॉन के संग्रह में जहाज़ की दो चौड़ाइयों का औसत |
| circle sectors rectangle; Kepler Nova stereometria 1615; Leonardo Marcolongo, MacCurdy; Franco of Liège De quadratura circuli; Winterberg 1882; Migne 143; Folkerts Smeur | archive.org, वेब-खोज, Crossref | फ़्रांको का लातीनी पाठ (1882) मिला और पढ़ा: यही चित्र लगभग 1050 में; नया संस्करण (1976) बंद |
| hedging, Dutch book, arbitrage history; Whitworth Choice and Chance; Ramsey Truth and Probability | archive.org, वेब-खोज | Whitworth 1886 और Ramsey 1931 पढ़े; महावीर के सवाल को इनसे जोड़ने वाला कोई लेख नहीं मिला |
| ellipse perimeter Mahavira; ayatavrtta; Smith Mikami; Mikami 1913; Koley | archive.org, arXiv, वेब-खोज | Koley 2025 पूरा पढ़ा; चीन और जापान की परिधि के नियम 19वीं शताब्दी के आरंभ से |
| siddhanta shiromani ganitadhyaya, goladhyaya, vasana; laghumanasa; laghubhaskariya; तात्कालिक, भुक्ति, जीवाभुक्ति, कोटिफल | archive.org, संस्कृत संग्रह | सिद्धान्तशिरोमणि के चार, लघुमानस और लघुभास्करीय के तीन-तीन स्कैन; सूर्यसिद्धान्त 2.47-49 GRETIL और DCS में |
| instantaneous velocity, derivative, "Use of calculus in Hindu mathematics", tatkalika | INSA सूची, arXiv, वेब-खोज | Datta-Singh 1984, Pai-Sriram 2023, Padmanabha Rao 2017 पूरे पढ़े; Ramasubramanian-Srinivas 2010 का संबंधित खंड |
| Ptolemy Almagest Toomer lunar velocity; Thabit ibn Qurra motion; Ibn al-Haytham lemma derivative; al-Khwarizmi tables buht | archive.org, arXiv | Almagest VI.4, Morelon 1996, Penchèvre 2019, Neugebauer 1962 और Suter 1914 पढ़े |
| kavyalankara rudrata namisadhu; haravijaya ratnakara; manasollasa somesvara vol 3; paduka sahasram desika; sarasvatikanthabharana bhoja; तुरगपद, तुरङ्गपद | archive.org, SARIT, संस्कृत संग्रह | पाँचों ग्रंथ मिले; हरविजय के तीन स्कैन; केवल भोज का पाठ यंत्र-पठनीय |
| knight's tour history; Jacobi 1896 Schachspiel; Murray History of Chess; Euler E309; Murthy Rudrata; Beluhov leaper tours; Jelliss knight's tour notes; al-Adli | archive.org, arXiv, GitHub, Crossref, वेब-खोज | Jacobi, ऑयलर और Murthy पूरे पढ़े; Murray के संबंधित पृष्ठ; Beluhov की भूमिका; Jelliss की साइट नहीं खुली |
| Goldstein lunar velocity Middle Ages; Hartner Schramm al-Biruni solar apogee; Boyer Concepts of the Calculus | Crossref, archive.org | नहीं खुले; Chabás और Goldstein 2012 का "Velocity" अध्याय (DOI 10.1163/9789004230590_010) केवल विवरण |
| Winckelmann "Relatio novissima ex Parnasso" 1648; Aretin Mnemonik 1810; Feinaigle 1813; Mnemonics (Britannica 1911); Herigone Cursus mathematicus; Raman Katapayadi hashing | archive.org, Crossref, वेब-खोज | विंकलमान और Aretin की पुस्तकें मिलीं (गोथिक OCR); Britannica का लेख पूरा पढ़ा; एरिगोन की कोई प्रति नहीं, तालिका का केवल खोज-सार; Raman का केवल DOI |
| Whish alphabetical notation; Burnell palaeography; Fleet Katapayadi 1911, 1912; gommatasara jivakanda; sadratnamala; vakyakarana; vedarthadipika; ग्रहचारनिबन्धन | archive.org | Whish 1827 और Fleet के दोनों लेख पूरे पढ़े; बाकी के संबंधित भाग; हरिदत्त का ग्रंथ 0 |
| "atapay", "akya", "Haridatta", chronogram, mnemonic | INSA सूची | Chandra Hari 1999 और 2002, Mahesh 2014, Gupta 2011, Pai 2025 पूरे पढ़े; Bag 2003 का सूची वाला भाग |
| S. R. Sarma Kaṭapayādi (DOI 10.24033/rhm.167); Hebrew gematria minor value | Crossref, वेब-खोज, archive.org | Sarma का लेख नहीं खुला; Jewish Encyclopedia का "Gematria" लेख पूरा पढ़ा |
| एकाधिकेन, निखिलं, ऊर्ध्वतिर्यग् आदि सोलह सूत्र; जय, जयो नामेतिहासो | संस्कृत संग्रह (अथर्ववेद की सात फ़ाइलें, महाभारत) | सूत्र 0 (जाँच के लिए रखा मंत्र "शं नो देवीरभिष्टये" मिला); महाभारत 5.134.17 और 1.56.19 |
| शतपथ 10.4.2, सप्तधा व्यभवत्, इष्टका; Eggeling Satapatha part 4; factors, divisibility, primality, "720 bricks" | संस्कृत संग्रह, archive.org, INSA सूची, arXiv, वेब-खोज | अध्याय 10.4.2 पूरा पढ़ा (GRETIL और DCS); Eggeling 1897; Kak 1993 और 2009, Dasgupta 2024, Dutta 2010; Plofker 2009 केवल सार में |
| Babylonian reciprocal table, Hilprecht 1906, Neugebauer Exact Sciences; Plato Laws 5040; Nicomachus sieve | archive.org | चारों खुले; भाजकों की क्रमबद्ध सूची बेबीलोन में पुरानी |
| गण्डव्यूह इन्द्रियेश्वर, कोटिः कोटीनामयुतम्; Cleary Flower Ornament; 華嚴經 KR6e0001 (418-420) और KR6e0010 (695-699); 數術記遺 KR3f0034; Nanjio; Winternitz | संस्कृत संग्रह, archive.org, Kanseki Repository | संस्कृत की 117 और चीनी अनुवादों की 121 और 122 कड़ियाँ; पहले अनुवाद में गण्डव्यूह का बालक पूरी सूची नहीं देता; 數術記遺 टीका समेत पूरा पढ़ा |
| Knuth "Supernatural Numbers", myriad myllion byllion, -yllion; numtxt; Avatamsaka numbers | वेब-खोज, PyPI, Crossref | numtxt का कोड पढ़ा; Knuth 1981 और Koyama 1962 का केवल विवरण |
| खहर, खहार, खगुण; Ganitamanjari, Patisara, Bijapallava, Bijanavankura | संस्कृत संग्रह, उतारे हुए ग्रंथों का पाठ, archive.org | बीजगणित और लीलावती GRETIL में; गणितमञ्जरी और पाटीसार के श्लोक दो टीकाओं में; अलग संस्करण archive.org पर 0 |
| Wallis Arithmetica Infinitorum; Cajori Notations II; Galileo Two New Sciences; Romig 1924; Cajori 1929 | archive.org, Crossref | पहले तीन पढ़े; दोनों लेखों का केवल विवरण |
| infinity plus finite quantity earliest, Thabit ibn Qurra infinite, Gersonides infinity; Lucretius On the Nature of Things | वेब-खोज, archive.org | Sabra 1997 और Kohler 2006 के नाम (नहीं खुले); लुक्रेटियस 3.1100-1107 पढ़ा |
| Rtuparna sampling; Grierson kaniya 1904; Hacking Emergence of Probability; Raju Probability in Ancient India; महाभारत 3.70 | संस्कृत संग्रह, archive.org, Crossref, वेब-खोज | महाभारत का अध्याय और Grierson का लेख पूरा पढ़ा; Hacking और Raju नहीं खुले |

## 4. दूसरी जाँच के बाद वाले दौर की खोजें (23 दिसंबर 2026)

| खोज के शब्द | कहाँ | क्या मिला |
|---|---|---|
| Encyclopedia of the History of Arabic Science (सं. Rashed, 1996); उसमें al-Biruni, Brahmagupta, interpolation, al-Samaw'al, al-Karaji, al-Farisi, al-Khazin, Ibn Tahir, square root, arithmetic mean | archive.org (तीनों खंडों का पाठ एक फ़ाइल में) | खंड 1 का अध्याय 5 और खंड 2 के अध्याय 10, 11, 12, 13, 15, 16 पूरे पढ़े, खंड 1 का अध्याय 4 अंश में [स-1.371 से स-1.377, स-1.385]। अरब जगत वाली तुलनाएँ इन्हीं से सुधरीं |
| Ibn Mun'im | Joseph की पहले से खुली पुस्तक | चुनाव का सामान्य नियम, पृ. 507 [स-1.206] |
| Kushyar ibn Labban, Principles of Hindu Reckoning | archive.org | केवल उधार वाली प्रति; पाठ नहीं मिला [स-1.391] |
| Uqlidisi arithmetic Saidan; al-Nasawi Rechenbuch Suter; al-Khwarizmi Algorismus Vogel; Hindu reckoning arabic arithmetic | archive.org | 0 |
| तन्त्रसंग्रह: "tantrasangraha"; लघुविवृति; 500 Years of Tantrasangraha | archive.org, INSA सूची | Narasimhan का अनुवाद (1998) और त्रिवेन्द्रम संस्करण (1958) के ज्या वाले पृष्ठ पढ़े [स-1.383, स-1.384]; "500 Years" के OCR में अंग्रेज़ी अक्षर बिगड़े हुए, काम का नहीं |
| बीजगणित: bijaganita, bijaganitam, vijaganita, बीजगणित | archive.org | 1927, 1930 और 1949 के संस्करण; चक्रवाल आदि के श्लोक इनसे मिलाए [स-1.381] |
| Arkasomayaji; Siddhanta Siromani English exposition | archive.org | 1980 के अनुवाद (गणिताध्याय) की दो नई प्रतियों का OCR पढ़ने योग्य नहीं; पहले से खुली तीसरी प्रति [स-1.280] से श्लोक 16 और 36-39 के अनुवाद लिए |
| "Siddhanta Siromani" Wilkinson, Bapu Deva Sastri 1861 | archive.org | गोलाध्याय का छपा अनुवाद; श-1.97 और श-1.98 के लिए [स-1.382] |
| Edward Strachey, Asiatic Researches 12 (1816); Bombelli, Diophantus, "Indian authors" | archive.org | लेख पूरा पढ़ा [स-1.392]; बॉम्बेली का कथन Heath और कोलब्रुक ने काटा है [स-1.48, स-1.37], इसलिए myths.md में (14) |
| Mahabharata Udyoga Parva, Vana Parva, Adi Parva (Ganguli, Dutt); Lalita Vistara (Mitra) | archive.org | श्लोक-तालिका के लिए छपे अनुवाद [स-1.378, स-1.379, स-1.380] |
| Trisatika Kaye; Trisatika English | archive.org | अंग्रेज़ी अनुवाद नहीं; 1899 का मूल और हिंदी अनुवाद की प्रतियाँ |
| Narayaneeyam (अंग्रेज़ी अनुवाद); Narayaniyam, नारायणीयम् (हिंदी) | archive.org | अंग्रेज़ी में केवल दशक 1-20 की पुस्तिकाएँ; गीताप्रेस का हिंदी अनुवाद मिला, अंतिम श्लोक सहित [स-1.395] |
| Sushruta Samhita Bhishagratna, Uttaratantra | archive.org | 1916 का अंग्रेज़ी अनुवाद, खंड 3; रसों के 63 मेलों वाला पूरा अध्याय पढ़ा [स-1.393] |
| Datta, Singh, "Use of Series in India" | IJHS 28(2), 1993 (INSA) | पूरा लेख पढ़ा; वारसङ्कलित और मेरु के छपे अनुवाद, और धवला (816) का अनंत गुणोत्तर जोड़ [स-1.394] |
| Jeremiah Day algebra 1814; Day, Introduction to Algebra | archive.org | 1814 का पहला संस्करण (4a वाली चाल नहीं) और 1819-1820 की छपाइयाँ (चाल है, भारत का नाम नहीं) [स-1.386, स-1.387] |
| James Ryan algebra; Bewick Bridge algebra; Bonnycastle algebra; Hutton Tracts; Hutton Course of Mathematics | archive.org | हटन 1812, ब्रिज 1818 (चौथा संस्करण) और रायन 1824 में चाल और भारतीय बीजगणित का नाम, दोनों [स-1.388, स-1.389, स-1.390]; ब्रिज के पहले तीन संस्करण नहीं मिले; हटन की "Course" की तीन छपाइयों (1816, 1818, 1822) में न चाल, न "Hindoo" |
| Strachey "Hindoos"; "Leelawuttee"; "Beej Gunnit"; "early history of algebra"; Asiatic Researches 12 | archive.org | Asiatic Researches का खंड 12 (1816 की छपाई): स्ट्रैची का बीजगणित के इतिहास वाला लेख पढ़ा, 4a वाली चाल उसमें नहीं; बाकी खोजें 0 |
| Agathe Keller; "Expounding the Mathematical Seed"; Hindu Mathematics in the Seventh Century (Shukla) | archive.org, Crossref | Keller 2006 के दोनों खंड मिले, पर उनका मशीन से पढ़ा पाठ पढ़ने योग्य नहीं [स-1.396]; Shukla का लेख-संग्रह: 0 |
| title:(Natyasastra) translation; title:(Sarasvatikanthabharana); title:(Manasollasa) | archive.org | हमारे बचे श्लोकों का कोई छपा अंग्रेज़ी अनुवाद नहीं मिला |
| rule of three, interpolation, second order, station, division by zero, Greek, Babylonian, Egyptian: हर मामले की पाँच परंपराओं वाली जाँच के लिए | पहले से खुली पुस्तकें: Boyer, Neugebauer (Exact Sciences), Toomer (Almagest), Sesiano, Rashed (अध्याय 13), Heath | भारत के विरुद्ध चार बातें मिलीं, जो पहले नहीं लिखी थीं (क-1.01 और ख-1.04, क-1.05, क-1.20, क-1.29) [स-1.203, स-1.339, स-1.22, स-1.290]; क-1.26 के लिए बनू मूसा [स-1.397] |

**`skt.py verify` का अंतिम परिणाम (23 दिसंबर 2026).** श्लोक-तालिका (132 पंक्तियाँ): 45 ठीक मिले; 12 में केवल संधि, पद-विच्छेद या कई अंश साथ रखने का अंतर (श-1.10, 1.13, 1.26, 1.28, 1.55, 1.57, 1.58, 1.65, 1.121, 1.123, 1.125, 1.126; हर एक GRETIL या छपे संस्करण से हाथ से मिलाया); 75 संग्रह में नहीं मिले (73 नीचे लिखे ग्रंथों के, और श-1.62 तथा श-1.131, जिनमें कई आधे श्लोक एक साथ हैं; श-1.131 का हर टुकड़ा अलग से 100% मिला)। दावों की तालिका (75): 30 ठीक, 6 संधि वाले, 39 नहीं मिले (उन्हीं ग्रंथों के, या चीनी पाठ, या जहाँ कोई मूल पाठ नहीं, जैसे द-1.18; द-1.27 में केवल आधा श्लोक है, जो श-1.45 में पूरा ठीक मिला)। इसी जाँच में कुट्टक वाले श्लोक (श-1.59, द-1.42) को छपे संस्करण के संधि वाले पाठ से बदला, और बाँस वाले श्लोक (श-1.66) के खाने से हमारा अपना नोट हटाया।

**उद्धरणों और DOI की जाँच (23 दिसंबर 2026).** लैटिन लिपि के सभी उद्धरण (पुस्तकों के नाम छोड़कर 378) उतारे हुए स्रोत-पाठों में प्रोग्राम से खोजे गए: पहले शब्दों के मेल से (319 सीधे मिले), फिर अक्षरों के मेल से, और बचे हुए लगभग बीस हाथ से। हर उद्धरण स्रोत में मिला; तीन में एक-एक शब्द सुधारा गया (review.md, खंड 2)। बाद में क-1.31 से क-1.34 के साथ जुड़े नए उद्धरण और DOI भी इसी तरह मिलाए गए; सब मिले। सभी DOI Crossref में मिलाए गए; स-1.284 का DOI लेख पर ही ग़लत छपा है, यहाँ सही दिया है।

**अपनी गणनाओं के प्रोग्राम.** दूसरे दौर की कई गणनाएँ [`../_working/build-01/calc/`](../_working/build-01/calc/) में रखी हैं और कोई भी उन्हें फिर चला सकता है: मुर्गों की लड़ाई के दाँव (`calc_gss.py`), आयतवृत्त की परिधि (`calc_ell.py`), चन्द्रमा की गति के नियम (`calc_gati.py`), भास्कर के श्लोक 39 और अपोलोनियस की रुकने वाली शर्त का मिलान (`calc_station.py`), घोड़े की चाल वाले पाँचों ग्रंथ (`calc_turaga.py`), कटपयादि के सभी उदाहरण (`calc_katapayadi.py`), 248 चन्द्रवाक्यों का OCR पाठ (`calc_candravakya.py`), 720 के भाजक (`calc_720.py`), गण्डव्यूह और चीनी अनुवाद की गिनती (`calc_gandavyuha.py`), खहर की गणना और खगुण के उदाहरण (`calc_khahara.py`) और श्लोक की मात्राएँ (`matra.py`)।

**संस्कृत संग्रह में जो ग्रंथ नहीं मिले** (इसलिए श्लोक छपे संस्करणों के OCR से लिए गए और `skt.py verify` उन्हें "not found" दिखाता है): केरल के ग्रंथ (तन्त्रसंग्रह, युक्तिदीपिका, नीलकण्ठ का भाष्य, परमेश्वर की लीलावती-टीका), खण्डखाद्यक, ध्यानग्रहोपदेशाध्याय, सिद्धान्तशिरोमणि, लघुभास्करीय, लघुमानस, महासिद्धान्त, गणितकौमुदी, गणितसारसंग्रह, त्रिशतिका, बुद्धिविलासिनी (गणेश दैवज्ञ), जयदेवच्छन्दस्, पिंगल का छन्दःसूत्र (हलायुध सहित), वृत्तजातिसमुच्चय, छन्दोऽनुशासन, सङ्गीतरत्नाकर, काव्यालङ्कार (रुद्रट, नमिसाधु की टीका समेत), हरविजय, मानसोल्लास, पादुकासहस्र, लघुभास्करीय पर शङ्करनारायण का विवरण, गोम्मटसार, वेदार्थदीपिका, वाक्यकरण और उसकी लघुप्रकाशिका, सद्रत्नमाला, गणितमञ्जरी, पाटीसार, "Vedic Mathematics" के सूत्र और श्लोक।
