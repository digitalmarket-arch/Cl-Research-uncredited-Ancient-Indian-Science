# Raja Sridharan, R. Sridharan, M. D. Srinivas, "Nārāyaṇa Paṇḍita's Enumeration of Combinations and Associated Representation of Numbers as Sums of Binomial Coefficients" IJHS 47.4 (2012) 607-631
file: S/lib/ijhs/Vol47_4_5_RSridhan.txt | पूरा पढ़ा
- वराहमिहिर बृहत्संहिता 76.20: 16 में से 4 = 1820; 76.22: मेरु जैसी तालिका + लोष्टक-प्रस्तार. अनुवाद 76.20: "In a collection of sixteen substances, the number of variations which arise when we choose four out of them is eighteen hundred and twenty."
- नियम: C(n,r) = C(n-1,r-1)+C(n-2,r-1)+...+C(r-1,r-1) (hockey-stick), भट्टोत्पल ने तालिका पूरी दी: 16,120,560,1820.
- लोष्टक-प्रस्तार (भट्टोत्पल ~950/967): "Start with all loṣṭakas placed sequentially in the extreme left. At each stage, starting from the right, move the first loṣṭaka which can be moved to the right by one step. Leave the loṣṭakas to the left as they are. If there are loṣṭakas to the right, bring them back sequentially next to the loṣṭaka which has been moved." 13,12,...,1=91; 78 → 169; 66→235; 55→290; 45→335; 36→371; 28,21,15,10,6,3,1=84→455; फिर 1365 → 1820. (लेख में एक जगह 1335/1355/1365 छपाई गड़बड़; सही 1820-455=1365.)
  => यह ठीक lexicographic क्रम है; आज Python itertools.combinations का यही एल्गोरिदम (अपनी जाँच बाकी).
- नारायण GK 13.92-93 (मूलक्रम-भेद-प्रस्तार), 13.94-99 लड्डुक-चालन (नीचे से; colex क्रम). C(8,3)=56 और C(9,6)=84 की पूरी सूचियाँ.
  "Subtract the number of movements … remainder when added to one gives the uddiṣṭa."
- हर संख्या k<C(n,r) = C(n_r,r)+...+C(n_j,j) एकमात्र (आज "combinatorial number system", combinadics; पाद-टिप्पणी 2 देखें). लेखक: भारतीय नष्ट-उद्दिष्ट से "naturally lead", पर ग्रंथ में सामान्य प्रमेय नहीं.
- शार्ङ्गदेव (लगभग 1250): n! क्रमचय का प्रस्तार, "the so-called factorial representation of integers" (देखें उनका 2010 का लेख; नहीं खुला).
उपयोग: क-1.07, क-1.09 ; प-1.20, 1.16, 1.18
