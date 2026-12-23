"""Which neighbouring day of a Kali day number really had a solar eclipse at the place? Control: Paramesvara's six dated ones."""
import sys
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from solar_eclipse_local import *
UJ=75.77
ALA=(10.85,76.72)
SYA=(8.48,76.95)
rows=[('P 1398',1643524,1398,ALA),('P 1408',1647156,1408,ALA),('P 1413',1648722,1413,ALA),('P 1422',1652000,1422,ALA),
      ('P 1431',1655484,1431,ALA),('P 1432',1655662,1432,ALA),('N 1502',1681472,1502,SYA),('N 1517',1686847,1517,(14.51,75.81))]
for lab,kali,y,(la,lo) in rows:
    for d in (-1,0,1):
        noon=588465.5+kali+d+0.5-UJ/360.
        dt=Epoch(588465.5+kali+d+0.5).get_date()
        r=circ(noon,la,lo,y,'%s N%+d (%d-%02d-%02d)'%(lab,d,dt[0],dt[1],int(dt[2])))
