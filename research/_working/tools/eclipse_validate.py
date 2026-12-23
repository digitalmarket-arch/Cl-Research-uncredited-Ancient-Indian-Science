"""Validation of solar_eclipse_local.py on modern eclipses whose central lines are well documented."""
import sys
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
import solar_eclipse_local as S
from solar_eclipse_local import *
from pymeeus.Epoch import Epoch
mod={1980:50.5,1995:61.0,2010:66.1,2019:69.4}
old=S.dT
S.dT=lambda y: mod[y] if y in mod else old(y)
def central(jd_guess,y,lo,shift=0.0):
    """latitude of the central line at longitude lo, by nested golden search near jd_guess"""
    def ms(la):
        a,b=jd_guess-0.2,jd_guess+0.2
        js=[a+(b-a)*i/80 for i in range(81)]
        v=[S.topo(j,la,lo,y,shift)[0] for j in js]; m=min(range(81),key=lambda i:v[i])
        a,b=js[max(0,m-1)],js[min(80,m+1)]
        for _ in range(26):
            p=a+(b-a)/3;q=b-(b-a)/3
            if S.topo(p,la,lo,y,shift)[0]<S.topo(q,la,lo,y,shift)[0]: b=q
            else: a=p
        return S.topo((a+b)/2,la,lo,y,shift),(a+b)/2
    a,b=-5.0,40.0
    las=[a+i*1.5 for i in range(31)]
    v=[ms(l)[0][0] for l in las]; m=min(range(31),key=lambda i:v[i]); a,b=las[max(0,m-1)],las[min(30,m+1)]
    for _ in range(24):
        p=a+(b-a)/3;q=b-(b-a)/3
        if ms(p)[0][0]<ms(q)[0][0]: b=q
        else: a=p
    la=(a+b)/2; t,j=ms(la)
    # limits
    lim=abs(t[1]-t[2]); lims=[]
    for sg in (-1,1):
        x0,x1=0.0,3.0
        for _ in range(22):
            m_=(x0+x1)/2
            if ms(la+sg*m_)[0][0]<=lim: x0=m_
            else: x1=m_
        lims.append(la+sg*x0)
    return la,lims,t[2]/t[1],j
if __name__=='__main__':
    # (year, JD of greatest eclipse in India roughly, longitudes)
    for y,(Y,M,D_),lons in ((1980,(1980,2,16.42),[74.3,75.1,77.35,80.15,85.83]),(1995,(1995,10,24.13),[75.78,77.66,81.84,88.1]),
                            (2010,(2010,1,15.33),[76.95,77.55,79.4,79.8]),(2019,(2019,12,26.16),[75.17,75.37,76.96,78.0,79.0])):
        jd=float(Epoch(Y,M,D_).jde())
        print(y)
        for lo in lons:
            la,l,r,j=central(jd,y,lo); ut=((j+0.5)%1)*24
            print('   %.2f E: central line %.3f N, band %.3f to %.3f, ratio %.4f, UT %02d:%04.1f'%(lo,la,l[0],l[1],r,int(ut),(ut%1)*60))
