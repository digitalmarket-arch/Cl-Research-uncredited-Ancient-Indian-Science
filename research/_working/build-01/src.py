#!/usr/bin/env python3
"""registry of sources -> sources.md.  usage: src.py add FILE.json | set ID FIELD VALUE | build | list"""
import json,sys,os,re
B='/tmp/claude-0/s/785700075280/scratchpad/work01/build'; J=B+'/sources.json'
R='/home/user/Cl-Research-uncredited-Ancient-Indian-Science/research/01-ganit/sources.md'
D=json.load(open(J,encoding='utf-8')) if os.path.exists(J) else {}
F=['head','prakar','kahan','sthiti','kya','uddharan','upyog']
def save(): json.dump(D,open(J,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
def key(i): return int(i.split('.')[1])
def build():
    o=['# क्षेत्र 1: गणित — स्रोत','',
       'हर स्रोत इस शोध में स्वयं खोला गया है, जब तक "नहीं खुला" या "केवल सार" न लिखा हो। "PDF पृष्ठ" फ़ाइल का पृष्ठ है, छपा हुआ पृष्ठ नहीं। "पूरा पढ़ा" का अर्थ है पूरा लेख, या बड़ी पुस्तक का वह पूरा अध्याय जिसका नाम लिखा है।','']
    for i in sorted(D,key=key):
        s=D[i]; o+=[f"### {i} {s['head']}",f"- प्रकार: {s['prakar']}",f"- कहाँ खुला: {s['kahan']}",f"- स्थिति: {s['sthiti']}",f"- क्या मिला: {s['kya']}"]
        if s.get('uddharan'): o.append(f"- सीधा उद्धरण: {s['uddharan']}")
        o+= [f"- किसमें प्रयोग: {s['upyog']}",'']
    open(R,'w',encoding='utf-8').write('\n'.join(o)+'\n'); print(len(D),'sources ->',R)
a=sys.argv[1:]
if a[0]=='add':
    for s in json.load(open(a[1],encoding='utf-8')):
        i=s.pop('id'); assert re.fullmatch(r'स-1\.\d\d\d?',i),i
        miss=[f for f in F if f not in s and f!='uddharan']; assert not miss,(i,miss)
        D[i]=s
    save(); build()
elif a[0]=='set': D[a[1]][a[2]]=a[3]; save(); build()
elif a[0]=='build': build()
elif a[0]=='list':
    for i in sorted(D,key=key): print(i,D[i]['sthiti'][:30],'|',D[i]['head'][:110],'|',D[i]['upyog'][:60])
