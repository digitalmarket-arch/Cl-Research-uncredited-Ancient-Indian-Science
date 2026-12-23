#!/usr/bin/env python3
"""drafts + case table -> R/01-ganit/report.md.  usage: asm.py"""
import csv,glob,os,re
B='/tmp/claude-0/s/785700075280/scratchpad/work01/build'
R='/home/user/Cl-Research-uncredited-Ancient-Indian-Science/research'
def rd(p): return open(p,encoding='utf-8').read().strip() if os.path.exists(p) else ''
def table(p): return [r for r in csv.DictReader(open(p,encoding='utf-8-sig')) if r['क्रम'].split('-')[1].startswith('1.')]
o=['# क्षेत्र 1: गणित','',rd(B+'/00-saransh.md') or '**अभी अधूरा।** यह रिपोर्ट मामले-दर-मामले बन रही है; सारांश अंत में लिखा जाएगा।','']
one={}
if os.path.exists(B+'/oneline.txt'):
    for l in open(B+'/oneline.txt',encoding='utf-8'):
        if '|' in l: a,b=l.split('|',1); one[a.strip()]=b.strip()
o+=['### तालिका: धारा क','','| क्र. | खोज | पूर्वता | संचरण | विश्वास | एक वाक्य में |','|---|---|---|---|---|---|']
for r in table(R+'/uncredited/cases.csv'):
    o.append('| '+' | '.join(x.replace('|','/') for x in (r['क्रम'],r['खोज'],r['पूर्वता'],r['संचरण'],r['विश्वास'],one.get(r['क्रम'],'')))+' |')
o+=['','### तालिका: धारा ख','','| क्र. | प्राचीन कथन | मेल | प्रमाण श्रेणी | विश्वास | एक वाक्य में |','|---|---|---|---|---|---|']
for r in table(R+'/prior-knowledge/cases.csv'):
    o.append('| '+' | '.join(x.replace('|','/') for x in (r['क्रम'],r['प्राचीन कथन'],r['मेल की श्रेणी'],r['प्रमाण श्रेणी'],r['विश्वास'],one.get(r['क्रम'],'')))+' |')
o+=['','---','','## 2. धारा क: भारतीय खोज, जिसका श्रेय नहीं मिला','',rd(B+'/02-intro.md'),'']
VR=list(csv.DictReader(open(R+'/01-ganit/shlokas.csv',encoding='utf-8-sig')))
def vline(cid):
    L=[r['क्रम'] for r in VR if re.search(re.escape(cid)+r'(?![0-9])',r['किस दावे में प्रयोग'])]
    return ('*श्लोक-तालिका (`shlokas.csv`) में इस भाग के श्लोक:* '+', '.join(L)+'।') if L else ''
def case(p):
    t=rd(p); m=re.search(r'### ((?:क|ख)-1\.\d+)',t)
    v=vline(m.group(1)) if m else ''
    return [t,v,''] if v else [t,'']
for p in sorted(glob.glob(B+'/ka/ka*.md')): o+=case(p)
o+=['---','','## 3. धारा ख: पूर्व-ज्ञान और आधुनिक पुष्टि','',rd(B+'/03-intro.md'),'']
for p in sorted(glob.glob(B+'/kha/kha*.md')): o+=case(p)
for f in ('04-dono-paksh.md','05-nahin-ho-saka.md'):
    t=rd(B+'/'+f)
    if t and f.startswith('04'):
        v=vline('खंड 4')
        if v: t=t+'\n\n'+v
    if t: o+=['---','',t,'']
t=re.sub(r'\n{3,}','\n\n','\n'.join(o)).strip()+'\n'
open(R+'/01-ganit/report.md','w',encoding='utf-8').write(t); print('report.md',len(t),'chars,',t.count('### क-1.'),'क,',t.count('### ख-1.'),'ख')
