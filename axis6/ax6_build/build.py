import re,sys
sys.path.insert(0,'/tmp/ax6_src')
from refs_map import R
SRC='/tmp/ax6_src'; OUT='/tmp/ax6'
order=['s1_card','s2_trainee','s3_full','s4_trainer','s5_slides','s6_summary','s7_questions']
src={n:open(f'{SRC}/{n}.md',encoding='utf-8').read() for n in order}
num={}; tok=re.compile(r'\[\[([A-Z]\d+)\]\]')
for n in order:
    for m in tok.finditer(src[n]):
        k=m.group(1)
        if k not in R: sys.exit('unknown '+k+' in '+n)
        num.setdefault(k,len(num)+1)
extra=set(R)-set(num)
if extra: print('UNUSED in map:',extra)
for n in order:
    out=tok.sub(lambda m:f'[{num[m.group(1)]}]',src[n])
    if '[[' in out: sys.exit('leftover token in '+n)
    open(f'{OUT}/{n}.md','w',encoding='utf-8').write(out)
L=['## المراجع','','أرقام الصفحات هي صفحات ملف PDF.','','| رقم | المرجع | الصفحة |','|---|---|---|']
used={}
for k,i in sorted(num.items(),key=lambda x:x[1]):
    f,p,d=R[k]; L.append(f'| [{i}] | {f} | ص{p} ({d}) |'); used.setdefault(f,[]).append(p)
files=[
('TCS-40','IAEA Training Course Series No. 40: Radiation Protection and the Management of Radioactive Waste in the Oil and Gas Industry (2010)','TCS-40_web. RADIATION PROTECTION AND THE.pdf'),
('IOGP-412','IOGP Report 412: Managing naturally occurring radioactive material (NORM) in the oil and gas industry، الإصدار 3.0، فبراير 2025','Managing naturally occurring.pdf'),
('SRS-34','IAEA Safety Reports Series No. 34 (Radiation Protection and the Management of Radioactive Waste in the Oil and Gas Industry)','Pub1171_web.pdf'),
('TECDOC-1712','IAEA-TECDOC-1712: Management of NORM Residues','TE-1712_web.pdf'),
('Kuwait 2009','Bou-Rabee F. et al., Technologically enhanced naturally occurring radioactive materials in the oil industry (TENORM), Nukleonika 54(1) 2009','Technologically enhanced naturally occurring radioactive materials.pdf'),
('Egypt paper','Hilal M.A. et al., Evaluation of radiation hazard potential of TENORM waste from oil and natural gas production, J. Environ. Radioact. 136 (2014)','Evaluation_of_radiation_hazard_potential.pdf'),
]
L+=['','### ملفات المراجع','','| الرمز | المرجع | اسم الملف | الصفحات المستخدمة |','|---|---|---|---|']
for c,t,fn in files:
    pg=sorted(set(used.get(c,[])))
    if pg: L.append(f'| {c} | {t} | {fn} | {"، ".join(map(str,pg))} |')
open(f'{OUT}/s8_refs.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
print(len(num),'refs')
