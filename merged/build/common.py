import re
SRC='/mnt/project-files/merged/src'
def load(i): return open(f'{SRC}/ax{i}/ax{i}.md',encoding='utf-8').read()
def strip_span(s): return re.sub(r'</?span[^>]*>','',s)
def head_text(line): return strip_span(re.sub(r'^#+\s*','',line)).strip()
def sections(md):
    """split by '## ' headings -> list of (title, start_line, end_line) over lines"""
    L=md.split('\n'); out=[]
    for k,l in enumerate(L):
        if re.match(r'^## ',l): out.append([head_text(l),k,None])
    for j in range(len(out)): out[j][2]=out[j+1][1] if j+1<len(out) else len(L)
    return L,out
def rows(tbl_lines):
    res=[]
    for l in tbl_lines:
        if not l.startswith('|'): continue
        if re.match(r'^\|[-:| ]+\|$',l.strip()): continue
        cells=[strip_span(c).strip() for c in l.strip()[1:-1].split('|')]
        res.append(cells)
    return res
