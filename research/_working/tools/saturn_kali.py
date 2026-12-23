"""Coordinator's own check (field 2, lead 13): do the Indian mean motions of Saturn and Jupiter point to 3102 BC?
Uses VSOP87 (pymeeus) and Meeus' mean elements. Run with $S/venv/bin/python."""
import math
from pymeeus import Saturn, Jupiter, Mars, Venus, Mercury, Epoch
from pymeeus.Epoch import Epoch as E
AS=1296000.0
def poly(c,T): return sum(a*T**i for i,a in enumerate(c))
def rows(mod): return mod.ORBITAL_ELEM   # L,a,e,i,Omega,pi : mean equinox of date
def Lmean(mod,jd):
    T=(jd-2451545.0)/36525; return poly(rows(mod)[0],T)
def sun(jd):
    T=(jd-2451545.0)/36525; return 280.46646+36000.76983*T+0.0003032*T*T
def kepler_true(mod,jd):
    T=(jd-2451545.0)/36525; R=rows(mod)
    L=poly(R[0],T); e=poly(R[2],T); pi=poly(R[5],T)
    M=math.radians((L-pi)%360); Ea=M
    for _ in range(60): Ea=M+e*math.sin(Ea)
    v=2*math.atan2(math.sqrt(1+e)*math.sin(Ea/2),math.sqrt(1-e)*math.cos(Ea/2))
    return (L+math.degrees(v-M)), R
def vsop_L(mod,jd):
    t=(jd-2451545.0)/365250; s=0
    for k,ser in enumerate(mod.VSOP87_L):
        s+=t**k*sum(a*math.cos(b+c*t) for a,b,c in ser)
    return math.degrees(s*1e-8) if abs(mod.VSOP87_L[0][0][0])>1e3 else math.degrees(s)
def wrap(x): return (x+180)%360-180
if __name__=='__main__':
    for name,mod in (('Saturn',Saturn),('Jupiter',Jupiter)):
        R=rows(mod); print(name,'elements L:',R[0]); print('  e',R[2],' pi',R[5]); print('  VSOP first term',mod.VSOP87_L[0][0], 'orders',len(mod.VSOP87_L))
        for y in (2000,1800,1560,1000,500,-300):
            jd=2451545+(y-2000)*365.25
            print('  ',y,'vsop L %.4f'%(vsop_L(mod,jd)%360),'kepler from mean elements %.4f'%(kepler_true(mod,jd)[0]%360),'diff arcmin %.2f'%(60*wrap(vsop_L(mod,jd)-kepler_true(mod,jd)[0])))
