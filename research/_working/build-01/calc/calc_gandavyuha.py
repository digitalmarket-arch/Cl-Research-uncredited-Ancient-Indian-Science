# -*- coding: utf-8 -*-
"""Gandavyuha (Skt, GRETIL sa_gaNDavyUhasUtra, Gv 102-104) and Buddhabhadra's Chinese (T278, juan 29):
count the steps of the chain "X of X's = Y" and check that every step is a squaring.
Usage: python3 -I calc_gandavyuha.py SKT_LINES.txt KR6e0001_029.txt [KR6e0010_045.txt KR6e0010_065.txt]
Last two: Siksananda's translation (T279, 695-699): juan 45 (chapter on the uncountable) and juan 65 (the boy in the sand)."""
import re, sys
skt = open(sys.argv[1], encoding='utf-8').read()
chi = open(sys.argv[2], encoding='utf-8').read()
# --- Sanskrit
t = re.sub(r'\(Gv \d+\)', ' ', skt)
t = re.sub(r'\s+', ' ', t)
a = t.index('śataṃ śatasahasrāṇāṃ'); b = t.index('tasya purato')
seg = t[a:b].strip(' ,')
parts = [p.strip() for p in re.split(r',', seg) if p.strip()]
print('Sanskrit: pieces', len(parts))
print(' first :', parts[:4]); print(' last  :', parts[-3:])
# --- Chinese
c = re.sub(r'<pb:[^>]*>', '', chi); c = c.replace('¶', '').replace('\n', '')
a = c.index('「百千百千名一拘梨') + 1; b = c.index('」', a)
seg = c[a:b]
steps = [s for s in re.split('；', seg.strip('。')) if s]
print('Chinese : steps', len(steps), '| count of 名一 =', seg.count('名一'))
bad = 0; prev = None
for s in steps:
    m = re.match(r'(.+?)名一(.+)$', s)
    if not m: print('  ??', s); bad += 1; continue
    x, y = m.groups()
    h = len(x) // 2
    if x[:h] != x[h:]: print('  not doubled:', s); bad += 1
    if prev is not None and x[:h] != prev: print('  chain break:', prev, '->', s)
    prev = y
print('  irregular steps:', bad, '| last name', prev)
n = seg.count('名一')
print('  value of last name = 10^(10*2^%d)' % (n - 1), '; exponent has', len(str(10 * 2 ** (n - 1))), 'digits')
# --- Sanskrit, step by step: in "X X-anam Y" the first letters of the piece must come back at once as the genitive of X
def nrm(w): return w.replace('ā','a').replace('ī','i').replace('ū','u').replace('ṃ','m').replace('ṇ','n').replace(' ','')
ok = 0; odd = []
for p in parts:
    q = nrm(p)
    f = q[:3]
    j = q.find(f, 3)
    if j < 0 or 'nam' not in q[j:]: odd.append(p)
    else: ok += 1
print('Sanskrit: pieces of the form "X, of X\'s, Y":', ok, '| other pieces:', len(odd))
for o in odd: print('    ', o)
import math
for nm,k in (('Skt, 117 names',117),('Chinese, 121 names',121)):
    base = 7 if nm.startswith('Skt') else 10
    e = base*2**(k-1)
    print(nm, ': last = 10^(%d*2^%d); exponent = %.2e' % (base,k-1,e))
print('Archimedes: last number = 10^(8*10^16); squarings needed from 10^7 to pass it:', math.ceil(math.log2(8e16/7)))
# --- Siksananda (T279): "X X = one Y"
def t279(path, start, end):
    c = open(path, encoding='utf-8').read()
    c = re.sub(r'<pb:[^>]*>', '', c).replace('¶', '').replace('\n', '')
    c = re.sub(r'\([^)]*\)', '', c)          # sound notes such as (上聲呼)
    a = c.index(start); b = c.index(end, a) + len(end)
    seg = c[a:b]; ok = bad = 0; last = None
    for s in re.split('[，；。]', seg):
        m = re.match(r'(?:此又|廣說乃至)?(.+?)為一(.+)$', s)
        if not m:
            if s and s != '廣說乃至': print('  ??', s); bad += 1
            continue
        x, y = m.groups(); h = len(x) // 2
        if x[:h] == x[h:] and len(x) % 2 == 0: ok += 1
        elif s.startswith('一百洛叉'): print('  first step:', s)
        else: print('  not doubled:', s); bad += 1
        if last is not None and x[:h] != last and not s.startswith('一百洛叉'): print('  chain break (text says "and so on"):', last, '->', s)
        last = y
    print('  squared steps:', ok, '| irregular:', bad, '| last name:', last)
if len(sys.argv) > 4:
    print('T279 juan 45:'); t279(sys.argv[3], '一百洛叉為一俱胝', '為一不可說不可說轉')
    print('T279 juan 65:'); t279(sys.argv[4], '一百洛叉為一俱胝', '為一不可說不可說轉')
