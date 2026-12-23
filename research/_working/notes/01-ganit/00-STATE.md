# STATE (field 1 गणित) — updated 2026-12-23 (second helper stretch)
Done and in R: क-1.01, 1.03 (Kerala), 1.04, 1.06, 1.07, 1.08, 1.09, ख-1.04 (report via S/work01/build/asm.py from ka/ka*.md, kha/kha*.md; rows via `python3 rows.py rows/rNN.py`; sources via `python3 src.py add sNN.json`; hypothesis status via `python3 hyp.py ID TEXT …`, all in S/work01/build).
Amendments to ka01, ka07, ka08, ka09 are done. Statuses of प-1.01, 1.02, 1.33, 1.52 set.
FINISHED too: क-1.05, क-1.19, क-1.02 (ka02.md, r02.py, s10.py, notes 67-75), क-1.10 भागादान (ka10.md, r10.py, s11.py, notes 76-77). FINISHED ख-1.01 शुल्ब (kha01.md, r11.py, s12.py, s13.py, notes 78-80; प-1.08 सिद्ध). FINISHED ख-1.02 आसन्न π (kha02.md, r12.py, note 81; प-1.09 सिद्ध). FINISHED ख-1.05 अन्त्य-संस्कार (kha05.md, r13.py, s14.py, note 82, prog/antya.py, prog/aitken.py; प-1.48 आंशिक). FINISHED ख-1.06 negative Pell (kha06.md, r14.py, s15.py, note 83, prog/negpell.py; प-1.30 सिद्ध). NEXT: the mandatory field files (search-log, myths, review, open-questions, summary, oneline, dono-paksh, nahin-ho-saka, shared sections, glossary); then more क cases if time.
Free ids: स-1.152, note 84, श-1.59, द-1.42.
Sources mention (upyog) क-1.02, 1.05, 1.10, 1.12, 1.13, 1.15, 1.17, 1.18, ख-1.02, 1.03, 1.05, 1.06: these cases must exist at the end.
Then: oneline.txt, 00-saransh.md, 04-dono-paksh.md, 05-nahin-ho-saka.md, search-log.md, myths.md, review.md, open-questions.md, shared files, glossary, audit.
skt.py verify takes > 2 minutes: run it in the background.

## Update (third stretch, 2026-12-23)
WRITTEN in R/01-ganit: search-log.md, myths.md, open-questions.md; sources.md now 160 (स-1.152 to 1.160 = institutions "देखा, नहीं मिला"; s16.py).
Free ids now: स-1.161, note 84, श-1.59, द-1.42.
NEXT: review.md; build fragments oneline.txt, 00-saransh.md, 04-dono-paksh.md, 05-nahin-ho-saka.md, asm.py; shared sections (uncredited/ and prior-knowledge/ report, sources, review); glossary; then cases for the undefined ids (क-1.12 कुट्टक, क-1.15 ऋण, क-1.18 कटपयादि, ख-1.03 भावना; क-1.13, क-1.17 or remove their ids from cells); then statuses of the 29 open hypotheses; final audit, skt verify (background), lint.
- review.md WRITTEN. Fixes done: द-1.30 class ग, द-1.32 class ख, द-1.35/द-1.36 sources (Heath pp. 91-93), द-1.41 date, ka10 Heath quote, ka19 Berlin 854 (1625) + Playfair softened, ka02 OpenStax symbol sentence, ka04 Greek-text sentence, transmission wording standardised in cases.csv (r18.py) and drafts. myths.md has section 3 (NCERT trigonometry, OpenStax zero symbol).
- AUDIT now: 6 problems = undefined ids क-1.12, 1.13, 1.15, 1.17, 1.18, ख-1.03 only.
- NOW: writing cases ख-1.03 भावना (arXiv 2201.07743), then क-1.12 कुट्टक, क-1.15 ऋण, क-1.18 कटपयादि; क-1.13/1.17 probably remove ids from cells.

## Update (fourth stretch, 2026-12-23)
- FINISHED क-1.12 कुट्टक: ka12.md, rows/r19.py (श-1.59, श-1.60, द-1.42, K क-1.12), s17.py (स-1.161 Dickson vol. 2, स-1.162 Bachet/Labosne 1884, स-1.163 SymPy intfunc), note 84, prog/kuttaka.py (1,019,085 + 246,480 tests, 0 failures), प-1.38 status set; sources स-1.151, 1.32, 1.115, 1.97 extended. Report 173,841 chars, 12 क, 5 ख.
- arXiv 2201.07743 (Schwartz) is about the cyclic quadrilateral, NOT usable for भावना.
- Free ids now: स-1.164, note 85, श-1.61, द-1.43, rows r20.py, s18.py.
- AUDIT: 5 problems = undefined क-1.13, 1.15, 1.17, 1.18, ख-1.03.
- NEXT: क-1.15 ऋण संख्याएँ (प-1.37), then क-1.18 कटपयादि (प-1.25), ख-1.03 भावना (प-1.10) if a reviewed modern article naming Brahmagupta with Gauss composition can be opened; else remove ids. Remove क-1.13, क-1.17 from upyog cells. Then fragments, shared sections, glossary, hypothesis statuses, review.md overclaim fix, final checks.
- FINISHED क-1.15 ऋण संख्याएँ: ka15.md, rows/r20.py (श-1.45 u, श-1.61 Līlāvatī 168 prose, श-1.62 Bījagaṇita 3-13, द-1.43, द-1.44, K क-1.15), s18.py (स-1.164 Maseres, 1.165 Frend, 1.166 OpenStax World History 1, 1.167 NCERT 7, 1.168 Euler/Hewlett 1822, 1.169 Sarma et al. IJHS 2024 = पूरा पढ़ा), note 85; प-1.37 status set; myths.md items (8) OpenStax and Dickson "lost" added. Report 188,950 chars, 13 क, 5 ख.
- DECISION (context budget): क-1.18 कटपयादि and ख-1.03 भावना NOT written; remove their ids (and क-1.13, क-1.17) from sources upyog and shlokas cells; give प-1.25, प-1.10 "जाँच बाकी" with reasons.
- Free ids now: स-1.170, note 86, श-1.63, द-1.45, rows r21.py, s19.py.
- NEXT: remove ids; statuses of the 27 open hypotheses; fragments (oneline.txt, 00-saransh.md, 04-dono-paksh.md, 05-nahin-ho-saka.md); shared sections; glossary; review.md fix; search-log/open-questions update; skt verify in background; audit; lint; StructuredOutput.
- (after compaction) FIXED क-1.12 five points (ex34.py examples 3, 4 = 85, 301; Labosne preface + Note II read; SymPy igcd wording; al-Bīrūnī "19. On Kuttaka"; Clark p. 9 yuga numbers, स-1.111 upyog). 
- FINISHED ख-1.03 भावना: kha/kha03.md, rows/r21.py (H ख-1.03, द-1.13 k,s), s19.py (स-1.170 Dickson vol. III 1923, स-1.171 Gauss 1801, स-1.172 Chinta-Nair arXiv 2602.06898), note 86, prog/bhavana.py; प-1.10 set. Report 197,721 chars, 13 क, 6 ख.
- Removed undefined ids (क-1.17, क-1.18) from स-1.62, 1.66, 1.107 (→ open-questions), 1.122, 1.123, 1.53 and श-1.33 (r22.py). क-1.18 कटपयादि NOT written.
- Free ids: स-1.173, note 87, श-1.63, द-1.45, r23.py, s20.py.
- NEXT: statuses of 26 open hypotheses; open-questions section 6 rewrite (cite स-1.107); fragments; shared sections; glossary; review.md; search-log; verify; audit; lint; StructuredOutput.
- FOUND 00-COORDINATOR-critical-reading.md (sections A-R) with corrections; working through it. DONE: R (क-1.15: Chuquet 1484, Stevin 1585, Viète 1591, Girard 1629, China empty-place rule, Abū'l-Wafā' → open-questions TODO; s20 = स-1.173-177; r23; myths NCERT-7 box), Q (क-1.12: printed verse form, Bachet 1612 only announced, China limit + Yi-hsing check, 301 question travel, Dickson "lost" wording in ka12 + myths; s21 = स-1.178-180, r24).
- TODO from coordinator file: N (ख-1.02 Lambert 1766-67, Maimonides, Sturm), I.1 (क-1.04 149 from second letter, 433), L (क-1.02 China row), G (क-1.03 Faulhaber/Archimedes/Fermat), P2 (क-1.01 credit kept: Hutton 1803, Ahrens 1901/1918, Andrews 1908; myths part 2), A.4 (क-1.09 Persian guess), I.2 check क-1.19 verdict, J/K check क-1.02/1.05, O check ख-1.05, H/P1 (Boxhorn, Laplace) for क-1.02 credit, M (broken bamboo → दोनों पक्ष, प-1.51 status).
- Free ids: स-1.181, note 87, श-1.63, द-1.45, r25.py, s22.py.
- DONE coordinator N (ख-1.02 Lambert 1766-67, Maimonides, Sturm; s22 स-1.181-187; r25; note 87), P2 (क-1.01 Hutton/Ahrens; myths), L+J+K+H+P1 (क-1.02 China row, 九執曆 dot, 隋書, 新唐書, Boxhorn, Laplace; s23 स-1.188-196; r26), J.2 (क-1.05 question closed: no), J.4 (क-1.19 sine table in 718), I.1 (क-1.04 149 from second challenge, 433 sixth), G (क-1.03 Faulhaber 1631, Cavalieri, Fermat, Archimedes, AB 2.21-22; s24 स-1.197-198; r27; प-1.33 status), O (ख-1.05 Newton 1676, prog newton_half.py; r28), I.2 (क-1.19 verdict + gaps; r29), A.4 (क-1.09 guess marked). Report rebuilt 215,044 chars, lint clean.
- NEXT: M (प-1.51 + 04-dono-paksh), open-questions (Abū'l-Wafā', Sesiano, section 6), 26 hypothesis statuses (प-1.46 असिद्ध), review.md + search-log fixes, fragments (00-saransh, oneline, 04, 05), shared reports, glossary, audit, verify, lint.
- Free ids: स-1.199, note 88, श-1.63, द-1.45, r30.py, s25.py.

## Update (fifth stretch, after compaction, 2026-12-23)
- DONE S (ख-1.03): kha03 Euler 1753/Wallis 1657 (Dickson II p. 355), Chasles 1837 credit + transmission proposal weighed (संचरण असिद्ध, एकल मत), McClenon 1919, Liber quadratorum, बीजगणित 87 (श-1.63); gaps 1125/1029; ka04 credit Chasles; s25 (स-1.199 Chasles, 1.200 McClenon, 1.201 Liber quadratorum); r30 (H ख-1.03).
- DONE tables: r31 (printed kuttaka verse in श-1.59 and द-1.42), r32/r33 (श-1.63 बीजगणित 87, श-1.64 आर्यभटीय 2.22 printed, श-1.65 भास्कर I kuttaka ex. 4, श-1.66 bamboo GRETIL form).
- DONE open-questions items 12-16 (Abū'l-Wafā', Sesiano, Arabic bhāvanā, al-Bīrūnī π, Yabuuti) and section 6 rewrite; search-log rows for this stretch's searches.
- RUNNING: skt.py verify (background) -> S/work01/verify/shlokas.txt, claims.txt, DONE.
- Free ids: स-1.202, note 88, श-1.67, द-1.45, r34.py, s26.py.
- NEXT: review.md overclaims; myths (7) वासवदत्ता date; checks (a)-(i); note 88; fragments 00-saransh, oneline, 05; asm; shared reports; glossary; audit; lint; StructuredOutput.
- (later, fifth stretch) DONE checks (a)-(i): Rudio quote ok (+China parenthetical with Needham 264), Boxhorn "3 = g" ok, 開元占經 104 scanned (no second difference; स-1.191 sthiti), ka02 dot wording, 新唐書 1061 (Needham bibliography), AB 2.22 printed form (स-1.179), 04 item 4 textbook names corrected, Stifel (Smith II) ok, Sturm consectary ok, Sūryadeva 301 ok (स-1.179 kya), स-1.177/1.114/1.97 extended. NCERT 11 credits added to ka03, ka07, ka15 (coordinator library note). myths (7) वासवदत्ता date disputed.
- DONE fragments: 00-saransh.md, oneline.txt, 02-intro.md, 03-intro.md, 05-nahin-ho-saka.md; report rebuilt (239,221 chars), lint clean.
- VERIFY results: shlokas OK 27, CHECK 9 (sandhi only), NONE 30; claims OK 18, CHECK 4, NONE 22 (files in S/work01/verify/).
- NEXT: review.md rewrite parts; search-log verify line; shared reports (uncredited/ and prior-knowledge/ report, sources, review); glossary; audit; final lint; StructuredOutput.
- DONE: review.md (overclaims corrected; sections 4 and 5 added), search-log verify paragraph, shared sections appended to uncredited/{report,sources,review}.md and prior-knowledge/{report,sources,review}.md (from build/shared.py), glossary rows, note 88, asm.py verse-id lines. AUDIT field 1: 0 problems. Lint: all clean.
- Free ids: स-1.202, note 89, श-1.67, द-1.45, r35.py, s26.py.
- REMAINING: final StructuredOutput (sources_full 46, sources_partial 134).
- FINISHED (fifth stretch end): report.md 240,971 chars (13 क, 6 ख), audit 0 problems, lint clean on all field and shared files, verify run recorded. StructuredOutput being returned. No git commit made (coordinator commits).
