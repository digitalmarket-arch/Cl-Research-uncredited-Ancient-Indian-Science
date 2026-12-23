S='/tmp/claude-0/s/785700075280/scratchpad/briefs/'
p=S+'china-witnesses.md'; t=open(p,encoding='utf-8').read()
old=[l for l in t.split('\n') if l.startswith('- **647: plants sent to the Tang court**')]
assert len(old)==1
new="""- **647: plants sent to the Tang court** (唐會要 100, `kr2m0002/KR2m0002_100.txt` 364-383): Magadha: the bodhi tree, "一名皮羅" (पिप्पल?); 罽賓: 俱物頭 (कुमुद), red and white, scented; 伽失畢: 泥樓鉢羅 (नीलोत्पल); Nepal: **波稜** (spinach), a leek, a bitter herb, a kind of celery. Credit given in a state record. **On spinach the evidence is mixed, read it before you claim it** (Laufer 1919 p. 392-398, `sinoiranicachin00laufgoog` line 11300-11660, read whole): this is "the earliest datable mention" of the vegetable anywhere; the *name* 波稜 is Indian, from पालङ्क्या, in Sanskrit an older leaf vegetable, a beet (*Beta*), चरक सूत्र 27.100 (2127 line 8831), सुश्रुत सूत्र 46.256 and 46.261 (2390 line 3282, 3291), अष्टाङ्गहृदय सूत्र 6.84 (2112 line 1825); the *plant* came to Nepal "from some Iranian region". So: the word travelled from India, the vegetable from Persia: do not write "spinach is Indian", and do not translate पालङ्क्या in चरक as spinach."""
t=t.replace(old[0],new); open(p,'w',encoding='utf-8').write(t)
p=S+'new-leads.md'; t=open(p,encoding='utf-8').read()
old=[l for l in t.split('\n') if l.startswith('48. ')]; assert len(old)==1
t=t.replace(old[0],"48. **Spinach: an Indian name on a Persian plant.** Settled by the coordinator from Laufer 1919 (china-witnesses, field 7): पालङ्क्या of चरक and सुश्रुत is a beet; spinach got its name in Nepal and is first named anywhere in the Tang register of 647. A small, clean example of \"name travelled, thing did not\"; good for the chapter on method, not a धारा क case.")
open(p,'w',encoding='utf-8').write(t)
