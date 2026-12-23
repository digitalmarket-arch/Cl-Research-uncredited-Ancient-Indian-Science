import sys
sys.path.insert(0,'/tmp/claude-0/s/785700075280/scratchpad/tools')
from saturn_kali import *
import saturn_kali3 as K, saturn_kali5 as N, saturn_kali4 as Pt
j=588465.75
print('Kali epoch, degrees ahead (+) or behind (-) the mean Sun')
print('real sky (modern theory)   ',{p:round(wrap(K.mod(p,j,False)-K.mod('Sun',j)),1) for p in K.P})
print('Tantrasangraha 1.35-38     ',{p:round(wrap(N.ts(p,j)-N.ts('Sun',j)),1) for p in K.P})
print('Brahmagupta                ',{p:round(wrap(K.ind('Brahmagupta',p,j)-K.ind('Brahmagupta','Sun',j)),1) for p in K.P})
print('Aryabhata, Suryasiddhanta  ',{p:round(wrap(K.ind('Aryabhata',p,j)-K.ind('Aryabhata','Sun',j)),1) for p in K.P})
print('Ptolemy carried back       ',{p:round(wrap(Pt.pt(p,j-K.UJ)-Pt.pt('Sun',j-K.UJ)),1) for p in K.P})
j=1903397.0
print('499: Ptolemy carried forward minus real', {p:round(Pt.devP(p,j-K.UJ),2) for p in K.P})
