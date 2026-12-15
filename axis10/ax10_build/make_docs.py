import re,sys,json,importlib,os
sys.path.insert(0,'/tmp/ax10_src')
import refs_map; importlib.reload(refs_map)
R=dict(refs_map.R)
SRC='/tmp/ax10_src'; OUT='/tmp/ax10'; B='/tmp/ax10_build'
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
PERM='(صورة منقولة من المصدر لأغراض التدريب؛ قد يلزم إذن من صاحب الحقوق لنشرها خارج التدريب.)'
ORIG='(رسم توضيحي أُعِدّ للتدريب استنادًا إلى {r}؛ ليس منقولًا من المصدر.)'
TFILE='TCS-40_web. RADIATION PROTECTION AND THE.pdf'; IFILE='Managing naturally occurring.pdf'
FLsrc={
'10-1':'[[I42]][[I41]][[N66]][[T144]][[T131]][[E48]][[T145]][[S81]][[I54]]',
'10-2':'[[I40]][[I41]][[I42]][[I43]][[R59]][[N64]][[N66]][[C29]][[T145]]',
'10-4':'[[T141]][[T142]][[T133]][[I17]][[I18]][[I19]][[N26]][[N63]][[N64]][[S75]][[Z99]]',
'10-5':'[[T145]][[S81]][[I54]][[T146]][[T147]][[T148]][[T149]][[T150]][[T151]][[T152]][[T153]][[S84]][[S127]][[T190]]',
'10-6':'[[U6]][[U65]]',
'10-9':'[[G1]][[G2]][[G4]][[G5]][[J1]][[J2]][[J4]]'}
O=lambda f:ORIG.format(r=FLsrc[f])
cap={
'10-1':'الشكل 10-1: من تولّد النفاية إلى قرار المختص: تتولد النفاية في الصيانة والتنظيف والتفكيك بحسب خطة الموقع [[I42]]؛ ثم يفصلها العامل ويحتويها ويوسمها ويسجّلها بحسب الإجراء [[I41]][[N66]]؛ ثم تُخزَّن مؤقتًا في منطقة مخصصة [[I42]][[T144]]؛ ثم يوصّفها مختصون بالقياس أو العينات في مختبر مؤهل [[T131]][[E48]]؛ ثم تختار الجهة المشغِّلة المسار بتقييم مخاطر [[T145]][[S81]]، وتربط المراجع ذلك بموافقة الجهة الرقابية، مع اختلاف المتطلبات بحسب الطريقة والبلد [[T145]][[S81]][[I54]]. والرسم توضيحي لا يحدد حدودًا، ولا يعني أن مسارًا واحدًا ينطبق على كل نفاية؛ و«أبلّغ عند أي شك» توضيح تدريبي. '+O('10-1'),
'10-2':'الشكل 10-2: خطوات العامل: أفصل بحسب المصدر ونوع النفاية كما في الإجراء [[I42]][[R59]]؛ أحتوي في برميل أو حاوية، مع غطاء أرضي تحت الأجزاء قبل فتح الفتحات [[I40]][[I41]]؛ أوسم ما يكلّفني الإجراء بوسمه، ووسم المناطق للمكلَّفين المدرَّبين [[I41]]؛ أسجّل ما يطلبه الإجراء [[I43]][[N66]]؛ وأبلّغ من حدده الموقع (توضيح تدريبي). ولا أفتح ولا أخلط ولا أخفّف ولا أختار المسار [[N64]][[C29]][[T145]]. وتختلف التسمية والمسؤوليات بحسب نظام الموقع؛ وإجراء الموقع هو المرجع. '+O('10-2'),
'10-4':'الشكل 10-4: أشكال نفايات NORM في النفط والغاز: قشور تتكوّن داخل الأنابيب والمعدات بتغيرات الحرارة والضغط وغيرها [[I18]][[N26]]؛ وحمأة في قيعان الخزانات والفواصل قد تحمل هيدروكربونات ومعادن ثقيلة [[I19]][[T142]]؛ ومياه مصاحبة كبيرة الحجم منخفضة التركيز [[S75]][[I17]]؛ وأشياء وأدوات ملوثة قد تبدو نظيفة بالعين [[N64]][[Z99]]؛ ونفايات إزالة التلوث [[T133]]؛ وأنماط حزم: براميل وأنابيب وخردة وأكياس وسائبة [[N63]]. والقائمة من TCS-40 وSRS-34 وTECDOC-2136 [[T141]][[S75]][[N63]]. بلا أرقام نشاط، والترتيب لا يدل على الخطورة (توضيح تدريبي). '+O('10-4'),
'10-5':'الشكل 10-5: خريطة خيارات التخلص كما تسمّيها TCS-40 وSRS-34، بلا أرقام: للمياه المصاحبة إعادة الحقن والتصريف البحري وبرك التسرب [[T146]][[T147]][[S84]]؛ وللقشور والحمأة التصريف البحري والحقن في تكوينات مشققة والتخلص في آبار مهجورة والنثر على الأرض والدفن الضحل والتدوير بالصهر والتخلص العميق [[T148]][[T149]][[T150]][[T151]][[T152]]. يقررها المختص والجهة المشغِّلة بتقييم مخاطر، وتربطها المراجع بموافقة الجهة الرقابية، والمتطلبات تختلف بحسب الطريقة والبلد [[T145]][[S81]][[I54]][[T153]]؛ والمرجعان في إطار معايير أقدم [[S127]][[T190]]. لا يعني الرسم أن كل خيار متاح في بلدك ولا أنه موصى به (توضيح تدريبي). '+O('10-5'),
'10-6':'الشكل 10-6: هرم إدارة النفايات، مثال وطني من المملكة المتحدة (2014): المنع، ثم التقليل، ثم إعادة الاستعمال، ثم التدوير (وليس خيارًا لكل أنواع نفايات NORM)، ثم خفض الحجم، ثم التخلص «الخيار الأخير» [[U6]][[U65]]. إعادة رسم أصلية لقائمة نصية في الاستراتيجية، لا نسخ لشكلها؛ وهو مثال وطني لا قاعدة دولية، والقرار في موقعك للمختص والجهة الرقابية (توضيح تدريبي). '+O('10-6'),
'10-9':'الشكل 10-9: الدراستان بنظرة واحدة وحدود التعميم: مصر (Hilal وآخرون 2014): حمأة رواسب خزانات من حقل واحد، 30 عينة، ومعالجة كيميائية مخبرية أولية، وما بقي ما زال أعلى من المستويات المسموح بها بحسب الورقة [[G1]][[G2]][[G4]][[G5]]؛ وإندونيسيا (Anggraini وآخرون 2021): خبث قصدير لا نفط، ونمذجة حاسوبية (RESRAD OFFSITE) لمكب من الفئة 3 بسيناريو مقيم افتراضي [[J1]][[J2]][[J4]]. لا تُنقل أرقام الدراستين إلى حدود عمل (توضيح تدريبي). '+O('10-9'),
'10-3':'الشكل 10-3: براميل نفايات حقول نفط ملوثة بـNORM (Drums of NORM contaminated oilfield waste). المصدر: IOGP-412، ملف '+IFILE+'، ص41 (Figure 7.2) [[I41]]. منسوبة إلى ExxonMobil كما في تعليق IOGP-412. صورة توضيحية، لا نموذج بطاقة ولا إجراء؛ وإجراء موقعك هو المرجع (توضيح تدريبي). '+PERM,
'10-7':'الشكل 10-7: مخطط عام لمعالجة الأرض الملوثة بـNORM (Generalized remediation management plan for NORM contaminated land). المصدر: IOGP-412، ملف '+IFILE+'، ص53 (Figure 12.1) [[I53]]؛ والنص في البند 12 [[I52]]. من IOGP-412، وتعليقه في المصدر بلا نسبة إلى جهة أخرى. مخطط عام لا يعني أن العامل ينفذ المعالجة؛ فهي خطة معتمدة وفريق مختص (توضيح تدريبي). '+PERM,
'10-8':'الشكل 10-8 (للمدرب فقط): خيارات التخلص من NORM (NORM disposal options). المصدر: IOGP-412، ملف '+IFILE+'، ص55 (Figure 13.1) [[I55]]؛ والنص في البند 13 [[I54]]. من IOGP-412، وتعليقه في المصدر بلا نسبة إلى جهة أخرى. فيه أرقام (حدود تركيز وسماكة غطاء) لا تُعرض على العمال معيارًا ولا تُترجم إلى حدود عمل؛ والمعايير في المحور الثاني عشر ولدى الجهة الرقابية. '+PERM,
'10-10':'الشكل 10-10: برك مياه مصاحبة (Lagoons of produced water). المصدر: TCS-40، ملف '+TFILE+'، ص147 (FIG. 58) [[T147]]؛ ومقابله في SRS-34 الشكل 28 [[S85]]. منسوبة إلى Atomic Energy Commission of Syria كما في تعليق TCS-40. مثال لممارسة وصفها المصدر، لا خيار موصى به (القسم 6) (توضيح تدريبي). '+PERM,
'10-11':'الشكل 10-11: معالجة الأرض الملوثة بعد تجفيف البركة (Remediation of contaminated land after drying the lagoon). المصدر: TCS-40، ملف '+TFILE+'، ص147 (FIG. 59) [[T147]]؛ والنص عن تنظيف أرض برك التسرب ومستويات التنظيف [[T148]]. منسوبة إلى Atomic Energy Commission of Syria كما في تعليق TCS-40. ظهور عامل ببدلة واقية لا يعني أن المعالجة عمل أي عامل؛ فهي عمل فريق مختص بخطة معتمدة (القسم 8)؛ ومعدات الوقاية في المحور الثامن (توضيح تدريبي). '+PERM,
}
F=open(f'{SRC}/figures.md',encoding='utf-8').read()
keys={}
PH=['10-3','10-7','10-8','10-10','10-11']
for f in PH:
    i=F.index(f'## الشكل {f} ·'); j=F.find('\n## ',i+5); sec=F[i:j if j>0 else None]
    rows=[]
    for l in sec.split('\n'):
        m=re.match(r'^\| (.+?) \| (.+?) \| (.+?) \|$',l)
        if m and m.group(1) not in ('ما في الشكل','---'): rows.append((m.group(1),m.group(2)+' '+m.group(3)))
    assert rows,f; keys[f]=rows
imgs={'10-3':'IOGP_fig7.2_p41','10-7':'IOGP_fig12.1_p53','10-8':'IOGP_fig13.1_p55','10-10':'TCS_fig58_p147','10-11':'TCS_fig59_p147'}
NOTSHOWN='[[U5]][[S85]]'
extra=''.join(cap.values())+''.join(b for v in keys.values() for _,b in v)+''.join(FLsrc.values())+NOTSHOWN
for m in tok.finditer(extra):
    if m.group(1) not in R: sys.exit('unknown cap tok '+m.group(1))
    if m.group(1) not in num: print('caption-only token',m.group(1)); num[m.group(1)]=len(num)+1
unused=set(R)-set(num)
if unused: print('UNUSED in map:',sorted(unused))
def srt(x): return re.sub(r'(?:\[\d+\])+',lambda m:''.join(f'[{v}]' for v in sorted(set(int(y) for y in re.findall(r'\d+',m.group(0))))),x)
def T(s):
    out=tok.sub(lambda m:f'[{num[m.group(1)]}]',s); assert '[[' not in out, out[:200]; return srt(out)
for k in cap: cap[k]=T(cap[k])
for n in order: open(f'{OUT}/{n}.md','w',encoding='utf-8').write(T(src[n]))
def photo_block(f):
    L=[f'⟦IMG {imgs[f]}⟧','','*'+cap[f]+'*','',f'**مفتاح عربي للنصوص الإنجليزية في الشكل {f}:**','','| ما في الشكل | معناه بالعربية |','|---|---|']
    for a,b in keys[f]: L.append(f'| {a} | {T(b)} |')
    return '\n'.join(L)
def one(s,a,b):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
FIGS=lambda f:f'\nانظر الشكل {f}.\n\n*'+cap[f]+'*\n'
END=' في آخر المادة العلمية الكاملة'
# ---------- s2 ----------
s2=T(src['s2_trainee'])
s2=one(s2,'انظر الشكل 10-1.','انظر الشكل 10-1.\n\n*'+cap['10-1']+'*')
s2=one(s2,'\n### 3. ',FIGS('10-4')+'\n### 3. ')
s2=one(s2,' (الشكل 10-6.)','')
s2=one(s2,'\n### 4. ',FIGS('10-6')+'\n### 4. ')
s2=one(s2,' انظر الشكل 10-2.','')
s2=one(s2,'(الشكل 10-3.)',f'(الشكل 10-3{END}.)')
s2=one(s2,'\n### 5. ',FIGS('10-2')+'\n### 5. ')
s2=one(s2,'\n- (الشكل 10-5.)','')
s2=one(s2,'\n### 7. ',FIGS('10-5')+'\n### 7. ')
s2=one(s2,'(الشكل 10-7.)',f'(الشكل 10-7{END}.)')
s2=one(s2,'\n- (الشكل 10-9.)','')
s2=one(s2,'\n### 9. ',FIGS('10-9')+'\n### 9. ')
open(f'{B}/s2_doc.md','w',encoding='utf-8').write(s2)
# ---------- s3 ----------
s3=T(src['s3_full'])
PHR='في «أشكال مرجعية مفصلة» آخر هذا القسم'
s3=one(s3,'(الشكل 10-1: «من تولّد النفاية إلى قرار المختص»: رسم أصلي توضيحي؛ التفاصيل في figures.md.)\n\n','')
s3=one(s3,'انظر الشكل 10-1.','انظر الشكل 10-1 في المحتوى العلمي (القسم 1).')
s3=one(s3,'(انظر الشكل 10-4 وتحويله إلى «أشكال مرجعية».)','(انظر الشكل 10-4 في المحتوى العلمي (القسم 2).)')
s3=one(s3,'(الشكل 10-6: إعادة رسم أصلية للهرم.','(انظر الشكل 10-6 في المحتوى العلمي (القسم 3)، وهو إعادة رسم أصلية للهرم.')
s3=one(s3,'انظر الشكل 10-2.','انظر الشكل 10-2 في المحتوى العلمي (القسم 4).')
s3=one(s3,'وهو الشكل 10-3 عندنا)',f'وهو الشكل 10-3 {PHR})')
s3=one(s3,'(انظر الشكل 10-5 بوصفه خريطة أصلية، دون أرقام، لما سبق.)','(انظر الشكل 10-5 في المحتوى العلمي (القسم 6) بوصفه خريطة أصلية، دون أرقام، لما سبق؛ وشجرة خيارات التخلص في IOGP (الشكل 10-8) في ملاحظات المدرب، للمدرب فقط لأن فيها أرقامًا.)')
s3=one(s3,'(الشكل 10-7.)',f'(الشكل 10-7 {PHR}.)')
s3=one(s3,'(الشكلان 10-10 و10-11 صورتان من TCS-40 لبحيرات المياه المصاحبة وللأرض بعد تجفيف البحيرة.)',f'(الشكلان 10-10 و10-11 {PHR}: صورتان من TCS-40 لبرك المياه المصاحبة وللأرض بعد تجفيف البركة.)')
s3=one(s3,'(الشكل 10-9: بطاقة أصلية للحالتين.)','(انظر الشكل 10-9 في المحتوى العلمي (القسم 8).)')
assert 'figures.md' not in s3.split('### أشكال المحور العاشر')[0]
i=s3.index('### أشكال المحور العاشر'); j=s3.index('### مسرد المصطلحات')
FIGPAR=('### أشكال المحور العاشر\n\nالأشكال 10-1 و10-2 و10-4 و10-5 و10-6 و10-9 رسوم توضيحية أُعدّت للتدريب استنادًا إلى المراجع المذكورة في كل منها، وتُعرض في المحتوى العلمي؛ وهي توضيحية لا معيارية: لا تعرض أرقام تصنيف ولا حدود إفراج ولا حدود تخلص، ولا تُقرأ إجراء موقع. ولا تنسخ رسوم IAEA أو كندا أو ARPANSA أو المملكة المتحدة؛ '
 'والشكل 10-6 إعادة رسم أصلية لقائمة نصية في استراتيجية المملكة المتحدة (2014)، ويُعرض **مثالًا وطنيًا** لا قاعدة دولية. '
 'والأشكال 10-3 و10-7 و10-10 و10-11 صور منقولة مع مفتاح عربي لكل منها، وتُعرض في «أشكال مرجعية مفصلة» آخر هذا القسم: 10-3 منسوبة إلى ExxonMobil كما في تعليق IOGP-412؛ و10-7 من IOGP-412 (الشكل 12.1، وتعليقه بلا نسبة إلى جهة أخرى)؛ و10-10 و10-11 منسوبتان إلى Atomic Energy Commission of Syria كما في تعليق TCS-40. '
 'والشكل 10-8 (الشكل 13.1 في IOGP-412، وتعليقه بلا نسبة إلى جهة أخرى) فيه أرقام، فيُعرض في ملاحظات المدرب للمدرب فقط. وقائمة الأشكال كاملة قبل المراجع.\n\n')
s3=s3[:i]+FIGPAR+s3[j:]
REF=['### أشكال مرجعية مفصلة','',
 'الأشكال 10-3 و10-7 و10-10 و10-11 منقولة من IOGP-412 وTCS-40 بتسمياتها الإنجليزية، ومع كل منها مفتاح عربي. وهي أمثلة توضح فكرة، لا نماذج بطاقات ولا خطط معالجة ولا خيارات موصى بها؛ والقرار للمختص والجهة الرقابية وإجراء الموقع (توضيح تدريبي). ويُحال إليها من الأقسام 4 و6 و8.','']
for f in ['10-3','10-7','10-10','10-11']: REF+=[photo_block(f),'']
s3=s3.rstrip('\n')+'\n\n'+'\n'.join(REF).rstrip('\n')+'\n'
assert 'figures.md' not in s3 and '<<' not in s3, [l[:80] for l in s3.split('\n') if 'figures.md' in l or '<<' in l]
open(f'{B}/s3_doc.md','w',encoding='utf-8').write(s3)
# ---------- s4 ----------
s4=T(src['s4_trainer'])
s4=one(s4,'\n### نقاط تنبيه للمدرب','\n**الشكل 10-8 (للمدرب فقط؛ لا يُعرض على المتدربين):**\n\n'+photo_block('10-8')+'\n\n### نقاط تنبيه للمدرب')
open(f'{B}/s4_trainer_doc.md','w',encoding='utf-8').write(s4)
for n in ['s1_card','s5_slides','s6_summary','s7_questions']:
    open(f'{B}/{n}_doc.md','w',encoding='utf-8').write(T(src[n]))
# ---------- figure list ----------
def fl(f,desc,kind,srcs): return f'| {f} | {desc} | {kind} | {srcs} |'
G=lambda f:'أُعدّ للتدريب استنادًا إلى '+T(FLsrc[f])
REFP='المادة العلمية الكاملة، أشكال مرجعية مفصلة'
FL=['## قائمة الأشكال','','| رقم الشكل | الوصف | النوع | المصدر |','|---|---|---|---|',
fl('10-1','من تولّد النفاية إلى قرار المختص (المحتوى العلمي، القسم 1)','رسم توضيحي',G('10-1')),
fl('10-2','خطوات العامل: أفصل وأحتوي وأوسم وأسجّل وأبلّغ (المحتوى العلمي، القسم 4)','رسم توضيحي',G('10-2')),
fl('10-3',f'براميل نفايات حقول نفط ملوثة بـNORM ({REFP})','صورة منقولة',f'IOGP-412 ص41، Figure 7.2 {T("[[I41]]")}؛ منسوبة إلى ExxonMobil كما في تعليق IOGP-412'),
fl('10-4','أشكال نفايات NORM في النفط والغاز (المحتوى العلمي، القسم 2)','رسم توضيحي',G('10-4')),
fl('10-5','خريطة خيارات التخلص بلا أرقام (المحتوى العلمي، القسم 6)','رسم توضيحي',G('10-5')),
fl('10-6','هرم إدارة النفايات: مثال وطني من المملكة المتحدة (المحتوى العلمي، القسم 3)','إعادة رسم أصلية لقائمة نصية (مثال وطني)',G('10-6')),
fl('10-7',f'مخطط عام لمعالجة الأرض الملوثة ({REFP})','رسم منقول',f'IOGP-412 ص53، Figure 12.1 {T("[[I53]]")}'),
fl('10-8','خيارات التخلص من NORM في IOGP، للمدرب فقط (ملاحظات المدرب)','رسم منقول (فيه أرقام)',f'IOGP-412 ص55، Figure 13.1 {T("[[I55]]")}'),
fl('10-9','الدراستان بنظرة واحدة وحدود التعميم (المحتوى العلمي، القسم 8)','رسم توضيحي',G('10-9')),
fl('10-10',f'برك مياه مصاحبة ({REFP})','صورة منقولة',f'TCS-40 ص147، FIG. 58 {T("[[T147]]")}؛ منسوبة إلى Atomic Energy Commission of Syria كما في تعليق TCS-40'),
fl('10-11',f'معالجة الأرض بعد تجفيف البركة ({REFP})','صورة منقولة',f'TCS-40 ص147، FIG. 59 {T("[[T147]]")}؛ منسوبة إلى Atomic Energy Commission of Syria كما في تعليق TCS-40'),
'',
'الصور والرسوم المنقولة (10-3 و10-7 و10-8 و10-10 و10-11) تُنسب كما في تعليقات مصادرها برقم الشكل والصفحة؛ وقد يلزم إذن من صاحب الحقوق لنشرها خارج التدريب. والرسوم التوضيحية أُعدّت للتدريب وليست منقولة من المصادر؛ والشكل 10-6 إعادة رسم لقائمة نصية في استراتيجية المملكة المتحدة بوصفها مثالًا وطنيًا، ويُراجَع شرط استعمالها قبل النشر خارج التدريب.',
'',
f'أشكال يُشار إليها ولا تُعرض: الشكل 1 في استراتيجية المملكة المتحدة (ص5) {T("[[U5]]")}، والشكل 10-6 إعادة رسم لقائمتها النصية لا نسخ له؛ ومقابلا الشكلين 10-10 و10-11 في SRS-34 (الشكل 28، ص85 {T("[[S85]]")}؛ والشكل 29، ص86) لا يُعرضان تكرارًا.']
FL=[srt(x) for x in FL]
open(f'{B}/s9_figlist.md','w',encoding='utf-8').write('\n'.join(FL)+'\n')
# ---------- references ----------
LBL={'TCS-18 (عربي)':'TCS-18 (العربي)','Canada NORM 2011':'Canada 2011','UK NORM Strategy 2014':'UK 2014 (مثال وطني)','ورقة مصر (Hilal 2014)':'Egypt 2014','ورقة إندونيسيا (Anggraini 2021)':'Indonesia 2021','مراجعة الكويت 2009':'مراجعة كويتية (2009)'}
L=['## المراجع','','أرقام الصفحات هي صفحات ملف PDF.','','| رقم | المرجع | الصفحة |','|---|---|---|']
used={}
for k,i in sorted(num.items(),key=lambda x:x[1]):
    f,p,d=R[k]; f=LBL.get(f,f); L.append(f'| [{i}] | {f} | ص{p} ({d}) |'); used.setdefault(f,[]).append(p)
files=[
('IOGP-412','IOGP Report 412: Managing naturally occurring radioactive material (NORM) in the oil and gas industry، الإصدار 3.0، فبراير 2025',IFILE,0),
('TCS-40','IAEA Training Course Series No. 40: Radiation Protection and the Management of Radioactive Waste in the Oil and Gas Industry (2010)',TFILE,0),
('SRS-34','IAEA Safety Reports Series No. 34: Radiation Protection and the Management of Radioactive Waste in the Oil and Gas Industry (2003)','Pub1171_web.pdf',0),
('TECDOC-1712','IAEA-TECDOC-1712: Management of NORM Residues (2013)','TE-1712_web.pdf',0),
('Egypt 2014','Hilal M.A. et al., Evaluation of radiation hazard potential of TENORM waste from oil and natural gas production, J. Environ. Radioact. 136 (2014)','Evaluation_of_radiation_hazard_potential.pdf',0),
('Indonesia 2021','Anggraini et al., Radiological Impact Assessment of Class 3 Landfill of TENORM Waste from Tin Industry in Bangka Island, Environment and Natural Resources Journal (2021)','Radiological Impact Assessment of Class 3 Landfill of TENORM Waste.pdf',0),
('مراجعة كويتية (2009)','Bou-Rabee F. et al., Technologically enhanced naturally occurring radioactive materials in the oil industry (TENORM), Nukleonika 54(1) 2009','Technologically enhanced naturally occurring radioactive materials.pdf',0),
('GSR Part 3','IAEA Safety Standards Series No. GSR Part 3: Radiation Protection and Safety of Radiation Sources: International Basic Safety Standards (2014)','مراجع جديدة/pub1578_web-57265295.pdf',1),
('GSG-7','IAEA Safety Standards Series No. GSG-7: Occupational Radiation Protection (2018)','مراجع جديدة/pub1785_web.pdf',1),
('GSG-18','IAEA Safety Standards Series No. GSG-18: Application of the Concept of Clearance (2023)','مراجع جديدة/PUB2058_web.pdf',1),
('SSG-60','IAEA Safety Standards Series No. SSG-60: Management of Residues Containing Naturally Occurring Radioactive Material from Uranium Production and Other Activities (2021)','مراجع جديدة/PUB1883_web.pdf',1),
('TECDOC-2136','IAEA-TECDOC-2136: Developing a National Level Inventory of NORM Residues and Waste','مراجع جديدة/TE-2136web.pdf',1),
('TECDOC-2071','IAEA-TECDOC-2071: Holistic Approach to Management of NORM: A Case Study in Brazil (2024)','مراجع جديدة/TE-2071web.pdf',1),
('UK 2014 (مثال وطني)','UK Government (DECC, Scottish Government, Welsh Government, DoE Northern Ireland): Strategy for the Management of Naturally Occurring Radioactive Material (NORM) Waste in the United Kingdom (July 2014)','مراجع جديدة/Final_strategy_NORM.pdf',1),
('ARPANSA RPS-15','ARPANSA Radiation Protection Series No. 15: Safety Guide for the Management of Naturally Occurring Radioactive Material (NORM) (2008)','مراجع جديدة/rps15.pdf',1),
('Canada 2011','Federal Provincial Territorial Radiation Protection Committee (Health Canada): Canadian Guidelines for the Management of Naturally Occurring Radioactive Materials (NORM) (Revised 2011)','مراجع جديدة/norm-mrn-eng.pdf',1),
('TCS-18 (العربي)','IAEA Training Course Series No. 18 (Rev. 1): النسخة العربية (2020)','مراجع جديدة/TCS-18-R1_A_web.pdf',1),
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
