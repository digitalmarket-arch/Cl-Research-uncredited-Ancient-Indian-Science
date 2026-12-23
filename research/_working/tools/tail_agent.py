import json,sys
f=sys.argv[1]; k=int(sys.argv[2])
rows=[json.loads(l) for l in open(f,encoding='utf-8')]
out=[]
for i,r in enumerate(rows):
    m=r.get('message') or {}
    c=m.get('content')
    if isinstance(c,str): out.append((i,m.get('role'),'TEXT',c[:700])); continue
    for b in c or []:
        t=b.get('type')
        if t=='text': out.append((i,m.get('role'),'TEXT',b['text'][:1200]))
        elif t=='tool_use': out.append((i,m.get('role'),'USE '+b['name'],json.dumps(b['input'],ensure_ascii=False)[:500]))
        elif t=='tool_result':
            x=b.get('content'); x=x if isinstance(x,str) else ' '.join(y.get('text','') for y in x or [] if isinstance(y,dict))
            out.append((i,m.get('role'),'RESULT',x[:200]))
for o in out[-k:]: print(*o,sep=' | '); print()
