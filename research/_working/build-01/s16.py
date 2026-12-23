import json
D='23-12-2026'
def inst(i,name,url,why,kya):
    return dict(id=i,head=name,prakar='संस्था (PROMPT.md खंड 6)',kahan=url,sthiti='देखा, नहीं मिला',
                kya=kya+' (जाँच की तिथि '+D+')',upyog='संस्था-जाँच, सभी मामले')
NET='साइट इस कंप्यूटर के नेटवर्क से नहीं खुली ("नेटवर्क की अनुमति नहीं", research/institutions.md); इसलिए इस क्षेत्र के किसी मामले पर यहाँ से कुछ नहीं लिया जा सका'
S=[
dict(id='स-1.152',head='भारत सरकार, शिक्षा मंत्रालय, Indian Knowledge Systems (IKS) Division',prakar='संस्था (PROMPT.md खंड 6)',kahan='https://iksindia.org',sthiti='देखा, नहीं मिला',
 kya='साइट खुली: मुख्य पृष्ठ, researchprojects.php, newresearchprojects.php और ikstextbooks.php पढ़े। गणित पर केवल एक विभाग का नाम मिला ("गणित-भौत-ज्यौतिष विभाग / Mathematical, Physical and Astronomical Sciences"); इस क्षेत्र के किसी मामले पर कोई लेख, परियोजना-रिपोर्ट या पाठ नहीं मिला (जाँच की तिथि 23-12-2026)',upyog='संस्था-जाँच, सभी मामले'),
inst('स-1.153','CSIR-NIScPR (पहले NISCAIR) और उसकी पत्रिकाओं का भंडार NOPR/NSDL','https://nopr.niscpr.res.in','',NET),
inst('स-1.154','CSIR, Traditional Knowledge Digital Library (TKDL)','https://www.tkdl.res.in','',NET),
inst('स-1.155','राष्ट्रीय पांडुलिपि मिशन (अब ज्ञान भारतम् मिशन)','https://namami.gov.in','',NET+'; केरल और गणितकौमुदी की पांडुलिपियों की सूची यहीं से मिल सकती थी'),
inst('स-1.156','शोधगंगा (INFLIBNET), भारतीय विश्वविद्यालयों के शोध प्रबंध','https://shodhganga.inflibnet.ac.in','',NET+'; एक शोध प्रबंध (बख्शाली पर, स-1.134) archive.org से मिला'),
inst('स-1.157','IIT खड़गपुर, Centre of Excellence for Indian Knowledge Systems','https://www.iitkgp.ac.in','',NET),
inst('स-1.158','IIT मद्रास, Centre for Indian Knowledge Systems','https://hss.iitm.ac.in','',NET),
inst('स-1.159','IIT गुवाहाटी, Centre for Indian Knowledge Systems','https://www.iitg.ac.in','',NET),
inst('स-1.160','Centre for Indian Knowledge Systems (CIKS), चेन्नई','https://ciks.org','',NET),
]
json.dump(S,open('s16.json','w'),ensure_ascii=False,indent=1)
print(len(S))
