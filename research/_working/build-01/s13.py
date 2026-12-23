import json
IA='https://archive.org/details/'
S=[
dict(id='स-1.143',head='Bibhutibhusan Datta, "The Science of the Sulba: A Study in Early Hindu Geometry", University of Calcutta, 1932',prakar='शोध ग्रंथ',kahan=IA+'in.ernet.dli.2015.62092',sthiti='अंश पढ़ा (कर्ण-प्रमेय का अध्याय पृ. 104-106; √2 की अपरिमेयता और "सविशेष" का अर्थ, पृ. 195-202)',
 kya='बौधायन के कर्ण-नियम का अनुवाद; कपर्दिस्वामी और करविन्दस्वामी की टीकाओं का अंग्रेज़ी अनुवाद (577² और 2 × 408² में 1 का अंतर); लेखक का मत कि टीकाकार इसे "थोड़ा अधिक" वाला अनुमान मानते थे।',
 uddharan='"no really trustworthy evidence exists that it was actually discovered by him" (पाइथागोरस के बारे में)',upyog='ख-1.01'),
dict(id='स-1.144',head='बौधायन शुल्बसूत्र, टीका सहित, सं. विभूतिभूषण भट्टाचार्य, सम्पूर्णानन्द संस्कृत विश्वविद्यालय, वाराणसी, 1979',prakar='मूल संस्कृत ग्रंथ (मुद्रित संस्करण, OCR पाठ)',kahan=IA+'lbof-baudhayana-sulba-sutram-by-bodhayanacarya-edited-b',sthiti='अंश पढ़ा (अध्याय 1, सूत्र 35-50 और टीका; OCR में सूत्र 1.37 के बीच के शब्द टूटे, पन्ने की छवि नहीं खुली)',
 kya='आयत के कर्ण वाला सूत्र (इस संस्करण में 1.37) और √2 वाला सूत्र (1.50, "सविशेष"); टीका आयत के कर्ण का अर्थ खोलती है।',
 upyog='ख-1.01'),
dict(id='स-1.145',head='S. G. Dani, "Cognition of the circle in ancient India", arXiv:1703.09645, 2017',prakar='शोध लेख (प्रीप्रिंट)',kahan='https://arxiv.org/abs/1703.09645',sthiti='पूरा पढ़ा',
 kya='शुल्ब के √2 मान (1.4142157) की बेबीलोनी मान (1.4142129, लगभग हज़ार साल पहले) से तुलना और दोनों में "organic link" न होने का तर्क; आर्यभट का 3.1416 और 384 भुजाओं वाला बहुभुज (गणेश की टीका); माधव का 11 अंकों वाला मान।',
 uddharan='"rule out any organic link between the values"',upyog='ख-1.01, ख-1.02'),
dict(id='स-1.146',head='S. G. Dani, "Kātyāyana Śulvasūtra: Some Observations", arXiv:2006.10285, 2020',prakar='शोध लेख (प्रीप्रिंट)',kahan='https://arxiv.org/abs/2006.10285',sthiti='अंश पढ़ा (पृ. 1-8)',
 kya='शुल्बसूत्रों की तिथियाँ (Kashikar: बौधायन 800-500 ई.पू., आपस्तम्ब 650-300 ई.पू., कात्यायन 300 ई.पू.-400 ई.) और यह कि सब तिथियाँ अटकल हैं; टीकाकारों की तिथि भी तय नहीं; बौधायन के पाँच मूल त्रिक; कथन आयत के लिए है, समकोण त्रिभुज के लिए नहीं।',
 uddharan='"all dates seem to be quite speculative"',upyog='ख-1.01'),
dict(id='स-1.147',head='T. A. Sarasvati Amma, "Geometry in Ancient and Medieval India", Motilal Banarsidass, दिल्ली, 1979 (दूसरा सं. 1999)',prakar='शोध ग्रंथ',kahan=IA+'geometry-in-ancient-and-medieval-india-t.-a.-sarasvati-amma',sthiti='अंश पढ़ा (अध्याय 2: शुल्बसूत्रों की तिथि, समकोण त्रिभुज और √2)',
 kya='तिथि पर Keith और Bühler के मत, लेखिका का अनुमान "c. 800 b.c."; आपस्तम्ब 1.4 का अंग्रेज़ी अनुवाद; शुल्ब के त्रिक और √2 का "सविशेष" नियम।',
 upyog='ख-1.01'),
]
json.dump(S,open('s13.json','w'),ensure_ascii=False,indent=1)
