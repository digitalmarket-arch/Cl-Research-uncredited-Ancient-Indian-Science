"""own calculation for k-1.29: Moon's manda correction, Bhaskara II's parameters.
R=3438', manda epicycle 31;36 deg, mean motion 790'35", anomaly motion 783'54" (per day)"""
from math import sin,cos,asin,sqrt,radians,degrees
R=3438.0; p=31+36/60.; k=p/360.; n=790+35/60.; w=783+54/60.
W=radians(w/60.)
def eq(a): return degrees(asin(k*sin(a)))*60   # arc of equation, minutes
def true_rate(a): return n - degrees(k*cos(a)/sqrt(1-(k*sin(a))**2)*W)*60   # exact instantaneous, minutes/day
def rule37(a): return n - k*cos(a)*w               # kotiphala*w/R
def day(a): return n-(eq(a+W)-eq(a))               # difference of two sunrises
# old rule: tabular sine difference (24 sines of 225')
T=[0]+[round(R*sin(radians(3.75*i))) for i in range(1,25)]
def table(a):
    m=degrees(a)*60; q=int(m//5400); r=m%5400
    s=1
    if q==0: idx=int(r//225); d=T[idx+1]-T[idx]; s=1
    elif q==1: r2=5400-r; idx=int((r2-1e-9)//225); d=T[idx+1]-T[idx]; s=-1
    elif q==2: idx=int(r//225); d=T[idx+1]-T[idx]; s=-1
    else: r2=5400-r; idx=int((r2-1e-9)//225); d=T[idx+1]-T[idx]; s=1
    return n - s*d*w/225*k
print("k=%.6f"%k)
print("anomaly  exact   rule37  day-diff  table | day-exact rule-exact table-exact")
for d in (0,15,30,45,60,75,90,105,120,150,180):
    a=radians(d)
    print("%5d  %7.2f %7.2f %7.2f %7.2f | %6.2f %6.3f %6.2f"%(d,true_rate(a),rule37(a),day(a),table(a),day(a)-true_rate(a),rule37(a)-true_rate(a),table(a)-true_rate(a)))
A=[radians(x/10.) for x in range(0,3600)]
print("max |day-exact| %.2f at %.1f"%max((abs(day(a)-true_rate(a)),degrees(a)) for a in A))
print("max |rule-exact| %.3f at %.1f"%max((abs(rule37(a)-true_rate(a)),degrees(a)) for a in A))
print("max |table-exact| %.2f at %.1f"%max((abs(table(a)-true_rate(a)),degrees(a)) for a in A))
# Ptolemy's rule VI.4: increment of equation for 1 deg of anomaly times hourly motion in anomaly
def ptol(a): return n-(eq(a+radians(1))-eq(a))*(w/60.)
print("max |Ptolemy-type 1deg diff - exact| %.2f at %.1f"%max((abs(ptol(a)-true_rate(a)),degrees(a)) for a in A))
print("range of true motion: %.1f to %.1f minutes/day"%(min(true_rate(a) for a in A),max(true_rate(a) for a in A)))
# timing effect: event h hours after sunrise, tithi-end; relative speed Moon-Sun ~ (true-59.1)
for h in (2,6,12,24):
    m=0
    for a in A:
        # true displacement in h hours
        t=h/24.
        disp=n*t-(eq(a+W*t)-eq(a))
        dday=day(a)*t; dinst=rule37(a)*t
        rel=true_rate(a)-59.13
        e1=abs(dday-disp)/rel*24*60; e2=abs(dinst-disp)/rel*24*60
        m=max(m,e1) if False else m
    e1=max(abs(day(a)*h/24.-(n*h/24.-(eq(a+W*h/24.)-eq(a))))/(true_rate(a)-59.13)*1440 for a in A)
    e2=max(abs(rule37(a)*h/24.-(n*h/24.-(eq(a+W*h/24.)-eq(a))))/(true_rate(a)-59.13)*1440 for a in A)
    print("event %2d h after sunrise: largest time error, day-motion %.1f min, rule37 %.1f min"%(h,e1,e2))
# al-Khwarizmi table 61-66 (Neugebauer p.105-106): is it cosine-like?
sun={0:142,30:143,60:145,90:148,120:151,150:153,180:154}
print("sun table vs 148-6cos:",[(d,v,round(148-6*cos(radians(d)),1)) for d,v in sun.items()])
# karnabhukti: R*w/K + apogee motion, with the iterated hypotenuse (K solves K^2=(R+kK cos a)^2+(kK sin a)^2)
def Kit(a):
    # K^2(1-k^2) - 2RkK cos a - R^2 = 0
    A_=1-k*k; B_=-2*R*k*cos(a); C_=-R*R
    return (-B_+sqrt(B_*B_-4*A_*C_))/(2*A_)
def karna(a): return (n-w)+w*R/Kit(a)
print("karnabhukti (iterated hyp.) error at 0,45,90,135,180:",[round(karna(radians(d))-true_rate(radians(d)),2) for d in (0,45,90,135,180)])
print("max |karnabhukti-exact| %.2f at %.1f"%max((abs(karna(a)-true_rate(a)),degrees(a)) for a in A))
# Sun: epicycle 13;40, mean motion 59'8"
# verse 39 (sighra): true rate = S' - R cos(E) (S'-M')/K ; exact?
import random
from math import atan2,pi
def theta(M,Sg,r): return atan2(R*sin(M)+r*sin(Sg),R*cos(M)+r*cos(Sg))
def wrap(x): return (x+pi)%(2*pi)-pi
mx=0
for _ in range(5000):
    M=random.uniform(0,2*pi); Sg=random.uniform(0,2*pi); r=random.uniform(0.05,0.95)*R
    m1=random.uniform(0.001,0.03); s1=random.uniform(0.001,0.03)
    h=1e-5
    num=wrap(theta(M+m1*h,Sg+s1*h,r)-theta(M-m1*h,Sg-s1*h,r))/(2*h)
    K=sqrt((R*cos(M)+r*cos(Sg))**2+(R*sin(M)+r*sin(Sg))**2)
    E=wrap(theta(M,Sg,r)-M)
    f=s1-R*cos(E)*(s1-m1)/K
    mx=max(mx,abs(f-num))
print("verse 39 vs numerical derivative, 5000 random cases, largest difference: %.1e rad/day"%mx)
# valana: sin eps cos lam/cos dec = d(dec)/d(lam)
eps=radians(24); mx2=0
for x in range(0,360,1):
    l=radians(x+0.3); h=1e-6
    dec=lambda t: asin(sin(eps)*sin(t))
    num=(dec(l+h)-dec(l-h))/(2*h); mx2=max(mx2,abs(num-sin(eps)*cos(l)/cos(dec(l))))
print("valana rule vs d(dec)/d(lambda): largest difference %.1e"%mx2)
# finite half-disc 16': jya difference/half disc vs rule
b=radians(16/60.); mx3=max(abs((sin(radians(x)+b)-sin(radians(x)))/b-cos(radians(x))) for x in range(360))
print("half disc 16': (sin(x+b)-sin x)/b - cos x, largest %.4f"%mx3)
