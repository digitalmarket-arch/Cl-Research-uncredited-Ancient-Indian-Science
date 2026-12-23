# Dossier for field 2: was the sky of 3102 BC observed? When were the Indian planetary numbers really fixed? (lead 13)

Written by the coordinator, 23 Dec 2026, 06:10-07:10 UTC. **प्रमाण पंजीकरण से पहले देखा गया**: everything here was seen before the hypotheses of field 2 are registered. Mark the rows that use it. Open each place again yourself; the line numbers are those of the raw text files in `S/lib/ia/` or `S/lib/ijhs/`.
Programs (run each with `$S/venv/bin/python $S/tools/NAME`): `saturn_kali2.py` (yearly motions), `saturn_kali3.py` (Aryabhata, सूर्यसिद्धान्त, Brahmagupta against the real sky), `saturn_kali4.py` (Ptolemy, same test), `saturn_kali5.py` (Nilakantha), `saturn_kali6.py` (3102 BC). Theory: mean elements of Meeus and VSOP87 as given in the package PyMeeus; Moon and Sun from Meeus; ΔT = −20 + 32u² seconds. VSOP87 is good for Jupiter and Saturn only within about 2000 years of today, so for 3102 BC only mean elements were used, without the long inequality. All planets are compared **relative to the mean Sun**, as Bentley, Whitney and Billard did, because the Indian Sun has its own small error.

## Why this makes several good cases
1. **धारा ख / myth:** "the Indian tables rest on observations made in 3102 BC" (Bailly 1787, Playfair 1790; in a new form in a peer-reviewed paper of 2025). The numbers say no.
2. **धारा क, प्रयोग:** Aryabhata's numbers fit the real sky of about 509, not Ptolemy's numbers carried forward: strong evidence of fresh observation in India about 500. Known since Billard 1971; disputed by Pingree. Little told outside the special literature.
3. **धारा क:** परमेश्वर (1431) and नीलकण्ठ (about 1500) corrected the numbers again **and gave up the belief that the planets were together at the start of कलि**, with the distances in degrees. In Europe this critique carries the names of Laplace, Bentley and Whitney (1796-1860). Noted for परमेश्वर by K. Chandra Hari in 2003 (see E); the comparison with the real sky may be new.

## A. What was claimed in Europe
- **Bailly 1787**, *Traité de l'astronomie indienne et orientale*, `b28773573` 15195-15300 (p. 175-176): the Indian yearly motion of Saturn is about 23″ too small; Laplace told him that Saturn's motion can seem 21″ slower or faster in a period of 877 years; Bailly holds the Indian numbers to be independent of Ptolemy ("un caractère d'originalité") and very old.
- **Playfair**, *Remarks on the Astronomy of the Brahmins*, Trans. Roy. Soc. Edinburgh 2 (1790), §41-42, p. 168-169, `transactionsofro02murr` 12255-12330: quotes a letter of Laplace in the *Journal des Savans*: in 3102 BC the apparent yearly motion of Saturn was 12°13′14″, and the Indian tables have 12°13′13″; Jupiter 30°20′42″, "precisely as in the Indian astronomy". The journal itself was not found.
- **Laplace**, *Exposition du système du monde*: 1796 `bnf-bpt6k1050382f` 3120-3185; 1799 `b28760165` 8913; 1808 `india.history.resource.100031` 8617; 1813 `expositiondusys01laplgoog` 9328; 1824 `expositiondusys00lapl` 8596-8635: Saturn was slowest and Jupiter fastest about 1560; the Indians fixed their numbers in such a phase; the epochs 3102 BC and 1491 CE nearly fit this. But his general judgement goes **against** Bailly (1796 lines 10107-10200; 1799 12496-12556; 1808 14146-14210; 1824 13443-13512): the general conjunction of 3102 BC was **invented** as a common starting point; from 1799 on he adds that the Indian Moon is faster than Ptolemy's, so the tables are later than Ptolemy; and yet "Lorsque les Grecs et les Arabes commencèrent à se livrer aux sciences, ils allèrent en puiser chez eux, les premiers élémens."
- **A translator's slip:** Brennand 1896, `hinduastronomy00brenuoft` 15690-15760, gives "1491 before the Christian Era". The French has only "l'autre à 1491": it is 1491 **CE**, the epoch of the Krishnapuram tables (Playfair, line 13262). Such slips made the tables look older.
- **Bentley 1825**, *A Historical View of the Hindu Astronomy*, `ahistoricalview00bentgoog` 7356 and following, 9318-9330: errors of the सूर्यसिद्धान्त relative to the Sun shrink from up to 33° in 3102 BC and vanish about 1000; his mean date is 1091 CE. (He was hostile to India and wrong in other places; his method is sound.)
- **Burgess and Whitney 1860**, `bub_gb_AhXKVWQ_1ZsC`: text on the epoch 2505-2530; table and criticism of Bentley 2835-3130; own table 6788-6860. Their explanation (line 3006-3010, about Mercury) is the key to everything: a planet that was really behind its assumed place at the epoch has to be given a slower motion than the true one. **So the tables carry the mark of 3102 BC because they were made to start there, not because somebody looked at the sky then.** Whitney also says (31562 and following) that Bentley must be used "with the extremest caution".
- **Delambre 1817**, `india.history.resource.37655` 20118-20140, 20238-20250, 20310-20330, 24020-24036: criticism.

## B. The numbers Laplace and Playfair used are those of the सूर्यसिद्धान्त (recomputed, exact)
Saturn 146,568 and Jupiter 364,220 revolutions in 4,320,000 years of 1,577,917,828 days, for 365 days, plus the Indian precession of 54″ a year: **12°13′13.2″ and 30°20′42.6″**. So the comparison also depends on the Indian precession, which is about 4″ a year too fast.

## C. The slow phase of Saturn comes back every 880 years or so; 3102 BC is not special
Real yearly motion (365 days) with the long inequality, from VSOP87:

| year | Saturn | Jupiter |
|---|---|---|
| −300 | 12°13′15.4″ | 30°20′39.9″ |
| **600 CE** | **12°13′15.4″** | **30°20′40.0″** |
| 1000 | 12°13′52.2″ | 30°20′25.0″ |
| 1500-1600 | 12°13′17.9″ | 30°20′39.4″ |
| Indian | 12°13′13.2″ | 30°20′42.6″ |

The match that was held to prove 3102 BC is just as good for **about 600 CE**, the age of the texts themselves. (Laplace knew the return of the phase; he named 1491 too.)

## D. Positions, the stronger test
**Kali epoch, 18 February 3102 BC, degrees ahead (+) of or behind (−) the mean Sun:**

| | Moon | Mars | Mercury | Jupiter | Venus | Saturn |
|---|---|---|---|---|---|---|
| real sky (my computation) | +9.4 | −12.2 | −29.7 | +15.5 | +33.8 | −20.6 |
| Aryabhata, सूर्यसिद्धान्त | 0 | 0 | 0 | 0 | 0 | 0 |
| Brahmagupta 628 | 0 | −0.9 | −2.6 | −0.5 | −1.3 | −1.2 |
| **तन्त्रसंग्रह 1.35-38, about 1500** | +4.8 | **−12.2** | −0.6 | **+12.2** | **+36.2** | −12.7 |

The planets were spread over 63°, no conjunction in one point. (The Moon's value hangs on the slowing of the Earth's rotation, uncertain by some degrees. Bentley's own table has nearly the same sizes: 33°, 33°, 12°, 17°, 21°.)

**21 March 499, noon at Ujjain (Kali 3600), text minus real sky, degrees, relative to the Sun:**

| | Moon | Mars | Mercury | Jupiter | Venus | Saturn | root mean square without Mercury |
|---|---|---|---|---|---|---|---|
| **Aryabhata** | −0.09 | +0.05 | +2.34 | +0.05 | −0.07 | −0.02 | **0.06** |
| Brahmagupta's numbers | −0.23 | +0.07 | −3.84 | −0.54 | −0.38 | −1.09 | 0.58 |
| सूर्यसिद्धान्त as printed today | −0.38 | +2.46 | +14.3 | −1.13 | −3.68 | +1.20 | 2.12 |
| Ptolemy carried forward to 499 | +0.06 | +0.05 | −2.79 | +1.06 | −2.53 | −0.43 | 1.24 |
| Ptolemy in his own time, 137 | +0.09 | −0.02 | +1.14 | +0.17 | −0.89 | −0.12 | 0.41 |

Year of the best fit without Mercury: **Aryabhata 509** (0.05°), Brahmagupta 539 (0.54°), the सूर्यसिद्धान्त of today 969 (0.58°), Ptolemy about 40 (0.26°). With all six: Aryabhata 619 (0.73°), Ptolemy 170 (0.56°).
Single bodies in Aryabhata: Moon 560, Mars 520, Jupiter 480, Venus 510, Saturn 490; Mercury 790.
Bentley's years for the सूर्यसिद्धान्त: Venus 939, Jupiter 906, Saturn 887, Moon 1097, Mars 1458; mine: Venus 950, Jupiter 910, Saturn 970, Moon 1145. So the सूर्यसिद्धान्त we read was corrected about 900-1100, as Whitney concluded.
**Be fair:** Ptolemy's Mercury is better than Aryabhata's, and his numbers are 360 years older. Ptolemy's Sun itself is 1.1° off (known).

**A caution that belongs in the report (coordinator's own remark; look for it in Billard and his critics):** if all planets must start together at Kali 0 and make whole numbers of turns, their places at Kali 3600 can only be multiples of 1.2°. Even perfect observers would then miss by 0.35° on average. A fit of 0.06° for five bodies happens by luck about once in 1800 trials (`_chance_grid.py`). So the closeness is partly luck, or there is a reason we do not know. The conclusion "fixed near 500 by new observations" does not need the 0.06°: 1° would do, since Ptolemy's numbers miss by 2.5° in Venus and Mercury.

## E. नीलकण्ठ, about 1500: corrected by observation, and no conjunction at the start of कलि
Edition: K. V. Sarma 1977, `tantrasangrahanilakanthasomyajiyuktidipikalaghuvrittiofsankarasarmak.v.vishveshv` (bad OCR: check each word).
- Numbers of turns (commentary verses 67-72, lines 6375-6420; days line 6390), read by the coordinator from the number words: Moon 57,753,320 · Mars 2,296,864 · Mercury 17,937,048 · Jupiter 364,180 · Venus 7,022,268 · Saturn 146,612 · days 1,577,917,500. Same as table 3 of Narayanan 2025.
- Places at the start of कलि, तन्त्रसंग्रह 1.35-38 (lines 10098-10128): Moon +4°45′46″ · Mars 11 signs 17°47′ · Mercury −36′ · Jupiter +12°10′ · Venus 1 sign 6°13′ · Saturn 11 signs 17°20′.
- शङ्कर's commentary, verse 784 (lines 10146-10147): "कल्यादौ न निरंशत्वं भगणादेर्द्युचारिणाम् । गतिभेदात्तु दृक्सिद्धास्तत्रैषां स्युर्ध्रुवास्ततः ॥": at the start of कलि the planets had **not** come out even; because the motions differ (from the older ones), their constants there are got **by observation** (दृक्सिद्ध). Coordinator's rendering: check with a second translation. Verse 80 (line 6474): "दृक्संवादविशुद्धासौ गृह्यते गोलवित्तमैः".
- **English translation** (second witness for the numbers): V. S. Narasimhan, IJHS 33(1) 1998 Supplement, p. S30-S31, `Vol33_1_8_Supplement` 1428-1445: "The Zero-positions of Planets at the beginning of Kali", the same values; Sanskrit text again at 760-800.
- **Already said by a scholar (credit!):** K. Chandra Hari 2003, "Eclipse observations of Paramesvara", IJHS 38(1), p. 55-56, `Vol38_1_4_KCHari` 555-585: "Perhaps, Paramesvara is the first astronomer of the Aryabhatan tradition of Kerala, who has postulated zero correction for the planets at the beginning of Kaliyuga", with his values from the दृग्गणित (1431): Moon +3°15′2″, Jupiter −2°59′, Venus −4°, Saturn +4°8′ and others; he "could disregard the traditional belief of zero mean longitudes at Yugadi only because of his scientific outlook and the knowledge he had gained … through observations of the sky". So the *idea* is परमेश्वर's (1431) and the *remark* is Hari's. Possibly new here: the comparison of नीलकण्ठ's much larger constants with the real sky of 3102 BC, and the link with the European debate of 1787-1860.
- Test in 1500: Moon −0.04°, Mars −0.12°, Jupiter −0.35°, Venus −0.60°, Saturn +0.53°, **Mercury +4.3°**; without Mercury 0.39°. Aryabhata's numbers, a thousand years old by then, miss by 1.3 (Moon), 3.2 (Mars), 4.4 (Jupiter), 9.2 (Venus), 5.2 (Saturn), 5.8 (Mercury). So most of the correction can only come from new observations (परमेश्वर's दृग्गणित 1431 stands between: not tested, its text is not in the library).
- Limits: Mercury is wrong by 4.3° in 1500 and by 29° in 3102 BC. The best year of the set is about 1340 (0.27°), flat between 1300 and 1500: it does not date the observation closely.

## F. Both sides of the modern debate
- **For observation in India:** Billard 1971, *L'astronomie indienne*; Billard 1977, IJHS 12(2): 207-224 (not in the INSA list we have); van der Waerden 1980, JHA 11: 50-62 (DOI 10.1177/002182868001100105); Mercier 1987 (DOI 10.1017/s0252921100105913); summary in Sen and Shukla 1985, `history-of-astronomy-in-india` 8038-8330 (read in full: table of his datings, e.g. दृग्गणित 1427-1475); Ohashi 1994, IJHS 29(2), `Vol29_2_3_YOhashi` 80-115 and 6500 (भास्कर II describes correct methods of finding the constants).
- **Against:** Pingree, review in JRAS 1976 no. 1: 87-88 and JHA 11 (1980): 58-62: no tradition of observation before Aryabhata; he could only see true places, not mean ones, and with his model could not have reached such good results; the constants come from Greek sources. Quoted at length by Ohashi, same lines. Not opened by us in the original.
- **Babylonian source:** Abhyankar 2000, `Vol35_3_2_KDAbhyankar` (read in full, 4 pages): the *approximate* periods from Babylonian ones, then corrected by Aryabhata's own observations at 3600. His table 2 shows corrections of 2° to 46°. This is the middle way, and it fits the numbers.
- **K. Chandra Hari 1998**, `Vol33_3_2_KCHari` (read in full): the conjunction as a by-product of the arithmetic of synodic periods; his modern elongations at the start of कलि (lines 155-166: Mars −11°37′, Mercury −33°16′, Jupiter +17°00′, Venus +33°05′, Saturn −19°16′) agree with mine within 1 to 4 degrees. He holds the numbers to be "solely theoretical rather than observational" but with "observationally determined accurate epochal planetary positions": so he too needs observation near the epoch. He argues against Billard and Whitney.
- **A. Narayanan 2025**, "On mean motions in Indian astronomy", IJHS 60: 227-235, `IJHS_60_3_1` (read in full): compares only the **periods** and concludes that the सूर्यसिद्धान्त's data are "possibly several millennia old" (Saturn: "in the neighborhood of 3000 BCE"). It does not name Bailly, Laplace, Bentley, Whitney or Billard, does not test **positions**, and takes 10,755.70 days as Saturn's modern period (the mean elements used here give 10,759.2). The slow motion of Saturn is explained by the assumed conjunction (Whitney 1860). Treat the paper with respect in the report, state the test, and let the reader see the numbers.

## G. Hypotheses to register (write the criteria before you look further)
1. Aryabhata's mean planets agree with the sky of about 500 better than any older source carried forward. Proof: positions of at least five bodies within 1° for 480-530 and Ptolemy's numbers worse; disproof: an older source (Paulisha, Romaka, Persian tables) that fits equally well in 499.
2. The start of कलि as a general conjunction was computed backwards, not observed. Proof: real positions far apart; disproof: agreement within a few degrees for all.
3. Indian astronomers themselves gave up the exact conjunction before Laplace (1796): परमेश्वर 1431, नीलकण्ठ about 1500. Proof: a dated Sanskrit text with constants other than zero and the reason; disproof: the verse means something else.
4. The correction of the numbers between 500 and 1500 (बीज) follows the real sky. Test also लल्ल, the numbers of 1431 and those of गणेश 1520 (Hari's papers in IJHS 38 and 40 compare गणेश and परमेश्वर with modern values).

## Open
- Hari 2003 has the first half (see E). Has anyone compared नीलकण्ठ's constants with the real sky of 3102 BC? Look in Ramasubramanian and Sriram 2011 (not in the library) and S. B. Dikshit; `KeralaSchoolOfAstronomy` was searched for epoch, conjunction and ध्रुव: only lists of works. Until then: "नई संभावना" at most, for the comparison only.
- The same test for परमेश्वर is published: Hari 2003, p. 54-55, `Vol38_1_4_KCHari` 480-530: mean places of the दृग्गणित for 29 March 1431 against modern means: Moon 8′, Mars 1′, Venus 36′, Jupiter 1°01′, Saturn 1°10′ apart (Mercury and the apogee of the Moon are misprinted or defined otherwise there). His modern means leave out the long inequality of Jupiter and Saturn. His list of परमेश्वर's eclipses (1408-1432), with dates and shadow lengths, is on p. 52-53: a real **record of observations**, level प्रयोग.
- Did Whish (1834) or any European before 1900 know these verses?
- Zero at the start for the Moon's apogee and node, and why Brahmagupta has small numbers that are not zero (his कल्प).
- Second translation of verse 784; the printed page must be seen by the owner (put it among the ten verses to check).
