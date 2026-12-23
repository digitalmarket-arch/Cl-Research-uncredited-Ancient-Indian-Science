"""Why is the new form not better? Variants: true Sun as centre; Kepler-like; aphelia; latitudes."""
import sys, math
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from nilakantha_run import *
from saturn_kali import poly, rows
from saturn_kali3 import MOD
def true_sun(j):
    x,y,z=helio(Earth.Earth,j); return math.degrees(math.atan2(-y,-x)), math.hypot(x,y)
def real_lat(p,j):
    x,y,z=helio(M[p],j); X,Y,Z=helio(Earth.Earth,j)
    return math.degrees(math.atan2(z-Z,math.hypot(x-X,y-Y)))
if __name__=='__main__':
    jm=2451545+(1500-2000)*365.25; T=(jm-2451545)/36525
    ay=wrap(K.mod('Sun',jm)-N.ts('Sun',jm)); print('zero point of the Tantrasangraha zodiac in 1500: tropical minus its own = %.2f deg'%ay)
    for p in ('Mercury','Venus','Mars','Jupiter','Saturn'):
        pi=poly(rows(MOD[p])[5],T); print('  ',p,'real aphelion in 1500 in that zodiac: %.0f ;  Tantrasangraha apogee %d, Aryabhata %d ; e = %.4f'%((pi+180-ay)%360,APO_TS[p],APO_AB[p],poly(rows(MOD[p])[2],T)))
    es=[wrap(true_sun(j)[0]-K.mod('Sun',j)) for j in J]; print('   Sun: largest equation of centre %.2f ; real apogee in 1500 in that zodiac %.0f ; Indian apogee 78'%(max(es),(poly([282.93735,0.71946],T)-180-ay+0)%360))
    for p in ('Mercury','Venus'):
        R=[real_elong(p,j) for j in J]; S=[S_sid(j) for j in J]; MM=[modrel(p,j) for j in J]
        TS_=[true_sun(j) for j in J]; dS=[wrap(t[0]-K.mod('Sun',j)) for t,j in zip(TS_,J)]
        def EE(vals): return [wrap(v-x) for v,x in zip(vals,R)]
        # new rule, but with the true Sun as sighrocca instead of the mean Sun (own constants)
        a=[wrap(new_way(p,s+r,s+d)+d) for s,r,d in zip(S,MM,dS)]
        print(p,'new rule, own constants, TRUE Sun as centre:',stats(EE(a)))
        for nm,sunon in (('mean Sun as centre',0),('TRUE Sun as centre',1)):
            best=None
            for a0 in range(0,360,60):
                fn=lambda v:[wrap(new_way(p,s+r,s+sunon*d,manda=lambda k:v[1],apo=v[0],sig=lambda k:v[2])+sunon*d-x) for s,r,d,x in zip(S[::3],MM[::3],dS[::3],R[::3])]
                q=least_squares(fn,[a0,.05,.4 if p=='Mercury' else .7])
                if best is None or q.cost<best.cost: best=q
            v=best.x; print(p,'new form, best constants,',nm,': apogee %.0f manda %.4f sighra %.4f'%(v[0]%360 if v[1]>0 else (v[0]+180)%360,abs(v[1]),v[2]),stats(EE([wrap(new_way(p,s+r,s+sunon*d,manda=lambda k:v[1],apo=v[0],sig=lambda k:v[2])+sunon*d) for s,r,d in zip(S,MM,dS)])))
