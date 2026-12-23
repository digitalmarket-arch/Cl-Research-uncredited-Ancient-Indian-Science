import json
L=[
{"id":"स-1.383",
 "head":"V. S. Narasimhan (अनु.), \"Tantrasamgraha of Nilakantha Somayaji\" (अंग्रेज़ी अनुवाद और टिप्पणी; भूमिका K. V. Sarma के साथ), Indian Journal of History of Science 33(1), Supplement, 1998, S1-S48",
 "prakar":"प्रकाशित अंग्रेज़ी अनुवाद (समीक्षित पत्रिका का परिशिष्ट)",
 "kahan":"https://insa.nic.in/writereaddata/UpLoadedFiles/IJHS/Vol33_1_8_Supplement.pdf",
 "sthiti":"अंश पढ़ा (भूमिका का काल वाला भाग, S3; अध्याय 1 का श्लोक 1, S26; अध्याय 2 के श्लोक 1-14, S32-S35)",
 "kya":"तन्त्रसंग्रह का काल उसी के अक्षरों से: आरंभ कलि-दिन 1680548, समाप्ति 1680553, दोनों 1500 में। अध्याय 2 में 24 ज्याओं की विधि: पहली ज्या 224′50″, और हर अगला अंतर पिछले अंतर में से ज्या का 233½वाँ भाग घटाकर। दो पास की ज्याओं के बीच का दूसरे क्रम वाला नियम (2.10-14) भी अनुवाद सहित।",
 "uddharan":"\"Dividing the first R sine by 233 1/2 and diminishing the result from the same, the second difference of the R Sines is obtained.\" (2.4, S33)",
 "upyog":"क-1.05, क-1.19, श-1.34, श-1.115, श-1.132"},
{"id":"स-1.384",
 "head":"नीलकण्ठ सोमयाजी, \"तन्त्रसंग्रह\", शङ्कर वारियर की लघुविवृति सहित, सं. सूरनाड कुञ्जन पिल्लै, Trivandrum Sanskrit Series 188, University of Kerala, 1958",
 "prakar":"मूल ग्रंथ (संस्कृत) और टीका, छपा संस्करण",
 "kahan":"https://archive.org/details/exxd-tantrasangraha-commentary-laghuvivrti-shankara-var ; दूसरी प्रति https://archive.org/details/tantrasangraha-commentary-laghuvivrti-shankara-variar-author-nilakantha-somasutv",
 "sthiti":"अंश पढ़ा (मूल 2.3-9 और उस पर लघुविवृति, पृ. 17-18; दो स्कैनों के OCR मिलाकर)",
 "kya":"ज्या-सारणी के नियम का पाठ 1977 के संस्करण जैसा ही। शिष्य शङ्कर वारियर टीका में सुधार बताते हैं: चाप और ज्या का अंतर 10 विकला मोटे हिसाब से है, ठीक 9 विकला 38 तत्परा है, और इसलिए ठीक भाजक 233½ नहीं, 233 कला 32 विकला है। (आज का मान 233 कला 31.6 विकला।)",
 "uddharan":"\"भागहारोऽपि न तत्र सार्धदेवाश्वितुल्यः । अपि तु द्वात्रिंशद्विलिप्ताधिकदेवाश्वितुल्य इति ।\" (पृ. 17)",
 "upyog":"क-1.19, श-1.132"}
]
json.dump(L,open('s54.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
