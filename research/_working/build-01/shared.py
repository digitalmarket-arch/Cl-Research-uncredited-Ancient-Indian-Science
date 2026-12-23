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
o=['','## क्षेत्र 1: गणित','',
 'पूरे मामले, श्लोक, अनुवाद, टीकाएँ और दोनों पक्ष '+LINK+' के खंड 2 में हैं; यहाँ हर मामले का निर्णय और एक वाक्य है। "असिद्ध" का अर्थ है "प्रमाण नहीं मिला", "असत्य सिद्ध हुआ" नहीं। 13 मामलों में से पूर्वता सबमें सिद्ध निकली (हर एक अपनी सीमा के साथ); संचरण केवल दो में (क-1.01, क-1.02) लिखा मिला।','']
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
o=['','## क्षेत्र 1: गणित','',
 'पूरे मामले '+LINK+' के खंड 3 में हैं। यहाँ हर मामले का मेल, प्रमाण श्रेणी और एक वाक्य है।','']
for r in H:
    i=r['क्रम']
    o.append(f"**{i} {head[i]}.** {one[i]} मेल: {r['मेल की श्रेणी']}। प्रमाण श्रेणी: {r['प्रमाण श्रेणी']}। विश्वास: {r['विश्वास']}। पूरा मामला: {LINK}, {i}।")
    o.append('')
open(B+'/shared_pk_report.md','w',encoding='utf-8').write('\n'.join(o))
miss=[x for r in K+H for x in ids(r['स्रोत']) if x not in src]
print('missing source ids:',miss)
