import re,glob,json
fs=['s1_card_doc.md','s2_doc.md','s3_doc.md','s4_trainer_doc.md','s5_slides_doc.md','s6_summary_doc.md','s7_questions_doc.md','s9_figlist.md','s8_doc.md']
txt={f:open('/tmp/ax8_build/'+f,encoding='utf-8').read() for f in fs}
allt=''.join(txt.values())
body=''.join(v for k,v in txt.items() if k!='s8_doc.md')
print('tokens left',re.findall(r'\[\[[A-Z]\d+\]\]',allt))
for bad in ['غاما','جراي','بإذن من','<<','figures.md']:
    print(bad, allt.count(bad))
print('comma cites',re.findall(r'\[\d+\s*[،,]\s*\d+\]',allt))
print('range cites',re.findall(r'\[\d+\s*[-–]\s*\d+\]|\]\s*[-–]\s*\[',allt))
cited=set(int(x) for x in re.findall(r'\[(\d+)\]',body))
n=len(json.load(open('num.json')))
print('n',n,'missing cites',sorted(set(range(1,n+1))-cited),'out of range',sorted(c for c in cited if c>n))
refrows=re.findall(r'^\| \[(\d+)\] \|',txt['s8_doc.md'],re.M); print('ref rows consecutive',[int(x) for x in refrows]==list(range(1,n+1)))
# first-appearance order check
seen=[]
for f in fs[:7]:
    for x in re.findall(r'\[(\d+)\]',txt[f]):
        x=int(x)
        if x not in seen: seen.append(x)
print('first-appearance monotonic', seen==sorted(seen), seen[:12])
print('br count',allt.count('<br>'))
