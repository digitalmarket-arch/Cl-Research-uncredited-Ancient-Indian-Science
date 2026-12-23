# -*- coding: utf-8 -*-
"""क-1.31: 248 चन्द्रवाक्यों ("वररुचि" के नाम वाले) की जाँच।
python3 -I calc_candravakya.py PATH [शुरू-पंक्ति अंत-पंक्ति]
PATH = "वाक्यकरण" (सं. Kuppanna Sastri और Sarma, 1962) का archive.org वाला OCR पाठ; परिशिष्ट पृ. 125-133 (पंक्तियाँ 8066-8880)।
हर पंक्ति को बिना सुधारे कटपयादि से पढ़ते हैं (राशि-अंश-कला) और चंद्रमा के अपने हिसाब से मिलाते हैं:
मध्यम = 57753320/1577917500 चक्र प्रतिदिन, मन्द-केन्द्र = 57265198/1577917500 चक्र प्रतिदिन, मन्द परिधि 7/80।
गिनती: कितने दिनों का वाक्य क्रम से 3 कला के भीतर बैठता है। तुलना के लिए वही गिनती यादृच्छिक संख्याओं से।"""
import re,sys,random
from math import sin,asin,radians,degrees
G=[('कटपय',1),('खठफर',2),('गडबल',3),('घढभव',4),('ङणमश',5),('चतष',6),('छथस',7),('जदह',8),('झधळ',9),('ञन',0)]
VAL={c:v for s,v in G for c in s}; VOW='अआइईउऊऋॠऌएऐओऔ'
def digits(t):
    t=re.sub(r'[^\u0900-\u097F]','',t); t=re.sub('[।॥ऽ०-९ंःँ]','',t); o=[];i=0
    while i<len(t):
        c=t[i]
        if c in VOW: o.append(0);i+=1;continue
        if c not in VAL: i+=1;continue
        if i+1<len(t) and t[i+1]=='्': i+=2;continue
        o.append(VAL[c]); i+=1
    return o
units=lambda d: sum(x*10**k for k,x in enumerate(d))
lam=lambda i: (57753320/1577917500*360*i-degrees(asin(7/80*sin(radians(57265198/1577917500*360*i)))))%360
def val(n):
    r,d,m=n//10000,n//100%100,n%100
    return None if r>11 or d>=30 or m>=60 else r*30+d+m/60
near=lambda v,i: abs((v-lam(i)+180)%360-180)*60
def chain(V):
    """सबसे लंबी कड़ी: पंक्तियाँ और दिन दोनों बढ़ते हुए"""
    best={}
    for x,v in enumerate(V):
        if v is None: continue
        for day in range(1,249):
            if near(v,day)<=3:
                q=max(((best[p][0],p) for p in best if p[0]<x and p[1]<day),default=(0,None))
                best[(x,day)]=(q[0]+1,q[1])
    if not best: return []
    p=max(best,key=lambda z:best[z][0]); o=[]
    while p: o.append(p); p=best[p][1]
    return o[::-1]
if __name__=='__main__':
    a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (8066,8880)
    L=open(sys.argv[1],encoding='utf8').read().split('\n')[a-1:b]
    S=[l.strip() for l in L if len(re.findall('[\u0905-\u0939]',l))>=3]
    E=[(l,val(units(digits(l)))) for l in S if 4<=len(digits(l))<=7]
    P=chain([v for _,v in E])
    print('देवनागरी पंक्तियाँ:',len(S),'| सही लंबाई की:',len(E))
    print('बिना सुधार, क्रम से, 3 कला के भीतर बैठे वाक्य:',len(P),'/ 248; सबसे बड़ा अंतर',round(max(near(E[x][1],i) for x,i in P),1),'कला')
    print('पहले बारह:',[(i,E[x][0]) for x,i in P[:12]])
    random.seed(1)
    rnd=lambda: val(random.randrange(12)*10000+random.randrange(30)*100+random.randrange(60))
    print('यादृच्छिक संख्याओं से वही गिनती (10 बार):',[len(chain([rnd() for _ in E])) for _ in range(10)])
