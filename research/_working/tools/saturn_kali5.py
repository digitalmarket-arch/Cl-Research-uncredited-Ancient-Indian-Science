"""Nilakantha's Tantrasangraha (1500): same test. Revolutions as in Narayanan 2025, table 3; epoch constants TS 1.35-38 (Sarma 1977, p. 73)."""
import sys, math
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from saturn_kali import *
import saturn_kali3 as K
R={'Sun':4320000,'Moon':57753320,'Mars':2296864,'Mercury':17937048,'Jupiter':364180,'Venus':7022268,'Saturn':146612}
DH={'Sun':0,'Moon':4+45/60+46/3600,'Mars':347+47/60,'Mercury':-36/60,'Jupiter':12+10/60,'Venus':36+13/60,'Saturn':347+20/60}
DAYS=1577917500; E0=588465.75
def ts(p,j): return (DH[p]+360*((R[p]*(j-E0)/DAYS)%1))%360
def rms(v): return math.sqrt(sum(x*x for x in v)/len(v))
def dv(p,j): return wrap((ts(p,j)-ts('Sun',j))-(K.mod(p,j)-K.mod('Sun',j)))
if __name__=='__main__':
    for y in (-3101,499,1000,1300,1400,1430,1450,1475,1500,1525,1550,1600,1700,1900):
        j=2451545+(y-2000)*365.25+80 if y!=-3101 else 588465.75
        v={p:round(dv(p,j),2) for p in K.P}; print(y,v,'rms six %.2f'%rms(list(v.values())),'without Mercury %.2f'%rms([v[p] for p in K.P if p!='Mercury']))
    b=min((rms([dv(p,2451545+(y-2000)*365.25+80) for p in K.P]),y) for y in range(-500,2000,10)); print('best, six bodies: %.2f in %d'%b)
    b=min((rms([dv(p,2451545+(y-2000)*365.25+80) for p in K.P if p!='Mercury']),y) for y in range(-500,2000,10)); print('best, without Mercury: %.2f in %d'%b)
    j=2451545+(1500-2000)*365.25+80
    print('for comparison Aryabhata in 1500:',{p:round(K.dev('Aryabhata',p,j),2) for p in K.P})
