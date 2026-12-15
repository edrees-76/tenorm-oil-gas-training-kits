import re,sys,json,importlib,os
sys.path.insert(0,'/tmp/ax12_src')
import refs_map; importlib.reload(refs_map)
R=dict(refs_map.R)
SRC='/tmp/ax12_src'; OUT='/tmp/ax12'; B='/tmp/ax12_build'
order=['s1_card','s2_trainee','s3_full','s4_trainer','s5_slides','s6_summary','s7_questions']
src={n:open(f'{SRC}/{n}.md',encoding='utf-8').read() for n in order}
tok=re.compile(r'\[\[([A-Z]\d+)\]\]')
num={}
for n in order:
    for m in tok.finditer(src[n]):
        k=m.group(1)
        if k not in R: sys.exit('unknown '+k+' in '+n)
        num.setdefault(k,len(num)+1)
if os.path.exists(B+'/order.json'):
    num={k:i+1 for i,k in enumerate(json.load(open(B+'/order.json')))}
ORIG='(رسم توضيحي أُعِدّ للتدريب استنادًا إلى {r}؛ ليس منقولًا من المصدر.)'
FLsrc={
'12-1':'[[O12]][[O13]][[O14]][[B31]][[B53]]',
'12-2':'[[B38]][[B39]][[B60]][[R39]]',
'12-3':'[[B61]][[B62]][[B63]][[T50]][[O90]][[A48]]',
'12-4':'[[B60]][[O88]][[X22]][[B158]][[C37]][[C29]][[C62]][[E25]]',
'12-5':'[[B53]][[B55]][[B81]][[S98]][[B83]][[O137]]',
'12-6':'[[T63]][[S99]][[B84]][[B55]][[B63]]'}
O=lambda f:ORIG.format(r=FLsrc[f])
RPO='تختلف التسمية والمسؤوليات المحددة بحسب نظام الموقع؛ تحقّق ممن يتولى هذه المهام لديك'
cap={
'12-1':'الشكل 12-1: من أين تأتي القواعد؟ سلّم من خمس درجات: معايير IAEA بفئاتها الثلاث: مبادئ أساسية، ومتطلبات بصيغة «يجب»، وأدلة بصيغة «ينبغي» [[O12]][[O13]]؛ ثم GSR Part 3 (2014) المعايير الأساسية التي حلّت محل معايير 1996 [[B31]]؛ ثم قانون البلد ولوائحه، إذ تستعمل الدول المعايير مرجعًا للوائحها [[O14]]؛ ثم الجهة الرقابية بالتصاريح والتفتيش [[B53]]؛ ثم رخصة الموقع وإجراءاته المكتوبة وصولًا إليّ، وهي المقدَّمة عند الاختلاف (توضيح تدريبي). وسهم جانبي: المعايير الدولية لا تنطبق على العامل مباشرة؛ ما يلزمه هو قانون بلده وإجراءات موقعه (توضيح تدريبي). '+O('12-1'),
'12-2':'الشكل 12-2: حالات التعرض الثلاث وأين يقع NORM: «مخطط لها»: نشاط يُدار من البداية [[B38]]؛ «قائمة»: موجودة أصلًا حين يُقرَّر الضبط، مثل مواد متخلفة [[B39]]؛ «طارئة»: حدث غير متوقع يتطلب إجراءً عاجلًا (المحور الحادي عشر) [[B39]]، وهي في إدارة بقايا NORM سيناريوهات قليلة جدًا [[R39]]. وشريط أسفل: يقع نشاط NORM الصناعي عادةً بين المخطط له والقائم بحسب التصنيف الرقابي [[B60]]؛ والتصنيف للجهة الرقابية لا للعامل. لا حدود أرقام في الرسم، والأمثلة تحت الصناديق توضيح تدريبي. '+O('12-2'),
'12-3':'الشكل 12-3: درجات الرقابة: من الإعفاء إلى الترخيص: أربع درجات متصاعدة: إعفاء (رقابة أقل) ثم إخطار ثم تسجيل ثم ترخيص (رقابة أشد) [[T50]][[B62]][[A48]]؛ وتتناسب الرقابة مع الخطر (النهج المتدرج) [[B61]][[O90]]؛ والقرار للهيئة الرقابية لا للعامل [[B63]]. ولا تُرسم قيم جرعات (توضيح تدريبي). '+O('12-3'),
'12-4':'الشكل 12-4: سياق قيمتي 1 و10 Bq/g: حدّ للنطاق لا حدّ جرعة: يبدأ المخطط بقيمة تركيز النشاط في مادة العملية، وهي يحددها المختصون بالقياس؛ فإن زادت نويدة من سلسلتي اليورانيوم أو الثوريوم عن 1 Bq/g أو البوتاسيوم-40 عن 10 Bq/g عُدّ النشاط ممارسة تنطبق عليه متطلبات حالة التعرض المخطط لها، وما دون ذلك يُعامَل عمومًا حالة قائمة [[B60]][[O88]][[X22]]؛ والقيمتان مبنيتان على اعتبارات عملية لا على الجرعة [[E25]]. ورفع الرقابة قرار منفصل للهيئة الرقابية، يُقارن فيه كل نويدة على حدة، ولا يُقبل التخفيف المتعمد عمومًا [[B158]][[C37]][[C29]][[C62]]. هذه القيم للمختصين وللوائح؛ ليست حدّ جرعة ولا يطبقها العامل بنفسه، ولا تعني «آمن» أو «خطر». والرسم مستقل عن الشكل 3 في GSG-7 والشكل 3 في GSG-17 ولا ينسخهما [[O89]][[X46]]. '+O('12-4'),
'12-5':'الشكل 12-5: من المسؤول عن ماذا؟ ست بطاقات: الحكومة والهيئة الرقابية: لوائح وتصاريح وتفتيش [[B53]]؛ المشغّل (المسجِّل أو المرخَّص له): المسؤولية الأولى، ولا تُفوَّض [[B55]]؛ صاحب العمل: حماية عماله [[B81]]؛ المقاول: مسؤول عن عماله ويتعاون مع إدارة المرفق [[O137]]؛ مسؤول الوقاية: يرصد وينصح وله إيقاف العمل عند الخطر [[S98]] ('+RPO+')؛ العامل: يتبع القواعد ويبلّغ [[B83]]. '+O('12-5'),
'12-6':'الشكل 12-6: من أسأل عند الشك؟ سلسلة مقترحة من أربع خطوات: مشرفي، ثم مسؤول الوقاية أو من يتولى مهامه، ثم المشغّل أو الإدارة، ثم الجهة الرقابية (عادة عبر صاحب الترخيص)؛ وبجانب كل خطوة خانة فارغة لاسم من يتولاها في موقعي. وتحتها: أتوقف إن لزم؛ لا أقرر وحدي؛ أبلّغ بما رأيت [[T63]][[S99]][[B84]]؛ والمسؤولية الأولى للمشغّل [[B55]]، وقرارات الإعفاء ورفع الرقابة للهيئة الرقابية [[B63]]. السلسلة اقتراح تدريبي لا نص من المراجع. '+O('12-6'),
}
extra=''.join(cap.values())+''.join(FLsrc.values())
for m in tok.finditer(extra):
    if m.group(1) not in R: sys.exit('unknown cap tok '+m.group(1))
    if m.group(1) not in num: print('caption-only token',m.group(1)); num[m.group(1)]=len(num)+1
unused=set(R)-set(num)
if unused: print('UNUSED in map:',sorted(unused))
def srt(x): return re.sub(r'(?:\[\d+\])+',lambda m:''.join(f'[{v}]' for v in sorted(set(int(y) for y in re.findall(r'\d+',m.group(0))))),x)
def T(s):
    out=tok.sub(lambda m:f'[{num[m.group(1)]}]',s); assert '[[' not in out, out[:200]; return srt(out)
for k in cap: cap[k]=T(cap[k])
os.makedirs(OUT,exist_ok=True)
for n in order: open(f'{OUT}/{n}.md','w',encoding='utf-8').write(T(src[n]))
def one(s,a,b):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
# ---------- s1 ----------
s1=T(src['s1_card'])
open(f'{B}/s1_card_doc.md','w',encoding='utf-8').write(s1)
# ---------- s2 ----------
s2=T(src['s2_trainee'])
for f in ['12-1','12-2','12-3','12-4','12-5','12-6']:
    s2=one(s2,f'انظر الشكل {f}.\n',f'انظر الشكل {f}.\n\n*'+cap[f]+'*\n')
open(f'{B}/s2_doc.md','w',encoding='utf-8').write(s2)
# ---------- s3 ----------
s3=T(src['s3_full'])
SEC={'12-1':2,'12-2':3,'12-3':4,'12-4':5,'12-5':7,'12-6':13}
s3=one(s3,'انظر الشكلين 12-1 و12-5.','انظر الشكلين 12-1 و12-5 في المحتوى العلمي (القسمان 2 و7).')
s3=one(s3,'انظر الشكلين 12-3 و12-4.','انظر الشكلين 12-3 و12-4 في المحتوى العلمي (القسمان 4 و5).')
for f,n in SEC.items():
    s3=one(s3,f'انظر الشكل {f}.',f'انظر الشكل {f} في المحتوى العلمي (القسم {n}).')
s3=one(s3,'(والتفاصيل في figures.md)','(وتُعرض الأشكال الستة في المحتوى العلمي، وقائمة الأشكال كاملة قبل المراجع)')
s3=one(s3,'رسم أصلي (إعادة رسم أصلية لفكرة الشكلين المذكورين)','رسم أصلي (يعيد صياغة الفكرة دون نسخ الشكلين المذكورين أعلاه)')
assert 'figures.md' not in s3 and 'notes.md' not in s3 and '<<' not in s3
open(f'{B}/s3_doc.md','w',encoding='utf-8').write(s3)
# ---------- s4..s7 ----------
for n in ['s4_trainer','s5_slides','s6_summary','s7_questions']:
    s=T(src[n]); assert 'figures.md' not in s and 'notes.md' not in s, n
    open(f'{B}/{n}_doc.md','w',encoding='utf-8').write(s)
# ---------- figure list ----------
def fl(f,desc,kind,srcs): return f'| {f} | {desc} | {kind} | {srcs} |'
G=lambda f:'أُعدّ للتدريب استنادًا إلى '+T(FLsrc[f])
FL=['## قائمة الأشكال','','| رقم الشكل | الوصف | النوع | المصدر |','|---|---|---|---|',
fl('12-1','من أين تأتي القواعد؟ (المحتوى العلمي، القسم 2)','رسم توضيحي',G('12-1')),
fl('12-2','حالات التعرض الثلاث وأين يقع NORM (المحتوى العلمي، القسم 3)','رسم توضيحي',G('12-2')),
fl('12-3','درجات الرقابة: من الإعفاء إلى الترخيص (المحتوى العلمي، القسم 4)','رسم توضيحي',G('12-3')),
fl('12-4','سياق قيمتي 1 و10 Bq/g: حدّ للنطاق لا حدّ جرعة (المحتوى العلمي، القسم 5)','رسم توضيحي',G('12-4')),
fl('12-5','من المسؤول عن ماذا؟ (المحتوى العلمي، القسم 7)','رسم توضيحي',G('12-5')),
fl('12-6','من أسأل عند الشك؟ (المحتوى العلمي، القسم 13)','رسم توضيحي (سلسلة مقترحة)',G('12-6')),
'',
'الأشكال الستة رسوم توضيحية أُعدّت للتدريب وليست منقولة من المصادر؛ ولا صور منقولة في هذا المحور.',
'',
f'أشكال يُشار إليها ولا تُعرض: الشكل 3 في GSG-7 (ص89 {T("[[O89]]")}) والشكل 3 في GSG-17 (مخطط تدفق للإعفاء الخاص، ص46 {T("[[X46]]")})؛ لأنهما من المراجع الجديدة ولا يُنقلان، وأُعيدت صياغة فكرتهما برسم أصلي (الشكل 12-4).']
FL=[srt(x) for x in FL]
open(f'{B}/s9_figlist.md','w',encoding='utf-8').write('\n'.join(FL)+'\n')
# ---------- references ----------
TFILE='TCS-40_web. RADIATION PROTECTION AND THE.pdf'
LBL={'TCS-18 (عربي)':'TCS-18 (العربي)','SSR-6 Rev.2':'SSR-6 (Rev. 2)','GSR Part 7 (عربي)':'GSR Part 7 (العربي)','Canada NORM 2011':'Canada 2011','TECDOC-2071 (البرازيل)':'TECDOC-2071 (البرازيل)','UK NORM Strategy 2014':'UK 2014 (مثال وطني)'}
L=['## المراجع','','أرقام الصفحات هي صفحات ملف PDF.','','| رقم | المرجع | الصفحة |','|---|---|---|']
used={}
for k,i in sorted(num.items(),key=lambda x:x[1]):
    f,p,d=R[k]; f=LBL.get(f,f); L.append(f'| [{i}] | {f} | ص{p} ({d}) |'); used.setdefault(f,[]).append(p)
files=[
('GSR Part 3','IAEA Safety Standards Series No. GSR Part 3: Radiation Protection and Safety of Radiation Sources: International Basic Safety Standards (2014)','مراجع جديدة/pub1578_web-57265295.pdf',1),
('GSG-7','IAEA Safety Standards Series No. GSG-7: Occupational Radiation Protection (2018)','مراجع جديدة/pub1785_web.pdf',1),
('GSG-17','IAEA Safety Standards Series No. GSG-17: Application of the Concept of Exemption (2023)','مراجع جديدة/PUB2060_web.pdf',1),
('GSG-18','IAEA Safety Standards Series No. GSG-18: Application of the Concept of Clearance (2023)','مراجع جديدة/PUB2058_web.pdf',1),
('SSG-60','IAEA Safety Standards Series No. SSG-60: Management of Residues Containing Naturally Occurring Radioactive Material from Uranium Production and Other Activities (2021)','مراجع جديدة/PUB1883_web.pdf',1),
('SSR-6 (Rev. 2)','IAEA Safety Standards Series No. SSR-6 (Rev. 2): Regulations for the Safe Transport of Radioactive Material, 2025 Edition','مراجع جديدة/p15912-PUB2120_web.pdf',1),
('GSR Part 7 (العربي)','IAEA Safety Standards Series No. GSR Part 7: التأهب والتصدي لحالات الطوارئ النووية أو الإشعاعية (2015)، النسخة العربية','مراجع جديدة/P1708_A_web.pdf',1),
('TCS-18 (العربي)','IAEA Training Course Series No. 18 (Rev. 1): النسخة العربية (2020)','مراجع جديدة/TCS-18-R1_A_web.pdf',1),
('TCS-40','IAEA Training Course Series No. 40: Radiation Protection and the Management of Radioactive Waste in the Oil and Gas Industry (2010)',TFILE,0),
('SRS-34','IAEA Safety Reports Series No. 34: Radiation Protection and the Management of Radioactive Waste in the Oil and Gas Industry (2003)','Pub1171_web.pdf',0),
('IOGP-412','IOGP Report 412: Managing naturally occurring radioactive material (NORM) in the oil and gas industry، الإصدار 3.0، فبراير 2025','Managing naturally occurring.pdf',0),
('TECDOC-1712','IAEA-TECDOC-1712: Management of NORM Residues (2013)','TE-1712_web.pdf',0),
('TECDOC-1484','IAEA-TECDOC-1484: Regulatory and Management Approaches for the Control of Environmental Residues Containing Naturally Occurring Radioactive Material (NORM), Proceedings of a Technical Meeting, Vienna, 6–10 December 2004 (2006)','te_1484_web.pdf',0),
('TECDOC-2136','IAEA-TECDOC-2136: Developing a National Level Inventory of NORM Residues and Waste','مراجع جديدة/TE-2136web.pdf',1),
('TECDOC-2071 (البرازيل)','IAEA-TECDOC-2071: Holistic Approach to Management of NORM: A Case Study in Brazil (2024)','مراجع جديدة/TE-2071web.pdf',1),
('Canada 2011','Federal Provincial Territorial Radiation Protection Committee (Health Canada): Canadian Guidelines for the Management of Naturally Occurring Radioactive Materials (NORM) (Revised 2011)','مراجع جديدة/norm-mrn-eng.pdf',1),
('UK 2014 (مثال وطني)','UK Government (DECC, Scottish Government, Welsh Government, DoE Northern Ireland): Strategy for the Management of Naturally Occurring Radioactive Material (NORM) Waste in the United Kingdom (July 2014)','مراجع جديدة/Final_strategy_NORM.pdf',1),
('ARPANSA RPS-15','ARPANSA Radiation Protection Series No. 15: Safety Guide for the Management of Naturally Occurring Radioactive Material (NORM) (2008)','مراجع جديدة/rps15.pdf',1),
]
L+=['','### ملفات المراجع','','الملفات القديمة في مجلد المشروع «الحقائب التدريبية فى مجال الوقاية من الاشعاع»، والجديدة في مجلد «مراجع جديدة».','','| الرمز | المرجع | اسم الملف | الصفحات المستخدمة |','|---|---|---|---|']
for c,t,fn,new in files:
    pg=sorted(set(used.get(c,[])))
    if pg: L.append(f'| {c} | {t} | {fn} | {"، ".join(("ص"+str(x)) if new else str(x) for x in pg)} |')
missing=set(used)-{c for c,*_ in files}
assert not missing, missing
open(f'{B}/s8_doc.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
open(f'{OUT}/s8_refs.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
open(f'{OUT}/s9_figlist.md','w',encoding='utf-8').write('\n'.join(FL)+'\n')
json.dump(cap,open(f'{B}/captions.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(num,open(f'{B}/num.json','w'),indent=0)
print(len(num),'refs')
fs=['s1_card_doc.md','s2_doc.md','s3_doc.md','s4_trainer_doc.md','s5_slides_doc.md','s6_summary_doc.md','s7_questions_doc.md','s9_figlist.md']
inv={v:k for k,v in num.items()}; seen=[]
for f in fs:
    for x in re.findall(r'\[(\d+)\]',open(B+'/'+f,encoding='utf-8').read()):
        k=inv[int(x)]
        if k not in seen: seen.append(k)
assert len(seen)==len(num),(len(seen),len(num))
json.dump(seen,open(B+'/order.json','w'))
print('order stable', seen==sorted(num,key=num.get))
