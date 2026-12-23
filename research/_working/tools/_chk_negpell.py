# independent check of the counts in case kha-1.06 (coordinator)
from math import isqrt
def period(N):
    a0=isqrt(N); m,d,a=0,1,a0; k=0
    while True:
        m=d*a-m; d=(N-m*m)//d; a=(a0+m)//d; k+=1
        if a==2*a0: return k
def two(N): return any(isqrt(N-a*a)**2==N-a*a for a in range(isqrt(N)+1))
def primes(n):
    f=[];p=2
    while p*p<=n:
        while n%p==0: f.append(p); n//=p
        p+=1
    if n>1: f.append(n)
    return f
sol=two_only=block=rest=exc=tot=sf=sfs=0; r=[]
for N in range(2,2001):
    if isqrt(N)**2==N: continue
    tot+=1
    s=period(N)%2==1; t=two(N); f=primes(N)
    if s: sol+=1
    if s and not t: exc+=1
    if t and not s:
        two_only+=1
        if N%4==0 or any(p%4==3 for p in f): block+=1
        else: rest+=1; r.append(N)
    if len(set(f))==len(f) and all(p%4!=3 for p in f):
        sf+=1; sfs+=s
print("N",tot,"solvable",sol,"exceptions",exc,"two squares but no integer solution",two_only,"blocked",block,"rest",rest,r[:8],"squarefree",sf,"with solution",sfs)
