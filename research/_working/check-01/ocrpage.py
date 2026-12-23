# map a djvu text to pages via form feeds, or djvu.xml counting
import sys,re
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
print('formfeeds',t.count('\x0c'),'len',len(t))
