#!/usr/bin/env python3
"""Safe editing and checking of the research CSV tables (UTF-8 with BOM, Hindi headers).

show   CSV                     header and one line per row
add    CSV ROWS.json           append rows; ROWS.json is a list of objects keyed by the exact column names
set    CSV ID COLUMN VALUE     change one cell of the row whose first column is ID
check  FIELD_DIR|CSV ...       structural check: columns, duplicate ids, empty required cells, blank owner column
lint   FILE.md ...             flag words that PROMPT.md section 3.7 forbids, and exaggeration
audit  N                       whole-field audit for field N (1-7): files present, row counts, sources by status,
                               ids used but never defined, ids defined twice, criteria changed since pre-registration
"""
import sys, csv, json, os, re

OWNER = 'स्वयं जाँचा (हाँ/नहीं)'
MAYBE_EMPTY = {OWNER, 'लिंक', 'दूसरी परंपरा की संख्या', 'खंड'}


def read(p):
    with open(p, encoding='utf-8-sig', newline='') as f:
        r = csv.reader(f); h = next(r); return h, [x for x in r if any(c.strip() for c in x)]


def write(p, h, rows):
    with open(p, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f); w.writerow(h); w.writerows(rows)


def check(p):
    h, rows = read(p); bad = 0; seen = set()
    for n, r in enumerate(rows, 2):
        if len(r) != len(h):
            print(f'  {p}: row {n} has {len(r)} cells, header has {len(h)}'); bad += 1; continue
        d = dict(zip(h, r))
        if r[0] in seen:
            print(f'  {p}: duplicate id {r[0]}'); bad += 1
        seen.add(r[0])
        e = [c for c in h if not d[c].strip() and c not in MAYBE_EMPTY]
        if e:
            print(f'  {p}: {r[0]} empty: {", ".join(e)}'); bad += 1
        if d.get(OWNER, '').strip():
            print(f'  {p}: {r[0]} the owner column must stay blank'); bad += 1
    print(f'{p}: {len(rows)} rows, {bad} problem(s)')
    return bad


R = '/home/user/Cl-Research-uncredited-Ancient-Indian-Science/research'
DIRS = {'1': '01-ganit', '2': '02-khagol', '3': '03-ayurveda', '4': '04-yoga-man', '5': '05-dhatu-rasayan', '6': '06-bhasha', '7': '07-vastu-krishi-anya'}
STAT = ['पूरा पढ़ा', 'अंश पढ़ा', 'केवल सार', 'नहीं खुला', 'देखा, नहीं मिला']


def nukta(t):
    import unicodedata
    return unicodedata.normalize('NFC', t).replace('ढ़', 'ढ़').replace('ड़', 'ड़')


def audit(n):
    import subprocess, io
    d = f'{R}/{DIRS[n]}'; bad = 0
    need = ['report.md', 'claims.csv', 'shlokas.csv', 'sources.md', 'search-log.md', 'myths.md', 'review.md', 'open-questions.md']
    miss = [f for f in need if not os.path.exists(f'{d}/{f}') or os.path.getsize(f'{d}/{f}') < 600]
    print('missing or nearly empty files:', miss or 'none'); bad += len(miss)
    text = {}
    for p in [f'{d}/{f}' for f in need] + [f'{R}/{x}' for x in ('uncredited/report.md', 'uncredited/hypotheses.csv', 'uncredited/cases.csv', 'uncredited/sources.md', 'uncredited/review.md', 'prior-knowledge/report.md', 'prior-knowledge/cases.csv', 'prior-knowledge/sources.md', 'prior-knowledge/review.md')]:
        if os.path.exists(p):
            text[p] = nukta(open(p, encoding='utf-8-sig').read())
    # defined ids
    defs = {}
    for f, k in (('uncredited/hypotheses.csv', 'प'), ('uncredited/cases.csv', 'क'), ('prior-knowledge/cases.csv', 'ख'), (f'{DIRS[n]}/claims.csv', 'द'), (f'{DIRS[n]}/shlokas.csv', 'श')):
        h, rows = read(f'{R}/{f}'); ids = [r[0] for r in rows if r[0].startswith(f'{k}-{n}.')]
        defs[k] = set(ids); print(f'{f}: {len(ids)} rows for field {n}')
        if len(ids) != len(set(ids)): print('  duplicate ids!'); bad += 1
    src = text.get(f'{d}/sources.md', '')
    blocks = re.split(r'(?m)^###\s+', src)[1:]; sid = {}; st = {}
    for b in blocks:
        m = re.match(r'(स-%s\.\d+)' % n, b)
        if not m: continue
        if m[1] in sid: print('  source id defined twice:', m[1]); bad += 1
        sid[m[1]] = b; q = re.search(r'स्थिति[:*\s]*([^\n(।]*)', b); v = (q[1] if q else '').strip(' *:|')
        k = next((x for x in STAT if v.startswith(nukta(x))), '??'); st.setdefault(k, []).append(m[1])
        if k == '??': print('  no valid status line in', m[1], repr(v[:40])); bad += 1
        if k in (nukta(STAT[0]), STAT[0], STAT[1]) and 'http' not in b: print('  no link in', m[1]); bad += 1
    print('sources defined:', len(sid), {k: len(v) for k, v in st.items()})
    full = len(st.get('पूरा पढ़ा', [])) or len(st.get(nukta('पूरा पढ़ा'), []))
    if full < 20: print(f'  ONLY {full} sources read in full; PROMPT.md needs 20'); bad += 1
    defs['स'] = set(sid)
    used = {}
    for p, t in text.items():
        for k, num in re.findall(r'(प|क|ख|द|श|स)-(%s\.\d+)' % n, t):
            used.setdefault(k, {}).setdefault(f'{k}-{num}', set()).add(os.path.relpath(p, R))
    for k in 'पकखदशस':
        und = {i: f for i, f in used.get(k, {}).items() if i not in defs.get(k, set())}
        for i, f in sorted(und.items()): print(f'  {i} is used in {", ".join(sorted(f))} but never defined'); bad += 1
        idle = sorted(i for i in defs.get(k, set()) if len(used.get(k, {}).get(i, ())) < 2 and k in 'शस')
        if idle: print(f'  defined but never cited elsewhere ({k}): {", ".join(idle[:40])}')
    # pre-registration
    tag = subprocess.run(['git', '-C', R, 'log', '--format=%H', '--grep', f'^क्षेत्र {n}: परिकल्पनाएँ और कसौटियाँ'], capture_output=True, text=True).stdout.split()
    if tag:
        old = subprocess.run(['git', '-C', R, 'show', f'{tag[-1]}:research/uncredited/hypotheses.csv'], capture_output=True, text=True).stdout.lstrip('\ufeff')
        o = {r[0]: r for r in csv.reader(io.StringIO(old)) if r}; h, rows = read(f'{R}/uncredited/hypotheses.csv')
        ch = [r[0] for r in rows if r[0] in o and [r[1], r[6], r[7]] != [o[r[0]][1], o[r[0]][6], o[r[0]][7]]]
        new = [r[0] for r in rows if r[0].startswith(f'प-{n}.') and r[0] not in o]; gone = [i for i in o if i.startswith(f'प-{n}.') and i not in {r[0] for r in rows}]
        print(f'pre-registered {sum(i.startswith("प-"+n+".") for i in o)} hypotheses; changed text/criteria: {ch or "none"}; added later: {new or "none"}; removed: {gone or "none"}'); bad += len(ch) + len(gone)
    else: print('  no pre-registration commit found'); bad += 1
    for f in (f'{DIRS[n]}/claims.csv', f'{DIRS[n]}/shlokas.csv', 'uncredited/hypotheses.csv', 'uncredited/cases.csv', 'prior-knowledge/cases.csv'): bad += check(f'{R}/{f}')
    print(f'AUDIT field {n}: {bad} problem(s)')


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    if a[0] == 'show':
        h, rows = read(a[1]); print(' | '.join(h))
        for r in rows: print(' | '.join(c.replace('\n', ' ')[:60] for c in r))
    elif a[0] == 'add':
        h, rows = read(a[1]); new = json.load(open(a[2], encoding='utf-8')); ids = {r[0] for r in rows}
        for o in new:
            x = set(o) - set(h)
            if x: sys.exit(f'unknown column(s): {x}\nallowed: {h}')
            if str(o.get(h[0], '')) in ids: sys.exit(f'duplicate id {o.get(h[0])}')
            if str(o.get(OWNER, '')).strip(): sys.exit('the owner column must stay blank')
            ids.add(str(o[h[0]])); rows.append([str(o.get(c, '')) for c in h])
        write(a[1], h, rows); print(f'added {len(new)}, now {len(rows)} rows')
    elif a[0] == 'set':
        h, rows = read(a[1]); k = h.index(a[3]); hit = [r for r in rows if r[0] == a[2]]
        if not hit: sys.exit('no such id')
        if a[3] == OWNER: sys.exit('the owner column must stay blank')
        hit[0][k] = a[4]; write(a[1], h, rows); print('ok')
    elif a[0] == 'check':
        t = 0
        for p in a[1:]:
            for q in ([os.path.join(p, f) for f in sorted(os.listdir(p)) if f.endswith('.csv')] if os.path.isdir(p) else [p]):
                t += check(q)
        sys.exit(1 if t else 0)
    elif a[0] == 'audit': audit(a[1])
    elif a[0] == 'lint':
        rx = re.compile('सर्वप्रथम|सबसे पहले (?:खोज|आविष्कार)|सब कुछ वेद|चुरा|चोरी|विश्वगुरु|निस्संदेह|अद्वितीय|महानतम|चमत्कार')
        for p in a[1:]:
            for n, l in enumerate(open(p, encoding='utf-8'), 1):
                for m in rx.finditer(l): print(f'{p}:{n}: "{m.group()}" … {l.strip()[:110]}')
    else: sys.exit(__doc__)


main()
