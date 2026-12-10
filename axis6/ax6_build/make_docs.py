import re,sys,json
sys.path.insert(0,'/tmp/ax6_src')
from refs_map import R
R=dict(R); R['T5']=('TCS-40',5,'إشعار حقوق النشر')
SRC='/tmp/ax6_src'; OUT='/tmp/ax6'; B='/tmp/ax6_build'
order=['s1_card','s2_trainee','s3_full','s4_trainer','s5_slides','s6_summary','s7_questions']
src={n:open(f'{SRC}/{n}.md',encoding='utf-8').read() for n in order}
num={}; tok=re.compile(r'\[\[([A-Z]\d+)\]\]')
for n in order:
    for m in tok.finditer(src[n]): num.setdefault(m.group(1),len(num)+1)
num.setdefault('T5',len(num)+1)
def T(s):
    out=tok.sub(lambda m:f'[{num[m.group(1)]}]',s)
    assert '[[' not in out, out
    return out
PERM='(صورة منقولة من المصدر لأغراض التدريب؛ قد يلزم إذن من صاحب الحقوق لنشرها خارج التدريب.)'
ORIG='(رسم توضيحي أُعِدّ للتدريب استنادًا إلى {r}؛ ليس منقولًا من المصدر.)'
cap={
'6-1':'الشكل 6-1: أربعة أجهزة لأربعة أسئلة: ماذا يقيس كلٌّ منها، وبأي وحدة، وما الذي لا يخبرنا به [[I33]][[T156]][[T34]]؛ ولا جهاز واحد يكشف كل الأنواع والطاقات [[T155]]. لا أرقام حدود في الرسم. '+ORIG.format(r='[[I33]][[T156]][[T155]]'),
'6-5':'الشكل 6-5: كيف آخذ قراءة؟ فحص الجهاز [[T167]]، ثم الخلفية [[I34]][[I36]]، ثم المعدة: قرب المحيط للكشف، وعلى بعد متر وارتفاع متر لتقدير جرعة العامل بحسب IOGP [[I32]][[I36]]، ثم الاستقرار [[T158]] والتسجيل والمقارنة والإبلاغ. الرسم بلا مقياس رسم ولا مسافة آمنة؛ والتسلسل نفسه اقتراح تدريبي. '+ORIG.format(r='[[I32]][[I36]][[T167]]'),
'6-7':'الشكل 6-7: القراءة مؤشر لا حكم: ما تخبرنا به القراءة [[T156]][[I36]][[T162]]، وما لا تخبرنا به [[T34]][[I32]][[T157]][[I34]][[T163]]، ولماذا قد يقرأ الجهاز صفرًا مع وجود إشعاع [[I33]][[T157]][[T156]][[S101]]. لا قراءات ولا حدود في الرسم. '+ORIG.format(r='[[T156]][[I33]][[T157]][[I35]]'),
'6-8':'الشكل 6-8: قبل أن تقرأ: فحوص ما قبل الاستعمال: البطارية والاستجابة المألوفة والمجس والمعايرة [[T167]][[I35]][[I46]]، والتصنيف للمكان [[I34]][[T168]]. '+ORIG.format(r='[[T167]][[I34]][[T168]]'),
'6-2':'الشكل 6-2: أجهزة قياس معدل الجرعة: (أ) جهاز بغرفة تأين؛ (ب) جهازان بمجس مُعوَّض الطاقة وبمجس ذي نافذة طرفية؛ (ج) جهاز آمن جوهريًا. المصدر: TCS-40، ملف TCS-40_web. RADIATION PROTECTION AND THE.pdf، ص156 (FIG. 61) [[T156]] وص157 (FIG. 62) [[T157]] وص158 (FIG. 64) [[T158]]؛ ولا يذكر تعليق المصدر نسبة لجهة. والأسماء التجارية الظاهرة على الأجهزة لا تعني توصية. '+PERM,
'6-3':'الشكل 6-3: أجهزة قياس التلوث السطحي: (أ) نوعان من أجهزة التلوث السطحي؛ (ب) جهاز محمول بمجس بيتا ومجس مزدوج ألفا–بيتا. المصدر: TCS-40، ملف TCS-40_web. RADIATION PROTECTION AND THE.pdf، ص161 (FIG. 69) [[T161]] وص162 (FIG. 70) [[T162]]؛ ولا يذكر تعليق المصدر نسبة لجهة. '+PERM,
'6-4':'الشكل 6-4: القياس في الميدان: (أ) قياس تلوث NORM داخل وعاء بجهاز قياس التلوث السطحي؛ (ب) فحص أنابيب بحثًا عن تلوث NORM. المصدر: TCS-40، ملف TCS-40_web. RADIATION PROTECTION AND THE.pdf، ص163 (FIG. 71 وFIG. 72) [[T163]]؛ منسوبة إلى HPA-RPD (المملكة المتحدة) كما في تعليق TCS-40؛ ومقابلهما في SRS-34 الشكلان 30 و31 (ملف Pub1171_web.pdf، ص105) [[S105]]. ومعدات الوقاية الظاهرة تُشرح في المحور الثامن. '+PERM,
'6-6':'الشكل 6-6: مراقبة السطح الخارجي للمنشأة والمعدات بجهاز معدل جرعة. المصدر: TCS-40، ملف TCS-40_web. RADIATION PROTECTION AND THE.pdf، ص127 (FIG. 48) [[T127]]؛ منسوبة إلى HPA-RPD (المملكة المتحدة) كما في تعليق TCS-40؛ ومقابلها في SRS-34 الشكل 25 (ملف Pub1171_web.pdf، ص69) [[S69]]. والصورة لا تحدد مسافة ولا موضعًا معياريًا للقياس. '+PERM,
'6-9':'الشكل 6-9: مقاييس الجرعة الشخصية: (أ) مقاييس شخصية (تألق حراري، لاصقة فيلم، لاصقة نيوترون)؛ (ب) مقاييس قراءة مباشرة: مقياس كهربائي بألياف الكوارتز (يسارًا) ومقاييس إلكترونية (يمينًا). المصدر: TCS-40، ملف TCS-40_web. RADIATION PROTECTION AND THE.pdf، ص160 (FIG. 67 وFIG. 68) [[T160]]؛ ولا يذكر تعليق المصدر نسبة لجهة. '+PERM,
}
keys={
'6-2':[('FIG. 61. Ion chamber dose rate meter','الشكل 61: جهاز معدل جرعة بغرفة تأين [[T156]]'),
 ('FIG. 62. Compensated and end window dose rate meters','الشكل 62: جهازا معدل جرعة بمجس مُعوَّض وبمجس ذي نافذة طرفية [[T157]]'),
 ('FIG. 64. Intrinsically safe dose rate meter','الشكل 64: جهاز معدل جرعة آمن جوهريًا [[T158]]'),
 ('ION CHAMBER (على غلاف الجهاز في أ)','غرفة تأين (وصف للصورة)'),
 ('Range 10 / 100 / 1000 (في ج)','مفتاح اختيار نطاق القياس (وصف للصورة؛ التعليق لا يذكره)'),
 ('Fast response (في ج)','زر استجابة سريعة (وصف للصورة)'),
 ('الشاشة «0.00» (في ج)','قراءة لحظة التصوير؛ لا تعني غياب الإشعاع (توضيح تدريبي)'),
 ('mrads/h و ×10 µGy/h (على الشاشة في ج)','وحدتان لمعدل الجرعة الممتصة تظهران في صورة المصدر، وmrad وحدة قديمة (توضيح تدريبي)؛ ويذكر المرجع أن جهاز معدل الجرعة يقرأ بالميكروسيفرت في الساعة [[T156]]'),
 ('Intrinsically Safe Apparatus (في ج)','جهاز آمن جوهريًا [[T158]]')],
'6-3':[('FIG. 69. Two types of surface contamination monitor','الشكل 69: نوعان من أجهزة قياس التلوث السطحي [[T161]]'),
 ('FIG. 70. Portable contamination rate meter with beta probe and alpha–beta dual probe','الشكل 70: جهاز محمول لقياس معدل التلوث بمجس بيتا ومجس مزدوج ألفا–بيتا [[T162]]'),
 ('cps و α+β (على شاشة الجهاز الأيسر في أ)','عدّات في الثانية، والجهاز يكشف ألفا وبيتا؛ فالقراءة عدّات لا نشاط لكل وحدة مساحة (وصف للصورة) [[T160]][[I34]]'),
 ('النافذة المربعة للمجس المزدوج (في ب)','نافذة رقيقة سهلة التلف [[I35]][[T162]]')],
'6-4':[('FIG. 71. NORM contamination within a vessel being measured using a surface contamination measuring instrument','الشكل 71: قياس تلوث NORM داخل وعاء بجهاز قياس التلوث السطحي [[T163]]'),
 ('FIG. 72. Checking tubulars for NORM contamination','الشكل 72: فحص أنابيب بحثًا عن تلوث NORM [[T163]]'),
 ('(Courtesy: HPA-RPD, UK)','منسوبة إلى HPA-RPD (المملكة المتحدة) كما في تعليق TCS-40 [[T163]]'),
 ('الجهاز المحمول وكابل المجس','جهاز التلوث السطحي ومجسه [[T162]]')],
'6-6':[('FIG. 48. Monitoring the outside of plant and equipment using a dose rate meter','الشكل 48: مراقبة السطح الخارجي للمنشأة والمعدات بجهاز معدل جرعة [[T127]]'),
 ('(Courtesy: HPA-RPD, UK)','منسوبة إلى HPA-RPD (المملكة المتحدة) كما في تعليق TCS-40 [[T127]]'),
 ('الجهاز بيد العامل','جهاز معدل الجرعة قرب السطح الخارجي [[T127]]'),
 ('الشيء الأصفر على صدر العامل','يبدو مقياس جرعة شخصيًا (وصف للصورة؛ التعليق لا يذكره)')],
'6-9':[('FIG. 67. Personal dosimeters','الشكل 67: مقاييس الجرعة الشخصية [[T160]]'),
 ('Thermoluminescent','مقياس التألق الحراري (TLD) [[T160]][[I34]]'),
 ('Film badge','لاصقة الفيلم [[T160]][[S121]]'),
 ('Neutron badge','لاصقة النيوترون (لمصادر النيوترونات في آبار التسجيل؛ ليست NORM) [[T160]][[T159]]'),
 ('FIG. 68. Direct reading dosimeters: quartz fibre electrometer (left) and electronic dosimeters (right)','الشكل 68: مقاييس قراءة مباشرة: مقياس كهربائي بألياف الكوارتز (يسارًا) ومقاييس إلكترونية (يمينًا) [[T160]]')],
}
imgs={'6-2':['TCS_fig61_p156','TCS_fig62_p157','TCS_fig64_p158'],'6-3':['TCS_fig69_p161','TCS_fig70_p162'],
 '6-4':['TCS_fig71_p163','TCS_fig72_p163'],'6-6':['TCS_fig48_p127'],'6-9':['TCS_fig67_p160','TCS_fig68_p160']}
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
sect={'6-1':'2','6-5':'6','6-7':'7','6-8':'8'}
for f in ['6-1','6-7','6-8']:
    a=f'انظر الشكل {f}.'
    assert s2.count(a)==1,f
    s2=s2.replace(a,a+'\n\n*'+cap[f]+'*')
h='### 6. كيف آخذ قراءة؟ الخلفية ثم المعدة\n'
assert s2.count(h)==1
a='انظر الشكلين 6-5 و6-6.'; assert s2.count(a)==1
s2=s2.replace(a,'انظر الشكل 6-5 (والشكل 6-6 في المادة العلمية الكاملة، القسم 6).\n\n*'+cap['6-5']+'*')
a='انظر الشكل 6-9.'; assert s2.count(a)==1
s2=s2.replace(a,'انظر الشكل 6-9 في المادة العلمية الكاملة (القسم 10).')
open(f'{B}/s2_doc.md','w',encoding='utf-8').write(s2)
# s3
s3=T(src['s3_full'])
secnum={'6-1':'2','6-5':'6','6-7':'7','6-8':'8'}
def rep(m):
    f=m.group(1)
    if f in secnum: return '<<DROP>>'
    return photo_block(f)
s3,n=re.subn(r'^<<FIG (6-\d):.*?>>$',rep,s3,flags=re.M); assert n==7,n
s3=s3.replace('\n<<DROP>>\n','')
for f,sn in secnum.items():
    a=f'انظر الشكل {f}.'; assert s3.count(a)==1,f
    s3=s3.replace(a,f'انظر الشكل {f} في المحتوى العلمي (القسم {sn}).')
assert '<<DROP>>' not in s3
a='انظر الأشكال 6-3 (الأجهزة) و6-4 (قياس التلوث داخل وعاء وفحص أنابيب).'
assert s3.count(a)==1
s3=s3.replace(a,a+'\n\n'+photo_block('6-4'))
a='انظر الشكل 6-9.'; assert s3.count(a)==1
s3=s3.replace(a,a+'\n\n'+photo_block('6-9'))
# figures subsection: drop internal file mention and the table (moved to قائمة الأشكال)
s3=s3.replace(' التفاصيل في ملف figures.md.',' وقائمة الأشكال كاملة قبل المراجع.')
s3=re.sub(r'(### أشكال المحور السادس\n\n[^\n]*\n)\n\| الشكل \| العنوان[\s\S]*?\n\n(### مسرد)',r'\1\n\2',s3)
assert 'figures.md' not in s3 and '<<FIG' not in s3
open(f'{B}/s3_doc.md','w',encoding='utf-8').write(s3)
for n in ['s1_card','s4_trainer','s5_slides','s6_summary','s7_questions']:
    open(f'{B}/{n}_doc.md','w',encoding='utf-8').write(T(src[n]))
# figure list
FL=['## قائمة الأشكال','','| رقم الشكل | الوصف | النوع | المصدر |','|---|---|---|---|',
f'| 6-1 | أربعة أجهزة لأربعة أسئلة: ماذا يقيس كلٌّ منها (المحتوى العلمي، القسم 2) | رسم توضيحي | أُعدّ للتدريب استنادًا إلى {T("[[I33]][[T156]][[T155]]")} |',
f'| 6-2 | أجهزة قياس معدل الجرعة (المادة العلمية الكاملة، القسم 3) | صورة منقولة | TCS-40 ص156 وص157 وص158، FIG. 61 و62 و64 {T("[[T156]][[T157]][[T158]]")} |',
f'| 6-3 | أجهزة قياس التلوث السطحي (المادة العلمية الكاملة، القسم 4) | صورة منقولة | TCS-40 ص161 وص162، FIG. 69 و70 {T("[[T161]][[T162]]")} |',
f'| 6-4 | القياس في الميدان: داخل وعاء وفي أنابيب (المادة العلمية الكاملة، القسم 4) | صورة منقولة | TCS-40 ص163، FIG. 71 و72 {T("[[T163]]")}؛ ومقابلها SRS-34 ص105 {T("[[S105]]")} |',
f'| 6-5 | كيف آخذ قراءة؟ الخلفية أولًا ثم المعدة (المحتوى العلمي، القسم 6) | رسم توضيحي | أُعدّ للتدريب استنادًا إلى {T("[[I32]][[I36]][[T167]]")} |',
f'| 6-6 | مراقبة السطح الخارجي لمعدة بجهاز معدل جرعة (المادة العلمية الكاملة، القسم 6) | صورة منقولة | TCS-40 ص127، FIG. 48 {T("[[T127]]")}؛ ومقابلها SRS-34 ص69 {T("[[S69]]")} |',
f'| 6-7 | القراءة مؤشر لا حكم (المحتوى العلمي، القسم 7) | رسم توضيحي | أُعدّ للتدريب استنادًا إلى {T("[[T156]][[I33]][[T157]][[I35]]")} |',
f'| 6-8 | قبل أن تقرأ: افحص جهازك (المحتوى العلمي، القسم 8) | رسم توضيحي | أُعدّ للتدريب استنادًا إلى {T("[[T167]][[I34]][[T168]]")} |',
f'| 6-9 | مقاييس الجرعة الشخصية (المادة العلمية الكاملة، القسم 10) | صورة منقولة | TCS-40 ص160، FIG. 67 و68 {T("[[T160]]")} |',
'',f'الصور المنقولة تُنسب إلى مصادرها كما في تعليق كل شكل، ووفق شرط حقوق النشر في منشورات الوكالة الدولية للطاقة الذرية (TCS-40) {T("[[T5]]")}، وقد يلزم إذن من صاحب الحقوق لنشرها خارج التدريب. الرسوم التوضيحية أُعدّت للتدريب وليست منقولة من المصادر.',
'','الأشكال 1-7 (المحور الأول) و2-4 و2-5 (المحور الثاني) و5-5 (المحور الخامس) يُشار إليها في هذا المحور ولا يُعاد عرضها.']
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
json.dump(cap,open(f'{B}/captions.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(num,open(f'{B}/num.json','w'),indent=0)
print(len(num),'refs')
