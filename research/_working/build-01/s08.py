import json
IA='https://archive.org/details/'
INSA='https://insa.nic.in/writereaddata/UpLoadedFiles/IJHS/'
S=[
dict(id='स-1.79',head='NCERT, "Mathematics", कक्षा 12, भाग 1',prakar='पाठ्यपुस्तक',kahan=IA+'ncert-lemh1',
 sthiti='अंश पढ़ा (अध्याय 2 के अंत का "Historical Note", छपा पृष्ठ 54; पूरी फ़ाइल में माधव, नीलकण्ठ, Yuktibhasa शब्दों की खोज)',
 kya='युक्तिभाषा का नाम केवल sin(A+B) की उपपत्ति के लिए है; उसकी अनंत श्रेणियों की बात नहीं। माधव और नीलकण्ठ के नाम पुस्तक में नहीं मिले।',
 uddharan='"A sixteenth century Malayalam work Yuktibhasa … contains a proof for the expansion of sin (A + B)."',upyog='क-1.03'),
dict(id='स-1.80',head='S. N. Sen, "Scientific Works in Sanskrit, Translated into Foreign Languages and Vice-versa in the 18th and 19th Century A.D.", Indian Journal of History of Science 7(1), 1972, 44-70',
 prakar='शोध पत्र (समीक्षित)',kahan=INSA+'Vol07_1_5_SNSen.pdf',sthiti='पूरा पढ़ा',
 kya='लेख पृ. 44-57 पूरा पढ़ा; पीछे की ग्रंथ-तालिका OCR में पढ़ने योग्य नहीं थी। 8वीं शताब्दी के अरबी अनुवाद, अल-ख़्वारिज़्मी से अडेलार्ड तक की कड़ी; मध्यकाल के उत्तरार्ध में संपर्क का टूटना; 1687 में ला लूबेर की लाई पहली खगोल-पांडुलिपि; मलाबार के हांक्सलेडेन का 1699 का अप्रकाशित संस्कृत व्याकरण।',
 uddharan='"During later medieval periods such contacts ceased, and cases of such activities also became few and far between."',upyog='क-1.02, क-1.03'),
dict(id='स-1.81',head='C. K. Raju, "Cultural Foundations of Mathematics: The Nature of Mathematical Proof and the Transmission of the Calculus from India to Europe in the 16th c. CE", Pearson Longman, 2007',
 prakar='पुस्तक',kahan=IA+'culturalfoundati0000raju',sthiti='नहीं खुला',
 kya='केवल सूची का पन्ना खुला, पुस्तक का पाठ नहीं। इसका तर्क हमने समीक्षा [स-1.70] से जाना; इस पर कोई निष्कर्ष नहीं टिका है।',upyog='क-1.03'),
dict(id='स-1.82',head='V. J. Katz, "Ideas of Calculus in Islam and India", Mathematics Magazine 68(3), 1995, 163-174',
 prakar='शोध पत्र (समीक्षित)',kahan='https://doi.org/10.1080/0025570x.1995.11996307',sthiti='नहीं खुला',
 kya='इब्न अल-हैसम के घात-योग और केरल की तुलना पर मानक लेख। खुली प्रति नहीं मिली; पढ़ने योग्य स्रोतों की सूची में रखा गया है।',upyog='क-1.03'),
dict(id='स-1.83',head='H. Suter, "Die Abhandlung über die Ausmessung des Paraboloides von el-Ḥasan b. el-Ḥasan b. el-Haitham", Bibliotheca Mathematica (3) 12, 1911-12',
 prakar='मूल अरबी ग्रंथ का जर्मन अनुवाद',kahan='archive.org पर शीर्षक और पत्रिका से खोजा',sthiti='नहीं खुला',
 kya='घातों के जोड़ का इब्न अल-हैसम वाला नियम इसी में है। हम तक केवल बाद के तीन लेखों [स-1.56, स-1.74, स-1.78] से पहुँचा।',upyog='क-1.03'),
]
json.dump(S,open('s08.json','w'),ensure_ascii=False,indent=1)
