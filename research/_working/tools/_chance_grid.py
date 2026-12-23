# how likely is it that a real sky agrees by luck with a grid of 1.2 degrees? (coordinator's own remark)
import random, math
random.seed(1); N=400000; a=b=0
for _ in range(N):
    d=[random.uniform(-0.6,0.6) for _ in range(6)]
    s=sorted(abs(x) for x in d)
    if s[4]<=0.094: a+=1                       # five best of six within 0.094
    if math.sqrt(sum(x*x for x in s[:5])/5)<=0.0625: b+=1
print('five of six within 0.094 deg: 1 in %.0f ; rms of best five <= 0.0625: 1 in %.0f'%(N/max(a,1),N/max(b,1)))
print('typical rms of rounding alone (uniform +-0.6): %.2f'%(1.2/math.sqrt(12)))
