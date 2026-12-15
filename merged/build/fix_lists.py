#!/usr/bin/env python3
"""Restart numbering of each separate ordered list in a Claude-Docs docx export
(the export reuses one w:num for many lists: 'list restart (over cap)').
Usage: fix_lists.py in.docx out.docx"""
import sys, re, zipfile
src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src)
doc = zin.read('word/document.xml').decode('utf-8')
num = zin.read('word/numbering.xml').decode('utf-8')
nums = {m.group(1): m.group(0) for m in re.finditer(r'<w:num w:numId="(\d+)"[^>]*>.*?</w:num>', num, re.S)}
absof = {k: re.search(r'<w:abstractNumId w:val="(\d+)"/>', v).group(1) for k, v in nums.items()}
ordered_abs = set()
for aid, body in re.findall(r'<w:abstractNum w:abstractNumId="(\d+)"[^>]*>(.*?)</w:abstractNum>', num, re.S):
    m = re.search(r'<w:lvl w:ilvl="0">.*?<w:numFmt w:val="(\w+)"', body, re.S)
    if m and m.group(1) != 'bullet': ordered_abs.add(aid)
shared = {k for k, v in nums.items() if absof[k] in ordered_abs}
nextid = max(int(k) for k in nums) + 1
new_nums = []
last = {}        # numId -> paragraph counter of last occurrence
broken = {}      # numId -> True if a non-list paragraph was seen since
cur = {}         # numId -> current replacement id
count = 0
def para(m):
    global nextid, count
    p = m.group(0)
    mm = re.search(r'<w:numId w:val="(\d+)"/>', p)
    if not mm:
        if re.sub(r'<[^>]+>', '', p).strip():
            for k in broken: broken[k] = True
        return p
    nid = mm.group(1)
    if nid not in shared: return p
    if nid not in cur or broken.get(nid):
        if nid in cur:  # a new list instance -> new num restarting at 1
            new = str(nextid); nextid += 1; count += 1
            ov = ''.join(f'<w:lvlOverride w:ilvl="{i}"><w:startOverride w:val="1"/></w:lvlOverride>' for i in range(3))
            new_nums.append(f'<w:num w:numId="{new}"><w:abstractNumId w:val="{absof[nid]}"/>{ov}</w:num>')
            cur[nid] = new
        else:
            cur[nid] = nid
        broken[nid] = False
    return p.replace(f'<w:numId w:val="{nid}"/>', f'<w:numId w:val="{cur[nid]}"/>')
doc = re.sub(r'<w:p[ >](?:(?!<w:p[ >]).)*?</w:p>', para, doc, flags=re.S)
num = num.replace('</w:numbering>', ''.join(new_nums) + '</w:numbering>')
zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    data = zin.read(it.filename)
    if it.filename == 'word/document.xml': data = doc.encode('utf-8')
    if it.filename == 'word/numbering.xml': data = num.encode('utf-8')
    zout.writestr(it, data)
zout.close()
print('restarted lists:', count)
