import re,sys,os,glob
S='/tmp/claude-0/s/785700075280/scratchpad'
f=sys.argv[1]
t=open(f,encoding='utf-8').read()
ia={os.path.basename(p)[:-4] for p in glob.glob(S+'/lib/ia/*.txt')}
ij={os.path.basename(p)[:-4] for p in glob.glob(S+'/lib/ijhs/*.txt')}
pm={os.path.basename(p)[:-4] for p in glob.glob(S+'/lib/pmc/*.txt')}
ar={os.path.basename(p)[:-4] for p in glob.glob(S+'/lib/arxiv/*.txt')}
print('library: ia',len(ia),'ijhs',len(ij),'pmc',len(pm),'arxiv',len(ar))
toks=set(re.findall(r'[A-Za-z0-9][A-Za-z0-9_.\-]{5,}[A-Za-z0-9_\-]\.?',t))
bad=[]
for k in sorted(toks):
    k2=k.rstrip('.')
    if re.match(r'^PMC\d+$',k2):
        if not any(k2 in x for x in pm): bad.append(('pmc',k2))
    elif re.match(r'^(Vol\d+_|IJHS_?\d+_|57_2_2)',k2):
        if not any(x.startswith(k2) or k2 in x for x in ij): bad.append(('ijhs',k2))
    elif re.match(r'^(in\.ernet|in\.gov|dli\.|india\.history|wbsl|jstor-|philtrans|sim_|bub_gb|b\d{7,}|pli\.)',k2) or re.search(r'(goog|uoft|rich|geij|hers|faul|bain|mari|perr|edye|cast|feti|enge|arisuoft|vill_0|naro)$',k2):
        if k2 not in ia and k not in ia: bad.append(('ia',k2))
for b in bad: print('MISSING',*b)
print('tokens',len(toks),'missing',len(bad), 'size',len(t.encode()))
