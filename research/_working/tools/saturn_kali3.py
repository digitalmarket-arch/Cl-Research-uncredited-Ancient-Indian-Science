import sys, math
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from saturn_kali import *
from saturn_kali2 import gi, IND
UJ=75.77/360
MOD={'Saturn':Saturn,'Jupiter':Jupiter,'Mars':Mars,'Venus':Venus,'Mercury':Mercury}
def dT(y): u=(y-1820)/100; return (-20+32*u*u)/86400
def moon(jd):
    T=(jd-2451545.0)/36525; return 218.3164477+481267.88123421*T-0.0015786*T*T+T**3/538841
MOONREV={'SS':57753336,'Aryabhata':57753336,'Brahmagupta':57753300000}
SUNREV={'SS':4320000,'Aryabhata':4320000,'Brahmagupta':4320000000}
EPOCH={'SS':588465.5,'Aryabhata':588465.75,'Brahmagupta':588465.75}
ELAPSED=1972944000
def ind(sch,p,jdloc):
    yrs,days,rev=IND[sch]; r=dict(rev); r['Moon']=MOONREV[sch]; r['Sun']=SUNREV[sch]
    base=(r[p]*ELAPSED%yrs)/yrs if sch=='Brahmagupta' else 0.0
    return ((r[p]*((jdloc-EPOCH[sch])/days))%1+base)*360%360
def mod(p,jdloc,withgi=True):
    y=2000+(jdloc-2451545)/365.25; jd=jdloc-UJ+dT(y)
    if p=='Sun': return sun(jd)
    if p=='Moon': return moon(jd)
    L=Lmean(MOD[p],jd)
    if withgi and p in('Saturn','Jupiter') and -2100<y<4000: L+=gi(MOD[p],y)
    return L
P=['Moon','Mars','Mercury','Jupiter','Venus','Saturn']
def dev(sch,p,jdloc,g=True): return wrap((ind(sch,p,jdloc)-ind(sch,'Sun',jdloc))-(mod(p,jdloc,g)-mod('Sun',jdloc,g)))
if __name__=='__main__':
    print('1. Real mean longitudes minus the mean Sun at the Kali epoch (18 Feb 3102 BC, sunrise at Ujjain): the Indian texts say 0 for all')
    j=588465.75
    print('  ',{p:round(wrap(mod(p,j,False)-mod('Sun',j)),1) for p in P})
    print('2. Same at Kali + 3600 years, 21 March 499, noon at Ujjain: Indian value, modern value, difference in degrees (relative to the Sun)')
    j=1903397.0
    for s in IND: print('  ',s,{p:(round(wrap(ind(s,p,j)-ind(s,'Sun',j)),1),round(wrap(mod(p,j)-mod('Sun',j)),1),round(dev(s,p,j),2)) for p in P})
    print('3. root mean square of the differences by year (all six / without Mercury)')
    for s in IND:
        out=[];best=None;best5=None
        for y in range(-3101,1901,10):
            j=2451545+(y-2000)*365.25+80
            d=[dev(s,p,j) for p in P]; r=math.sqrt(sum(x*x for x in d)/6); d5=[x for p,x in zip(P,d) if p!='Mercury']; r5=math.sqrt(sum(x*x for x in d5)/5)
            if best is None or r<best[0]: best=(r,y)
            if best5 is None or r5<best5[0]: best5=(r5,y)
            if y in(-3101,-2001,-1001,-1,299,399,499,599,699,799,999,1499,1899): out.append((y,round(r,2),round(r5,2)))
        print('  ',s,out); print('      smallest with six: %.2f° in %d; without Mercury: %.2f° in %d'%(best+best5))
    print('4. year in which each single body fits best (difference 0), between 0 and 1200')
    for s in IND:
        o={}
        for p in P:
            prev=None;z=[]
            for y in range(0,1201,5):
                j=2451545+(y-2000)*365.25+80; v=dev(s,p,j)
                if prev is not None and prev*v<=0 and abs(prev-v)<5: z.append(y)
                prev=v
            o[p]=z
        print('  ',s,o)
