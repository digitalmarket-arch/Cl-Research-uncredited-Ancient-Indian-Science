import sys
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from solar_eclipse_local import *
UJ=75.77
places={'Trivandrum (Syanandura)':(8.48,76.95),'Trkkantiyur (Nilakantha)':(10.87,75.92),'Alattur (Paramesvara)':(10.64,76.54),'Rameswaram':(9.29,79.31),'Harihar (Karnataka)':(14.51,75.81),'Kodungallur':(10.23,76.20)}
for kali,y in ((1681472,1502),(1686847,1517)):
    j0=588465.5+kali     # sunrise at Ujjain/Lanka is j0+0.25 local; civil day
    print('Kali day',kali,'-> Julian Day',j0,'date (Julian calendar)',Epoch(j0+0.5).get_date())
    noon=j0+0.5-UJ/360.
    for n,(la,lo) in places.items():
        res=circ(noon,la,lo,y,n)
        if res:
            r=res[0]
            rs=sunset(noon-0.45,la,lo,y,rise=True); ss=sunset(noon,la,lo,y)
            print('        first contact %.2f ghatikas after sunrise; last contact %.2f ghatikas after sunrise, %.2f ghatikas before sunset'%((r[0][0]-rs)*60,(r[2][0]-rs)*60,(ss-r[2][0])*60))
