import json,sys,difflib
P='/root/.claude/projects/-home-user-Cl-Research-uncredited-Ancient-Indian-Science/9e339300-d195-507a-96f8-8884b6f421e9.jsonl'
R='/home/user/Cl-Research-uncredited-Ancient-Indian-Science/research/PROMPT.md'
saved=open(R,encoding='utf-8').read().strip()
hits=[]
def texts(o):
    if isinstance(o,str): yield o
    elif isinstance(o,list):
        for x in o: yield from texts(x)
    elif isinstance(o,dict):
        for v in o.values(): yield from texts(v)
for n,l in enumerate(open(P,encoding='utf-8')):
    if 'कठोर आलोचक' not in l and '\\u0915\\u0920\\u094b\\u0930' not in l: continue
    try: j=json.loads(l)
    except Exception: continue
    for t in texts(j):
        if '=== 14. भाषा ===' in t and '=== 1. विषय और लक्ष्य ===' in t:
            i=t.index('तुम एक व्यावसायिक'); e=t.index('=== 14. भाषा ===')
            end=t.find('में कोष्ठक में।',e)
            body=t[i:end+len('में कोष्ठक में।')].strip()
            hits.append((n,j.get('type'),j.get('timestamp'),body))
print('saved length',len(saved),'copies found',len(hits))
seen=set()
for n,ty,ts,b in hits:
    same = b==saved
    k=(same,len(b))
    print(n,ty,ts,'same as PROMPT.md' if same else 'DIFFERENT',len(b))
    if not same and k not in seen:
        seen.add(k)
        for d in list(difflib.unified_diff(saved.splitlines(),b.splitlines(),lineterm='',n=0))[:30]: print('   ',d[:200])
