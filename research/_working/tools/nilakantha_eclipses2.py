"""Nilakantha's two solar eclipses (Jyotirmimamsa, chapter 1): records against calculation; central path; Aryabhata's constants."""
import sys, math
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from solar_eclipse_local import *
UJ=75.77
def track(day_noon,y,lons,shift=0.0):
    out=[]
    for lo in lons:
        def ms(la):
            js=[day_noon-0.35+i/240. for i in range(169)]
            v=[topo(j,la,lo,y,shift)[0] for j in js]; m=min(range(len(v)),key=lambda i:v[i])
            a,b=js[max(m-1,0)],js[min(m+1,len(js)-1)]
            for _ in range(30):
                p=a+(b-a)/3;q=b-(b-a)/3
                if topo(p,la,lo,y,shift)[0]<topo(q,la,lo,y,shift)[0]: b=q
                else: a=p
            t=topo((a+b)/2,la,lo,y,shift); return t
        best=min(((ms(la)[0],la) for la in [x*2.0 for x in range(-10,20)]),key=lambda z:z[0])
        a,b=best[1]-2,best[1]+2
        for _ in range(28):
            p=a+(b-a)/3;q=b-(b-a)/3
            if ms(p)[0]<ms(q)[0]: b=q
            else: a=p
        la=(a+b)/2; t=ms(la)
        # half width in latitude where still central
        lim=abs(t[1]-t[2]); hw=[]
        for sg in (1,-1):
            x=0
            while x<6 and ms(la+sg*x)[0]<=lim: x+=0.1
            hw.append(la+sg*x)
        out.append((lo,la,hw[1],hw[0],t[2]/t[1],t[0]))
    return out
for lab,kali,y,places in (('1502 Oct 1',1681471,1502,{'Trivandrum':(8.48,76.95),'Trkkantiyur':(10.87,75.92),'Rameswaram':(9.29,79.31),'Kanyakumari':(8.08,77.55),'Tirunelveli':(8.71,77.76),'Thanjavur':(10.79,79.14)}),
                          ('1517 Jun 19',1686846,1517,{'Harihar':(14.51,75.81),'Trkkantiyur':(10.87,75.92),'Alattur':(10.85,76.72),'Trivandrum':(8.48,76.95),'Hampi':(15.34,76.46)})):
    noon=588465.5+kali+0.5-UJ/360.
    print('==',lab)
    for n,(la,lo) in places.items():
        r=circ(noon,la,lo,y,n)
        c=r[0]; ss=sunset(noon,la,lo,y); sr=sunset(noon-0.4,la,lo,y,rise=True)
        print('        sunrise to first contact %.2f gh, sunrise to last contact %.2f gh, last contact to sunset %.2f gh'%((c[0][0]-sr)*60,(c[2][0]-sr)*60,(ss-c[2][0])*60))
    print('   central line: longitude, latitude, southern and northern limit, Moon/Sun size')
    for o in track(noon,y,[74,75,76,77,78,79,80,81]): print('     %5.1f E  %6.2f   %6.2f .. %6.2f   %.3f   (%.2f)'%o)
