import sys
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from solar_eclipse_local import *
UJ=75.77
for lab,k,y in (('10 Nov 1425',1653387,1425),('19 Aug 1430',1655130,1430)):
    print(lab,Epoch(588465.5+k+0.5).get_date())
    for n,(la,lo) in {'Gokarna':(14.55,74.32),'Alattur (Nila)':(10.85,76.72),'mouth of the Nila (Ponnani)':(10.78,75.92)}.items():
        noon=588465.5+k+0.5-UJ/360.
        r=circ(noon,la,lo,y,n)
        ss=sunset(noon,la,lo,y,h0=-0.833); print('        visible sunset',hm(topo(ss,la,lo,y)[3]))
