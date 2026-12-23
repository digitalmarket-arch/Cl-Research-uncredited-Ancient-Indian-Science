"""Turn an OpenStax CNXML repository (sparse clone) into one plain-text file per collection (book)."""
import sys,os,re,glob
import xml.etree.ElementTree as ET
repo,out=sys.argv[1],sys.argv[2]
def loc(t): return t.rsplit('}',1)[-1]
def text(e):
    s=e.text or ''
    for c in e:
        s+=text(c)+(c.tail or '')
    return s
BLOCK={'para','title','item','caption','entry','problem','solution','note','section','list','exercise','example','figure','table','definition','quote','equation'}
def walk(e,o):
    k=loc(e.tag)
    if k in('para','item','caption','entry','meaning','quote'):
        o.append(re.sub(r'\s+',' ',text(e)).strip()); return
    if k=='title':
        o.append('## '+re.sub(r'\s+',' ',text(e)).strip()); return
    if k in('metadata',): return
    for c in e: walk(c,o)
sha=os.popen(f'git -C {repo} rev-parse --short HEAD').read().strip()
name=os.path.basename(repo.rstrip('/'))
for col in sorted(glob.glob(repo+'/collections/*.collection.xml')):
    t=ET.parse(col).getroot(); slug=os.path.basename(col).replace('.collection.xml','')
    title=next((text(x) for x in t.iter() if loc(x.tag)=='title'),slug)
    lines=[f'=== OpenStax textbook: {title} === public repository https://github.com/openstax/{name} (commit {sha}); reader page https://openstax.org/details/books/{slug}']
    n=0
    def rec(e):
        global n
        for c in e:
            k=loc(c.tag)
            if k=='subcollection':
                tt=next((text(x) for x in c if loc(x.tag)=='title'),'')
                lines.append(''); lines.append('######## CHAPTER: '+tt); rec(c)
            elif k=='module':
                m=c.get('document'); p=f'{repo}/modules/{m}/index.cnxml'
                if not os.path.exists(p): continue
                try: r=ET.parse(p).getroot()
                except Exception as x: lines.append(f'[{m}: {x}]'); continue
                mt=next((text(x) for x in r if loc(x.tag)=='title'),'')
                lines.append(''); lines.append(f'#### SECTION: {mt}   [file modules/{m}/index.cnxml]'); o=[]
                for x in r:
                    if loc(x.tag) in('content','glossary'): walk(x,o)
                lines.extend(y for y in o if y); n+=1
            elif k=='content': rec(c)
    rec(t)
    f=f'{out}/openstax-{slug}.txt'; open(f,'w',encoding='utf-8').write('\n'.join(lines)+'\n')
    print(f, n,'sections', sum(len(x.split()) for x in lines),'words')
