#!/usr/bin/env python3
"""Append TEI texts to the local Sanskrit index without changing existing file ids.
usage: skt_add.py NAME=PATH.xml [NAME=PATH.xml ...]"""
import sys, os, re, pickle, shutil
import xml.etree.ElementTree as ET
from array import array
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skt

X = '{http://www.w3.org/XML/1998/namespace}'
SKIP = {'note', 'metamark', 'del', 'script', 'corr', 'interp', 'graphic', 'fw', 'milestone'}


def tag(e):
    return e.tag.rsplit('}', 1)[-1] if isinstance(e.tag, str) else '#'


def text(e, top=False):
    t = tag(e)
    if t == '#' or (t in SKIP) or (t in ('trailer', 'head') and e.get(X + 'lang') == 'en'):
        return ''
    if t == 'gap':
        return ' … '
    s = ' ' if t == 'caesura' else ''
    s += e.text or ''
    for c in e:
        s += text(c) + (c.tail or '')
    return s


def lines(path):
    root = ET.parse(path).getroot()
    out = []
    bodies = [b for b in root.iter() if tag(b) == 'body'] or [root]
    for b in bodies:
        for e in b.iter():
            i = e.get(X + 'id') if isinstance(e.tag, str) else None
            if i and tag(e) in ('lg', 'p', 'l', 'trailer', 'ab', 'div', 'seg') and re.match(r'[A-Za-z]+\.?\d', i) and tag(e) != 'div':
                s = re.sub(r'\s+', ' ', text(e)).strip()
                if s and s not in ('…',):
                    out.append(f'{s}   [{i}]')
    return out


meta, starts, fids, lnos = pickle.load(open(skt.BASE + '/index.pkl', 'rb'))
have = {m[0] for m in meta}
new = skt.BASE + '/norm.bin.new'
shutil.copyfile(skt.BASE + '/norm.bin', new)
off = os.path.getsize(new)
added = []
with open(new, 'ab') as nb:
    for a in sys.argv[1:]:
        name, path = a.split('=', 1)
        if name in have:
            print('already there', name); continue
        L = lines(path)
        if not L:
            print('NO LINES', name, path); continue
        fid = len(meta)
        open(f'{skt.BASE}/txt/{fid}.txt', 'w', encoding='utf-8').write('\n'.join(L))
        for k, l in enumerate(L):
            b = skt.norm(re.sub(r'\s*\[[^\]]*\]$', '', l)).encode('ascii')
            if b:
                starts.append(off); fids.append(fid); lnos.append(k); nb.write(b); off += len(b)
        nb.write(b'#' * 50); off += 50
        meta.append((name, path, len(L))); added.append((fid, name, len(L)))
pickle.dump((meta, starts, fids, lnos), open(skt.BASE + '/index.pkl.new', 'wb'), protocol=5)
os.replace(new, skt.BASE + '/norm.bin')
os.replace(skt.BASE + '/index.pkl.new', skt.BASE + '/index.pkl')
for x in added:
    print(*x)
