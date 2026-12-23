#!/usr/bin/env python3
"""Local Sanskrit corpus search and verse verification.

build                      build the index (GRETIL, SARIT, DCS, ashtadhyayi data)
files  [REGEX]             list indexed texts whose name matches
find   QUERY [--in RE] [--ctx N] [--max N] [--exact]
                           find a verse/phrase (Devanagari or IAST), fuzzy, anywhere in the corpora
show   FILE_ID START [END] print lines of one text in IAST and Devanagari
verify CSV [--col NAME]    check every verse of a shlokas.csv/claims.csv against the corpora
"""
import sys, os, re, html, json, bisect, unicodedata, argparse, csv, mmap, pickle
from multiprocessing import Pool

HOME = '/home/user'
BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'skt-index')
GRETIL = HOME + '/indology/gretil-mirror/gretil.sub.uni-goettingen.de/gretil'
SARIT = HOME + '/sarit/sarit-corpus'
DCS = HOME + '/oliverhellwig/sanskrit/dcs/data/conllu/files'
ASHTA = HOME + '/ashtadhyayi-com/data'

# ---------- Devanagari -> IAST ----------
V = dict(zip('अआइईउऊऋॠऌॡएऐओऔ', 'a ā i ī u ū ṛ ṝ ḷ ḹ e ai o au'.split()))
M = dict(zip('ािीुूृॄॢॣेैोौ', 'ā i ī u ū ṛ ṝ ḷ ḹ e ai o au'.split()))
C = dict(zip('कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहळ',
             'k kh g gh ṅ c ch j jh ñ ṭ ṭh ḍ ḍh ṇ t th d dh n p ph b bh m y r l v ś ṣ s h ḻ'.split()))
O = {'ं': 'ṃ', 'ः': 'ḥ', 'ँ': 'm̐', 'ऽ': "'", '।': '|', '॥': '||', 'ॐ': 'oṃ', '\u200c': '', '\u200d': ''}
D = {chr(0x966 + i): str(i) for i in range(10)}


def dev2iast(s):
    if not re.search('[\u0900-\u097f]', s):
        return s
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c in C:
            out.append(C[c])
            j = i + 1
            if j < n and s[j] == '़':
                j += 1
            if j < n and s[j] == '्':
                i = j + 1
                continue
            if j < n and s[j] in M:
                out.append(M[s[j]])
                i = j + 1
                continue
            out.append('a')
            i = j
            continue
        out.append(V.get(c) or M.get(c) or O.get(c, D.get(c, c)) if c in V or c in M or c in O or c in D else c)
        i += 1
    return ''.join(out)


TR = str.maketrans({'ā': 'A', 'ī': 'I', 'ū': 'U', 'ṛ': 'q', 'ṝ': 'q', 'ḷ': 'x', 'ḹ': 'x', 'ḻ': 'l',
                    'ś': 'z', 'ṣ': 'S', 'ṭ': 'w', 'ḍ': 'W', 'ṅ': 'n', 'ñ': 'n', 'ṇ': 'n', 'ṃ': 'n', 'ṁ': 'n',
                    'm': 'n', 'n': 'n', 'ḥ': 'H'})


def norm(s):
    s = unicodedata.normalize('NFC', dev2iast(s)).lower()
    s = s.replace('r̥̄', 'ṝ').replace('r̥', 'ṛ').replace('l̥', 'ḷ').replace('m̐', 'ṃ')
    return re.sub('[^a-zA-Z]', '', s.translate(TR))


def clean(t):
    t = re.sub(r'(?s)<(style|script).*?</\1>', '', t)
    t = re.sub(r'<(br|/p|/div|/l|/lg|/ab|/h\d|/li|/tr)[^>]*>', '\n', t)
    t = re.sub(r'<[^>]+>', '', t)
    return html.unescape(t).replace('\xa0', ' ')


def parse(job):
    kind, path, name = job
    try:
        if kind in ('gretil', 'sarit'):
            raw = open(path, encoding='utf-8', errors='replace').read()
            if raw.count('\ufffd') > 50:
                return None
            L = [re.sub(r'\s+', ' ', l).strip() for l in clean(raw).split('\n')]
            L = [l for l in L if l]
        elif kind == 'dcs':
            L = []
            for f in sorted(os.listdir(path)):
                if not f.endswith('.conllu'):
                    continue
                ch = cnt = ''
                for l in open(os.path.join(path, f), encoding='utf-8'):
                    if l.startswith('## chapter:'):
                        ch = l.split(':', 1)[1].strip()
                    elif l.startswith('# text ='):
                        txt = l[8:].strip()
                    elif l.startswith('# sent_counter'):
                        cnt = l.split('=')[1].strip()
                    elif l.startswith('# sent_subcounter'):
                        L.append(f'{txt}   [{ch} · {cnt}]')
        else:
            raw = open(path, encoding='utf-8').read()
            L = []
            try:
                d = json.loads(raw)
                if isinstance(d, dict) and 'data' in d and isinstance(d['data'], list):
                    for r in d['data']:
                        lab = r.get('i') or r.get('num') or r.get('id') or ''
                        for k, v in r.items():
                            if isinstance(v, str) and re.search('[\u0900-\u097f]', v) and k in ('s', 'text', 'artha', 'ss', 'pc', 'title', 'arth'):
                                L.append(f'[{lab}·{k}] {v}')
                elif isinstance(d, dict):
                    for k, v in d.items():
                        for part in str(v).split('\n'):
                            if part.strip():
                                L.append(f'[{k}] {part.strip()}')
            except json.JSONDecodeError:
                L = [l.strip() for l in raw.split('\n') if l.strip()]
        return name, path, L, [norm(l) for l in L]
    except Exception as e:  # report, do not hide
        return ('ERR', path, repr(e))


def jobs():
    J = []
    d = GRETIL + '/corpustei/transformations/html'
    for f in sorted(os.listdir(d)):
        if f.endswith('.htm'):
            J.append(('gretil', f'{d}/{f}', 'GRETIL-TEI/' + f[:-4]))
    for r, _, fs in os.walk(GRETIL + '/1_sanskr'):
        for f in sorted(fs):
            if re.search(r'u\.htm$', f):
                J.append(('gretil', f'{r}/{f}', 'GRETIL-OLD/' + os.path.relpath(r, GRETIL + '/1_sanskr').replace('/', '.') + '/' + f[:-4]))
    for f in sorted(os.listdir(SARIT)):
        if f.endswith('.xml') and not f.startswith(('00-', 'saritcorpus')):
            J.append(('sarit', f'{SARIT}/{f}', 'SARIT/' + f[:-4]))
    for f in sorted(os.listdir(DCS)):
        J.append(('dcs', f'{DCS}/{f}', 'DCS/' + unicodedata.normalize('NFC', f)))
    for sub in ('sutraani', 'mahabhashyam', 'vakyapadeeyam', 'shiksha', 'shivasutra', 'tarkasangraha', 'paramalaghumanjoosha', 'bhushanasara', 'paribhashendushekhar', 'pratyahara', 'unaadi', 'ganapath', 'linganushasanam'):
        p = f'{ASHTA}/{sub}'
        for f in sorted(os.listdir(p)) if os.path.isdir(p) else []:
            if f.endswith('.txt') and 'english' not in f:
                J.append(('ashta', f'{p}/{f}', f'ASHTA/{sub}.{f[:-4]}'))
    return J


def build():
    os.makedirs(BASE + '/txt', exist_ok=True)
    meta, starts, fids, lnos, off, errs = [], [], [], [], 0, []
    with open(BASE + '/norm.bin', 'wb') as nb, Pool(4) as pool:
        for r in pool.imap(parse, jobs(), chunksize=4):
            if r is None:
                continue
            if r[0] == 'ERR':
                errs.append(r)
                continue
            name, path, L, N = r
            fid = len(meta)
            open(f'{BASE}/txt/{fid}.txt', 'w', encoding='utf-8').write('\n'.join(L))
            for k, s in enumerate(N):
                if s:
                    b = s.encode('ascii')
                    starts.append(off); fids.append(fid); lnos.append(k)
                    nb.write(b); off += len(b)
            nb.write(b'#' * 50); off += 50
            meta.append((name, path, len(L)))
    from array import array
    pickle.dump((meta, array('q', starts), array('i', fids), array('i', lnos)), open(BASE + '/index.pkl', 'wb'), protocol=5)
    print(f'{len(meta)} texts, {len(starts)} lines, {off/1e6:.0f} MB normalized, {len(errs)} errors')
    for e in errs[:10]:
        print(e)


class Index:
    def __init__(self):
        self.meta, self.starts, self.fids, self.lnos = pickle.load(open(BASE + '/index.pkl', 'rb'))
        f = open(BASE + '/norm.bin', 'rb')
        self.mm = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)

    def loc(self, off):
        k = bisect.bisect_right(self.starts, off) - 1
        return self.fids[k], self.lnos[k]

    def lines(self, fid):
        return open(f'{BASE}/txt/{fid}.txt', encoding='utf-8').read().split('\n')

    def search(self, q, only=None, exact=False, limit=8, min_score=60):
        from rapidfuzz import fuzz
        n = norm(q)
        if len(n) < 6:
            sys.exit('query too short after normalisation')
        res, seen = [], set()
        allowed = None
        if only:
            allowed = {i for i, m in enumerate(self.meta) if re.search(only, m[0], re.I)}
            if not allowed:
                sys.exit(f'no indexed text matches {only!r}')

        def scan(pat, delta, cap):
            p, c = self.mm.find(pat), 0
            while p != -1 and c < cap:
                fid, ln = self.loc(p)
                if allowed is None or fid in allowed:
                    c += 1
                    a = max(0, p - delta)
                    if (fid, a // 40) not in seen:
                        seen.add((fid, a // 40))
                        pad = 6
                        w = self.mm[max(0, a - pad):a + len(n) + pad].decode('ascii')
                        res.append((fuzz.partial_ratio(n, w) if len(w) >= len(n) else fuzz.ratio(n, w), p, fid, ln))
                p = self.mm.find(pat, p + 1)

        scan(n.encode(), 0, 400)
        if not exact and not any(r[0] > 99 for r in res):
            step = max(4, len(n) // 14)
            for i in range(0, max(1, len(n) - 9), step):
                scan(n[i:i + 10].encode(), i, 300)
        res = sorted({(round(s, 1), f, l) for s, _, f, l in res if s >= min_score}, reverse=True)
        out, used = [], set()
        for s, f, l in res:
            if (f, l // 3) in used:
                continue
            used.add((f, l // 3)); out.append((s, f, l))
            if len(out) >= limit:
                break
        return out


def deva(s):
    from indic_transliteration import sanscript
    return sanscript.transliterate(s, sanscript.IAST, sanscript.DEVANAGARI) if re.search('[a-zāīūṛ]', s) else s


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['build', 'files', 'find', 'show', 'verify'])
    ap.add_argument('args', nargs='*')
    ap.add_argument('--in', dest='only'); ap.add_argument('--ctx', type=int, default=1)
    ap.add_argument('--max', type=int, default=6); ap.add_argument('--exact', action='store_true')
    ap.add_argument('--col', default='मूल श्लोक')
    a = ap.parse_args()
    if a.cmd == 'build':
        return build()
    ix = Index()
    if a.cmd == 'files':
        for i, m in enumerate(ix.meta):
            if not a.args or re.search(a.args[0], m[0], re.I):
                print(i, m[0], f'({m[2]} lines)')
    elif a.cmd == 'find':
        hits = ix.search(' '.join(a.args), a.only, a.exact, a.max)
        if not hits:
            print('no match')
        for s, f, l in hits:
            L = ix.lines(f)
            print(f'== {s}%  file {f} {ix.meta[f][0]}  line {l}')
            for k in range(max(0, l - a.ctx), min(len(L), l + a.ctx + 2)):
                print(f'   {k}: {L[k][:400]}')
                print(f'       {deva(L[k][:400])}')
    elif a.cmd == 'show':
        f, s = int(a.args[0]), int(a.args[1]); e = int(a.args[2]) if len(a.args) > 2 else s + 10
        L = ix.lines(f); print('==', ix.meta[f][0], ix.meta[f][1])
        for k in range(max(0, s), min(len(L), e + 1)):
            print(f'{k}: {L[k][:900]}\n    {deva(L[k][:900])}')
    elif a.cmd == 'verify':
        bad = 0
        for r in csv.DictReader(open(a.args[0], encoding='utf-8-sig')):
            v = (r.get(a.col) or '').strip()
            tag = r.get('क्रम', ''); ref = ' '.join(x for x in (r.get('ग्रंथ') or r.get('ग्रंथ और श्लोक संख्या'), r.get('खंड'), r.get('अध्याय'), r.get('श्लोक संख्या')) if x)
            if len(norm(v)) < 6:
                print(f'--    {tag} {ref}: no verse text'); continue
            h = ix.search(v, limit=2, min_score=50)
            s = h[0][0] if h else 0
            flag = 'OK   ' if s >= 88 else ('CHECK' if s >= 72 else 'NONE ')
            bad += s < 88
            print(f'{flag} {s:5}  {tag} {ref}  ->  ' + ('; '.join(f'{ix.meta[f][0]} line {l} ({sc}%)' for sc, f, l in h) or 'not found'))
        print(f'{bad} verse(s) need a manual check')


if __name__ == '__main__':
    main()
