import sys,unicodedata,re
f=sys.argv[1]; pat=re.compile(sys.argv[2]); ctx=int(sys.argv[3]) if len(sys.argv)>3 else 0
t=unicodedata.normalize('NFKC',open(f,encoding='utf-8',errors='ignore').read())
t=t.replace('‫','').replace('‪','').replace('‬','').replace('‏','')
for i,p in enumerate(t.split('\f'),1):
    L=p.split('\n')
    for j,l in enumerate(L):
        if pat.search(l):
            print(f"[p{i}]", ' | '.join(x.strip() for x in L[max(0,j-ctx):j+ctx+1] if x.strip())[:500])
