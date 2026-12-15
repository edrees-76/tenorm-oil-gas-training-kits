import re,sys,json,importlib
sys.path.insert(0,'/tmp/ax9_src')
import refs_map; importlib.reload(refs_map)
R=dict(refs_map.R)
SRC='/tmp/ax9_src'; OUT='/tmp/ax9'; B='/tmp/ax9_build'
order=['s1_card','s2_trainee','s3_full','s4_trainer','s5_slides','s6_summary','s7_questions']
src={n:open(f'{SRC}/{n}.md',encoding='utf-8').read() for n in order}
tok=re.compile(r'\[\[([A-Z]\d+)\]\]')
num={}
for n in order:
    for m in tok.finditer(src[n]):
        k=m.group(1)
        if k not in R: sys.exit('unknown '+k+' in '+n)
        num.setdefault(k,len(num)+1)
import os
if os.path.exists(B+'/order.json'):
    num={k:i+1 for i,k in enumerate(json.load(open(B+'/order.json')))}
PERM='(صورة منقولة من المصدر لأغراض التدريب؛ قد يلزم إذن من صاحب الحقوق لنشرها خارج التدريب.)'
ORIG='(رسم توضيحي أُعِدّ للتدريب استنادًا إلى {r}؛ ليس منقولًا من المصدر.)'
SSRN=' وقد يلزم التحقق من شروط استعمال SSR-6 قبل نشر هذا الرسم خارج التدريب.'
TFILE='TCS-40_web. RADIATION PROTECTION AND THE.pdf'; IFILE='Managing naturally occurring.pdf'
FLsrc={
'9-1':'[[I40]][[I41]][[I42]][[I43]][[I44]][[I46]][[I50]][[T165]][[B63]]',
'9-4':'[[I44]][[T134]][[T136]][[T137]][[T138]][[T139]][[S114]]',
'9-6':'[[I46]][[N64]][[P27]][[O258]][[O259]][[Z98]][[B63]]',
'9-7':'[[I42]][[I43]][[I46]][[I50]][[T165]][[P77]][[P79]][[B63]][[T134]]',
'9-8':'[[P23]][[P29]][[P30]][[P32]][[P41]][[P42]][[I49]]',
'9-9':'[[P67]][[P68]][[P71]][[P72]][[P73]][[P74]]',
'9-10':'[[P42]][[P74]][[P75]][[P76]][[P77]]'}
O=lambda f:ORIG.format(r=FLsrc[f])
cap={
'9-1':'الشكل 9-1: مسار المعدة المشتبه بها: أكتشف، وما لا يمكن مسحه في موضعه يُفترض ملوثًا [[I44]][[I43]]؛ ثم أعزل وأوسم وأغطي الفتحات، والتخزين في منطقة مخصصة [[I43]][[I41]][[I40]]؛ ثم أبلّغ وأنتظر (توضيح تدريبي)؛ ثم مسح المختص وتقييمه [[I46]][[I42]][[T165]]؛ ثم القرار: إزالة تلوث في جهة معتمدة (الموصى به بشدة) أو محليًا (الأقل تفضيلًا) [[I44]]، أو إفراج بقرار الجهة المخولة [[B63]]، أو تخزين مؤقت أو نفاية (المحور العاشر) [[I42]]، أو نقل بتصنيف ووسم من المرسِل [[I50]]. السلسلة توضيحية تجمع عناصر من IOGP وليست إجراء موقع؛ و«لا أفتح ولا أنظف قبل التقييم» رسالة تدريبية. '+O('9-1'),
'9-4':'الشكل 9-4: طرق إزالة التلوث وما قد ينتشر منها وضوابط تذكرها المراجع: يدوي وشفط [[T136]][[S114]]؛ حفر وتوسيع ميكانيكي (غبار؛ مستخلصات في نظام مغلق، أو عمل رطب مغلق مع ترشيح ماء الغسيل) [[T136]][[S114]]؛ كيميائي (سائل نفايات؛ المحور العاشر) [[T137]]؛ كاشط جاف أو رطب (الرطب يقلل الخطر كثيرًا) [[T138]]؛ ماء عالي الضغط (رذاذ وماء وقشور تحتاج احتواء) [[T138]]؛ صهر في منشآت مخصصة [[T139]][[T134]]. والإرسال إلى جهة معتمدة موصى به بشدة والمحلي الأقل تفضيلًا، وكل الطرق قد تنشر NORM وتحتاج تقييم مخاطر [[I44]]. الرسم لا يرتب الطرق بحسب الأمان، وعمود الضوابط ليس إجراء موقع (توضيح تدريبي). '+O('9-4'),
'9-6':'الشكل 9-6: نظيف بالعين لا يكفي: معيارا القبول في IOGP خلو بصري وخلو من تلوث يمكن كشفه [[I46]]، والفحص البصري لا يصلح عادةً للأنابيب [[N64]]؛ والتلوث غير الثابت يمكن إزالته من السطح في ظروف النقل الاعتيادية والثابت ما سواه (تعريفا SSR-6 للنقل) [[P27]]؛ وتقول GSG-7 إن ضوابط التلوث القابل للإزالة قد لا تناسب المناطق التي بها تلوث ثابت فقط، وقد يلزم ضوابط تمنع إزالته بطرائق تثير السطح [[O258]][[O259]]؛ والخلفية تتفاوت بين المواقع [[Z98]]؛ والإفراج تقرره الهيئة الرقابية [[B63]]. لا يعرض الرسم أرقامًا؛ والطبقات في المقطع توضيح تدريبي. '+O('9-6'),
'9-7':'الشكل 9-7: من يقرر ماذا؟ العامل يتوقف ويعزل ويوسم ويبلّغ (توضيح تدريبي) [[I43]]؛ والمختص (RSO أو ما يعادله) يمسح ويقيّم، والمراقبة لأجل الإفراج لمدرَّبين [[I42]][[I46]][[T165]]؛ والمرسِل يصنف الشحنة ويغلّفها ويوسمها ويعدّ مستنداتها [[I50]][[P77]][[P79]]؛ والهيئة الرقابية توافق على ما يجوز رفع الرقابة عنه [[B63]][[T134]]. وتختلف التسمية والمسؤوليات بحسب نظام الموقع، والرسم لا يعطي مسؤولية قانونية (المحور الثاني عشر). '+O('9-7'),
'9-8':'الشكل 9-8: شحنة NORM: التصنيف للمختص. لا تنطبق SSR-6 على NORM ما دام تركيز نشاطه لا يتجاوز 10 أضعاف القيم المحددة [[P23]]، وتعريف NORM في [[P30]]؛ وفوق ذلك تنطبق اللائحة، ومن فئاتها LSA (مادة نشاطها النوعي محدود بطبيعتها) [[P29]] وSCO (جسم صلب ليس مشعًا بذاته وعلى سطحه مادة مشعة) [[P32]]، ورقما UN 2912 لـLSA-I وUN 2913 لـSCO [[P41]][[P42]]؛ والتصنيف (LSA أو SCO أو خارج نطاق اللائحة) يقرره المختص والمرسِل بحسب النشاط والكمية والمتطلبات [[P23]][[P29]][[P32]][[I49]]. رسم مفاهيمي بلا مجموعات ولا حدود، والعامل لا يصنف. '+O('9-8'),
'9-9':'الشكل 9-9: ملصق النقل: أتعرف ولا ألمس. ثلاث فئات: I-WHITE (الأدنى) وII-YELLOW وIII-YELLOW (الأعلى) [[P67]][[P68]]؛ I-WHITE أبيض بشريط أحمر واحد [[P72]]، وII-YELLOW نصفه العلوي أصفر وبشريطين ومربع TRANSPORT INDEX [[P73]]، وIII-YELLOW بثلاثة أشرطة [[P74]]؛ ويُلصق على جانبين متقابلين من الطرد [[P71]]. وعدد الأشرطة قُرئ من رسوم SSR-6 لا من نصها؛ ولا يُحكم من لون الملصق على أن الطرد «آمن» أو «خطر» (توضيح تدريبي). الرسم إعادة رسم أصلية استنادًا إلى وصف SSR-6 ورسومها، بلا مقاسات ولا ألوان معيارية، ولا يُستعمل ملصقًا حقيقيًا. '+O('9-9')+SSRN,
'9-10':'الشكل 9-10: الصهاريج والحاويات الكبيرة: لوحات (placards) على الجوانب الأربعة [[P74]][[P75]]؛ اللوحة نصفها العلوي أصفر والسفلي أبيض، والرمز والطباعة سوداء، وفيها الرقم 7 [[P76]]؛ ولوحة رقم UN برتقالية بحدود وأرقام سوداء تُلصق بجوار اللوحة [[P76]][[P77]]؛ وUN 2913 مثال توضيحي فقط [[P42]]، ولا يحدد العامل الرقم. الرسم إعادة رسم أصلية استنادًا إلى وصف SSR-6، بلا مقاسات ولا ارتفاعات أرقام، ولا يُستعمل في الشحن. '+O('9-10')+SSRN,
'9-2':'الشكل 9-2: مراقبة المعدات الملوثة بـNOR (Control of NOR contaminated equipment). المصدر: IOGP-412، ملف '+IFILE+'، ص44 (Figure 9.1) [[I44]]؛ والنص في البند 9.1 [[I43]]. من IOGP-412، وتعليقه في المصدر بلا نسبة إلى جهة أخرى. والمفتاح ترجمة للعبارات الظاهرة؛ والمخطط يعرض الاتجاهات لا شروط الحسم، و«Screen» فيه مسح يقوم به مختص (توضيح تدريبي)؛ وإجراء الموقع هو المرجع. '+PERM,
'9-3':'الشكل 9-3: حاجز يحدد منطقة مضبوطة لتقييد الدخول إلى معدات ملوثة بـNORM مخزنة خارج مرفق إزالة التلوث. المصدر: TCS-40، ملف '+TFILE+'، ص135 (FIG. 51) [[T135]]؛ ومقابله في SRS-34 الشكل 27 [[S73]]. منسوبة إلى HPA-RPD, UK كما في تعليق TCS-40. الصورة مثال على حاجز، ولا تُقرأ معيارًا لشكله أو مسافته (توضيح تدريبي). '+PERM,
'9-5':'الشكل 9-5: عامل يستعمل رمح الماء عالي الضغط (HPWJ)، ومستخلص علوي يزيل التلوث المحمول بالهواء. المصدر: TCS-40، ملف '+TFILE+'، ص138 (FIG. 54) [[T138]]؛ ومقابله في SRS-34 الشكل 36 [[S117]]. منسوبة إلى Atomic Energy Commission of Syria كما في تعليق TCS-40. عمل متخصص في مرفق أو حيز مهيأ، لا يؤديه العامل (توضيح تدريبي)؛ ومعدات الوقاية في المحور الثامن. '+PERM,
'9-11':'الشكل 9-11: NORM جاهز للنقل. المصدر: IOGP-412، ملف '+IFILE+'، ص50 (Figure 11.1) [[I50]]. منسوبة إلى ExxonMobil كما في تعليق IOGP-412. لا يُقرأ التصنيف من الصورة؛ وما يُكتب على اللوحة البرتقالية ومستندات الشحنة يحدده المرسِل (توضيح تدريبي) [[P77]]. '+PERM,
}
# keys from figures.md tables
F=open(f'{SRC}/figures.md',encoding='utf-8').read()
keys={}
for f in ['9-2','9-3','9-5','9-11']:
    i=F.index(f'## الشكل {f} ·'); j=F.find('\n## ',i+5); sec=F[i:j if j>0 else None]
    rows=[]
    for l in sec.split('\n'):
        m=re.match(r'^\| (.+?) \| (.+?) \| (.+?) \|$',l)
        if m and m.group(1) not in ('ما في الشكل','---'): rows.append((m.group(1),m.group(2)+' '+m.group(3)))
    keys[f]=rows
imgs={'9-2':'IOGP_fig9.1_p44','9-3':'TCS_fig51_p135','9-5':'TCS_fig54_p138','9-11':'IOGP_fig11.1_p50'}
extra=''.join(cap.values())+''.join(b for v in keys.values() for _,b in v)+''.join(FLsrc.values())
for m in tok.finditer(extra):
    if m.group(1) not in R: sys.exit('unknown cap tok '+m.group(1))
    if m.group(1) not in num: print('caption-only token',m.group(1)); num[m.group(1)]=len(num)+1
unused=set(R)-set(num)
if unused: print('UNUSED in map:',sorted(unused))
def T(s):
    out=tok.sub(lambda m:f'[{num[m.group(1)]}]',s); assert '[[' not in out, out[:200]; return srt(out)
def srt(x): return re.sub(r'(?:\[\d+\])+',lambda m:''.join(f'[{v}]' for v in sorted(set(int(y) for y in re.findall(r'\d+',m.group(0))))),x)
for k in cap: cap[k]=srt(T(cap[k]))
for n in order: open(f'{OUT}/{n}.md','w',encoding='utf-8').write(T(src[n]))
def photo_block(f):
    L=[f'⟦IMG {imgs[f]}⟧','','*'+cap[f]+'*','',f'**مفتاح عربي للنصوص الإنجليزية في الشكل {f}:**' if f!='9-3' else f'**مفتاح عربي لعناصر الشكل {f}:**','','| ما في الشكل | معناه بالعربية |','|---|---|']
    for a,b in keys[f]: L.append(f'| {a} | {srt(T(b))} |')
    return '\n'.join(L)
def one(s,a,b):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
FIGS=lambda f:f'\nانظر الشكل {f}.\n\n*'+cap[f]+'*\n'
# ---------- s2 ----------
s2=T(src['s2_trainee'])
s2=one(s2,'انظر الشكل 9-1.','انظر الشكل 9-1.\n\n*'+cap['9-1']+'*')
s2=one(s2,'(الشكل 9-2.)','(الشكل 9-2 في آخر المادة العلمية الكاملة.)')
s2=one(s2,'- انظر الشكل 9-3 (حاجز','- انظر الشكل 9-3 في آخر المادة العلمية الكاملة (حاجز')
s2=one(s2,'(انظر الشكلين 9-4 و9-5.)','(والشكل 9-5 في آخر المادة العلمية الكاملة.)')
s2=one(s2,'\n### 6. ',FIGS('9-4')+'\n### 6. ')
s2=one(s2,' (الشكل 9-6.)','')
s2=one(s2,'\n### 7. ',FIGS('9-6')+'\n### 7. ')
s2=one(s2,'\n### 8. ',FIGS('9-7')+'\n### 8. ')
s2=one(s2,'والمستندات يوقعها ممثل المرسِل [50].'.replace('[50]',f'[{num["I50"]}]'),'والمستندات يوقعها ممثل المرسِل [%d]. (الشكل 9-11 في آخر المادة العلمية الكاملة.)'%num['I50'])
s2=one(s2,' انظر الشكل 9-8.','')
s2=one(s2,'\n### 9. ',FIGS('9-8')+'\n### 9. ')
s2=one(s2,' (الشكل 9-9.)','')
s2=one(s2,' (الشكل 9-10.)','')
s2=one(s2,'\n### 10. ',FIGS('9-9')+FIGS('9-10')+'\n### 10. ')
open(f'{B}/s2_doc.md','w',encoding='utf-8').write(s2)
# ---------- s3 ----------
s3=T(src['s3_full'])
s3=re.sub(r'\n<<FIG 9-8:[^\n]*>>\n','\nانظر الشكل 9-8 في المحتوى العلمي (القسم 8).\n',s3)
s3,n=re.subn(r'\n<<FIG [^\n]*>>\n','\n',s3); assert n>=6,n
s3=re.sub(r'\n<<FIG [^\n]*>>','',s3)
assert '<<FIG' not in s3
s3=re.sub(r'\n\n\n+','\n\n',s3)
PH='في «أشكال مرجعية مفصلة» آخر هذا القسم'
s3=one(s3,'انظر الشكل 9-1.','انظر الشكل 9-1 في المحتوى العلمي (القسم 1).')
s3=one(s3,'انظر الشكل 9-2.',f'انظر الشكل 9-2 {PH}.')
s3=one(s3,'انظر الشكل 9-3.',f'انظر الشكل 9-3 {PH}.')
s3=one(s3,'انظر الشكلين 9-4 و9-5.',f'انظر الشكل 9-4 في المحتوى العلمي (القسم 5)، والشكل 9-5 {PH}.')
s3=one(s3,'انظر الشكل 9-6.','انظر الشكل 9-6 في المحتوى العلمي (القسم 6).')
s3=one(s3,'انظر الشكلين 9-7 و9-11.',f'انظر الشكل 9-7 في المحتوى العلمي (القسم 7)، والشكل 9-11 {PH}.')
s3=one(s3,'انظر الشكلين 9-9 و9-10.','انظر الشكلين 9-9 و9-10 في المحتوى العلمي (القسم 9).')
i=s3.index('### أشكال المحور التاسع'); j=s3.index('### مسرد المصطلحات')
FIGPAR=('### أشكال المحور التاسع\n\nالأشكال 9-1 و9-4 و9-6 و9-7 و9-8 و9-9 و9-10 رسوم توضيحية أُعدّت للتدريب استنادًا إلى المراجع المذكورة في كل منها، وتُعرض في المحتوى العلمي؛ وهي توضيحية لا معيارية: لا تعرض أرقام تصنيف ولا حدودًا ولا مسافات، ولا تُقرأ إجراء موقع أو مستند شحن. '
 'والشكلان 9-9 و9-10 إعادة رسم أصلية استنادًا إلى وصف SSR-6، لا نسخ لرسومها، وقد يلزم التحقق من شروط استعمال SSR-6 قبل نشرهما خارج التدريب. '
 'والأشكال 9-2 و9-3 و9-5 و9-11 صور منقولة مع مفتاح عربي لكل منها، وتُعرض في «أشكال مرجعية مفصلة» آخر هذا القسم: 9-2 من IOGP-412 (الشكل 9.1، وتعليقه بلا نسبة إلى جهة أخرى)؛ و9-3 منسوبة إلى HPA-RPD, UK كما في تعليق TCS-40؛ و9-5 منسوبة إلى Atomic Energy Commission of Syria كما في تعليق TCS-40؛ و9-11 منسوبة إلى ExxonMobil كما في تعليق IOGP-412. '
 'والشكل 7.2 في IOGP-412 (براميل) محجوز للمحور العاشر. وقائمة الأشكال كاملة قبل المراجع.\n\n')
s3=s3[:i]+FIGPAR+s3[j:]
REF=['### أشكال مرجعية مفصلة','',
 'الأشكال 9-2 و9-3 و9-5 و9-11 منقولة من IOGP-412 وTCS-40 بتسمياتها الإنجليزية، ومع كل منها مفتاح عربي. وهي أمثلة توضح فكرة، لا معايير لشكل الحاجز أو طريقة التنظيف أو تجهيز الشحنة؛ والقرار للمختص وإجراء الموقع (توضيح تدريبي). ويُحال إليها من الأقسام 2 و3 و6 و9.','']
for f in ['9-2','9-3','9-5','9-11']: REF+=[photo_block(f),'']
s3=s3.rstrip('\n')+'\n\n'+'\n'.join(REF).rstrip('\n')+'\n'
assert 'figures.md' not in s3 and '<<' not in s3, [l for l in s3.split('\n') if 'figures.md' in l or '<<' in l]
open(f'{B}/s3_doc.md','w',encoding='utf-8').write(s3)
for n in ['s1_card','s4_trainer','s5_slides','s6_summary','s7_questions']:
    open(f'{B}/{n}_doc.md','w',encoding='utf-8').write(T(src[n]))
# ---------- figure list ----------
def fl(f,desc,kind,srcs): return f'| {f} | {desc} | {kind} | {srcs} |'
G=lambda f:'أُعدّ للتدريب استنادًا إلى '+T(FLsrc[f])
FL=['## قائمة الأشكال','','| رقم الشكل | الوصف | النوع | المصدر |','|---|---|---|---|',
fl('9-1','مسار المعدة المشتبه بها: لا أفتح ولا أنظف قبل التقييم (المحتوى العلمي، القسم 1)','رسم توضيحي',G('9-1')),
fl('9-2','مراقبة المعدات الملوثة بـNOR (المادة العلمية الكاملة، أشكال مرجعية مفصلة)','صورة منقولة',f'IOGP-412 ص44، Figure 9.1 {T("[[I44]]")}'),
fl('9-3','حاجز يقيد الدخول إلى معدات ملوثة مخزنة (المادة العلمية الكاملة، أشكال مرجعية مفصلة)','صورة منقولة',f'TCS-40 ص135، FIG. 51 {T("[[T135]]")}؛ منسوبة إلى HPA-RPD, UK كما في تعليق TCS-40'),
fl('9-4','طرق إزالة التلوث وما قد ينتشر وضوابطها (المحتوى العلمي، القسم 5)','رسم توضيحي',G('9-4')),
fl('9-5','عامل يستعمل رمح HPWJ ومستخلص علوي (المادة العلمية الكاملة، أشكال مرجعية مفصلة)','صورة منقولة',f'TCS-40 ص138، FIG. 54 {T("[[T138]]")}؛ منسوبة إلى Atomic Energy Commission of Syria كما في تعليق TCS-40'),
fl('9-6','نظيف بالعين لا يكفي (المحتوى العلمي، القسم 6)','رسم توضيحي',G('9-6')),
fl('9-7','من يقرر ماذا؟ أربعة أدوار (المحتوى العلمي، القسم 7)','رسم توضيحي',G('9-7')),
fl('9-8','شحنة NORM: التصنيف للمختص (المحتوى العلمي، القسم 8)','رسم مفاهيمي',G('9-8')),
fl('9-9','ملصقات النقل I-WHITE وII-YELLOW وIII-YELLOW (المحتوى العلمي، القسم 9)','إعادة رسم أصلية من وصف SSR-6',G('9-9')),
fl('9-10','اللوحة ولوحة رقم UN البرتقالية (المحتوى العلمي، القسم 9)','إعادة رسم أصلية من وصف SSR-6',G('9-10')),
fl('9-11','NORM جاهز للنقل (المادة العلمية الكاملة، أشكال مرجعية مفصلة)','صورة منقولة',f'IOGP-412 ص50، Figure 11.1 {T("[[I50]]")}؛ منسوبة إلى ExxonMobil كما في تعليق IOGP-412'),
'',
'الصور المنقولة (9-2 و9-3 و9-5 و9-11) تُنسب كما في تعليقات مصادرها برقم الشكل والصفحة؛ وقد يلزم إذن من صاحب الحقوق لنشرها خارج التدريب. والرسوم التوضيحية أُعدّت للتدريب وليست منقولة من المصادر؛ والشكلان 9-9 و9-10 إعادة رسم لوصف SSR-6، وقد يلزم التحقق من شروط استعمال SSR-6 قبل نشرهما خارج التدريب.',
'',
f'أشكال يُشار إليها ولا تُعرض: أشكال TCS-40 الأخرى لإزالة التلوث (الأشكال 50 و52 و53 و55 و56، ص135 إلى ص139) {T("[[T135]][[T136]][[T137]][[T139]]")}؛ ومقابلاتها في SRS-34 {T("[[S72]][[S73]][[S114]]") if "S72" in num else T("[[S73]][[S114]]")}؛ وشكل IOGP-412 رقم 7.2 (ص41) محجوز للمحور العاشر؛ ورسوم الملصقات واللوحات في SSR-6 (الأشكال 2 إلى 4 و6 و7) {T("[[P72]][[P73]][[P74]][[P76]][[P77]]")} لا تُنسخ.']
FL=[srt(x) for x in FL]
open(f'{B}/s9_figlist.md','w',encoding='utf-8').write('\n'.join(FL)+'\n')
# ---------- references ----------
LBL={'TCS-18 (عربي)':'TCS-18 (العربي)','Canada NORM 2011':'Canada 2011','Canada NORM Transport 2021':'Canada 2021 (النقل)'}
L=['## المراجع','','أرقام الصفحات هي صفحات ملف PDF.','','| رقم | المرجع | الصفحة |','|---|---|---|']
used={}
for k,i in sorted(num.items(),key=lambda x:x[1]):
    f,p,d=R[k]; f=LBL.get(f,f); L.append(f'| [{i}] | {f} | ص{p} ({d}) |'); used.setdefault(f,[]).append(p)
files=[
('IOGP-412','IOGP Report 412: Managing naturally occurring radioactive material (NORM) in the oil and gas industry، الإصدار 3.0، فبراير 2025','Managing naturally occurring.pdf',0),
('TCS-40','IAEA Training Course Series No. 40: Radiation Protection and the Management of Radioactive Waste in the Oil and Gas Industry (2010)',TFILE,0),
('SRS-34','IAEA Safety Reports Series No. 34 (Radiation Protection and the Management of Radioactive Waste in the Oil and Gas Industry)','Pub1171_web.pdf',0),
('SSR-6 (Rev. 2)','IAEA Safety Standards Series No. SSR-6 (Rev. 2): Regulations for the Safe Transport of Radioactive Material, 2025 Edition','مراجع جديدة/p15912-PUB2120_web.pdf',1),
('GSR Part 3','IAEA Safety Standards Series No. GSR Part 3: Radiation Protection and Safety of Radiation Sources: International Basic Safety Standards (2014)','مراجع جديدة/pub1578_web-57265295.pdf',1),
('GSG-7','IAEA Safety Standards Series No. GSG-7: Occupational Radiation Protection (2018)','مراجع جديدة/pub1785_web.pdf',1),
('GSG-18','IAEA Safety Standards Series No. GSG-18: Application of the Concept of Clearance (2023)','مراجع جديدة/PUB2058_web.pdf',1),
('ARPANSA RPS-15','ARPANSA Radiation Protection Series No. 15: Safety Guide for the Management of Naturally Occurring Radioactive Material (NORM) (2008)','مراجع جديدة/rps15.pdf',1),
('Canada 2011','Federal Provincial Territorial Radiation Protection Committee (Health Canada): Canadian Guidelines for the Management of Naturally Occurring Radioactive Materials (NORM) (Revised 2011)','مراجع جديدة/norm-mrn-eng.pdf',1),
('Canada 2021 (النقل)','Federal Provincial Territorial Radiation Protection Committee (Health Canada): Canadian Guidelines for the Management of NORM, Volume III: Transportation (2021)','مراجع جديدة/27-20-2790-norm-guidelines-eng-final.pdf',1),
('TECDOC-2136','IAEA-TECDOC-2136: Developing a National Level Inventory of NORM Residues and Waste','مراجع جديدة/TE-2136web.pdf',1),
('TECDOC-2071','IAEA-TECDOC-2071: Holistic Approach to Management of NORM: A Case Study in Brazil (2024)','مراجع جديدة/TE-2071web.pdf',1),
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
assert len(seen)==len(num)
json.dump(seen,open(B+'/order.json','w'))
print('order stable', seen==sorted(num,key=num.get))
