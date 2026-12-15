import sys,unicodedata,re
f=sys.argv[1]; 
t=open(f,encoding='utf-8',errors='ignore').read()
t=unicodedata.normalize('NFKC',t)
pages=t.split('\f')
for a in sys.argv[2:]:
    n=int(a); print(f'======= PAGE {n} / {len(pages)}')
    print(re.sub(r'\n\s*\n+','\n',pages[n-1]))
