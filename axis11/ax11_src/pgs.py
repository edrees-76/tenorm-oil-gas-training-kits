import sys
f=sys.argv[1]
pages=open(f,encoding='utf-8',errors='ignore').read().split('\f')
for n in sys.argv[2:]:
    print(f"=========== PAGE {n} ============")
    print(pages[int(n)-1])
