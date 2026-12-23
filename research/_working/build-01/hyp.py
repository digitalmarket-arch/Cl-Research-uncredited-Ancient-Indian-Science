# usage: hyp.py 'ID' 'STATUS TEXT'
import csv,sys
P='/home/user/Cl-Research-uncredited-Ancient-Indian-Science/research/uncredited/hypotheses.csv'
raw=open(P,'rb').read(); bom=raw.startswith(b'\xef\xbb\xbf')
rows=list(csv.reader(open(P,encoding='utf-8-sig')))
d=dict(zip(sys.argv[1::2],sys.argv[2::2])); done=set()
for r in rows[1:]:
    if r[0] in d: r[-1]=d[r[0]]; done.add(r[0])
assert done==set(d),(set(d)-done)
import io
b=io.StringIO(); w=csv.writer(b,lineterminator='\r\n' if b'\r\n' in raw else '\n'); w.writerows(rows)
open(P,'wb').write((b'\xef\xbb\xbf' if bom else b'')+b.getvalue().encode())
print('set',len(done),'open:',sum(1 for r in rows[1:] if r[0].startswith('प-1.') and r[-1].startswith('जाँच बाकी')))
