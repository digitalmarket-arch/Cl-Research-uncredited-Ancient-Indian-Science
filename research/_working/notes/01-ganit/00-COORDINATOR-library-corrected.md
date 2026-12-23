# Note from the coordinator: books re-downloaded in full (23 Dec 2026, 02:40 UTC)

The download tool had a bug, now fixed: items made of several files had been cut after the first 4 files, without a warning.
Complete now in S/lib/ia (line 3 of each file says "TEXT FILES n of n"):
- all `ncert-*` books (every chapter)
- `culture-and-history-of-mathematics-k.-v.-sarma-k.-ramasubramanian-m.-d.-srinivas` (Ganita-yukti-bhasa, now 752,000 words, 7 of 7 files; before only 4)
- `PingreeCESS` (new: Pingree, Census of the Exact Sciences in Sanskrit; useful for the dates of manuscripts)
If anyone concluded from one of these books that something is missing in it, check again.

What NCERT prints (line numbers of the new files; open them yourself, these are leads):
- class 11 maths `ncert-kemh1`: 5526 (trigonometry "first started in India"), 6310 (Pascal and induction), 7602 (Mahavira on the square root of a negative number), 10566-10582 (combinations among the Jains, Mahavira's nPr and nCr, Pingala), 10715-10720 and 11771 ff. (Pascal's triangle, "Meru Prastara by Pingla"), 13606 (Aryabhata, sums of squares and cubes)
- class 10 maths `ncert-jemh1`: 9372 (Baudhayana), 4506 (Brahmagupta, quadratic equation), 11465 (the word sine)
- class 9 maths `ncert-iemh1`: 807 (Sulbasutra and the square root of 2), 4870; class 7 maths `ncert-gemh1`: 9875, 10175 (Baudhayana)
So several cases already have credit in Indian school books. "आज क्या पढ़ाया जाता है" and "श्रेय की स्थिति" must say this exactly, and also check whether what the school book says is itself right (for example: does Pingala's own sutra contain the triangle, or only his commentator Halayudha?).

# Added 23 Dec 2026, 04:00 UTC: open college textbooks
15 OpenStax books are now in S/lib/textbooks/ (see S/briefs/textbooks.md, part "Field 1"). For the Kerala series: `openstax-calculus-volume-2.txt` line 8332 says the series for π "was discovered by Gregory and Leibniz in the late 1600s", India is not named. For zero and place value: `openstax-contemporary-mathematics.txt` lines 121, 3606, 3627. This is what a world-wide free college book teaches today, better than an old history book for the part "आज क्या पढ़ाया जाता है".
