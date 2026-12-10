import re,sys,json
sys.path.insert(0,'/tmp/ax7_src')
from refs_map import R
R=dict(R); R['I2']=('IOGP-412',2,'إشعار حقوق النشر (Copyright notice)')
SRC='/tmp/ax7_src'; OUT='/tmp/ax7'; B='/tmp/ax7_build'
order=['s1_card','s2_trainee','s3_full','s4_trainer','s5_slides','s6_summary','s7_questions']
src={n:open(f'{SRC}/{n}.md',encoding='utf-8').read() for n in order}
num={}; tok=re.compile(r'\[\[([A-Z]\d+)\]\]')
for n in order:
    for m in tok.finditer(src[n]): num.setdefault(m.group(1),len(num)+1)
num.setdefault('I2',len(num)+1)
def T(s):
    out=tok.sub(lambda m:f'[{num[m.group(1)]}]',s)
    assert '[[' not in out, out
    return out
PERM='(صورة منقولة من المصدر لأغراض التدريب؛ قد يلزم إذن من صاحب الحقوق لنشرها خارج التدريب.)'
ORIG='(رسم توضيحي أُعِدّ للتدريب استنادًا إلى {r}؛ ليس منقولًا من المصدر.)'
cap={
'7-1':'الشكل 7-1: قبل العمل وأثناءه وبعده: قبل العمل نعرف المسؤول ونقيّم ونخطط ونحدد الحدود ونجتمع [[I39]][[I36]][[I37]][[I40]]؛ وأثناءه نلتزم بالحدود وقواعد النظافة ونمنع الغبار ونبلّغ [[I40]][[I47]][[T63]]؛ وبعده ننزع ونفحص ونغتسل، ثم تُرفع الحدود بعد التحقق [[I41]]. والترتيب إلى ثلاث مراحل تدريبي، ولا أرقام في الرسم. '+ORIG.format(r='[[I36]][[I37]][[I39]][[I40]][[I41]][[I47]]'),
'7-3':'الشكل 7-3: تخطيط منطقة العمل: حدود بعلامات تحذير [[I39]]، ونقطة واحدة للدخول والخروج والفحص [[T48]]، وغطاء أرضي تحت المعدة المفتوحة وحاويات عند المخرج [[I40]]، ونزع الملابس الواقية والفحص والغسل قبل المغادرة [[I41]]. الرسم بلا مقياس رسم ولا يحدد مسافة؛ فالحدود يحددها المختص بحسب الموقع، ومواضع نقطة النزع والاستراحة ترتيب تدريبي. '+ORIG.format(r='[[I39]][[I40]][[I41]][[T48]]'),
'7-4':'الشكل 7-4: قواعد النظافة في منطقة العمل: لا أكل ولا شرب ولا تدخين ولا مضغ [[I47]][[T130]]، ولا نقل للمادة إلى الوجه [[T130]]، والغسل بعد العمل وقبل الأكل وفي نهاية اليوم [[I47]]، والترطيب بدل الكنس الجاف حيثما أمكن [[I40]][[T128]]. '+ORIG.format(r="[[I47]][[T130]]"),
'7-5':'الشكل 7-5: قبل دخول وعاء في محطة معالجة غاز: تقييم المخاطر الكامل [[I48]]، ثم التفريغ والتهوية القسرية التي قد تلزم أربع ساعات على الأقل، في محطات الغاز فقط (خاصة خطوط البروبان والميثان) [[I48]]، ثم إجراءات الموقع وحماية العاملين [[I47]]، ثم فحص الخروج [[I48]]. وخارج محطات الغاز يحدد التقييم المعتمد ما يلزم؛ والصندوقان 4 و6 تدريبيان. '+ORIG.format(r='[[I47]][[I48]]'),
'7-2':'الشكل 7-2: لافتة تحذير على حدود منطقة العمل بعلامة الإشعاع الدولية (الوريقات الثلاث). المصدر: IOGP-412، ملف Managing naturally occurring.pdf، ص39 (Figure 7.1) [[I39]]؛ ولا يذكر تعليق المصدر نسبة لجهة؛ © International Association of Oil & Gas Producers™ (IOGP™). واللافتة نموذجية: لا تدل على مستوى إشعاع ولا على قيمة، وقد يختلف شكل اللافتات في موقعك بحسب الجهة المنظمة (توضيح تدريبي). '+PERM,
}
keys={
'7-2':[('Figure 7.1 – Boundary warning sign with the internationally recognized radiation trefoil sign','الشكل 7.1: لافتة تحذير على الحدود بعلامة الإشعاع الدولية [[I39]]'),
 ('CAUTION','تحذير (انتبه) [[I39]]'),
 ('NATURALLY OCCURRING RADIOACTIVE MATERIAL','مواد مشعة طبيعية المنشأ [[I39]]'),
 ('رمز الوريقات الثلاث (يسار اللافتة)','علامة الإشعاع الدولية (trefoil) [[I39]]'),
 ('نسبة الصورة','لا يذكر تعليق IOGP-412 جهة؛ تُنسب إلى IOGP-412 (الشكل 7.1، ص39) [[I39]]')],
}
imgs={'7-2':['IOGP_fig7.1_p39']}
for k in cap: cap[k]=T(cap[k])
def photo_block(f):
    L=[]
    letters='أبج'
    for i,im in enumerate(imgs[f]):
        tag=f' ({letters[i]})' if len(imgs[f])>1 else ''
        L.append(f'<<IMG {im}|الشكل {f}{tag}>>'); L.append('')
    L.append('*'+cap[f]+'*'); L.append('')
    L.append(f'**مفتاح عربي للنصوص الإنجليزية في الشكل {f}:**'); L.append('')
    L+=['| ما في الشكل | معناه بالعربية |','|---|---|']
    for a,b in keys[f]: L.append(f'| {a} | {T(b)} |')
    return '\n'.join(L)
# s2: originals in trainee text
s2=T(src['s2_trainee'])
for f in ['7-1','7-4','7-5']:
    a=f'انظر الشكل {f}.'
    assert s2.count(a)==1,f
    s2=s2.replace(a,a+'\n\n*'+cap[f]+'*')
a='انظر الشكلين 7-2 و7-3.'; assert s2.count(a)==1
s2=s2.replace(a,'انظر الشكل 7-3 (والشكل 7-2 في المادة العلمية الكاملة، القسم 3).\n\n*'+cap['7-3']+'*')
open(f'{B}/s2_doc.md','w',encoding='utf-8').write(s2)
# s3
s3=T(src['s3_full'])
secnum={'7-1':'1','7-3':'4','7-4':'7','7-5':'10'}
def rep(m):
    f=m.group(1)
    if f in secnum: return '<<DROP>>'
    return photo_block(f)
s3,n=re.subn(r'^<<FIG (7-\d):.*?>>$',rep,s3,flags=re.M); assert n==5,n
s3=s3.replace('\n<<DROP>>\n','')
for f,sn in secnum.items():
    a=f'انظر الشكل {f}.'; assert s3.count(a)==1,f
    s3=s3.replace(a,f'انظر الشكل {f} في المحتوى العلمي (القسم {sn}).')
assert '<<DROP>>' not in s3
# figures subsection: drop the table (moved to قائمة الأشكال)
a='والشكل 6-5 (المحور السادس).'
assert s3.count(a)==1
s3=s3.replace(a,a+' وقائمة الأشكال كاملة قبل المراجع.')
s3,n=re.subn(r'(### أشكال المحور السابع\n\n[^\n]*\n)\n\| الشكل \| العنوان[\s\S]*?\n\n(### مسرد)',r'\1\n\2',s3); assert n==1
assert 'figures.md' not in s3 and '<<FIG' not in s3
open(f'{B}/s3_doc.md','w',encoding='utf-8').write(s3)
open(f'{B}/s3_noimg.md','w',encoding='utf-8').write(re.sub(r'<<IMG [^>]*>>\n\n','',s3))
for n in ['s1_card','s4_trainer','s5_slides','s6_summary','s7_questions']:
    open(f'{B}/{n}_doc.md','w',encoding='utf-8').write(T(src[n]))
# figure list
FL=['## قائمة الأشكال','','| رقم الشكل | الوصف | النوع | المصدر |','|---|---|---|---|',
f'| 7-1 | قبل العمل وأثناءه وبعده (المحتوى العلمي، القسم 1) | رسم توضيحي | أُعدّ للتدريب استنادًا إلى {T("[[I36]][[I37]][[I39]][[I40]][[I41]][[I47]]")} |',
f'| 7-2 | لافتة تحذير على حدود منطقة العمل (المادة العلمية الكاملة، القسم 3) | صورة منقولة | IOGP-412 ص39، Figure 7.1 {T("[[I39]]")} |',
f'| 7-3 | تخطيط منطقة العمل، بلا مقياس رسم (المحتوى العلمي، القسم 4) | رسم توضيحي | أُعدّ للتدريب استنادًا إلى {T("[[I39]][[I40]][[I41]][[T48]]")} |',
f'| 7-4 | قواعد النظافة في منطقة العمل (المحتوى العلمي، القسم 7) | رسم توضيحي | أُعدّ للتدريب استنادًا إلى {T("[[I47]][[T130]]")} |',
f'| 7-5 | قبل دخول وعاء في محطة معالجة غاز (المحتوى العلمي، القسم 10) | رسم توضيحي | أُعدّ للتدريب استنادًا إلى {T("[[I47]][[I48]]")} |',
'',f'الصورة المنقولة (الشكل 7-2) تُنسب إلى مصدرها كما في تعليقها، ووفق شرط حقوق النشر في IOGP-412 الذي يشترط ذكر IOGP مصدرًا مع عبارة «© International Association of Oil & Gas Producers™ (IOGP™)» {T("[[I2]]")}؛ وقد يلزم إذن من صاحب الحقوق لنشرها خارج التدريب. الرسوم التوضيحية أُعدّت للتدريب وليست منقولة من المصادر.',
'',f'صورة براميل نفايات NORM الموسومة (IOGP-412، Figure 7.2، ص41) {T("[[I41]]")} لا تُعرض في هذا المحور؛ يُحال إليها في المحور العاشر. والأشكال 1-7 (المحور الأول) و5-5 (المحور الخامس) و6-5 (المحور السادس) يُشار إليها في هذا المحور ولا يُعاد عرضها.']
open(f'{B}/s9_figlist.md','w',encoding='utf-8').write('\n'.join(FL)+'\n')
# refs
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
missing=set(used)-{c for c,_,_ in files}
assert not missing, missing
open(f'{B}/s8_doc.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
open(f'{OUT}/s8_refs.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
json.dump(cap,open(f'{B}/captions.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(num,open(f'{B}/num.json','w'),indent=0)
print(len(num),'refs')
