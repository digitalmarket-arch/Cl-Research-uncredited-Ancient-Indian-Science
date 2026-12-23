#!/usr/bin/env python3
"""Compare one passage of the Susruta-samhita in all witnesses.
usage: susruta.py STHANA.ADHYAYA.VERSE [more ...]    e.g. susruta.py 1.16.28 2.5.33 5.8.36
       susruta.py --chapter 2.5 [WITNESS-REGEX]       print a whole chapter (default: critical-edition)
Witnesses: K = Kathmandu KL 699, palm leaf, dated 878 CE; N = NAK 1-1079, paper, undated; H = NAK 5-333, paper, Nepal era 663 (663+880 = about 1543 CE);
critical-edition = the Susruta Project's provisional text from K, N, H; vulgate-1938 = Y. T. Acharya's printed edition.
'covers' says whether the witness has the neighbouring verses, so that a missing verse means something."""
import sys, os, re, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skt

meta, _, _, _ = pickle.load(open(skt.BASE + '/index.pkl', 'rb'))
W = [(i, m[0].split('/', 1)[1]) for i, m in enumerate(meta) if m[0].startswith('SUSRUTA-NEPAL/') and 'Gayadasa' not in m[0]]
T = {i: [(m.group(1), m.group(2)) for l in open(f'{skt.BASE}/txt/{i}.txt', encoding='utf-8').read().split('\n') for m in [re.match(r'(.*?)\s*\[([^\[\]]*)\]$', l)] if m] for i, _ in W}
ORDER = ['vulgate-1938', 'critical-edition', 'K-878CE', 'N', 'H']


def key(w):
    s = w.split('.')[0]
    return ORDER.index(s) if s in ORDER else 9


def show(s):
    return skt.deva(s)


a = sys.argv[1:]
if a and a[0] == '--chapter':
    ch, rx = a[1], (a[2] if len(a) > 2 else 'critical-edition')
    for i, w in W:
        if re.search(rx, w):
            L = [(t, k) for t, k in T[i] if re.match(r'SS\.' + re.escape(ch) + r'(\.|$)', k)]
            if L:
                print('##', w)
                for t, k in L:
                    print(f'{k}: {show(t)}')
    sys.exit()
for v in a:
    print('########', v)
    s, c, n = v.split('.')[:3]
    num = int(re.match(r'\d+', n).group())
    for i, w in sorted(W, key=lambda x: key(x[1])):
        ch = [(t, k) for t, k in T[i] if k.startswith(f'SS.{s}.{c}.')]
        if not ch:
            continue
        hit = [(t, k) for t, k in ch if re.match(rf'SS\.{s}\.{c}\.{num}(?!\d)', k)]
        for t, k in hit:
            print(f'{w} [{k}]\n    {t}\n    {show(t)}')
        if not hit:
            nums = sorted({int(m.group(1)) for _, k in ch for m in [re.match(rf'SS\.{s}\.{c}\.(\d+)', k)] if m})
            near = [x for x in nums if abs(x - num) <= 3]
            print(f'{w}: NOT THERE; chapter has {len(nums)} numbered verses, last {nums[-1] if nums else "-"}, neighbours present: {near}')
