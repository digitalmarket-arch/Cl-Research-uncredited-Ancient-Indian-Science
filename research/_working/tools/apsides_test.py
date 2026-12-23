"""Apogees of the planets in three Indian texts against the real aphelia (VSOP mean elements), zodiac of the Tantrasangraha.
For Venus the 'apogee' of the older texts is compared with the Sun's own apogee as well."""
import sys
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
import saturn_kali3 as K, saturn_kali5 as N
from saturn_kali import poly, rows, wrap
from saturn_kali3 import MOD
AB={'Mars':118,'Mercury':210,'Jupiter':180,'Venus':90,'Saturn':236,'Sun':78}
SS={'Mars':130.0,'Mercury':220.5,'Jupiter':171.3,'Venus':79.9,'Saturn':236.6,'Sun':77.3}
TS={'Mars':127,'Mercury':220,'Jupiter':172,'Venus':80,'Saturn':240,'Sun':78}
for y in (499,1500):
    j=2451545+(y-2000)*365.25; T=(j-2451545)/36525
    ay=wrap(K.mod('Sun',j)-(N.ts('Sun',j) if y>1000 else K.ind('Aryabhata','Sun',j)))
    print(y,'tropical minus Indian zero: %.2f'%ay)
    for p in ('Mars','Mercury','Jupiter','Saturn','Venus'):
        a=(poly(rows(MOD[p])[5],T)+180-ay)%360
        print('   %-8s real aphelion %.0f ;  difference: Aryabhata %+.0f, Suryasiddhanta %+.0f, Tantrasangraha %+.0f'%(p,a,wrap(AB[p]-a),wrap(SS[p]-a),wrap(TS[p]-a)))
    s=(282.93735+1.71946*T+0.00046*T*T-180-ay)%360
    print('   Sun      real apogee %.0f ; difference: Aryabhata %+.0f, Suryasiddhanta %+.0f, Tantrasangraha %+.0f'%(s,wrap(AB['Sun']-s),wrap(SS['Sun']-s),wrap(TS['Sun']-s)))
