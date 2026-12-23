import sys, json, subprocess
from urllib.parse import quote
i = sys.argv[1]
for k in range(3):
    r = subprocess.run(['curl', '-sS', '-m', '40', 'https://archive.org/metadata/' + quote(i)], capture_output=True, text=True).stdout
    try: d = json.loads(r); break
    except Exception: d = None
if not d or not d.get('files'): print('?', i)
else: print(sum(x['name'].endswith('_djvu.txt') for x in d['files']), i)
