"""True new moon by the constants of the Aryabhatiya (499) for a Kali day, for testing Nilakantha's complaint."""
import math
CD=1577917500.0
REV={'Sun':4320000,'Moon':57753336,'Apogee':488219,'Node':-232226}
START={'Sun':0,'Moon':0,'Apogee':90.0,'Node':180.0}
def mean(b,d): return (START[b]+360.0*REV[b]*d/CD)%360
def wrap(x): return (x+180)%360-180
def true_sun(d):
    m=mean('Sun',d); k=math.radians(m-78.0)
    return (m-math.degrees(math.asin(13.5/360*math.sin(k))))%360
def true_moon(d):
    m=mean('Moon',d); k=math.radians(m-mean('Apogee',d))
    return (m-math.degrees(math.asin(31.5/360*math.sin(k))))%360
def newmoon(d0):
    f=lambda d: wrap(true_moon(d)-true_sun(d))
    a,b=d0-1.5,d0+1.5
    n=600; prev=(a,f(a))
    for i in range(1,n+1):
        x=a+(b-a)*i/n; v=f(x)
        if prev[1]<0<=v and abs(v)<20:
            lo,hi=prev[0],x
            for _ in range(60):
                mid=(lo+hi)/2
                if f(mid)<0: lo=mid
                else: hi=mid
            return (lo+hi)/2
        prev=(x,v)
if __name__=='__main__':
    for lab,N in (('Paramesvara 1398',1643524),('Paramesvara 1408',1647156),('1413',1648722),('1422',1652000),('1431',1655484),('1432',1655662),('Nilakantha 1502',1681472),('Nilakantha 1517',1686847)):
        nm=newmoon(N)
        if nm is None: nm=newmoon(N-1)
        d=nm
        nodeD=wrap(true_moon(d)-mean('Node',d))
        lat=4.5*math.sin(math.radians(nodeD))
        print('%-18s N=%d new moon at Kali day %.4f = %.2f ghatikas after mean sunrise of day %d; Moon minus node %.2f deg, latitude %.1f min'%(lab,N,nm,(nm%1)*60,int(nm),nodeD,lat*60))
