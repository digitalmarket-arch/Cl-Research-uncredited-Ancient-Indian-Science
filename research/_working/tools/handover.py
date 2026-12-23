import json,sys
f,out=sys.argv[1],sys.argv[2]
rows=[json.loads(l) for l in open(f,encoding='utf-8')]
best=None
for i,r in enumerate(rows):
    m=r.get('message') or {}
    c=m.get('content')
    t=c if isinstance(c,str) else ' '.join(b.get('text','') for b in c or [] if isinstance(b,dict) and b.get('type')=='text')
    if t.startswith('This session is being continued from a previous conversation'): best=(i,t)
print('rows',len(rows),'summary at',best and best[0],'chars',best and len(best[1]))
open(out,'w',encoding='utf-8').write(best[1])
