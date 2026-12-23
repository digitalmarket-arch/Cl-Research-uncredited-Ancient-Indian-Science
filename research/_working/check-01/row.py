import csv,sys
S='/tmp/claude-0/s/785700075280/scratchpad'
f=sys.argv[1]
rows=list(csv.DictReader(open(S+'/chk_verses/'+f,encoding='utf-8-sig')))
k=list(rows[0].keys())
for r in rows:
    if r[k[0]] in sys.argv[2:]:
        print('=====',r[k[0]])
        for x in k[1:]:
            if r[x]: print('  ',x,':',r[x])
