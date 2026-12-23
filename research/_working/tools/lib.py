#!/usr/bin/env python3
"""Local library: find, download and turn sources into readable text.

find  REGEX                 search the IJHS article catalogue (title/url) and the IGNCA scanned-book list
ijhs  NAME_OR_URL ...       download IJHS article(s), extract or OCR text -> lib/ijhs/NAME.txt
book  ACCNO PAGES [LANG]    IGNCA scanned book: OCR pages e.g. 120-140 -> lib/books/ACCNO/pNNNN.txt (prints them)
bookall ACCNO [LANG]        OCR the whole book (slow, run in background)
pmc   PMCID ...             full text of open-access PubMed Central article(s) -> lib/pmc/PMCID.txt
arxiv ID ...                full arXiv paper(s), e.g. 1504.01234 or math/0511111 -> lib/arxiv/ID.txt
url   URL NAME [LANG]       any other reachable PDF/HTML -> lib/web/NAME.txt
iasearch QUERY [ROWS]       search archive.org items, e.g. 'title:(asiatick researches) AND year:1790' or free words
ia    ID [ID ...]           full OCR text of archive.org item(s) -> lib/ia/ID.txt (use the item id from iasearch)
doi   DOI [DOI ...]         check that a DOI is real: title, authors, journal, year, volume, pages (Crossref)
cr    QUERY [ROWS]          find the DOI of an article from title/author words (Crossref)
grep  REGEX [SUBDIR]        search everything already in the library (with page markers)

LANG is a tesseract language string such as eng, san+eng, hin+eng, fra, deu, lat (default eng).
Every .txt has "=== page N ===" markers (N = PDF page, not the printed page number).
"""
import sys, os, re, subprocess, html, tempfile, shutil
from concurrent.futures import ThreadPoolExecutor

S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB, DL = S + '/lib', S + '/dl'
IJHS = 'https://insa.nic.in/writereaddata/UpLoadedFiles/IJHS/'
W = int(os.environ.get('LIBW', 4))


def sh(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def fetch(url, out, tries=4):
    if os.path.exists(out) and os.path.getsize(out) > 0:
        return True
    os.makedirs(os.path.dirname(out), exist_ok=True)
    tmp = out + '.part'
    for _ in range(tries):
        r = sh('curl', '-sS', '-L', '-f', '--max-time', '240', '-C', '-', '-o', tmp, url)
        if r.returncode == 0:
            os.rename(tmp, out)
            return True
        if r.returncode in (22, 56) and '40' in r.stderr:
            break
    print('FAILED', url, r.stderr.strip()[-160:])
    return False


def npages(pdf):
    m = re.search(r'Pages:\s+(\d+)', sh('pdfinfo', pdf).stdout)
    return int(m.group(1)) if m else 0


def ocr(pdf, p, lang, dpi=230):
    with tempfile.TemporaryDirectory(dir=S) as d:
        sh('pdftoppm', '-r', str(dpi), '-gray', '-f', str(p), '-l', str(p), '-png', pdf, d + '/x')
        f = [x for x in os.listdir(d) if x.endswith('.png')]
        if not f:
            return ''
        env = dict(os.environ, OMP_THREAD_LIMIT='1')
        return sh('tesseract', f'{d}/{f[0]}', '-', '-l', lang, '--psm', '3', env=env).stdout


def pdf2txt(pdf, out, lang='eng'):
    if os.path.exists(out) and os.path.getsize(out) > 200:
        return
    n = npages(pdf)
    pages = []
    for p in range(1, n + 1):
        pages.append(sh('pdftotext', '-layout', '-f', str(p), '-l', str(p), pdf, '-').stdout)
    need = [i for i, t in enumerate(pages) if len(re.sub(r'\s', '', t)) < 120]
    if need:
        with ThreadPoolExecutor(W) as ex:
            for i, t in zip(need, ex.map(lambda i: ocr(pdf, i + 1, lang), need)):
                pages[i] = t
    open(out, 'w', encoding='utf-8').write(''.join(f'\n=== page {i+1} ===\n{t}' for i, t in enumerate(pages)))


def report(name, out):
    t = open(out, encoding='utf-8').read()
    print(f'OK {name}: {t.count("=== page ")} pages, {len(t.split())} words -> {out}')


def find(rx):
    n = 0
    for l in open(DL + '/ijhs_catalog.tsv', encoding='utf-8'):
        if re.search(rx, l, re.I):
            y, t, u = l.rstrip('\n').split('\t')
            print(f'IJHS {y} | {t} | {u.rsplit("/", 1)[1]}'); n += 1
    print(f'-- {n} IJHS articles')
    m = 0
    for l in open(DL + '/ignca_list.txt', encoding='utf-8'):
        if re.search(rx, l, re.I):
            print('IGNCA', re.sub(r'\s{2,}', ' | ', l.strip())[:190]); m += 1
    print(f'-- {m} IGNCA lines (first number = ACCNO)')


def ijhs(names):
    for n in names:
        n = n.rsplit('/', 1)[-1]
        n = n[:-4] if n.lower().endswith('.pdf') else n
        pdf, out = f'{LIB}/ijhs/{n}.pdf', f'{LIB}/ijhs/{n.replace("%20", "_")}.txt'
        if fetch(IJHS + n + '.pdf', pdf):
            pdf2txt(pdf, out); report(n, out)


def bookpdf(acc):
    pdf = f'{LIB}/books/{acc}.pdf'
    if os.path.exists(pdf) and not npages(pdf):
        os.rename(pdf, pdf + '.part')
    return pdf if fetch(f'https://ignca.gov.in/Asi_data/{acc}.pdf', pdf) else None


def bookpages(acc, a, b, lang, echo=True):
    pdf = bookpdf(acc)
    if not pdf:
        return
    n = npages(pdf); d = f'{LIB}/books/{acc}'; os.makedirs(d, exist_ok=True)
    a, b = max(1, a), min(n, b)
    todo = [p for p in range(a, b + 1) if not os.path.exists(f'{d}/p{p:04d}.txt')]

    def one(p):
        t = ocr(pdf, p, lang)
        open(f'{d}/p{p:04d}.txt', 'w', encoding='utf-8').write(f'=== page {p} ===\n' + t)
    with ThreadPoolExecutor(W) as ex:
        list(ex.map(one, todo))
    print(f'OK book {acc}: PDF has {n} pages; {a}-{b} ready in {d}/')
    if echo:
        for p in range(a, b + 1):
            print(open(f'{d}/p{p:04d}.txt', encoding='utf-8').read())


def pmc(ids):
    for i in ids:
        i = i if i.upper().startswith('PMC') else 'PMC' + i
        out = f'{LIB}/pmc/{i}.txt'
        if not os.path.exists(out):
            r = sh('curl', '-sS', '--max-time', '40', f'https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={i}.&max-keys=50')
            k = sorted(x for x in re.findall(r'<Key>([^<]+)</Key>', r.stdout) if x.endswith('.txt'))
            if not k:
                print(f'NOT OPEN {i}: not in the PMC open-access bucket'); continue
            if not fetch('https://pmc-oa-opendata.s3.amazonaws.com/' + k[-1], out):
                continue
        t = open(out, encoding='utf-8', errors='replace').read()
        print(f'OK {i}: {len(t.split())} words -> {out}')


def arxiv(ids):
    for i in ids:
        i = re.sub(r'(?i)^arxiv:', '', i)
        base = re.sub(r'v\d+$', '', i)
        if '/' in base:
            cat, num = base.split('/'); pre = f'arxiv/{cat.split(".")[0]}/pdf/{num[:4]}/{num}v'
        else:
            pre = f'arxiv/arxiv/pdf/{base[:4]}/{base}v'
        r = sh('curl', '-sS', '--max-time', '40', f'https://storage.googleapis.com/storage/v1/b/arxiv-dataset/o?prefix={pre}&fields=items(name)')
        k = sorted(re.findall(r'"name":\s*"([^"]+\.pdf)"', r.stdout), key=lambda x: int(re.search(r'v(\d+)\.pdf', x).group(1)))
        if not k:
            print(f'NOT FOUND {i} in the arXiv bucket'); continue
        nm = base.replace('/', '_'); pdf, out = f'{LIB}/arxiv/{nm}.pdf', f'{LIB}/arxiv/{nm}.txt'
        if fetch('https://storage.googleapis.com/arxiv-dataset/' + k[-1], pdf):
            pdf2txt(pdf, out); report(k[-1].rsplit('/', 1)[1], out)


def url(u, name, lang='eng'):
    raw, out = f'{LIB}/web/{name}.raw', f'{LIB}/web/{name}.txt'
    if not fetch(u, raw, 2):
        return
    if open(raw, 'rb').read(5) == b'%PDF-':
        pdf2txt(raw, out, lang)
    else:
        t = open(raw, encoding='utf-8', errors='replace').read()
        t = re.sub(r'(?is)<(script|style).*?</\1>', '', t); t = re.sub(r'(?i)<(br|/p|/div|/li|/tr|/h\d)[^>]*>', '\n', t)
        t = html.unescape(re.sub(r'<[^>]+>', '', t)); t = '\n'.join(x.strip() for x in t.split('\n') if x.strip())
        open(out, 'w', encoding='utf-8').write('=== page 1 ===\n' + t)
    report(name, out)


UA = ['-A', 'research-script/1.0']


def getjson(u, t=45):
    import json
    for k in range(3):
        r = sh('curl', '-sS', '--max-time', str(t), *UA, u)
        try:
            return json.loads(r.stdout)
        except ValueError:
            e = (r.stderr or r.stdout)[:160]
            if 'not found' in e.lower():
                break
    print('FAILED', u[:140], e)
    return None


def iasearch(q, rows='25'):
    from urllib.parse import quote
    d = getjson('https://archive.org/advancedsearch.php?q=' + quote(q) + '&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year&fl%5B%5D=creator&fl%5B%5D=language&rows=' + rows + '&output=json')
    if not d:
        return
    d = d['response']; print('items found:', d['numFound'])
    for x in d['docs']:
        c = x.get('creator', ''); c = '; '.join(c) if isinstance(c, list) else c
        t = x.get('title', ''); t = t if isinstance(t, str) else '; '.join(t)
        print(f"{x['identifier']} | {x.get('year', '')} | {c[:50]} | {t[:120]} | {x.get('language', '')}")


def ia(ids):
    for i in ids:
        out = f'{LIB}/ia/{i}.txt'
        if not (os.path.exists(out) and os.path.getsize(out) > 200):
            d = getjson(f'https://archive.org/metadata/{i}')
            if not d or not d.get('files'):
                print(f'NOT FOUND {i} on archive.org'); continue
            m = d['metadata']; f = [x['name'] for x in d['files'] if x['name'].endswith('_djvu.txt')]
            if not f:
                print(f'NO FULL TEXT {i}: ' + ', '.join(sorted({x.get("format", "") for x in d['files']}))[:200]
                      + (' (lending only)' if d['metadata'].get('access-restricted-item') else '')); continue
            os.makedirs(LIB + '/ia', exist_ok=True); parts = []
            lost = []
            for n in f:
                from urllib.parse import quote
                raw = f'{LIB}/ia/{i}.{len(parts)}.raw'
                if fetch(f'https://archive.org/stream/{quote(i)}/{quote(n)}', raw, 3):
                    t = open(raw, encoding='utf-8', errors='replace').read()
                    g = re.search(r'(?is)<pre>(.*?)</pre>', t)
                    parts.append(f'=== file {n} ===\n' + html.unescape(g.group(1) if g else t)); os.remove(raw)
                else: lost.append(n)
            if not parts:
                continue
            if lost: print(f'WARNING {i}: {len(lost)} of {len(f)} files could not be fetched: ' + ', '.join(lost)[:200])
            hd = '; '.join(f'{k}={str(m.get(k))[:160]}' for k in ('title', 'creator', 'date', 'year', 'publisher', 'language') if m.get(k))
            open(out, 'w', encoding='utf-8').write(f'=== archive.org item {i} === {hd}\nURL https://archive.org/details/{i}\nTEXT FILES {len(parts)} of {len(f)}{" MISSING " + ", ".join(lost) if lost else ""}\n' + '\n'.join(parts))
        t = open(out, encoding='utf-8').read()
        print(f'OK {i}: {len(t.split())} words, {t.count(chr(10))} lines -> {out}\n   ' + t.split('\n')[0][:260])


def crline(m):
    a = '; '.join(f"{x.get('given', '')} {x.get('family', x.get('name', ''))}".strip() for x in m.get('author', [])[:5])
    y = (m.get('issued', {}).get('date-parts') or [['']])[0][0]
    return f"{m.get('DOI')} | {a} | {y} | {(m.get('title') or [''])[0][:160]} | {(m.get('container-title') or [''])[0]} {m.get('volume', '')}({m.get('issue', '')}): {m.get('page', '')}"


def doi(ids):
    for i in ids:
        i = re.sub(r'(?i)^(https?://(dx\.)?doi\.org/|doi:)', '', i.strip())
        d = getjson('https://api.crossref.org/works/' + i.replace('<', '%3C').replace('>', '%3E'))
        print('REAL ' + crline(d['message']) if d else f'NOT IN CROSSREF {i}')


def cr(q, rows='6'):
    from urllib.parse import quote
    d = getjson('https://api.crossref.org/works?query.bibliographic=' + quote(q) + '&rows=' + rows + '&select=DOI,title,author,container-title,issued,volume,issue,page')
    for m in (d or {}).get('message', {}).get('items', []):
        print(crline(m))


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    c, a = a[0], a[1:]
    if c == 'find': find(a[0])
    elif c == 'ijhs': ijhs(a)
    elif c == 'book':
        m = re.match(r'(\d+)(?:-(\d+))?$', a[1]); bookpages(a[0], int(m[1]), int(m[2] or m[1]), a[2] if len(a) > 2 else 'eng')
    elif c == 'bookall': bookpages(a[0], 1, 9999, a[1] if len(a) > 1 else 'eng', echo=False)
    elif c == 'pmc': pmc(a)
    elif c == 'arxiv': arxiv(a)
    elif c == 'url': url(*a)
    elif c == 'iasearch': iasearch(*a)
    elif c == 'ia': ia(a)
    elif c == 'doi': doi(a)
    elif c == 'cr': cr(*a)
    elif c == 'grep':
        os.execvp('rg', ['rg', '-n', '-i', '--no-heading', '-C', '1', '--sort', 'path', '-g', '*.txt', a[0], LIB + ('/' + a[1] if len(a) > 1 else '')])
    else: sys.exit(__doc__)
