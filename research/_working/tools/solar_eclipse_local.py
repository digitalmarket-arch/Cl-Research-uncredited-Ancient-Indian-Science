"""Local circumstances of a solar eclipse from Meeus's Sun and Moon (PyMeeus), for old Indian records.
Times are given as local apparent solar time of the place, altitude of the Sun, length of a man's shadow (man = 7 feet)."""
import sys, math
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from pymeeus.Epoch import Epoch
from pymeeus.Sun import Sun
from pymeeus.Moon import Moon
R=math.radians; D=math.degrees
def dT(y):
    # Espenak and Meeus polynomials, seconds
    if y<500:
        u=y/100.; return 10583.6-1014.41*u+33.78311*u**2-5.952053*u**3-0.1798452*u**4+0.022174192*u**5+0.0090316521*u**6
    if y<1600:
        u=(y-1000)/100.; return 1574.2-556.01*u+71.23472*u**2+0.319781*u**3-0.8503463*u**4-0.005050998*u**5+0.0083572073*u**6
    if y<1700:
        t=y-1600; return 120-0.9808*t-0.01532*t**2+t**3/7129.
    raise ValueError(y)
def obl(T): return 23.4392911-0.0130042*T
def gmst(jdut):
    T=(jdut-2451545.0)/36525
    return (280.46061837+360.98564736629*(jdut-2451545.0)+0.000387933*T*T)%360
def eq(lon,lat,e):
    l,b,e=R(lon),R(lat),R(e)
    ra=math.atan2(math.sin(l)*math.cos(e)-math.tan(b)*math.sin(e),math.cos(l))
    dec=math.asin(math.sin(b)*math.cos(e)+math.cos(b)*math.sin(e)*math.sin(l))
    return ra,dec
def topo(jdut,lat,lon,y,shift=0.0):
    """shift: extra delta-T in seconds, to see what it changes"""
    jde=jdut+(dT(y)+shift)/86400.
    e=Epoch(jde); T=(jde-2451545)/36525
    sl,sb,sr=Sun.apparent_geocentric_position(e)
    ml,mb,md,mp=Moon.apparent_ecliptical_pos(e)
    ob=obl(T)
    out=[]
    th=R(gmst(jdut)+lon); ph=R(lat)
    u=math.atan(0.99664719*math.tan(ph)); rs=0.99664719*math.sin(u); rc=math.cos(u)
    for (l,b,dist) in ((float(sl),float(sb),sr*149597870.7/6378.14),(float(ml),float(mb),md/6378.14)):
        ra,dec=eq(l,b,ob)
        x=dist*math.cos(dec)*math.cos(ra)-rc*math.cos(th)
        yv=dist*math.cos(dec)*math.sin(ra)-rc*math.sin(th)
        z=dist*math.sin(dec)-rs
        d=math.sqrt(x*x+yv*yv+z*z)
        out.append((math.atan2(yv,x),math.asin(z/d),d))
    (ras,des,ds),(ram,dem,dm)=out
    sep=D(math.acos(min(1,math.sin(des)*math.sin(dem)+math.cos(des)*math.cos(dem)*math.cos(ras-ram))))*60
    sds=D(math.asin(109.1222/ds))*60   # solar radius in earth radii
    sdm=D(math.asin(0.272481/dm))*60
    H=th-ras; H=(H+math.pi)%(2*math.pi)-math.pi
    alt=D(math.asin(math.sin(ph)*math.sin(des)+math.cos(ph)*math.cos(des)*math.cos(H)))
    return sep,sds,sdm,D(H),alt,D(des)
def bis(f,a,b,n=50):
    fa=f(a)
    for _ in range(n):
        m=(a+b)/2; fm=f(m)
        if (fa<0)==(fm<0): a,fa=m,fm
        else: b=m
    return (a+b)/2
def hm(H):
    t=(12+H/15.)%24; return '%02d:%02d'%(int(t),int(round((t%1)*60))%60)
def shadow(alt): return 7/math.tan(R(alt)) if alt>0 else float('inf')
def sunset(jd0,lat,lon,y,rise=False,h0=0.0):
    f=lambda j: topo(j,lat,lon,y)[4]-h0
    # scan
    prev=None
    for k in range(0,24*12+1):
        j=jd0+k/288.; v=f(j)
        if prev is not None:
            if (not rise and prev[1]>0>=v) or (rise and prev[1]<=0<v): return bis(f,prev[0],j)
        prev=(j,v)
def circ(jdnoon_ut,lat,lon,y,label='',shift=0.0,quiet=False):
    g=lambda j:(lambda t:t[0]-(t[1]+t[2]))(topo(j,lat,lon,y,shift))
    js=[jdnoon_ut-0.35+i/720. for i in range(505)]
    v=[g(j) for j in js]
    m=min(range(len(v)),key=lambda i:v[i])
    if v[m]>0:
        if not quiet: print('   %-28s no eclipse (nearest limb distance %.1f minutes of arc)'%(label,v[m]))
        return None
    i=m
    while v[i]<=0: i-=1
    c1=bis(g,js[i],js[i+1])
    i=m
    while v[i]<=0: i+=1
    c4=bis(g,js[i-1],js[i])
    s=lambda j: topo(j,lat,lon,y,shift)[0]
    a,b=js[m-1],js[m+1]
    for _ in range(60):
        p=a+(b-a)/3; q=b-(b-a)/3
        if s(p)<s(q): b=q
        else: a=p
    mx=(a+b)/2
    r=[]
    for j in (c1,mx,c4):
        t=topo(j,lat,lon,y,shift); r.append((j,t))
    t=r[1][1]; mag=(t[1]+t[2]-t[0])/(2*t[1])
    kind='central: '+('ring (annular)' if t[2]<t[1] else 'total') if t[0]<abs(t[1]-t[2]) else 'partial'
    if not quiet:
        print('   %-28s first %s (alt %.1f, shadow %.1f ft)  greatest %s (alt %.1f) magnitude %.3f, %s;  last %s (alt %.1f)'%(label,hm(r[0][1][3]),r[0][1][4],shadow(r[0][1][4]),hm(r[1][1][3]),r[1][1][4],mag,kind,hm(r[2][1][3]),r[2][1][4]))
    return r,mag,kind
