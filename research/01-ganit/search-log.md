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
| Kennedy, Rashed, Goldstine (इस्लामी अंतर्वेशन) | archive.org | नहीं खुले |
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
| katapaya, कटपयादि | INSA सूची, संस्कृत संग्रह | Smith-Karpinski (1184 का उदाहरण), युक्तिभाषा के वाक्य |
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
| Dickson History of the Theory of Numbers vol. 2, 3 | archive.org | खंड 2 (कुट्टक, इब्न अल-हैथम, वालिस 1657, यूलर 1753) और खंड 3 (रूपों का संयोजन) पढ़े (अंश) |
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

**`skt.py verify` का अंतिम परिणाम (23 दिसंबर 2026).** श्लोक-तालिका (66 श्लोक): 27 ठीक मिले; 9 में केवल संधि या पद-विच्छेद का अंतर (श-1.10, 1.13, 1.26, 1.28, 1.55, 1.57, 1.58, 1.65, 1.66; हर एक GRETIL या छपे संस्करण से हाथ से मिलाया); 30 संग्रह में नहीं मिले (29 नीचे लिखे ग्रंथों के, और श-1.62, जिसमें पाँच आधे श्लोक एक साथ हैं, GRETIL के पुराने पाठ से अक्षरशः)। दावों की तालिका (44): 18 ठीक, 4 संधि वाले, 22 नहीं मिले (उन्हीं ग्रंथों के, या चीनी पाठ, या जहाँ कोई मूल पाठ नहीं, जैसे द-1.18; द-1.27 में केवल आधा श्लोक है, जो श-1.45 में पूरा ठीक मिला)। इसी जाँच में कुट्टक वाले श्लोक (श-1.59, द-1.42) को छपे संस्करण के संधि वाले पाठ से बदला, और बाँस वाले श्लोक (श-1.66) के खाने से हमारा अपना नोट हटाया।

**संस्कृत संग्रह में जो ग्रंथ नहीं मिले** (इसलिए श्लोक छपे संस्करणों के OCR से लिए गए और `skt.py verify` उन्हें "not found" दिखाता है): बौधायन शुल्बसूत्र, केरल के ग्रंथ (तन्त्रसंग्रह, युक्तिदीपिका, नीलकण्ठ का भाष्य), खण्डखाद्यक, सिद्धान्तशिरोमणि, महासिद्धान्त, पाटीगणित, गणितकौमुदी, जयदेवच्छन्दस्।
