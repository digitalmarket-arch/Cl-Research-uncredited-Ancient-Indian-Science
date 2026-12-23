# -*- coding: utf-8 -*-
import sys
V='अआइईउऊऋॠऌएऐओऔ'; SH='अइउऋऌ'
M={'ा':2,'ि':1,'ी':2,'ु':1,'ू':2,'ृ':1,'ॄ':2,'े':2,'ै':2,'ो':2,'ौ':2}
CONS=[chr(c) for c in range(0x915,0x93a)]
def syl(s):
    out=[]; s=s.replace(' ','').replace('ॐ','ओम्')
    i=0; cur=None
    seq=[]
    # build list of (consonants-before, vowelweight, trailing)
    toks=[]
    while i<len(s):
        c=s[i]
        if c in CONS:
            # look ahead
            if i+1<len(s) and s[i+1]=='्': toks.append(('C',)); i+=2; continue
            if i+1<len(s) and s[i+1] in M: toks.append(('C',)); toks.append(('V',M[s[i+1]])); i+=2; continue
            toks.append(('C',)); toks.append(('V',1)); i+=1; continue
        if c in V: toks.append(('V',1 if c in SH else 2)); i+=1; continue
        if c in 'ंः': toks.append(('N',)); i+=1; continue
        i+=1
    w=[]
    for k,t in enumerate(toks):
        if t[0]!='V': continue
        x=t[1]; j=k+1; n=0; nas=False
        while j<len(toks) and toks[j][0]!='V':
            if toks[j][0]=='N': nas=True
            else: n+=1
            j+=1
        atend = j>=len(toks)
        if nas or n>=2 or (atend and n>=1): x=2
        w.append(x)
    return w
for line in sys.stdin:
    line=line.strip()
    if not line: continue
    w=syl(line); print(sum(w),len(w),''.join('g' if x==2 else 'l' for x in w),line)
