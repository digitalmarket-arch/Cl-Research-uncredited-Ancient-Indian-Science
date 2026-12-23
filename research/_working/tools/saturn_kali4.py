"""Same test for Ptolemy (Almagest) as for Aryabhata: mean longitudes relative to the mean Sun, against modern theory."""
import sys, math
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from saturn_kali import *
from saturn_kali2 import gi, IND
import saturn_kali3 as K
def sx(*a): return sum(x/60**i for i,x in enumerate(a))
D={'Sun':sx(0,59,8,17,13,12,31),'Moon':sx(13,10,34,58,33,30,30),'Saturn':sx(0,2,0,33,31,28,51),'Jupiter':sx(0,4,59,14,26,46,31),'Mars':sx(0,31,26,36,53,51,33),
   'aV':sx(0,36,59,25,53,11,28),'aM':sx(3,6,24,6,59,35,50)}
E0={'Sun':330.75,'Moon':41+22/60,'Saturn':296+43/60,'Jupiter':184+41/60,'Mars':3+32/60,'aV':71+7/60,'aM':21+55/60}
J0=1448638.0; AL=29.9/360
def pt(p,jdut):
    d=jdut+AL-J0
    f=lambda k:E0[k]+D[k]*d
    if p=='Venus': return f('Sun')+f('aV')
    if p=='Mercury': return f('Sun')+f('aM')
    return f(p)
P=K.P
def devP(p,jdut):
    jl=jdut+K.UJ     # K.mod expects local Ujjain time
    return wrap((pt(p,jdut)-pt('Sun',jdut))-(K.mod(p,jl)-K.mod('Sun',jl)))
def rms(v): return math.sqrt(sum(x*x for x in v)/len(v))
if __name__=='__main__':
    for y in (-746,-300,-128,1,100,130,137,150,200,300,499,1000):
        j=2451545+(y-2000)*365.25+80
        d={p:round(devP(p,j),2) for p in P}
        print(y,d,'rms six %.2f'%rms(list(d.values())),'without Mercury %.2f'%rms([d[p] for p in P if p!='Mercury']))
    best=min((rms([devP(p,2451545+(y-2000)*365.25+80) for p in P if p!='Mercury']),y) for y in range(-700,1000,10)); print('best without Mercury',best)
    best=min((rms([devP(p,2451545+(y-2000)*365.25+80) for p in P]),y) for y in range(-700,1000,10)); print('best six',best)
    j=2451545+(137-2000)*365.25+80; print('Sun itself, Ptolemy minus modern (tropical) in 137:',round(wrap(pt('Sun',j)-K.mod('Sun',j+K.UJ)),2))
    # Aryabhata around his own time in steps of 5 years
    for y in (476,490,499,505,510,515,523,540,560): 
        j=2451545+(y-2000)*365.25+80; v=[K.dev('Aryabhata',p,j) for p in P]; print('Aryabhata',y,[round(x,2) for x in v],'without Mercury %.3f'%rms([x for p,x in zip(P,v) if p!='Mercury']))
