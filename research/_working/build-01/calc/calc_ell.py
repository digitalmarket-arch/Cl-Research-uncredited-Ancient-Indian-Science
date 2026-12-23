import math
def ellE(a,b):
    # perimeter of ellipse with full axes a>=b  via AGM
    A,B=a/2,b/2
    if B==0: return 4*A
    x,y=A,B; s=0;p=1; c2=A*A-B*B; s=c2/2*1; t=0.5
    # use Simpson fine integration instead
    n=20000; h=(math.pi/2)/n
    f=lambda th: math.sqrt((A*math.cos(th))**2+(B*math.sin(th))**2)
    S=f(0)+f(math.pi/2)
    for i in range(1,n): S+= (4 if i%2 else 2)*f(i*h)
    return 4*S*h/3
def mah(a,b): return math.sqrt(4*a*a+6*b*b)
def mah_g(a,b): return 2*(a+b/2)
def kep(a,b): return math.pi*(a+b)/2
def mahpi(a,b): return math.sqrt(4*a*a+(math.pi**2-4)*b*b)
def rms(a,b): return math.pi*math.sqrt((a*a+b*b)/2)
a,b=36,12
E=ellE(a,b); print('ex 36,12 exact',E,'fine rule',mah(a,b),'gross',mah_g(a,b),'kepler',kep(a,b))
print('area exact',math.pi*a*b/4,'mah fine',mah(a,b)*b/4,'gross',mah_g(a,b)*b/4)
print('ratio  exact   mah%   kep%   mah_true_pi%  gross% rms%')
mx=[0]*5
for i in range(0,101):
    r=i/100; E=ellE(1,r)
    e=[100*(g(1,r)/E-1) for g in (mah,kep,mahpi,mah_g,rms)]
    mx=[max(m,abs(v),key=abs) if abs(v)>abs(m) else m for m,v in zip(mx,e)]
    if i%10==0: print('%.2f %.5f  '%(r,E)+' '.join('%+7.2f'%v for v in e))
print('max abs',mx)
# where is mah better than kepler
prev=None
for i in range(0,1001):
    r=i/1000;E=ellE(1,r) if i%10==0 else None
    if E is None: continue
    better=abs(mah(1,r)-E)<abs(kep(1,r)-E)
    if better!=prev: print('at ratio',r,'mah better' if better else 'kepler better'); prev=better
