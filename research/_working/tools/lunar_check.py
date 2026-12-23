"""Lunar eclipses of Paramesvara: is there a lunar eclipse on the day, how deep, when (local mean time of Alattur)?"""
import sys, math
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from solar_eclipse_local import dT
from pymeeus.Epoch import Epoch
from pymeeus.Sun import Sun
from pymeeus.Moon import Moon
def wrap(x): return (x+180)%360-180
LO=76.72
for k,y,txt in ((1655647,1432,'contact at shadow 15, release at 32 (or 2x..)'),(1655293,1431,'"not seen here"'),(1652694,1423,'slightly eclipsed at the zenith'),(1654614,1429,'total (vimarda)'),(1653403,1425,'total (vimarda)')):
    best=None
    for i in range(0,1700):
        j=588465.5+k-0.85+i/1440.-LO/360.
        e=Epoch(j+dT(y)/86400.)
        s=float(Sun.apparent_geocentric_position(e)[0]); l,b,d,p=Moon.apparent_ecliptical_pos(e)
        x=wrap(float(l)-s-180); sep=math.hypot(x*math.cos(math.radians(float(b))),float(b))*60
        if best is None or sep<best[0]: best=(sep,j,float(p)*60,0.2725*float(p)*60)
    sep,j,P,sm=best; sh=1.02*(P+0.15-16.0); mag=(sh+sm-sep)/(2*sm)
    t=((j+LO/360.+0.5)%1)*24
    print(k,Epoch(j+LO/360.).get_date(),'greatest %02d:%02d local mean time, umbral magnitude %.2f'%(int(t),int(t%1*60),mag),'| text:',txt)
