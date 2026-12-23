"""How good were the lunar constants that Paramesvara derived from his eclipses? (Siddhantadipika on Mahabhaskariya 5.77, v. 5 and 87-90)
Compares Aryabhata (499), the older school correction (vagbhavona..., attributed to Haridatta, 7th c.) and Paramesvara with modern mean longitudes,
and the time of true new moon of eight recorded eclipses."""
import sys, math
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from solar_eclipse_local import dT
from pymeeus.Epoch import Epoch
from pymeeus.Sun import Sun
from pymeeus.Moon import Moon
import aryabhata_newmoon as A
UJ=75.77; wrap=A.wrap
def modern(jdut,y):
    T=(jdut+dT(y)/86400.-2451545.0)/36525
    L=218.3164477+481267.88123421*T-0.0015786*T*T+T**3/538841-T**4/65194000
    per=83.3532465+4069.0137287*T-0.0103200*T*T-T**3/80053+T**4/18999000
    node=125.0445479-1934.1362891*T+0.0020754*T*T+T**3/467441-T**4/60616000
    sun=280.46646+36000.76983*T+0.0003032*T*T
    return dict(Sun=sun%360,Moon=L%360,Apogee=(per+180)%360,Node=node%360)
def corr(rule,saka):
    n=saka-444
    m,a,r=n*9/85./60,n*65/134./60,n*13/32./60
    if rule=='A': return 0,0,0
    if rule=='H': return m,a,r
    if rule=='P': return m*(1-1/5.),a,r*(1-1/12.)
def means(rule,d,saka):
    c=corr(rule,saka)
    return dict(Sun=A.mean('Sun',d),Moon=(A.mean('Moon',d)-c[0])%360,Apogee=(A.mean('Apogee',d)-c[1])%360,Node=(A.mean('Node',d)-c[2])%360)
def dms(x):
    x%=360; m=round(x*60); return '%d°%02d'%(m//60,m%60)
N=1651700; saka=1343
jd=588465.5+N+0.25-UJ/360.     # mean sunrise at Ujjain
mo=modern(jd,1421)
print('Kali day',N,'=',Epoch(588465.5+N+0.25).get_date())
text=dict(Sun=15/60.,Moon=304+6/60.,Apogee=99+57/60.,Node=143+55/60.)
print('%-8s %10s | modern minus: %8s %8s %8s %8s'%('body','text','text','Aryabh.','H-corr','P-rule'))
for b in ('Sun','Moon','Apogee','Node'):
    print('%-8s %10s | %10.3f %8.3f %8.3f %8.3f      P-rule value %s'%(b,dms(text[b]),wrap(mo[b]-text[b]),*(wrap(mo[b]-means(r,N,saka)[b]) for r in 'AHP'),dms(means('P',N,saka)[b])))
print('relative to the Sun (minutes of arc):')
for b in ('Moon','Apogee','Node'):
    print('   %-7s text %6.1f   Aryabhata %7.1f   older correction %6.1f   Paramesvara rule %6.1f'%(b,60*(wrap(mo[b]-text[b])-wrap(mo['Sun']-text['Sun'])),*(60*(wrap(mo[b]-means(r,N,saka)[b])-wrap(mo['Sun']-means(r,N,saka)['Sun'])) for r in 'AHP')))
def tnm(rule,d0,saka):
    def f(d):
        m=means(rule,d,saka)
        s=(m['Sun']-math.degrees(math.asin(13.5/360*math.sin(math.radians(m['Sun']-78)))))
        k=(m['Moon']-math.degrees(math.asin(31.5/360*math.sin(math.radians(m['Moon']-m['Apogee'])))))
        return wrap(k-s)
    a,b=d0-1.6,d0+1.6; n=400; p=(a,f(a))
    for i in range(1,n+1):
        x=a+(b-a)*i/n; v=f(x)
        if p[1]<0<=v and v<20:
            lo,hi=p[0],x
            for _ in range(50):
                mid=(lo+hi)/2
                if f(mid)<0: lo=mid
                else: hi=mid
            return (lo+hi)/2
        p=(x,v)
def modconj(d0,y):
    def f(d):
        j=588465.5+d+0.25-UJ/360.+dT(y)/86400.
        e=Epoch(j); return wrap(float(Moon.apparent_ecliptical_pos(e)[0])-float(Sun.apparent_geocentric_position(e)[0]))
    a,b=d0-1.5,d0+1.5; n=60; p=(a,f(a))
    for i in range(1,n+1):
        x=a+(b-a)*i/n; v=f(x)
        if p[1]<0<=v and v<20:
            lo,hi=p[0],x
            for _ in range(40):
                mid=(lo+hi)/2
                if f(mid)<0: lo=mid
                else: hi=mid
            return (lo+hi)/2
        p=(x,v)
print('\ntrue new moon: Indian time minus modern time, in minutes of time (Ujjain mean sunrise as zero of the day)')
res={r:[] for r in 'AHP'}
for lab,N0,y in (('1398',1643524,1398),('1408',1647156,1408),('1413',1648722,1413),('1422',1652000,1422),('1425 (Gokarna)',1653387,1425),('1430 (Gokarna)',1655130,1430),('1431',1655484,1431),('1432',1655662,1432),('1502 (N)',1681471,1502),('1517 (N)',1686846,1517)):
    m=modconj(N0+0.2,y); row=[]
    for r in 'AHP':
        t=tnm(r,N0+0.2,y-78); row.append((t-m)*1440); res[r].append(row[-1])
    print('   %-15s modern %.4f   Aryabhata %7.0f   older correction %6.0f   Paramesvara %6.0f'%(lab,m,*row))
for r,n in (('A','Aryabhata'),('H','older correction'),('P','Paramesvara')):
    v=res[r]; print('   %-17s mean %7.1f min, rms %6.1f min; his own eight: mean %6.1f, rms %5.1f'%(n,sum(v)/len(v),math.sqrt(sum(x*x for x in v)/len(v)),sum(v[:8])/8,math.sqrt(sum(x*x for x in v[:8])/8)))
