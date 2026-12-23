"""Print the last assistant texts (not tool calls) of a helper transcript, to rescue unfinished findings."""
import json,sys
p,n=sys.argv[1],int(sys.argv[2])
out=[]
for line in open(p,encoding='utf-8'):
    try: r=json.loads(line)
    except Exception: continue
    m=r.get('message') or {}
    if r.get('type')=='assistant' and isinstance(m.get('content'),list):
        for c in m['content']:
            if c.get('type')=='text' and c['text'].strip(): out.append((r.get('timestamp'),c['text']))
print(len(out),'texts')
for t,x in out[-n:]: print('---',t); print(x[:3500])
