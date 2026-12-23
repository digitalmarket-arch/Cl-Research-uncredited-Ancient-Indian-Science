import re,io
S='/tmp/claude-0/s/785700075280/scratchpad/'
def rd(p): return open(S+p,encoding='utf-8').read()
def wr(p,t): open(S+p,'w',encoding='utf-8').write(t)
# 1 guide
g=rd('AGENT_GUIDE.md')
old="3. This guide, then your brief in `S/briefs/`.\n"
new=("3. This guide, then your brief in `S/briefs/`. With it, the part for your own field in `S/briefs/new-leads.md` (leads found by going through branch × source), `S/briefs/china-witnesses.md` (dated Chinese texts that name India: the best written evidence for \"it left India\") and `S/briefs/rivals.md` (Greek, Arab, Chinese and European rivals already read).\n")
assert g.count(old)==1; g=g.replace(old,new)
old2="Page markers `=== page N ===` are PDF pages"
add=("Chinese originals: `/home/user/kanripo/<id>/` holds 26 texts in the original (list and line numbers in `S/briefs/china-witnesses.md`). For another one: grep its title in `/home/user/kanripo/kr-catalog/KR/*.txt`, then the tool `mcp__claude-code-remote__add_repo` (load it with ToolSearch; owner kanripo, repo ID, access read), then in `/home/user` `GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/kanripo/<id in lower case> /home/user/kanripo/<id>`, one at a time. A line there ends with ¶ and a sentence often runs over two lines, so search for short pieces.\n\n")
assert g.count(old2)==1; g=g.replace(old2,add+old2)
wr('AGENT_GUIDE.md',g)
# 2 briefs
f={'02-khagol':2,'03-ayurveda':3,'04-yoga-man':4,'05-dhatu-rasayan':5,'06-bhasha':6,'07-vastu-krishi-anya':7}
extra={2:"nine dated witnesses for the road to China, two of them against India's side (the test of 733, the verdict of 1060)",
3:"eleven items: the golden eye probe from before 421 to about 842, the hair oil that agrees with चरक चि. 26.267-268, the medicine of 713, and the cases where only the name is Indian",
4:"the \"Brahmin\" exercises of about 652 and the walking cure of 691",
5:"sugar masters from Bodh Gaya in the 640s, saltpetre of Udyāna 664, the dissolving water of 648, steel and brass words, the atom of 646",
6:"how पाणिनि was taught in 691, and the script of \"fourteen letters\" in the imperial catalogue of 636",
7:"plants sent to the Tang court in 647, the bowl clocks of Nālandā (in Field 2 there), building materials in 646"}
for k,n in f.items():
    p='briefs/%s.md'%k; t=rd(p)
    if 'china-witnesses' in t: print('already',k); continue
    lines=t.split('\n')
    i=[j for j,l in enumerate(lines) if l.startswith('**More leads, with the Sanskrit lines already found:**')][0]
    lines.insert(i+1,"**Chinese witnesses, dated, already read in the original:** read the head and the part \"Field %d\" of `S/briefs/china-witnesses.md`: %s. Mark them \"प्रमाण पंजीकरण से पहले देखा गया\"."%(n,extra[n]))
    wr(p,'\n'.join(lines)); print('ok',k,i+2)
# 3 new leads
t=rd('briefs/new-leads.md')
def after_heading(t,h,block):
    # append block at the end of the part that starts with heading h
    a=t.index(h); b=t.find('\n## ',a+5)
    part=t[a:b].rstrip('\n')
    return t[:a]+part+'\n'+block.rstrip('\n')+'\n'+t[b:]
t=after_heading(t,'## Field 3 (medicine)',"""40. **Testing sight by showing one, two, three fingers.** Indian text translated into Chinese before 421 (china-witnesses, field 3, A1): after the golden probe the doctor asks "do you see?" with one finger, then two and three. Today "counting fingers" (CF) is a step on the scale for very weak sight. Who is credited, since when? First European author? Rival: Paul of Aegina 6.21 "presenting him with some object". Is the passage in the Sanskrit fragments or the Tibetan of the महापरिनिर्वाणसूत्र? If not, say "known only through the Chinese".
41. **An Indian prescription in a Chinese official's handbook of 752 that agrees with चरक चि. 26.267-268** (china-witnesses, field 3, B): four substances of four, nose, posture, aim; amounts differ. Test it hard: are there other such pairs in 外臺秘要方 (`kr3e0015`, search 婆羅門, 天竺, 西域, 胡)? A name alone proves nothing (耆婆萬病丸).
""")
t=after_heading(t,'## Field 4 (mind)',"""42. **Walking up and down as medicine** (691, china-witnesses, field 4): "cures ills and digests food"; those who only sit get swollen feet and aching shoulders. With चङ्क्रमण in सुश्रुत चि. 24 and चरक. Modern side: walking after meals and blood sugar, long sitting: meta-analyses only.
""")
t=after_heading(t,'## Field 2 (astronomy, light)',"""43. **"Three Indian families hold posts in the Chinese Bureau of Astronomy" (764), the quarrel over credit in 733 and the public test** (china-witnesses, field 2). Who tells this story in textbooks today? Compare what Needham vol. 3 says of the Gautama family.
44. **The sinking-bowl clock at Nālandā, seen in use in 691**, with आर्यभट, ब्रह्मगुप्त and अर्थशास्त्र 2.20 on the same device; rivals: the outflow clocks of Egypt and Babylon (older) and the Chinese float clock. Question: which *type* is first seen where?
""")
t=after_heading(t,'## Field 5 (metals, chemistry, gems)',"""45. **Sugar masters from Bodh Gaya, the 640s** (china-witnesses, field 5, 1): two records of different kinds. Look for the third side: what the Sanskrit texts say of क्लियर sugar (मत्स्यण्डिका, खण्ड, शर्करा), and Persia (Gundeshapur) as a rival centre of refining.
46. **Saltpetre of Udyāna and a Brahmin who tests it by fire, 664** (china-witnesses, field 5, 2): Needham wrote two different things about the same passage in 1976 and 1986: quote both.
""")
t=t.replace('क्लियर sugar','crystal sugar')
old="how old is that text, and is it a Persian loan word?"
assert t.count(old)==1
t=t.replace(old,old+" *Added later:* there is one dated story from outside: the dissolving water of 648 in 酉陽雜俎 7, beside विषोदक and शैलोदक of रसार्णव 12.213-220 and 12.277-293 (china-witnesses, field 5, 3). It dissolves metals and the hand and is kept in a gourd; a marvel story, level कथन, no recipe. It softens \"no trace\" but does not change \"isolated acids: असिद्ध\".")
t=after_heading(t,'## Field 6 (language, logic)',"""47. **The timetable of a grammar school in 691** (china-witnesses, field 6): सिद्धम् at six, the सूत्र at eight, धातु and खिल at ten, वृत्ति at fifteen. Any claim about "how पाणिनि was learnt" can rest on this. What did Europe know of it before Takakusu 1896 and Max Müller?
""")
t=after_heading(t,'## Field 7 (others)',"""48. **Spinach (पालङ्क) and other plants in the Tang register of 647** (china-witnesses, field 7): Nepal's gift 波稜. Laufer 1919 argues for Persia as the home: read him (`sinoiranicachin00laufgoog`, under "spinach") before writing anything.
""")
wr('briefs/new-leads.md',t)
print(sorted(int(x) for x in re.findall(r'^(\d+)\. ',t,flags=re.M))[-12:])
