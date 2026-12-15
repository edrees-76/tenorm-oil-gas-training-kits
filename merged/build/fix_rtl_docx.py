#!/usr/bin/env python3
"""Make every Arabic paragraph in a docx right-to-left (w:bidi) and every table bidiVisual.
Usage: fix_rtl_docx.py in.docx out.docx"""
import sys, re, zipfile
AR = re.compile('[؀-ۿ]')
ORDER = ['pStyle','keepNext','keepLines','pageBreakBefore','framePr','widowControl','numPr',
         'suppressLineNumbers','pBdr','shd','tabs','suppressAutoHyphens','kinsoku','wordWrap',
         'overflowPunct','topLinePunct','autoSpaceDE','autoSpaceDN']
def fix_p(m):
    p = m.group(0)
    if '<w:bidi/>' in p or not AR.search(re.sub(r'<[^>]+>', '', p)):
        return p
    mp = re.search(r'<w:pPr>(.*?)</w:pPr>', p, re.S)
    if not mp:
        return re.sub(r'^(<w:p(?: [^>]*)?>)', r'\1<w:pPr><w:bidi/></w:pPr>', p, count=1)
    inner = mp.group(1).replace('<w:jc w:val="right"/>', '')
    # insert bidi after the last element that must precede it
    pos = 0
    for tag in ORDER:
        for mm in re.finditer(r'<w:%s\b(?:[^>]*/>|.*?</w:%s>)' % (tag, tag), inner, re.S):
            pos = max(pos, mm.end())
    inner = inner[:pos] + '<w:bidi/>' + inner[pos:]
    return p[:mp.start()] + '<w:pPr>' + inner + '</w:pPr>' + p[mp.end():]
def fix_tbl(x):
    def t(m):
        s = m.group(0)
        if '<w:bidiVisual/>' in s: return s
        return s.replace('<w:tblPr>', '<w:tblPr><w:bidiVisual/>', 1) if '<w:tblPr>' in s else s
    return re.sub(r'<w:tblPr>.*?</w:tblPr>', t, x, flags=re.S)
src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src)
zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
n = 0
for it in zin.infolist():
    data = zin.read(it.filename)
    if it.filename == 'word/document.xml':
        x = data.decode('utf-8')
        before = x.count('<w:bidi/>')
        x = re.sub(r'<w:p(?: [^>]*)?>(?:(?!<w:p[ >]).)*?</w:p>', fix_p, x, flags=re.S)
        x = fix_tbl(x)
        n = x.count('<w:bidi/>') - before
        data = x.encode('utf-8')
    zout.writestr(it, data)
zout.close()
print('bidi added to', n, 'paragraphs')
