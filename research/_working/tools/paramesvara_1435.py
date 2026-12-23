"""Paramesvara's test of Kali 4536 (1435 CE): 'the shift of the solstice has completed 15 degrees'.
Real sky (Meeus) against the true Sun computed with Indian constants, for every day of 1434-1436."""
import sys, math
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
import saturn_kali3 as K, saturn_kali5 as N
from saturn_kali import wrap
from pymeeus.Epoch import Epoch
from pymeeus.Sun import Sun
import statistics as st
def real_sun(jloc):
    y=2000+(jloc-2451545)/365.25
    j=jloc-K.UJ+K.dT(y)
    lon,lat,r=Sun.apparent_geocentric_position(Epoch(j))
    return float(lon)
def true_sun(mean,apo,circ):
    k=mean-apo
    return mean-math.degrees(math.asin(circ*math.sin(math.radians(k))))
def d2r(x): return math.radians(x)
def jd(y,m,d):
    return Epoch(y,m,d).jde()
for name,meanf,apo,circ in (('Aryabhatiya mean Sun, apogee 78, epicycle 3/80',lambda j:K.ind('Aryabhata','Sun',j),78,3/80.),
                            ('Tantrasangraha mean Sun, apogee 78, epicycle 3/80',lambda j:N.ts('Sun',j),78,3/80.)):
    for y in (1432,1435,1444,1500):
        a=[];j0=jd(y,1,1)
        for k in range(0,365):
            j=j0+k
            a.append(wrap(real_sun(j)-true_sun(meanf(j),apo,circ)))
        print('%-50s %d  shift from daily longitudes: mean %.2f  min %.2f  max %.2f'%(name,y,st.mean(a),min(a),max(a)))
    # at the solstices and equinoxes of 1435
    for lab,t in (('spring equinox',0),('summer solstice',90),('autumn equinox',180),('winter solstice',270)):
        j=jd(1435,1,1);best=None
        for k in range(0,365*24):
            jj=j+k/24.
            d=abs(wrap(real_sun(jj)-t)) if k%24==0 else 9
            if d<0.6:
                for h in range(-24,25):
                    x=jj+h/24.; dd=abs(wrap(real_sun(x)-t))
                    if best is None or dd<best[0]: best=(dd,x)
        x=best[1]; s=true_sun(meanf(x),apo,circ)%360
        print('     1435 %-16s computed Sun stands at %.2f, so shift %.2f'%(lab,s,wrap(t-s)))
