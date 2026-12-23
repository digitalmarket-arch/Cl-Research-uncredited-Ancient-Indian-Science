import re,io,sys
B='/tmp/claude-0/s/785700075280/scratchpad/briefs/'
def rd(f): return open(B+f,encoding='utf-8').read()
def wr(f,t): open(B+f,'w',encoding='utf-8').write(t)
def rep(t,a,b,name):
    n=t.count(a)
    if n!=1: print('PROBLEM',name,'found',n); return t
    print('ok',name); return t.replace(a,b)
# 1 cataract file: verse numbers
t=rd('case-cataract.md')
t=rep(t,"| the instrument | सुश्रुत 17.83: eight fingers long, wrapped with thread, of copper, iron or gold; one probe, **no lancet** in सुश्रुत, हृदय, संग्रह |",
"| the instrument | सुश्रुत 17.84-85: \"अष्टाङ्गुलायता मध्ये सूत्रेण परिवेष्टिता । अङ्गुष्ठपर्वसमिता वक्त्रयोर्मुकुलाकृतिः ॥ ताम्रायसी शातकुम्भी शलाका स्यादनिन्दिता\": eight fingers long, wrapped with thread in the middle, bud-shaped at both ends, of copper, iron or gold; 17.82-83: what a rough, blunt, too sharp or shaky probe does. One probe, **no lancet** in सुश्रुत, हृदय, संग्रह |",'instrument')
t=rep(t,"| faults and relapse | संग्रह 17.17-25;","| faults and relapse | सुश्रुत 17.81: it comes back after a blow on the head, exertion, vomiting, fainting, or when it was pierced too young (अतितरुण); संग्रह 17.17-25;",'relapse')
wr('case-cataract.md',t)
# 2 china witnesses: Faxian 418, magnet
t=rd('china-witnesses.md')
a="1. **Before 421:** महापरिनिर्वाणसूत्र"
t=rep(t,a,"0. **418, an independent second witness:** the same sutra in the shorter version of Faxian (`kr6g0022/KR6g0022_005.txt` 619-622): \"譬如有人膚翳覆眼不見五色，就彼良醫為治其目，翳便為除少分膚肉，**而以一物示之令見，彼視惑亂謂二謂三，久久諦視髣髴見之**\": the doctor takes away a little of the film and shows him *one object*; confused, he says it is two, it is three; after long looking he sees it dimly. No golden probe and no fingers here: the fingers stand only in the version of 421. The same text (`_006.txt` 206-222) has \"良醫解八種術\", the good doctor knows eight arts = the eight branches of आयुर्वेद, dated 418.\n"+a,'Faxian')
a="**K. From memory, not opened:** harelip repair"
t=rep(t,a,"**L. Iron drawn out by a lodestone.** 備急千金要方 (about 652), `kr3e0013/KR3e0013_078.txt` 239-244: \"治針折入肉中方 … 又方磁石吸鐵者著上即出\"; swallowed needles: `_014.txt` 334-335, `_053.txt` 116-118, 外臺 `kr3e0015/KR3e0015_012.txt` 1277-1282. No Indian name is given here. A rival, close in date, for सुश्रुत सूत्र 27.5: see `case-magnet.md`.\n"+a,'magnet')
wr('china-witnesses.md',t)
# 3 new leads
t=rd('new-leads.md')
m=re.search(r'^40\. \*\*Testing sight.*$',t,re.M)
if not m: print('PROBLEM lead 40')
else:
    t=t.replace(m.group(0),"40. **Testing sight by showing one, two, three fingers.** Now worked out in `case-cataract.md`, part 5. Short: the *test in general* is shared by Greek and Indian texts and already noted by Leffler et al. 2020 (not ours); what may be new is the graded count of fingers in the Indian sutra translated in 421. The version of 418 has \"one object\". Open: the first European author who counts fingers; the Sanskrit or Tibetan text.")
    print('ok lead 40')
if '\n49. ' not in t:
    # insert after lead 48 line
    m=re.search(r'^48\. .*$',t,re.M)
    if not m: print('PROBLEM lead 48')
    else:
        new=m.group(0)+"\n49. **Field 3: iron drawn out of a wound with a magnet** (अयस्कान्त, सुश्रुत सूत्र 27.4-5; वाग्भट twice). Whole case with rivals from China 652 to Fabry 1624: `case-magnet.md`. Already seen by Waldmann 1878 and Hirschberg 1899: say so.\n50. **Field 3: two small things from Hirschberg 1899, § 22** (`12029621bsb`, lines 4180-4376, read them): he calls the Indian description of the eye inflammation of the newborn \"vielleicht … die älteste\" and finds one of the oldest calls for practical teaching at the sick-bed or on models. Check सुश्रुत: कुकूणक (उत्तर 19) and सूत्र 9 (योग्या: practice on gourds, leather bags, lotus stalks). Today: Credé 1881 for the prevention in the newborn (from memory), surgical simulation as a modern idea. Compare with the Hippocratic texts and Soranus before you claim anything."
        t=t.replace(m.group(0),new); print('ok leads 49, 50')
wr('new-leads.md',t)
# 4 pointer in brief 03
t=rd('03-ayurveda.md')
if 'case-magnet.md' not in t:
    lines=t.split('\n')
    # after the first heading line
    i=next(k for k,l in enumerate(lines) if l.startswith('# '))
    lines.insert(i+1,"\n**Two cases are already worked out from the originals, read them first:** `case-cataract.md` (लिङ्गनाश: China proven, Greece and Arabs open, results of 1906 against) and `case-magnet.md` (iron drawn from wounds with अयस्कान्त). Both were collected before your registration: mark them so. With `china-witnesses.md` and `rivals.md` they are part of this brief.")
    t='\n'.join(lines); print('ok pointer 03')
wr('03-ayurveda.md',t)
