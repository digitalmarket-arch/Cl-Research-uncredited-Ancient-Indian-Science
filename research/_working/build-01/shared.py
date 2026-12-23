#!/usr/bin/env python3
"""compose field-1 sections for the six shared files (prints them to build/shared_*.md; append is a separate step)"""
import csv,glob,re,os
B='/tmp/claude-0/s/785700075280/scratchpad/work01/build'
R='/home/user/Cl-Research-uncredited-Ancient-Indian-Science/research'
head={}
for p in sorted(glob.glob(B+'/ka/ka*.md'))+sorted(glob.glob(B+'/kha/kha*.md')):
    for l in open(p,encoding='utf-8'):
        m=re.match(r'### ((?:क|ख)-1\.\d+) (.*)',l)
        if m: head[m.group(1)]=m.group(2).strip()
one={}
for l in open(B+'/oneline.txt',encoding='utf-8'):
    if '|' in l: a,b=l.split('|',1); one[a.strip()]=b.strip()
# short source names
src={}
txt=open(R+'/01-ganit/sources.md',encoding='utf-8').read()
for m in re.finditer(r'^### (स-1\.\d+) (.*)$',txt,re.M):
    h=m.group(2).strip()
    h=re.sub(r'\s+',' ',h)
    if len(h)>62: h=h[:60].rsplit(' ',1)[0]+' …'
    src[m.group(1)]=h
def ids(s): return re.findall(r'स-1\.\d+',s)
K=[r for r in csv.DictReader(open(R+'/uncredited/cases.csv',encoding='utf-8-sig')) if r['क्रम'].startswith('क-1.')]
H=[r for r in csv.DictReader(open(R+'/prior-knowledge/cases.csv',encoding='utf-8-sig')) if r['क्रम'].startswith('ख-1.')]
LINK='[`../01-ganit/report.md`](../01-ganit/report.md)'
# uncredited report
BANNER='> **स्थिति (23-12-2026):** पूर्ण। श्लोकों की जाँच और अंतिम दोबारा-जाँच पूरी हुईं; स्रोतों की जाँच और कठोर आलोचना उपयोग की सीमा के कारण बीच में रुकी थीं, पर उनमें मिले सब बिंदु सुधारे गए। हर कमी और उसका सुधार [`../01-ganit/review.md`](../01-ganit/review.md) के खंड 6 से 8 में है। श्लोक-तालिका का "स्वयं जाँचा" वाला खाना आपके लिए ख़ाली है।'
# हर मामला ठीक एक वर्ग में; शब्द तालिका से मिलाए जाते हैं
def n(*a): return ['क-1.%02d'%x for x in a]
P_S=n(1,2,3,4,5,6,7,8,9,10,12,15,20,22,23,24,25,27,30,32,33,34)   # सिद्ध, अपनी सीमा के साथ
P_A=n(19); P_V=n(31); P_M=n(28,29); P_N=n(21,26)
T_S=n(1,2,21,23)                     # यूरोप या अमेरिका तक पूरा लिखा रास्ता
T_A=n(5,8,20)                        # अल-बीरूनी तक सिद्ध
T_H=n(12,19)                         # केवल एक हिस्सा
T_N=n(3,4,6,7,9,10,15,22,24,25,26,27,28,29,30,31,32,33,34)
allk=sorted(r['क्रम'] for r in K)
assert sorted(P_S+P_A+P_V+P_M+P_N)==allk and sorted(T_S+T_A+T_H+T_N)==allk
c={r['क्रम']:r for r in K}
for i in P_S: assert c[i]['पूर्वता'].startswith('सिद्ध') or c[i]['पूर्वता'].startswith('यूरोप के सामने सिद्ध'),i
for i in P_A: assert c[i]['पूर्वता'].startswith('आंशिक'),i
for i in P_V: assert c[i]['पूर्वता'].startswith('विवादित'),i
for i in P_M: assert c[i]['पूर्वता'].startswith('संभावित'),i
for i in P_N: assert c[i]['पूर्वता'].startswith('असिद्ध'),i
for i in T_S: assert c[i]['संचरण'].startswith('सिद्ध'),i
for i in T_A: assert 'अल-बीरूनी' in c[i]['संचरण'] and 'सिद्ध' in c[i]['संचरण'],i
for i in T_N: assert c[i]['संचरण'].startswith('असिद्ध (मार्ग नहीं मिला'),i
print('cases',len(K),'| पूर्वता सिद्ध',len(P_S),'आंशिक',P_A,'विवादित',P_V,'संभावित',P_M,'असिद्ध',P_N,'| संचरण पूरा',T_S,'अल-बीरूनी तक',T_A,'हिस्सा',T_H,'कोई नहीं',len(T_N))
COUNT=(f"{len(K)} मामलों में से {len(P_S)} में भारत की पूर्वता सिद्ध निकली (हर एक अपनी सीमा के साथ; अधिकतर तुलना केवल यूरोप से है)। {P_A[0]} में वह आंशिक रूप से सिद्ध है, {P_V[0]} में विवादित, {' और '.join(P_M)} में केवल संभावित, और {' और '.join(P_N)} में असिद्ध। "
 +f"भारत से यूरोप या अमेरिका तक का पूरा रास्ता {len(T_S)} मामलों में लिखा मिला ({', '.join(T_S)})। {len(T_A)} में रास्ता अल-बीरूनी तक लिखा है, यूरोप तक नहीं ({', '.join(T_A)}; इनमें से क-1.20 यूरोप तक संभावित है)। क-1.19 में ज्या और उसकी सारणी यूरोप तक पहुँची, पर अंतर वाला नियम नहीं; क-1.12 में एक प्रश्न का पहुँचना संभावित है, विधि का नहीं। बाकी {len(T_N)} में कोई रास्ता नहीं मिला।")
o=['','## क्षेत्र 1: गणित','',BANNER,'',
 'पूरे मामले, श्लोक, अनुवाद, टीकाएँ और दोनों पक्ष '+LINK+' के खंड 2 में हैं; यहाँ हर मामले का निर्णय और एक वाक्य है। "असिद्ध" का अर्थ है "प्रमाण नहीं मिला", "असत्य सिद्ध हुआ" नहीं। '
 +COUNT,'']
for r in K:
    i=r['क्रम']
    o.append(f"**{i} {head[i]}.** {one[i]} पूर्वता: {r['पूर्वता']}। संचरण: {r['संचरण']}। विश्वास: {r['विश्वास']}। पूरा मामला: {LINK}, {i}।")
    o.append('')
open(B+'/shared_unc_report.md','w',encoding='utf-8').write('\n'.join(o))
o=['','## क्षेत्र 1: गणित','','हर स्रोत की स्थिति, कहाँ खुला, क्या मिला और सीधा उद्धरण [`../01-ganit/sources.md`](../01-ganit/sources.md) में है। यहाँ हर मामले के स्रोत केवल संख्या और छोटे नाम से:','']
for r in K:
    i=r['क्रम']; L=[x for x in dict.fromkeys(ids(r['स्रोत']))]
    o.append(f"- **{i}:** "+'; '.join(f"{x} {src.get(x,'?')}" for x in L))
open(B+'/shared_unc_sources.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
o=['','## क्षेत्र 1: गणित','','हर मामले के स्रोत [`../01-ganit/sources.md`](../01-ganit/sources.md) में हैं। यहाँ केवल संख्या और छोटे नाम:','']
for r in H:
    i=r['क्रम']; L=[x for x in dict.fromkeys(ids(r['स्रोत']))]
    o.append(f"- **{i}:** "+'; '.join(f"{x} {src.get(x,'?')}" for x in L))
open(B+'/shared_pk_sources.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
o=['','## क्षेत्र 1: गणित','',BANNER,'',
 'पूरे मामले '+LINK+' के खंड 3 में हैं। यहाँ हर मामले का मेल, प्रमाण श्रेणी और एक वाक्य है।','']
for r in H:
    i=r['क्रम']
    o.append(f"**{i} {head[i]}.** {one[i]} मेल: {r['मेल की श्रेणी']}। प्रमाण श्रेणी: {r['प्रमाण श्रेणी']}। विश्वास: {r['विश्वास']}। पूरा मामला: {LINK}, {i}।")
    o.append('')
open(B+'/shared_pk_report.md','w',encoding='utf-8').write('\n'.join(o))
miss=[x for r in K+H for x in ids(r['स्रोत']) if x not in src]
print('missing source ids:',miss)
