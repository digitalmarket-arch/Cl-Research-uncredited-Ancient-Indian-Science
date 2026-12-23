import sys, math, random
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from nilakantha_test import *
import saturn_kali3 as K, saturn_kali5 as N
from scipy.optimize import least_squares
J=[2451545+(y0-2000)*365.25 for y0 in [1450+i*5/365.25 for i in range(int(100*365.25/5))]]
def S_sid(j): return N.ts('Sun',j)
def modrel(p,j): return wrap(K.mod(p,j)-K.mod('Sun',j))
def tsrel(p,j): return wrap(N.ts(p,j)-N.ts('Sun',j))
def abrel(p,j): return wrap(K.ind('Aryabhata',p,j)-K.ind('Aryabhata','Sun',j))
if __name__=='__main__':
    for p in ('Mercury','Venus'):
        R=[real_elong(p,j) for j in J]; S=[S_sid(j) for j in J]
        TM=[tsrel(p,j) for j in J]; MM=[modrel(p,j) for j in J]; AM=[abrel(p,j) for j in J]
        print('=====',p,'n =',len(J),' largest real elongation from the mean Sun: %.1f / %.1f'%(max(R),min(R)))
        def E(f,rel,**k): return [wrap(f(p,s0+r,s0,**k)-x) for s0,r,x in zip(S,rel,R)]
        print('(a) own constants, own means:  TS new rule, TS means :',stats(E(new_way,TM)))
        print('                               old rule, Aryabhata means :',stats(E(old_way,AM)))
        print('(c) modern means:              TS new rule            :',stats(E(new_way,MM)))
        print('                               TS new rule, no mandakarna:',stats(E(new_way,MM,karna=False)))
        print('                               old rule (Aryabhata const.):',stats(E(old_way,MM)))
        print('                               old rule without the half step:',stats(E(old_way,MM,half=False)))
        print('    old rule with TS means     :',stats(E(old_way,TM)))
        print('    no manda at all (circle)   :',stats([wrap(sighra(SIG[p](r),r)-x) for r,x in zip(MM,R)]))
        # (b) best constants for each form
        def fit(fn,x0):
            best=None
            for a0 in range(0,360,45):
                r=least_squares(lambda v:[wrap(fn(v,s0+r_,s0)-x) for s0,r_,x in zip(S[::3],MM[::3],R[::3])],[a0]+x0)
                if best is None or r.cost<best.cost: best=r
            return best.x
        newf=lambda v,mh,s0: new_way(p,mh,s0,manda=lambda k:v[1],apo=v[0],sig=lambda k:v[2])
        oldf=lambda v,mh,s0: old_way(p,mh,s0,manda=lambda k:v[1],apo=v[0],sig=lambda k:v[2],half=False)
        oldh=lambda v,mh,s0: old_way(p,mh,s0,manda=lambda k:v[1],apo=v[0],sig=lambda k:v[2],half=True)
        for nm,fn in (('new form',newf),('old form, no half step',oldf),('old form with half step',oldh)):
            v=fit(fn,[.1,.4 if p=='Mercury' else .7]); print('(b) best constants, %-24s apogee %.0f, manda %.4f, sighra %.4f :'%(nm,v[0]%360,v[1],v[2]),stats([wrap(fn(v,s0+r,s0)-x) for s0,r,x in zip(S,MM,R)]))
