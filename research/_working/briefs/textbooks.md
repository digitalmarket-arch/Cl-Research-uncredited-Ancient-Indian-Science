# What textbooks teach today: a library for the part "आज क्या पढ़ाया जाता है"

Two sets are on disk. Open the passage yourself before you cite it, read a few lines on both sides, and cite book, edition or year, chapter or section title. A textbook proves only what is taught, never that it is true.

**OpenStax** (free American college textbooks, used world-wide; text taken from the publisher's own public repositories): `S/lib/textbooks/openstax-NAME.txt`. NAME = astronomy-2e, calculus-volume-1/2/3, chemistry-2e, chemistry-atoms-first-2e, college-physics-2e, contemporary-mathematics, introduction-anthropology, introduction-philosophy-2e, microbiology, psychology-2e, world-history-volume-1/2. Each `#### SECTION:` line gives the section title and the file in the repository; the first line of each file gives the repository, the commit and the public page (https://openstax.org/details/books/…). In sources.md write "कहाँ खुला: https://github.com/openstax/… , file modules/…/index.cnxml".
**NCERT** (India): `S/lib/ia/ncert-CODE.txt`, public page https://archive.org/details/ncert-CODE. These are scans of the 2020-21 printing (the page foot says so); newer printings can differ, say that. Codes: kemh1, lemh1 (maths 11, 12), femh1, gemh1, hemh1, iemh1, jemh1 (maths 6-10), keph1, keph2 (physics 11), kech1, kech2, lech1, lech2 (chemistry 11, 12), kebo1, lebo1 (biology 11, 12), kepy1, lepy1 (psychology 11, 12), lehs1, lehs2, lehs3 (Indian history 12), kehs1 (world history 11), fess1, gess1, hess2 (history 6, 7, 8), fesc1, gesc1, hesc1, iesc1 (science 6-9), kegy1, kegy2 (geography 11), keac1 (accountancy 11), iess1 (geography 9), jess3 (history 10). `bio_ncert_g11edi2025`, `bio_ncert_g12edi2025` = biology 2025-26.
Search all at once: `python3 S/tools/lib.py grep REGEX` for NCERT, `grep -n -i -E REGEX S/lib/textbooks/*.txt` for OpenStax.
If a topic is in none of these books, that is a finding too: "देखी गई पाठ्यपुस्तकों में इसका उल्लेख नहीं मिला", with the list of books searched.

## Passages the coordinator has seen (file, line, what it says)
**Field 1**
- openstax-calculus-volume-2 line 8332: the series for π "was discovered by Gregory and Leibniz in the late 1600s". No word about India.
- openstax-contemporary-mathematics line 121, 3606, 3627: "Early forms of the numerals … began in India"; Aryabhata "is credited with the place value notation"; Brahmagupta "introduced the symbol for 0" (is that exact? he gave rules for शून्य, no symbol is described). Line 3382 Fibonacci, line 15702 Pascal, both without India.
- ncert-kemh1 line 5522-5545: "The study of trigonometry was first started in India", the Greek approach "was so clumsy that when the Indian approach became known, it was immediately adopted throughout the world" (exaggeration to test: Hipparchus and Ptolemy came first with chords). Line 10570-10590: सुश्रुत "in the 6th century B.C." and 63 combinations; Mahavira "perhaps the world's first".

**Field 2**
- **ncert-keph1 line 23205-23222: the "heliocentric" model "was already mentioned by Aryabhatta (5 century A.D.) in his treatise"**. Test it against the आर्यभटीय itself: rotation of the Earth is there, is a Sun-centred model there?
- ncert-hesc1 line 19085-19137: Aryabhata: the Earth "rotates on its own axis", sidereal day "23 hours, 56 minutes and 4.1 seconds", distance of the Moon "very close to the known value today". Compute each from the text.
- ncert-fess1 line 1904: Aryabhata, day and night by rotation, eclipses.
- openstax-astronomy-2e: Indian astronomy does not occur at all (searched India, Hindu). Line 438 Aristarchus, 456-462 Hipparchus and precession, 536-544 Copernicus, 1159 rotation "since the seventeenth century".

**Field 3**
- **openstax-microbiology line 9862-9864 (section on variolation and vaccination): variolation "appears to have originated in the 10th century in China" and then "spread to other regions, including India, Africa, and Europe"**; line 2665; line 9866 Jenner 1796; line 237 al-Razi built also on "Chinese and Indian medicine".
- ncert-hesc1 line 1822: Jenner "discovered the vaccine for small-pox in 1798". ncert-iesc1 line 19056 ff. immunity after smallpox.
- ncert-lebo1 line 11616-11626: Ayurveda and Hippocrates share the humour theory, "arrived at by pure reflective thought".
- Rhinoplasty, Sushruta and cataract surgery: not in the OpenStax books on disk; of the NCERT books see kech1 line 178, 300.

**Field 4**
- openstax-psychology-2e line 2092-2100: meditation has "roots in religious practices", picture of the Buddha, no word of योगसूत्र; Mindfulness, blood pressure, limits of the data. Line 2082-2090 hypnosis.
- ncert-lepy1 line 7047-7053 ("yogic method of meditation"), line 11540-11595 (योगसूत्र, विपश्यना, सुदर्शन क्रिया, कुण्डलिनी with claims about depression, addiction and sleep: check the trials behind them).

**Field 5**
- openstax-chemistry-2e line 218, 1010: atoms "attributed to the Greek philosophers Leucippus and Democritus". openstax-college-physics-2e line 22367: "There is some evidence that philosophers in both India and China made similar speculations, at about the same time".
- **openstax-introduction-philosophy-2e line 1818-1823: an Indian atomic model "in the sixth century BCE by a philosopher named Acharya Kanad", with the legend of the rice grains; and द्व्यणुक, त्र्यणुक**. Test the date and the legend (scholars date the वैशेषिक सूत्र much later; who told the rice story first?).
- openstax-chemistry-2e line 13442-13444: zinc by distillation, no history.
- **ncert-kech1 line 112-330 (new historical section)**: "Chakrapani discovered mercury sulphide. The credit for inventing soap also goes to him"; चरक knew "sulphuric acid, nitric acid"; रसार्णव "metals could be identified by flame colour"; "Rasopanishada describes the preparation of gunpowder"; कणाद "born in 600 BCE"; चरक and "nanotechnology". Each is a claim to test in the texts.
- **ncert-lech1 line 14680-14790**: "Quintus Curtius, records that one of the gifts Porus of Taxila (326 BCE) gave to Alexander … some two-and-a-half tons of Wootz steel" (wrong giver; the Latin says envoys of two nations and *ferrum candidum*, see the end of your brief); Faraday; the iron pillar "no sign of corrosion".

**Field 6**
- openstax-introduction-philosophy-2e line 1344: Aristotle's logic is "the earliest formal systematized account of inference we know of"; line 838-862 दर्शन, न्याय. Panini is not in the OpenStax anthropology, philosophy or psychology books (searched Panini, Sanskrit grammar).
- ncert-fess1 line 5954-5960: पाणिनि used the sounds "to create formulae like those found in Algebra … (around 3000 of them!)" (count the सूत्र). ncert-lehs1 line 7095.

**Field 7**
- **ncert-keph1 line 10797-10822, box "Ideas on Motion in Ancient Indian Science"**: नोदन, अभिघात, संस्कार, वेग; "The notion of (vega) in the Vaisesika theory of motion perhaps comes closest to the concept of inertia"; भास्कर 1150 on instantaneous motion (तात्कालिकी गति). So in India the credit for वेग is taught. See the dossier in brief 07.
- ncert-keac1 line 193-216: accounting: कौटिल्य; Pacioli 1494 "is considered as the first book on double entry", but he "did not claim that he was the inventor".
- openstax-world-history-volume-1 line 734-790 (Indus towns), line 1931 (monsoon trade); volume-2 line 312 (Gujarat), 354 (Vasco da Gama, no pilot named). ncert-gess1 line 6596-6625 (Vasco da Gama, no pilot named); ncert-fess1 line 7938-7946 (sailors used the monsoon winds, nobody named).
- openstax-microbiology line 1541 (nitrogen fixing in legumes, no history).
