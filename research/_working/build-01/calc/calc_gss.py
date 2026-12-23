from fractions import Fraction as F
# cock-fight: rule GSS 6.268.5-269.5 with fractions 2/3 and 3/4, gain 12
def rule(a,b,c,d,p):
    # x: hand-money of the owner whose promised return is a/b of the stake; y: of the one with c/d
    x=F((c+d)*b,(c+d)*b-(a+b)*c)*p
    y=F((a+b)*d,(a+b)*d-(c+d)*a)*p
    return x,y
x,y=rule(2,3,3,4,12)
print('stakes',x,y)
print('bird 1 wins:',x-F(3,4)*y,' bird 2 wins:',y-F(2,3)*x)
# check general: random
import random
bad=0
for _ in range(2000):
    b=random.randint(2,9);a=random.randint(1,b-1);d=random.randint(2,9);c=random.randint(1,d-1);p=random.randint(1,30)
    try: X,Y=rule(a,b,c,d,p)
    except ZeroDivisionError: continue
    if X-F(c,d)*Y!=p or Y-F(a,b)*X!=p: bad+=1
print('bad',bad)
