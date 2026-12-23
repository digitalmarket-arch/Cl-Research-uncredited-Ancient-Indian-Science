# -*- coding: utf-8 -*-
"""क-1.30: घोड़े की चाल (turagapada) के श्लोकों की जाँच। चलाना: python3 calc_turaga.py
Rudrata 5.15, Namisadhu's key verse, Ratnakara (Haravijaya 43.145-146), Somesvara (Manasollasa 5.12.623-625),
Vedanta Desika (Padukasahasra 30.19-20); whole-board extensions; counts of all half-board tours."""
import sys, os, random, subprocess, tempfile, shutil
sys.setrecursionlimit(10000)
R,C=4,8
kn=lambda a,b: sorted((abs(a[0]-b[0]),abs(a[1]-b[1])))==[1,2]
def nb(p):
    r,c=divmod(p,C)
    for a,b in ((1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)):
        if 0<=r+a<R and 0<=c+b<C: yield (r+a)*C+c+b
def solve(grid,text,eq=lambda a,b:a==b):
    """all knight paths that visit every square once and whose syllables spell text"""
    N=len(grid); out=[]; used=[False]*N; path=[]
    def go(k):
        if k==N: out.append(path[:]); return
        for p in (range(N) if k==0 else nb(path[-1])):
            if not used[p] and eq(grid[p],text[k]):
                used[p]=True; path.append(p); go(k+1); path.pop(); used[p]=False
    go(0); return out
def P(m):
    """square numbers -> list of (row, column) in the order of the tour"""
    n=sum(len(r) for r in m); p=[None]*n
    for r,row in enumerate(m):
        for c,x in enumerate(row): p[x-1]=(r,c)
    return p
def table(path):
    n=[0]*len(path)
    for k,p in enumerate(path,1): n[p]=k
    return '\n'.join('   '+' '.join('%2d'%x for x in n[r*C:r*C+C]) for r in range(R))
idx=lambda q:[r*C+c for r,c in q]
RUD=[[1,30,9,20,3,24,11,26],[16,19,2,29,10,27,4,23],[31,8,17,14,21,6,25,12],[18,15,32,7,28,13,22,5]]      # diagram in Murray 1913 and Jacobi 1896
RAT=[[26,11,24,5,20,9,30,7],[23,4,27,10,29,6,19,16],[12,25,2,21,14,17,8,31],[3,22,13,28,1,32,15,18]]      # found below; = Murthy 2020, fig. 8
SOM=[[12,39,24,59,10,37,34,7],[25,60,11,38,23,8,21,36],[40,13,58,9,48,35,6,33],[61,26,51,54,57,22,47,20],[14,41,56,63,52,49,32,5],[27,62,53,50,55,64,19,46],[42,15,2,29,44,17,4,31],[1,28,43,16,3,30,45,18]]  # Murthy 2020, fig. 2
print('1. RUDRATA 5.15')
v='से ना ली ली ली ना ना ली ली ना ना ना ना ली ली ली ना ली ना ली ले ना ली ना ली ली ली ना ना ना ना ली'.split(); p=P(RUD)
print('   diagram is a legal tour of the 4x8 half board:',len(set(p))==32 and all(kn(a,b) for a,b in zip(p,p[1:])),'; verse read along it gives the same verse:',[v[i] for i in idx(p)]==v)
s=solve(v,v); print('   tours that reproduce the verse:',len(s),'; the diagram is one of them:',idx(p) in s)
seen=set(); cyc=[]
for k in range(32):
    c=[]; x=k
    while x not in seen: seen.add(x); c.append(x+1); x=idx(p)[x]
    if c: cyc.append(c)
print('   cycles of the tour as a permutation:',sorted(map(len,cyc)),': a verse that reproduces itself can hold at most',len(cyc),'different syllables')
print('2. NAMISADHU, key verse')
cons='क ख ग घ ङ च छ ज झ ञ ट ठ ड ढ ण त थ द ध न प फ ब भ म य र ल व श ष स'.split()
key='क श झ न ग भ ट य त ध ख व ञ र घ ब ष ज थ ढ प च म ठ द ण स छ ल ड फ ङ'.split()
print('   32 different consonants:',len(set(key))==32,'; their order numbers give the diagram:',[cons.index(k)+1 for k in key]==[x for r in RUD for x in r])
print('3. RATNAKARA, Haravijaya 43.145 (grid) -> 43.146 (read)')
tail=' सा दि मा या द से वि ता सा स ह स्त त या शा न्त सा रा हि त स मि द्यु ता'
t='स ह सा दि त से ना शा त या से सा हि त द्यु ता या ता वि त्र स्त रा सा द्धा स भा मा त द न न्त सित्'.split()
from collections import Counter
# printed text; the errata of the edition (sodhanapatra) correct the last syllable सित् to मित्; manuscript ख has "तन्न/तत्र तनना" for "हाततनना"
for lab,first,last in (('as printed','भा से द्धा हा त त न ना','सित्'),('with the errata मित्','भा से द्धा हा त त न ना','मि'),('errata, ms ख read as तत्र','भा से द्धा त त्र त न ना','मि')):
    g=(first+tail).split(); u=t[:-1]+[last]; assert len(g)==32==len(u)
    s=solve(g,u); print('  ',lab,': tours without any licence',len(s),'; syllables that do not match:',dict(Counter(g)-Counter(u)),dict(Counter(u)-Counter(g)))
print('   that tour = RAT:',idx(P(RAT))==s[0])
g=('भा से द्धा हा त त न ना'+tail).split(); w={'त':{'हा'},'त्र':{'त'}}; s=solve(g,t[:-1]+['मि'],eq=lambda a,b:a==b or a in w.get(b,()))
print('   printed text with हा, त allowed for त, त्र : tours',len(s),'; = RAT:',idx(P(RAT)) in s)
print(table(s[0]))
print('4. RATNAKARA AND RUDRATA')
A=[(r,7-c) for r,c in P(RUD)]; B=P(RAT); E=lambda q:{frozenset(x) for x in zip(q,q[1:])}
print('   Ratnakara = mirror image of Rudrata with the first seven squares reversed:',B==A[:7][::-1]+A[7:],'; common steps',len(E(A)&E(B)),'of 31')
print('5. WHOLE BOARD (not in the texts)')
for name,q in (('Rudrata',P(RUD)),('Ratnakara',P(RAT))):
    for lab,f in (('repeated on the second half',lambda r,c:(r+4,c)),('half-turn copy on the second half',lambda r,c:(7-r,7-c))):
        full=q+[f(*x) for x in q]; ok=len(set(full))==64 and all(kn(a,b) for a,b in zip(full,full[1:]))
        if ok: print('  ',name,lab,': legal; closed:',kn(full[-1],full[0]),'; opposite squares differ by 32:',all((full.index((7-r,7-c))-full.index((r,c)))%64==32 for r,c in full))
print('6. DESIKA, Padukasahasra 30.19 (grid) -> 30.20 (read)')
a='स्थि रा ग सां स दा रा ध्या वि ह ता क त ता म ता स त्पा दु के स रा सा मा रं ग रा ज प दं न य'.split()
b='स्थि ता स म य रा ज त्पा ग त रा मा द के ग वि दु रं ह सां स न्न ता दा सा ध्या ता प क रा स रा'.split()
r=[a[i] for i in idx(P(RUD))]; print('   read along the tour of Rudrata: differences only',[(x,y) for x,y in zip(r,b) if x!=y])
print('   tours that give 30.20:',len(solve(a,b,eq=lambda x,y:x==y or (x,y) in (('दं','द'),('न','न्न')))))
print('6b. BHOJA, Sarasvatikanthabharana 2.306 (grid) -> 2.308 (read)')
a='बा ला सु का ल बा ला का का न्ति ला ल क ला लि ता स स्वा सु त व ती सा रा द र्पि का व्र त ग र्धि त'.split()
b='बा ला ल लि त ती व्र स्वा सु क ला रा ग त र्पि का सु द न्ति का व र्धि ता वा सा का ला त ल ला स का'.split()
s=solve(a,b,eq=lambda x,y:x==y or (x,y)==('बा','वा')); print('   tours that give 2.308:',len(s),'; = tour of Rudrata:',s==[idx(P(RUD))])
print('7. SOMESVARA, Manasollasa 5.12.623-625')
rows={'च':0,'ग':1,'न':2,'द':3,'ट':4,'र':5,'स':6,'प':7}; vow={'':0,'ा':1,'ि':2,'ी':3,'ु':4,'ू':5,'े':6,'ै':7}
txt='प सि पु से टै ने चै गू नी चु गि च ना ट सा पी सू पै रे दै गे दू गु चि ग दा र पा सी पू सै टे नै चे नू गै चू गी चा न टा स पि सु पे रै दे नु टू री दि टु रि दी रु टि दु नि ची गा द रा टी रू'.split()
Q=[(rows[x[0]],vow[x[1:]]) for x in txt]
print('   64 different squares:',len(set(Q))==64==len(Q),'; all 63 steps are knight moves:',all(kn(x,y) for x,y in zip(Q,Q[1:])),'; closed:',kn(Q[-1],Q[0]),'; same as Murthy fig. 2:',P(SOM)==Q)
N={(r,c):[(r+x,c+y) for x in (-2,-1,1,2) for y in (-2,-1,1,2) if abs(x)!=abs(y) and 0<=r+x<8 and 0<=c+y<8] for r in range(8) for c in range(8)}
say={(0,0):2,(0,1):3}; ok=True
for (r,c),n in N.items():
    r1,c1=min(r,7-r),min(c,7-c); d,e=min(r1,c1),max(r1,c1)
    text= 2 if (d,e)==(0,0) else 3 if (d,e)==(0,1) else 4 if d==0 else 4 if (d,e)==(1,1) else 6 if d==1 else 8
    ok&= text==len(n)
print('   move counts 2,3,4,4,6,8 of 5.12.573-576 correct for all 64 squares:',ok)
def warn(path):
    used={path[0]}; hit=ch=0
    for k in range(63):
        o=[q for q in N[path[k]] if q not in used]
        if len(o)>1:
            w={q:sum(1 for x in N[q] if x not in used) for q in o}; ch+=1; hit+= w[path[k+1]]==min(w.values())
        used.add(path[k+1])
    return hit,ch
h,c=warn(Q); print('   goes to a square with the fewest exits in',h,'of',c,'choices = %.0f%%'%(100*h/c))
if '--sample' in sys.argv:
    random.seed(1759); q=Q[:]; S=[]
    for it in range(400000):
        if random.random()<.5: q.reverse()
        i=q.index(random.choice(N[q[-1]])); q[i+1:]=q[i+1:][::-1]
        if it>5000 and it%40==0: x,y=warn(q); S.append(x/y)
    print('   random tours (sample %d, end reversals): mean %.0f%%, share as high as Somesvara %.1f%%'%(len(S),100*sum(S)/len(S),100*sum(x>=h/c for x in S)/len(S)))
print('8. ALL TOURS OF THE HALF BOARD')
code=r'''
#include <stdio.h>
#include <stdint.h>
static uint32_t N[32]; static int path[32]; static long long total,rep,half,near; static unsigned char E[4][32][32];
static int kn(int a,int b,int c,int d){int x=a-c,y=b-d;if(x<0)x=-x;if(y<0)y=-y;return (x==1&&y==2)||(x==2&&y==1);}
static void done(void){int s=path[0],e=path[31],best=0;total++; if(kn(e/8,e%8,s/8+4,s%8))rep++; if(kn(e/8,e%8,7-s/8,7-s%8))half++;
 for(int q=0;q<4;q++){int n=0;for(int k=0;k<31;k++)n+=E[q][path[k]][path[k+1]];if(n>best)best=n;} if(best>=30)near++;}
static void go(int p,uint32_t used,int k){path[k-1]=p;if(k==32){done();return;}uint32_t left=~used,t=left;int low=0;
 while(t){int q=__builtin_ctz(t);t&=t-1;int d=__builtin_popcount(N[q]&(left|(1u<<p)));if(!d)return;if(d==1&&++low>1)return;}
 uint32_t m=N[p]&left;while(m){int q=__builtin_ctz(m);m&=m-1;go(q,used|(1u<<q),k+1);}}
int main(){int M[4][8]={{1,30,9,20,3,24,11,26},{16,19,2,29,10,27,4,23},{31,8,17,14,21,6,25,12},{18,15,32,7,28,13,22,5}},Q[33];
 for(int r=0;r<4;r++)for(int c=0;c<8;c++){Q[M[r][c]]=r*8+c;uint32_t b=0;for(int x=0;x<4;x++)for(int y=0;y<8;y++)if(kn(r,c,x,y))b|=1u<<(x*8+y);N[r*8+c]=b;}
 for(int s=0;s<4;s++)for(int k=1;k<32;k++){int a=Q[k],b=Q[k+1],x=a/8,y=a%8,z=b/8,w=b%8;if(s&1){y=7-y;w=7-w;}if(s&2){x=3-x;z=3-z;}E[s][x*8+y][z*8+w]=E[s][z*8+w][x*8+y]=1;}
 for(int s=0;s<32;s++)go(s,1u<<s,1);
 printf("   directed tours %lld (undirected %lld); continue by repetition %lld (%.1f%%); close by half-turn %lld (%.1f%%); share 30 or more of 31 steps with Rudrata's tour or its mirror images %lld\n",total,total/2,rep,100.0*rep/total,half,100.0*half/total,near);return 0;}
'''
if shutil.which('gcc'):
    d=tempfile.mkdtemp(dir=os.environ.get('TMPDIR') or '/tmp/claude-0/s/785700075280/scratchpad'); f=os.path.join(d,'k.c'); open(f,'w').write(code)
    subprocess.run(['gcc','-O2','-o',os.path.join(d,'k'),f],check=True); print(subprocess.run([os.path.join(d,'k')],capture_output=True,text=True).stdout.rstrip()); shutil.rmtree(d)
else: print('   (gcc not found)')
