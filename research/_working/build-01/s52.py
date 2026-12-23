import json
L="https://archive.org/details/encyclopedia-of-the-history-of-arabic-science-volume-1"
BK=', R. Rashed (सं.), "Encyclopedia of the History of Arabic Science", '
PG="पृष्ठ-संख्या इसी इलेक्ट्रॉनिक संस्करण की है; काग़ज़ वाली पुस्तक में गिनती खंड 1 से आगे चलती है।"
D=[
{"id":"स-1.377",
 "head":'Roshdi Rashed, "Infinitesimal determinations, quadrature of lunules and isoperimetric problems"'+BK+'खंड 2, अध्याय 13, पृ. 85-113, Routledge, London, 1996 (इलेक्ट्रॉनिक संस्करण)',
 "prakar":"विद्वत् अध्याय (अरबी मूल ग्रंथों के संपादक का)",
 "kahan":L+" (तीनों खंड एक ही जगह)",
 "sthiti":"पूरा पढ़ा (अध्याय 13, टिप्पणियों सहित)",
 "kya":'साबित इब्न क़ुर्रा (मृत्यु 901) ने ellipse का क्षेत्रफल πab सिद्ध किया (पृ. 92); परिधि का कोई नियम इस अध्याय में नहीं आता। बनू मूसा (नौवीं शताब्दी) ने वृत्त का क्षेत्रफल त्रिज्या गुणा आधी परिधि सिद्ध किया (पृ. 86-87)। इब्न अल-हैसम (मृत्यु 1040 के बाद) ने लगातार संख्याओं की किसी भी पूरी घात का जोड़ निकाला और उससे ठोस आकृतियों के घनफल (पृ. 94-98)। '+PG,
 "uddharan":'"the area of an ellipse is equal to the area of the circle whose semi-diameter squared is equal to the product of one of the two axes of this ellipse by the other" (साबित के शब्दों का अनुवाद, पृ. 92)',
 "upyog":"क-1.28, क-1.03"},
]
json.dump(D,open('s52.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
