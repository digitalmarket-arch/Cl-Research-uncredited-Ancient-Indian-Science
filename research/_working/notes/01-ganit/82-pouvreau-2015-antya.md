# David Pouvreau, "Sur l'accélération de la convergence de la « série de Mādhava-Leibniz »", Quadrature n° 97 (2015) 17-25; arXiv:2104.00522
https://arxiv.org/abs/2104.00522 (S/lib/arxiv/2104.00522.txt) | अंश पढ़ा (सार, खंड 2-4, पृ. 3-13) | फ्रांसीसी, शिक्षकों की पत्रिका का लेख
- शङ्कर वारियर (युक्तिदीपिका) के तीन सुधार R(1)=1/4n, R(2)=n/(4n²+1), R(3)=(n²+1)/((4n²+5)n), फ्रांसीसी अनुवाद सहित (Rajagopal-Rangachari और Gupta 1992 के आधार पर).
- शेष ρn = ∫0^1 x^(2n)/(1+x²) dx; ρn + ρn+1 = 1/(2n+1) (समीकरण 2) से अनंत भिन्न ρn = (1/2)/(2n + 1²/(2n + 2²/(2n + …))) निकालते हैं; केरल के सुधार उसके पहले अभिसारी.
- n=1 पर बना भिन्न ब्राउंकर (William Brouncker) के 1655 वाले भिन्न जैसा: "énoncée sans justification par William Brouncker au moins un siècle plus tard, en 1655".
- खंड 3: युक्तिदीपिका की तेज़ श्रेणियाँ π = 3 + 4Σ(−1)^(p−1)/((2p+1)³ − (2p+1)) और π = 16Σ(−1)^p/((2p+1)^5 + 4(2p+1)) को "l'évaluation asymptotique des restes" से निकालने की सामान्य विधि (Proposition 2). "Śāṇkara Vāriyar ne les justifia pas (aucun auteur indien de l'époque ne le fit d'ailleurs)" (यह युक्तिभाषा 6.8-6.9 की युक्ति से मेल नहीं खाता; युक्तिभाषा में स्थौल्य की गणना है).
- पहली तेज़ श्रेणी = लाइब्निज़ श्रेणी पर "delta-2 d'Aitken" (मैंने fractions से जाँचा: A_n = T_(n−1), 12 में से 12 बराबर; work01/prog/aitken.py).
- त्रुटि की सीमा क्रमशः 1/2n³, 1/2n⁵, 9/8n⁷ के क्रम की.
- Euler संख्याओं या बोर्वाइन (1989) का नाम नहीं.

# युक्तिभाषा 6.8-6.10 (स-1.61) और संपादकों की टिप्पणी (पृ. 205-207)
- 6.8: "Corrections should be instituted in such a manner that the above equality occurs." (पिछला सुधार + अगला सुधार = बीच की विषम संख्या वाला पद); पहले सुधार (भाजक 4n) का स्थौल्य = 4D/(p³ − p); दूसरे (n/(4n²+1)) का = 4/(p⁵ + 4p); कौड़ियों से बहुपद के गुणांक, ब्राह्मस्फुटसिद्धान्त 18.33 और लीलावती 30 के नियम.
- 6.10: तीसरा सुधार केवल श्लोक के रूप में (अन्ते समसंख्यादलवर्गः सैको गुणः…), युक्ति नहीं.
- संपादक (K. Ramasubramanian, IIT बंबई; M. D. Srinivas, Centre for Policy Studies, चेन्नई; M. S. Sriram, मद्रास विश्वविद्यालय): तीसरे सुधार का स्थौल्य विषम संख्या की सातवीं घात के उलटे अनुपात में; "successive optimal correction terms are indeed successive convergents of a continued fraction"; n = 50 तक ले जाने पर π के 11 दशमलव.

# J. M. Borwein, P. B. Borwein, K. Dilcher, "Pi, Euler Numbers, and Asymptotic Expansions", American Mathematical Monthly 96(8) (1989) 681-687, doi 10.1080/00029890.1989.11972263
नहीं खुला (केवल Crossref का रिकॉर्ड; लेख archive.org पर नहीं मिला, लेखक की प्रति वाला host यहाँ से नहीं खुलता). इसलिए आधुनिक श्रेणी मैंने स्वयं निकाली: ρn = ∫0^∞ e^(−2nt)/(2 cosh t) dt और sech t = Σ E_k t^k/k! से ρn ~ (1/2) Σ E_2k/(2n)^(2k+1) = 1/4n − 1/16n³ + 5/64n⁵ − 61/256n⁷ + … (work01/prog/antya.py, संख्यात्मक जाँच सहित).
उपयोग: ख-1.05
