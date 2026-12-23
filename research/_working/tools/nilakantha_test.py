"""Coordinator's own test (field 2): did Nilakantha's new way for Mercury and Venus (Tantrasangraha 2.68-79, about 1500)
predict the sky better than the older Indian way (Aryabhatiya 3.22-25) and than Ptolemy's?
Everything is measured from the MEAN SUN, so the zero point of the zodiac does not matter.
Real sky: VSOP87 (pymeeus). Run with $S/venv/bin/python -I is not possible (sys.path), so plain python of the venv."""
import sys, math
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from pymeeus.Epoch import Epoch
from pymeeus import Mercury, Venus, Earth, Mars, Jupiter, Saturn
import saturn_kali3 as K, saturn_kali5 as N
from saturn_kali import wrap
M={'Mercury':Mercury.Mercury,'Venus':Venus.Venus,'Mars':Mars.Mars,'Jupiter':Jupiter.Jupiter,'Saturn':Saturn.Saturn}
s=lambda x: math.sin(math.radians(x)); c=lambda x: math.cos(math.radians(x))
asn=lambda x: math.degrees(math.asin(max(-1,min(1,x))))
def helio(cls,jloc):
    # jloc = local mean time of Ujjain, as in saturn_kali3.mod; corrected 23-12-2026 (before, the real sky was taken 5 hours too late)
    j=jloc-K.UJ+K.dT(2000+(jloc-2451545)/365.25)
    l,b,r=cls.geometric_heliocentric_position(Epoch(j),tofk5=False)
    l=math.radians(float(l)); b=math.radians(float(b)); r=float(r)
    return r*math.cos(b)*math.cos(l), r*math.cos(b)*math.sin(l), r*math.sin(b)
def real_elong(p,j):
    x,y,z=helio(M[p],j); X,Y,Z=helio(Earth.Earth,j)
    lam=math.degrees(math.atan2(y-Y,x-X))
    return wrap(lam-K.mod('Sun',j,False) if False else lam-K.mod('Sun',j))
def avisesa(rho,k):
    """iterated hypotenuse (R=1); rho = manda radius ratio, k = anomaly from the apogee"""
    H=1.0
    for _ in range(60): H=math.hypot(1+rho*H*c(k), rho*H*s(k))
    return H
MANDA_TS={'Mercury':lambda k:1/6,'Venus':lambda k:1/(14+3437.7468*abs(s(k))/240)}
APO_TS={'Mars':127,'Mercury':220,'Jupiter':172,'Venus':80,'Saturn':240}
SIG={'Mercury':lambda k:(31-2*abs(s(k)))/80,'Venus':lambda k:(59-2*abs(s(k)))/80,'Mars':lambda k:(53-2*abs(s(k)))/80,'Jupiter':lambda k:(16-abs(s(k)))/80,'Saturn':lambda k:(9-abs(s(k)))/80}
def sighra(g,k):
    d=g*s(k); q=1+g*c(k); return asn(d/math.hypot(q,d)) if q>0 else (180-asn(d/math.hypot(q,d)))
def new_way(p,mh,S,manda=None,apo=None,sig=None,karna=True):
    """TS 2.68-79. mh = planet's own mean longitude (the old 'sighrocca'), S = mean Sun; sidereal degrees"""
    manda=manda or MANDA_TS[p]; apo=APO_TS[p] if apo is None else apo; sig=sig or SIG[p]
    k=(mh-apo)%360; rho=manda(k); L=mh-asn(rho*s(k)); H=avisesa(rho,k) if karna else 1.0
    ks=L-S; return wrap(sighra(sig(ks)*H,ks))
# old way, Aryabhatiya 1.9-11 and 3.22-25
MANDA_AB={'Mercury':lambda k:(31.5-9*abs(s(k)))/360,'Venus':lambda k:(18-9*abs(s(k)))/360}
APO_AB={'Mars':118,'Mercury':210,'Jupiter':180,'Venus':90,'Saturn':236}
def old_way(p,mh,S,manda=None,apo=None,sig=None,half=True):
    manda=manda or MANDA_AB[p]; apo=APO_AB[p] if apo is None else apo; sig=sig or SIG[p]
    if half:
        s1=sighra(sig(mh-S),mh-S); apo=apo-s1/2     # half the sighra result, reversed, on the apogee
    k=(S-apo)%360; P=S-asn(manda(k)*s(k)); ks=mh-P
    return wrap(P+sighra(sig(ks),ks)-S)
def rms(v): return math.sqrt(sum(x*x for x in v)/len(v))
def stats(v): a=sorted(abs(x) for x in v); return 'rms %.2f  median %.2f  95%% %.2f  max %.2f'%(rms(v),a[len(a)//2],a[int(.95*len(a))],a[-1])
if __name__=='__main__':
    j0=2451545+(1500-2000)*365.25+80
    print('error of the mean longitude (planet minus mean Sun) in 1500, Tantrasangraha:',{p:round(N.dv(p,j0),2) for p in ('Mercury','Venus','Mars','Jupiter','Saturn')})
