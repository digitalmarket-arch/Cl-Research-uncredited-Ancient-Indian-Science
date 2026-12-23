import sys, math
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from saturn_kali import *
def gi(mod,y,win=59.5,n=120):
    """long-period part of the longitude (degrees), mean of VSOP minus Kepler over a window"""
    s=0
    for k in range(n):
        yy=y+(k+0.5)/n*win-win/2; jd=2451545+(yy-2000)*365.25
        s+=wrap(vsop_L(mod,jd)-kepler_true(mod,jd)[0])
    return s/n
def dms(sec):
    d=int(sec//3600); m=int((sec-3600*d)//60); return "%d°%02d'%05.2f\""%(d,m,sec-3600*d-60*m)
SID=365.2587564814815   # Surya-siddhanta sidereal year
IND={'SS':(4320000,1577917828,{'Saturn':146568,'Jupiter':364220,'Mars':2296832,'Venus':7022376,'Mercury':17937060}),
     'Aryabhata':(4320000,1577917500,{'Saturn':146564,'Jupiter':364224,'Mars':2296824,'Venus':7022388,'Mercury':17937020}),
     'Brahmagupta':(4320000000,1577916450000,{'Saturn':146567298,'Jupiter':364226455,'Mars':2296828522,'Venus':7022389492,'Mercury':17936998984})}
print("A. Indian motion in 365 days, sidereal, and with 54\" precession a year")
for k,(yrs,days,rev) in IND.items():
    for p in ('Saturn','Jupiter'):
        s=rev[p]*AS/days*365; pr=54*365/(days/yrs)
        print("  %-12s %-8s %s  +prec %s"%(k,p,dms(s),dms(s+pr)))
print("B. modern: apparent mean motion in 365 days (tropical, mean equinox of date), Saturn and Jupiter")
ys=list(range(-1000,2001,50)); G={}
for name,mod in (('Saturn',Saturn),('Jupiter',Jupiter)):
    G[name]=[gi(mod,y) for y in ys]
def rate(name,mod,i):
    # numerical derivative of long-period part over 100 y + mean rate at that date
    y=ys[i]; d=(G[name][i+1]-G[name][i-1])*3600/(ys[i+1]-ys[i-1])   # arcsec per Julian year
    T=(y-2000)/100; c=rows(mod)[0]; m=(c[1]+2*c[2]*T+3*c[3]*T*T)*3600/100
    return (m+d)*365/365.25, m*365/365.25, G[name][i]*60
if __name__=="__main__":
  for i in range(1,len(ys)-1):
      s=rate('Saturn',Saturn,i); j=rate('Jupiter',Jupiter,i)
      if ys[i]%100==0: print("  %5d  Sat GI %+6.1f' rate %s  | Jup GI %+6.1f' rate %s"%(ys[i],s[2],dms(s[0]),j[2],dms(j[0])))
