#!/usr/bin/env python3
"""short-key rows -> tables.  usage: rows.py FILE.py   (FILE defines V, C, K, H = lists of dicts with short keys; existing ids are replaced)"""
import sys, csv, runpy, os
R='/home/user/Cl-Research-uncredited-Ancient-Indian-Science/research'
OWN='स्वयं जाँचा (हाँ/नहीं)'
T={'V':(R+'/01-ganit/shlokas.csv',dict(i='क्रम',g='ग्रंथ',kh='खंड',a='अध्याय',n='श्लोक संख्या',n2='दूसरी परंपरा की संख्या',m='मूल श्लोक',t='अनुवाद',l='लिंक',u='किस दावे में प्रयोग')),
 'C':(R+'/01-ganit/claims.csv',dict(i='क्रम',d='दावा',g='ग्रंथ और श्लोक संख्या',m='मूल संस्कृत',t='अनुवाद',k='ग्रंथ का काल',v='आधुनिक विज्ञान क्या कहता है',p='मेल-प्रतिशत और कारण',c='प्रमाण श्रेणी',o='अन्य सभ्यताओं में',s='स्रोत')),
 'K':(R+'/uncredited/cases.csv',dict(i='क्रम',kh='खोज',nam='आज किसके नाम, किस वर्ष',tb='पाठ्यपुस्तक संदर्भ',g='भारतीय ग्रंथ और श्लोक संख्या',k='भारतीय काल',st='स्तर (कथन/गणना/विधि/प्रयोग)',dt='समय का अंतर',sam='समानता और भिन्नता',pu='पूर्वता',sn='संचरण',vi='विश्वास',s='स्रोत')),
 'H':(R+'/prior-knowledge/cases.csv',dict(i='क्रम',d='प्राचीन कथन',g='ग्रंथ और श्लोक संख्या',k='काल',m='मूल श्लोक',lit='शब्दशः अर्थ',t1='अनुवाद 1',t2='अनुवाद 2',mod='आधुनिक खोज (किसने, कब, DOI)',gh='मेल की गहराई',cur='वर्तमान शोध (संस्थान)',cat='मेल की श्रेणी',c='प्रमाण श्रेणी',vi='विश्वास',s='स्रोत'))}
def read(p):
    with open(p,encoding='utf-8-sig',newline='') as f:
        r=csv.reader(f); h=next(r); return h,[x for x in r if any(c.strip() for c in x)]
def num(i): a,b=i.split('-')[1].split('.'); return (int(a),int(b))
ns=runpy.run_path(sys.argv[1])
for k,(p,m) in T.items():
    L=ns.get(k) or []
    if not L: continue
    h,rows=read(p); assert set(m.values())<=set(h),(k,set(m.values())-set(h))
    by={r[0]:r for r in rows}; a=b=0
    for o in L:
        x=set(o)-set(m); assert not x,(o['i'],x)
        d={m[q]:str(v).strip() for q,v in o.items()}
        if o['i'] in by:
            r=by[o['i']]
            for c,v in d.items(): r[h.index(c)]=v
            b+=1
        else:
            r=[d.get(c,'') for c in h]; by[o['i']]=r; rows.append(r); a+=1
        e=[c for c in h if not by[o['i']][h.index(c)].strip() and c not in (OWN,'लिंक','दूसरी परंपरा की संख्या','खंड')]
        if e: print('  EMPTY',o['i'],e)
    rows.sort(key=lambda r:num(r[0]))
    with open(p,'w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(h); w.writerows(rows)
    print(os.path.relpath(p,R),'added',a,'replaced',b,'total',len(rows))
