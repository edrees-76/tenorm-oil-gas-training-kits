import docx,copy,sys
from docx.oxml.ns import qn
d=docx.Document('full_raw.docx')
n=0
def fix_par(p):
    global n
    for r in list(p.runs):
        if '⏎' in r.text:
            parts=r.text.split('⏎')
            r.text=parts[0]
            prev=r._r
            for part in parts[1:]:
                br=copy.deepcopy(r._r)
                for t in br.findall(qn('w:t')): br.remove(t)
                br.append(br.makeelement(qn('w:br'),{}))
                t=br.makeelement(qn('w:t'),{}); t.text=part; t.set('{http://www.w3.org/XML/1998/namespace}space','preserve'); br.append(t)
                prev.addnext(br); prev=br; n+=1
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs: fix_par(p)
for p in d.paragraphs: fix_par(p)
d.save('full.docx'); print('breaks',n)
