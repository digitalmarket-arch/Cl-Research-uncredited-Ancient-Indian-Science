#!/usr/bin/env python3
"""क्या खोज-लेखे की हर पंक्ति सचमुच की गई खोज है?  प्रयोग: check_log.py N TRANSCRIPT_DIR
हर पंक्ति के शब्द सहायक के आदेशों (tool_use) में खोजता है; जो एक भी शब्द नहीं मिलता, उसे छापता है।"""
import sys,json,re,glob,io,os,unicodedata
N,D=sys.argv[1],sys.argv[2]
S='/tmp/claude-0/s/785700075280/scratchpad'
def uses(f):
    out=[]; first=''
    for l in io.open(f,encoding='utf-8'):
        try: r=json.loads(l)
        except Exception: continue
        c=(r.get('message') or {}).get('content')
        if isinstance(c,str):
            if not first: first=c
            continue
        for b in c or []:
            if b.get('type')=='tool_use': out.append(json.dumps(b.get('input'),ensure_ascii=False))
            elif b.get('type')=='text' and not first: first=b['text']
    return first,out
T={}
for f in glob.glob(D+'/agent-*.jsonl'):
    first,u=uses(f)
    m=re.search(r'orders/G(\d)\.md',first)
    if m: T.setdefault(m.group(1),[]).extend(u)
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c) or '\u0900'<=c<='\u097f')
tot=bad=0
for f in sorted(glob.glob(f'{S}/work0{N}/pieces/rows/*.json')):
    g=re.match(r'G(\d)',os.path.basename(f)).group(1)
    d=json.load(io.open(f,encoding='utf-8'))
    # आदेश जो स्वयं पंक्ति लिखते हैं, वे न गिने जाएँ
    U=[norm(x) for x in T.get(g,[]) if 'assemble.py' not in x and '"log"' not in x and "'log'" not in x and 'log=' not in x and 'PYEOF' not in x]
    blob='\n'.join(U)
    for row in d.get('log',[]):
        tot+=1
        q=norm(row[0]); toks=[t for t in re.findall(r'[a-zāīūṛṅñṭḍṇśṣ]{4,}|[\u0900-\u097f]{4,}|[\u4e00-\u9fff]{2,}|[\u0600-\u06ff]{3,}',q)]
        hit=[t for t in toks if t in blob]
        if not hit:
            bad+=1; print(os.path.basename(f),'|',row[0][:90],'|',row[1][:70],'|',row[2][:80])
print('कुल पंक्तियाँ',tot,'बिना निशान',bad,'| समूह',{k:len(v) for k,v in T.items()})
