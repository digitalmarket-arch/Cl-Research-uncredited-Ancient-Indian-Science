"""Latitude of Mercury and Venus: old way (node taken from the mean own longitude) against the new way (from the manda-corrected own longitude). Criterion as in section 0."""
import sys, math
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from nilakantha_run2 import *
NODE_AB={'Mercury':20,'Venus':60}
def lat(p,mh,S,new,node,i,manda=None,apo=None,sig=None):
    manda=manda or MANDA_TS[p]; apo=APO_TS[p] if apo is None else apo; sig=sig or SIG[p]
    k=(mh-apo)%360; rho=manda(k); Lc=mh-asn(rho*s(k)); H=avisesa(rho,k)
    L=Lc if new else mh; h=H if new else 1.0
    ks=L-S; g=sig(ks)*h; D=math.hypot(1+g*c(ks),g*s(ks))
    return asn(h*s(i)*s(L-node)/D)
if __name__=='__main__':
    jm=2451545-500*365.25; T=(jm-2451545)/36525
    ay=wrap(K.mod('Sun',jm)-N.ts('Sun',jm))
    for p in ('Mercury','Venus'):
        r=rows(MOD[p]); print(p,'real node in 1500 in that zodiac %.1f, Aryabhata %d ; inclination %.2f, as seen from the Earth at the mean distance %.2f'%((poly(r[4],T)-ay)%360,NODE_AB[p],poly(r[3],T),poly(r[3],T)*r[1][0]))
        B=[real_lat(p,j) for j in J]; S=[S_sid(j) for j in J]; MM=[modrel(p,j) for j in J]
        print('  size of the real latitude itself: ',stats(B))
        for new in (0,1):
            e=[lat(p,s0+r_,s0,new,NODE_AB[p],2)-b for s0,r_,b in zip(S,MM,B)]
            print('  own constants (2 deg, node of the Aryabhatiya),','new' if new else 'old',':',stats(e))
            fn=lambda v:[lat(p,s0+r_,s0,new,v[0],v[1])-b for s0,r_,b in zip(S[::3],MM[::3],B[::3])]
            v=least_squares(fn,[NODE_AB[p],2.4]).x
            print('  best node %.1f and size %.2f,'%(v[0],v[1]),'new' if new else 'old',':',stats([lat(p,s0+r_,s0,new,v[0],v[1])-b for s0,r_,b in zip(S,MM,B)]))
