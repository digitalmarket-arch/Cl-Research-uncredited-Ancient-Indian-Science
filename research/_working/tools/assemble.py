#!/usr/bin/env python3
"""Build all files of one field from small pieces.   usage: assemble.py N [--check]

Pieces live in S/work0N/pieces/ . They are the only place where text is edited; the files in R are written by this program.
  ka/ka-N.NN.md        full धारा क case, first line "### क-N.NN शीर्षक"
  kha/kha-N.NN.md      full धारा ख case, first line "### ख-N.NN शीर्षक"
  rows/*.json          one object per file, any of these keys:
      cases    [ {exact columns of uncredited/cases.csv} ]
      kha      [ {exact columns of prior-knowledge/cases.csv} ]
      claims   [ {exact columns of claims.csv} ]
      shlokas  [ {exact columns of shlokas.csv} ]          the owner column stays blank
      sources  [ {"id","title","type","where","status","found","quote","used"} ]
      status   { "प-N.NN": "सिद्ध (क-N.NN) ..." }           final status of a hypothesis
      oneline  { "क-N.NN": "one plain sentence" }
      log      [ ["शब्द","कहाँ","क्या मिला"] ]
      myths    [ {"kind":"india|europe|textbook|unproven","text":"markdown"} ]
      open     [ {"kind":"weak|verse|unread|question|other-field|untested","text":"markdown"} ]
      glossary [ ["शब्द (word)","सरल अर्थ"] ]
  00-saransh.md 02-intro.md 03-intro.md 04-dono-paksh.md 05-nahin-ho-saka.md review.md banner.txt log-head.md
"""
import csv, glob, io, json, os, re, sys, tempfile, datetime

S = '/tmp/claude-0/s/785700075280/scratchpad'
R = '/home/user/Cl-Research-uncredited-Ancient-Indian-Science/research'
DIRS = {'1': '01-ganit', '2': '02-khagol', '3': '03-ayurveda', '4': '04-yoga-man', '5': '05-dhatu-rasayan', '6': '06-bhasha', '7': '07-vastu-krishi-anya'}
NAMES = {'2': 'खगोल विज्ञान', '3': 'आयुर्वेद और चिकित्सा', '4': 'योग और मन', '5': 'धातु और रसायन', '6': 'भाषा और व्याकरण', '7': 'वास्तु, कृषि और अन्य'}
OWNER = 'स्वयं जाँचा (हाँ/नहीं)'
N = sys.argv[1]; ONLY = '--check' in sys.argv
if N not in NAMES: sys.exit('field number 2-7 (field 1 has its own builder)')
D = f'{R}/{DIRS[N]}'; P = f'{S}/work0{N}/pieces'; warn = []


def rd(p):
    return open(p, encoding='utf-8').read().strip() if os.path.exists(p) else ''


def wr(p, t):
    if ONLY: return
    os.makedirs(os.path.dirname(p), exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p)); os.close(fd)
    with open(tmp, 'w', encoding='utf-8', newline='') as f: f.write(t)
    os.chmod(tmp, 0o644); os.replace(tmp, p)


def rcsv(p):
    with open(p, encoding='utf-8-sig', newline='') as f:
        r = csv.reader(f); h = next(r); return h, [x for x in r if any(c.strip() for c in x)]


def wcsv(p, h, rows):
    b = io.StringIO(); w = csv.writer(b); w.writerow(h); w.writerows(rows); wr(p, '\ufeff' + b.getvalue())


def key(i): return [int(x) for x in re.findall(r'\d+', i)] or [0]


def cell(t): return re.sub(r'\s*\n\s*', ' ', str(t)).replace('|', '/')


# ---- load
K = {k: [] for k in ('cases', 'kha', 'claims', 'shlokas', 'sources', 'log', 'myths', 'open', 'glossary')}
status, one, seen = {}, {}, {}
for p in sorted(glob.glob(P + '/rows/*.json')):
    b = os.path.basename(p)
    try: o = json.load(open(p, encoding='utf-8'))
    except Exception as e: warn.append(f'{b}: not valid JSON: {e}'); continue
    for k in o:
        if k not in K and k not in ('status', 'oneline'): warn.append(f'{b}: unknown key {k}')
    for k in K:
        for x in o.get(k, []):
            if k in ('cases', 'kha', 'claims', 'shlokas', 'sources'):
                i = x.get('id') if k == 'sources' else x.get('क्रम')
                if not i or not re.match(r'(क|ख|द|श|स)-%s\.\d+$' % N, i): warn.append(f'{b}: {k}: bad id {i!r}'); continue
                if i in seen: warn.append(f'{i} is defined twice: {seen[i]} and {b}'); continue
                seen[i] = b
            K[k].append(x)
    for i, v in o.get('status', {}).items():
        if i in status and status[i] != v: warn.append(f'{b}: two different states for {i}')
        status[i] = v
    one.update(o.get('oneline', {}))

# ---- tables
HEAD = {'claims': f'{R}/01-ganit/claims.csv', 'shlokas': f'{R}/01-ganit/shlokas.csv', 'cases': f'{R}/uncredited/cases.csv', 'kha': f'{R}/prior-knowledge/cases.csv'}
ROWS = {}
for k, hp in HEAD.items():
    h, old = rcsv(hp); new = []
    for x in sorted(K[k], key=lambda x: key(x['क्रम'])):
        for c in set(x) - set(h): warn.append(f"{x['क्रम']}: unknown column {c!r}")
        for c in h:
            if c not in x and c not in (OWNER, 'लिंक', 'दूसरी परंपरा की संख्या', 'खंड'): warn.append(f"{x['क्रम']}: missing column {c!r}")
        if str(x.get(OWNER, '')).strip(): warn.append(f"{x['क्रम']}: owner column must stay blank")
        new.append(['' if c == OWNER else str(x.get(c, '')).strip() for c in h])
    ROWS[k] = [dict(zip(h, r)) for r in new]
    if k in ('claims', 'shlokas'): wcsv(f'{D}/{k}.csv', h, new)
    else:
        pre = ('क-' if k == 'cases' else 'ख-') + N + '.'
        keep = [r for r in old if not r[0].startswith(pre)]
        allr = keep + new; allr.sort(key=lambda r: key(r[0])); wcsv(hp, h, allr)
hp = f'{R}/uncredited/hypotheses.csv'; h, rows = rcsv(hp); si = h.index('स्थिति'); have = {r[0] for r in rows}
for i in status:
    if i not in have: warn.append(f'status for {i}, which is not in hypotheses.csv')
for r in rows:
    if r[0] in status: r[si] = status[r[0]]
wcsv(hp, h, rows)
open_h = [r[0] for r in rows if r[0].startswith(f'प-{N}.') and r[si].startswith('जाँच बाकी')]

# ---- sources
SRC = sorted(K['sources'], key=lambda x: key(x['id'])); STAT = ('पूरा पढ़ा', 'अंश पढ़ा', 'केवल सार', 'नहीं खुला', 'देखा, नहीं मिला')
url = {}
for x in SRC:
    for c in ('title', 'type', 'where', 'status', 'found', 'used'):
        if not str(x.get(c, '')).strip(): warn.append(f"{x['id']}: empty {c}")
    if not str(x.get('status', '')).startswith(STAT): warn.append(f"{x['id']}: status must begin with one of {STAT}")
    m = re.search(r'https?://[^\s;,)]+', x.get('where', ''))
    if m: url.setdefault(m.group(0).rstrip('/.'), []).append(x['id'])
twin = {i: [j for j in L if j != i] for L in url.values() for i in L if len(L) > 1}
o = [f'# क्षेत्र {N}: {NAMES[N]} — स्रोत', '', 'हर स्रोत इस शोध में स्वयं खोला गया है, जब तक "नहीं खुला" या "केवल सार" न लिखा हो। "PDF पृष्ठ" फ़ाइल का पृष्ठ है, छपी पुस्तक का नहीं। स्रोत-संख्या का पहला अंक काम के समूह का है, इसलिए संख्याएँ बीच में छूटती हैं।', '']
for x in SRC:
    o += [f"### {x['id']} {cell(x['title'])}", f"- प्रकार: {cell(x['type'])}", f"- कहाँ खुला: {cell(x['where'])}", f"- स्थिति: {cell(x['status'])}", f"- क्या मिला: {cell(x['found'])}"]
    if str(x.get('quote', '')).strip(): o.append(f"- सीधा उद्धरण: {cell(x['quote'])}")
    o.append(f"- किसमें प्रयोग: {cell(x['used'])}")
    if x['id'] in twin: o.append('- यही स्रोत दूसरे समूह में: ' + ', '.join(twin[x['id']]))
    o.append('')
wr(f'{D}/sources.md', '\n'.join(o))
full = len({(re.search(r'https?://[^\s;,)]+', x.get('where', '')) or [x['id']])[0] for x in SRC if x['status'].startswith('पूरा पढ़ा')})

# ---- log, myths, open questions
o = [f'# खोज-लॉग, क्षेत्र {N}: {NAMES[N]}', '', rd(P + '/log-head.md') or 'यहाँ लिखा है कि क्या-क्या खोजा गया, कहाँ, और क्या मिला।', '', '| शब्द | कहाँ खोजा | क्या मिला |', '|---|---|---|']
o += ['| ' + ' | '.join(cell(c) for c in (list(x) + ['', '', ''])[:3]) + ' |' for x in K['log']]
wr(f'{D}/search-log.md', '\n'.join(o) + '\n')


def grouped(L, order, title, intro):
    o = [title, '', intro, '']; n = 0
    for k, t in order:
        X = [x for x in L if x.get('kind') == k]
        if not X: continue
        n += 1; o += [f'## {n}. {t}', '']
        for j, x in enumerate(X, 1): o += [f'**({n}.{j})** ' + x['text'].strip(), '']
    for x in L:
        if x.get('kind') not in dict(order): warn.append(f"unknown kind {x.get('kind')!r}: {x.get('text', '')[:50]}")
    return '\n'.join(o)


wr(f'{D}/myths.md', grouped(K['myths'], (('india', 'भारत के पक्ष में कहे जाने वाले दावे, जो नहीं टिके'), ('europe', 'यूरोपीय पक्ष की वे बातें जो जाँच में ग़लत निकलीं'), ('textbook', 'पाठ्यपुस्तकों की भूल या अतिशयोक्ति'), ('unproven', 'जिनका प्रमाण नहीं मिला, पर जो असत्य सिद्ध भी नहीं हुए')),
   f'# मिथक और नकारे गए दावे, क्षेत्र {N}: {NAMES[N]}', 'यहाँ वे दावे हैं जो PROMPT.md खंड 9 के नियम से जाँच में नहीं टिके। हर दावे के साथ लिखा है कि क्या खोजा और कारण क्या है।\n\n**ध्यान दें:** "प्रमाण नहीं मिला" और "असत्य सिद्ध हुआ" अलग बातें हैं।'))
wr(f'{D}/open-questions.md', grouped(K['open'], (('weak', 'दुर्बल संबंध (20-49%)'), ('verse', 'श्लोक या संख्याएँ जिन्हें मूल पुस्तक से मिलाना ज़रूरी है'), ('unread', 'जो स्रोत नहीं खुले, पर निष्कर्ष बदल सकते हैं'), ('question', 'खुले प्रश्न, जिनके लिए नया प्रमाण चाहिए'), ('other-field', 'दूसरे क्षेत्रों के लिए सुराग'), ('untested', 'जिन परिकल्पनाओं की जाँच नहीं हो सकी')),
   f'# खुले प्रश्न, क्षेत्र {N}: {NAMES[N]}', 'यहाँ वह सब है जो इस शोध में पक्का नहीं हो सका, और कौन सा प्रमाण उसे पक्का कर सकता है।'))
g = rd(f'{R}/glossary.md'); title = f'## क्षेत्र {N}: {NAMES[N]} के शब्द'
if K['glossary']:
    L, used = [], set()
    for x in K['glossary']:
        w = cell(x[0]).strip()
        if w in used or f'| {w} |' in g.split(title)[0]: continue
        used.add(w); L.append(f'| {w} | {cell(x[1])} |')
    sec = '\n'.join([title, '', '| शब्द | सरल अर्थ |', '|---|---|'] + L)
    if title in g:
        a, b = g.split(title, 1); m = re.search(r'\n## ', b); g = a + sec + ('\n' + b[m.start():] if m else '')
    else: g = g + '\n\n' + sec
    wr(f'{R}/glossary.md', g.strip() + '\n')
rv = rd(P + '/review.md')
if rv: wr(f'{D}/review.md', rv + '\n')

# ---- report
ban = rd(P + '/banner.txt') or f'> **स्थिति ({datetime.date.today():%d-%m-%Y}):** अभी अधूरा। यह रिपोर्ट मामले-दर-मामले बन रही है; सारांश और स्वतंत्र जाँच बाकी है।'
VR = ROWS['shlokas']; T = {}; head = {}


def vline(c):
    L = [r['क्रम'] for r in VR if re.search(re.escape(c) + r'(?![0-9])', r['किस दावे में प्रयोग'])]
    return ('*श्लोक-तालिका (`shlokas.csv`) में इस भाग के श्लोक:* ' + ', '.join(L) + '।') if L else ''


for sub, pre in (('ka', 'क'), ('kha', 'ख')):
    for p in glob.glob(f'{P}/{sub}/*.md'):
        t = rd(p); m = re.match(r'### ((?:क|ख)-%s\.\d+) (.*)' % N, t)
        if not m or not m[1].startswith(pre): warn.append(f'{os.path.basename(p)}: first line must be "### {pre}-{N}.NN शीर्षक"'); continue
        T[m[1]] = t; head[m[1]] = m[2].strip()
ids = lambda pre: sorted((i for i in T if i.startswith(pre)), key=key)
CR = {r['क्रम']: r for k in ('cases', 'kha') for r in ROWS[k]}
for i in T:
    if i not in CR: warn.append(f'{i}: text but no table row')
    if i not in one: warn.append(f'{i}: no "oneline" sentence')
for i in CR:
    if i not in T: warn.append(f'{i}: table row but no text')
o = [f'# क्षेत्र {N}: {NAMES[N]}', '', ban, '', rd(P + '/00-saransh.md') or '## 1. सारांश\n\nसारांश अंत में लिखा जाएगा।', '']
if ROWS['cases']:
    o += ['### तालिका: धारा क', '', '| क्र. | खोज | पूर्वता | संचरण | विश्वास | एक वाक्य में |', '|---|---|---|---|---|---|']
    o += ['| ' + ' | '.join(cell(x) for x in (r['क्रम'], r['खोज'], r['पूर्वता'], r['संचरण'], r['विश्वास'], one.get(r['क्रम'], ''))) + ' |' for r in ROWS['cases']] + ['']
if ROWS['kha']:
    o += ['### तालिका: धारा ख', '', '| क्र. | प्राचीन कथन | मेल | प्रमाण श्रेणी | विश्वास | एक वाक्य में |', '|---|---|---|---|---|---|']
    o += ['| ' + ' | '.join(cell(x) for x in (r['क्रम'], r['प्राचीन कथन'], r['मेल की श्रेणी'], r['प्रमाण श्रेणी'], r['विश्वास'], one.get(r['क्रम'], ''))) + ' |' for r in ROWS['kha']] + ['']
for pre, nn, t in (('क', 2, 'धारा क: भारतीय खोज, जिसका श्रेय नहीं मिला'), ('ख', 3, 'धारा ख: पूर्व-ज्ञान और आधुनिक पुष्टि')):
    o += ['---', '', f'## {nn}. {t}', '', rd(f'{P}/0{nn}-intro.md'), '']
    for i in ids(pre): o += [T[i], '', vline(i), '']
for f in ('04-dono-paksh.md', '05-nahin-ho-saka.md'):
    t = rd(f'{P}/{f}')
    if t: o += ['---', '', t, '']
rep = re.sub(r'\n{3,}', '\n\n', '\n'.join(o)).strip() + '\n'; wr(f'{D}/report.md', rep)

# ---- shared files
LINK = f'[`../{DIRS[N]}/report.md`](../{DIRS[N]}/report.md)'; SL = f'[`../{DIRS[N]}/sources.md`](../{DIRS[N]}/sources.md)'
short = {}
for x in SRC:
    t = cell(x['title']); short[x['id']] = t if len(t) <= 62 else t[:60].rsplit(' ', 1)[0] + ' …'


def put(path, sec):
    t = rd(path); hd = f'## क्षेत्र {N}: {NAMES[N]}'
    if hd in t:
        a, b = t.split(hd, 1); m = re.search(r'\n## क्षेत्र ', b); t = a.rstrip() + '\n\n' + sec.strip() + ('\n' + b[m.start():] if m else '')
    else: t = t.rstrip() + '\n\n' + sec.strip()
    wr(path, t.strip() + '\n')


sb = ban.replace('](review.md)', f'](../{DIRS[N]}/review.md)').replace('[`review.md`]', f'[`../{DIRS[N]}/review.md`]')
for k, path, why in (('cases', 'uncredited', 'यहाँ हर मामले का निर्णय और एक वाक्य है। पूरे मामले, श्लोक, अनुवाद और दोनों पक्ष ' + LINK + ' के खंड 2 में हैं। "असिद्ध" का अर्थ है "प्रमाण नहीं मिला", "असत्य" नहीं।'), ('kha', 'prior-knowledge', 'यहाँ हर मामले का मेल, प्रमाण श्रेणी और एक वाक्य है। पूरे मामले ' + LINK + ' के खंड 3 में हैं।')):
    if not ROWS[k]: continue
    a = [f'## क्षेत्र {N}: {NAMES[N]}', '', sb, '', why, '']; b = [f'## क्षेत्र {N}: {NAMES[N]}', '', f'हर स्रोत की स्थिति, कहाँ खुला, क्या मिला और सीधा उद्धरण {SL} में है। यहाँ हर मामले के स्रोत केवल संख्या और छोटे नाम से हैं।', '']
    for r in ROWS[k]:
        i = r['क्रम']
        v = f"पूर्वता: {r['पूर्वता']}। संचरण: {r['संचरण']}। विश्वास: {r['विश्वास']}।" if k == 'cases' else f"मेल: {r['मेल की श्रेणी']}। प्रमाण श्रेणी: {r['प्रमाण श्रेणी']}। विश्वास: {r['विश्वास']}।"
        a += [re.sub(r'।।+', '।', f"**{i} {head.get(i, r[h2])}.** {one.get(i, '')} {v} पूरा मामला: {LINK}, {i}।") if (h2 := ('खोज' if k == 'cases' else 'प्राचीन कथन')) else '', '']
        L = list(dict.fromkeys(re.findall(r'स-%s\.\d+' % N, r['स्रोत'])))
        b.append(f'- **{i}:** ' + '; '.join(f"{x} {short.get(x, '?')}" for x in L))
    put(f'{R}/{path}/report.md', '\n'.join(a)); put(f'{R}/{path}/sources.md', '\n'.join(b))
    if rv: put(f'{R}/{path}/review.md', f'## क्षेत्र {N}: {NAMES[N]}\n\nपूरी स्व-परीक्षा [`../{DIRS[N]}/review.md`](../{DIRS[N]}/review.md) में है।' + (('\n\n' + rd(P + '/review-short.md')) if rd(P + '/review-short.md') else ''))

# ---- undefined ids inside the pieces
alltext = rep + json.dumps([K, status, one], ensure_ascii=False)
defined = set(seen) | have
und = sorted({f'{a}-{b}' for a, b in re.findall(r'(प|क|ख|द|श|स)-(%s\.\d+)' % N, alltext)} - defined, key=key)
if und: warn.append('used but not defined: ' + ', '.join(und))
print(f"field {N}: {len(ROWS['cases'])} क, {len(ROWS['kha'])} ख, {len(ROWS['claims'])} claims, {len(VR)} verses, {len(SRC)} sources ({full} read in full, counted once per link), {len(K['log'])} searches, {len(K['myths'])} myths, {len(K['open'])} open; hypotheses without final status: {', '.join(open_h) or 'none'}; report {len(rep)} characters" + (' (check only, nothing written)' if ONLY else ''))
for w in warn: print('  !', w)
