#!/usr/bin/env python3
"""patch_widget_img.py IN OUT PNG CAPTION : replace a widget 'kept as text' paragraph ('↗ CAPTION') with picture+caption (export cap of 32 charts per docx)."""
import zipfile,sys,struct
IN,OUT,PNG,CAP=sys.argv[1:5]
png=open(PNG,'rb').read(); w,h=struct.unpack('>II',png[16:24])
cx=5486400; cy=int(cx*h/w)
zi=zipfile.ZipFile(IN); doc=zi.read('word/document.xml').decode(); rels=zi.read('word/_rels/document.xml.rels').decode()
old=f'<w:p><w:pPr></w:pPr><w:r><w:t xml:space="preserve">↗ {CAP}</w:t></w:r></w:p>'
assert doc.count(old)==1, doc.count(old)
rid='rIdW9001'; media='media/widget_patch_1.png'
draw=(f'<w:p><w:pPr><w:keepNext/></w:pPr><w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="9001" name="widgetpatch1" descr="{CAP}"/><a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr><pic:cNvPr id="9001" name="widgetpatch1" descr="{CAP}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>'
      f'<w:p><w:pPr><w:pStyle w:val="Caption"/><w:bidi/></w:pPr><w:r><w:rPr><w:rtl/></w:rPr><w:t xml:space="preserve">{CAP}</w:t></w:r></w:p>')
doc=doc.replace(old,draw)
rels=rels.replace('</Relationships>',f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="{media}"/></Relationships>')
zo=zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED)
for it in zi.infolist():
    d=zi.read(it.filename)
    if it.filename=='word/document.xml': d=doc.encode()
    elif it.filename=='word/_rels/document.xml.rels': d=rels.encode()
    zo.writestr(it,d)
zo.writestr('word/'+media,png); zo.close()
print('patched',w,h,cx,cy)
