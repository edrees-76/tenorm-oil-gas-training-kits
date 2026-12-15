import json,math
N=json.load(open('/tmp/ax9_build/num.json'))
def R(*ks): return ''.join(f'[{n}]' for n in sorted(N[k] for k in ks))
HEAD="const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', warn = 'var(--cds-chart-status-warning)', crit = 'var(--cds-chart-status-critical)', tint = 'var(--cds-chart-reference-tint)', accent = 'var(--cds-chart-categorical-1)';"
ids=set()
def t(i,x,y,w,size=None,bold=False,fill='ink',anchor='start',rtl=True):
    assert i not in ids,i; ids.add(i)
    a=f"<text data-claude-text-id='{i}' x='{x}' y='{y}' direction='{'rtl' if rtl else 'ltr'}' textAnchor='{anchor}'"
    if size: a+=f" fontSize='{size}'"
    if bold: a+=" fontWeight='600'"
    return a+f" fill={{{fill}}}>{w}</text>"
def ref(i,x,y,w): return t(i,x,y,w,fill='quiet',rtl=False)
def lat(i,x,y,w,**k): return t(i,x,y,w,rtl=False,**k)
def rect(x,y,w,h,fill="'none'",stroke='edge',sw='1.25',extra=''): return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='8' fill={fill if fill.startswith(chr(39)) else '{'+fill+'}'} stroke={{{stroke}}} strokeWidth='{sw}'{extra}/>"
MARK=lambda s:f"<defs><marker id='{s}-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={{edge}}/></marker></defs>"
def svg(H,label,body,fs='11.5'):
    return "export default () => {\n  "+HEAD+"\n  return <svg viewBox='0 0 760 "+str(H)+"' role='img' aria-label='"+label+"' fontSize='"+fs+"'>\n"+'\n'.join('    '+b for b in body)+"\n  </svg>;\n};\n"
def g(anchor,*parts): return f"<g data-claude-anchor='{anchor}'>"+''.join(parts)+"</g>"
def path(d,s): return f"<path d='{d}' markerEnd='url(#{s}-arrow)'/>"
out={}
# ---------------- 9-1 ----------------
ids.clear(); s='flow'
W=224;xA,xB,xC=512,268,24;rA,rB,H=56,192,104
def card(a,x,y,name,lines,r,w=W,acc=False):
    p=[rect(x,y,w,H,fill='accent' if acc else "'none'",stroke='accent' if acc else 'edge',sw='2' if acc else '1.25',extra=" fillOpacity='0.12'" if acc else '')]
    p.append(t(a+'-name',x+w-14,y+24,name,size='13',bold=True))
    for k,(l,q) in enumerate(lines): p.append(t(f'{a}-l{k+1}',x+w-14,y+44+16*k,l,fill='quiet' if q else 'ink'))
    if r: p.append(ref(a+'-ref',x+12,y+94,r))
    return g(a,*p)
cw=166;cy=328;cxs=[570,388,206,24]
def chip(a,x,name,lines,r):
    p=[rect(x,cy,cw,104),t(a+'-name',x+cw-12,cy+24,name,size='13',bold=True)]
    for k,l in enumerate(lines): p.append(t(f'{a}-l{k+1}',x+cw-12,cy+44+16*k,l))
    p.append(ref(a+'-ref',x+10,cy+94,r)); return g(a,*p)
b=[MARK(s),t('title',380,30,'معدة مشتبه بتلوثها: لا أفتح ولا أنظف قبل التقييم',size='15',bold=True,anchor='middle'),
 g('connectors',"<g fill='none' stroke={edge} strokeWidth='1.25'>",
   path(f'M{xA} {rA+H//2}H{xB+W}',s),path(f'M{xB} {rA+H//2}H{xC+W}',s),
   path(f'M{xC+W//2} {rA+H}V{rA+H+16}H{xA+W//2}V{rB}',s),path(f'M{xA} {rB+H//2}H{xC+468}',s),
   f"<path d='M258 {rB+H}V312'/><path d='M107 312H653'/>",
   path('M653 312V328',s),path('M471 312V328',s),path('M289 312V328',s),path('M107 312V328',s),"</g>"),
 card('step-1',xA,rA,'1. أكتشف',[('معدة خرجت من الخدمة أو فُتحت',0),('تعذّر مسحها في موضعها؟',0),('تُفترض ملوثة',0)],R('I44','I43')),
 card('step-2',xB,rA,'2. أعزل وأوسم',[('أغطي الفتحات حيث أمكن',0),('بطاقة أو علامة واضحة',0),('منطقة تخزين مخصصة وسجل',0)],R('I43','I41','I40')),
 card('step-3',xC,rA,'3. أبلّغ وأنتظر',[('لا أفتح، لا أنظف، لا أنقل',0),('أبلّغ من حدده الموقع',0),('(توضيح تدريبي)',1)],''),
 card('step-4',xA,rB,'4. مسح المختص وتقييمه',[('مشغّلون مدرَّبون',0),('RSO أو ما يعادله بحسب الموقع',0)],R('I46','I42','T165')),
 card('step-5',xC,rB,'5. القرار: للمختص والجهة المخولة، لا للعامل',[('أحد أربعة مسارات بحسب نتيجة المسح والتقييم',0)],R('I44','B63','I42','I50'),w=468,acc=True),
 chip('out-a',cxs[0],'أ. إزالة التلوث',['جهة معتمدة: الموصى به','محليًا: الأقل تفضيلًا'],R('I44')),
 chip('out-b',cxs[1],'ب. الإفراج',['بعد التحقق','بقرار الجهة المخولة'],R('B63')),
 chip('out-c',cxs[2],'ج. تخزين أو نفاية',['منطقة مخصصة مؤقتًا','(المحور العاشر)'],R('I42')),
 chip('out-d',cxs[3],'د. النقل',['تصنيف ووسم ومستندات','من المرسِل'],R('I50')),
 g('note-band',rect(24,448,712,40,fill='tint'),t('note',380,472,'توضيح تدريبي: السلسلة تجمع عناصر من IOGP، وليست إجراء موقع',anchor='middle'))]
out['fig9-1_suspect_equipment_path']=svg(512,'معدة مشتبه بتلوثها: لا أفتح ولا أنظف قبل التقييم',b)
# ---------------- 9-4 ----------------
ids.clear()
cols=[(556,180),(368,180),(96,264),(24,64)]
y0=96;rh=52
hdr=['الطريقة','ما قد ينتشر','ضابط تذكره المراجع','المرجع']
rows=[('m-manual',['يدوي وشفط'],['جسيمات سائبة'],['يُستعمل غالبًا لمعدات سطح الإنتاج','(الضوابط التفصيلية للموقع)'],R('T136','S114')),
('m-drill',['حفر وتوسيع','(ميكانيكي)'],['غبار مشع'],['الجاف: مستخلصات في نظام مغلق','الرطب: يُغلق ويُرشَّح ماء الغسيل'],R('T136','S114')),
('m-chem',['كيميائي'],['سائل نفايات','فيه مذيبات وNORM'],['إزالة الدهون قبله','ونفاياته تُعالج (المحور العاشر)'],R('T137')),
('m-abr',['كاشط جاف أو رطب'],['غبار في الهواء (الجاف)'],['الجاف يُتجنَّب عادةً','الرطب يقلل الخطر كثيرًا'],R('T138')),
('m-hpwj',['ماء عالي الضغط (HPWJ)'],['رذاذ وماء وقشور'],['احتواء الرذاذ وجمع الماء والقشور','وخبرة خاصة؛ داخل الأنابيب أسهل'],R('T138')),
('m-melt',['صهر'],['غبار وأدخنة وخبث'],['في منشآت مخصصة','المعادن المتطايرة تقيّد الجدوى'],R('T139','T134'))]
b=[t('title',380,30,'كل طرق إزالة التلوث قد تنشر NORM: تحتاج خطة وتقييم مخاطر',size='15',bold=True,anchor='middle'),
 g('preference-band',rect(24,44,712,36,fill='warn',stroke='warn',extra=" fillOpacity='0.15'"),t('preference',724,67,'الإرسال إلى جهة معتمدة موصى به بشدة؛ وإزالة التلوث المحلية الخيار الأقل تفضيلًا',size='13',bold=True),ref('preference-ref',36,67,R('I44')))]
hy=y0+20
hp=[f"<line x1='24' y1='{y0+30}' x2='736' y2='{y0+30}' stroke={{edge}} strokeWidth='1.25'/>"]
for k,(h,(x,w)) in enumerate(zip(hdr,cols)): hp.append(t(f'h{k}',x+w-8,hy,h,size='13',bold=True))
b.append(g('header',*hp))
for i,(a,m,sp,ct,r) in enumerate(rows):
    yy=y0+30+i*rh; p=[]
    if i: p.append(f"<line x1='24' y1='{yy}' x2='736' y2='{yy}' stroke='var(--cds-chart-grid)'/>")
    for c,(lines,(x,w)) in enumerate(zip([m,sp,ct],cols[:3])):
        for k,l in enumerate(lines): p.append(t(f'{a}-c{c}-{k}',x+w-8,yy+22+16*k,l,bold=(c==0)))
    p.append(ref(a+'-ref',28,yy+22,r)); b.append(g(a,*p))
yb=y0+30+6*rh
b.append(f"<line x1='24' y1='{yb}' x2='736' y2='{yb}' stroke={{edge}} strokeWidth='1.25'/>")
b.append(g('note-band',rect(24,yb+16,712,40,fill='tint'),t('note',380,yb+40,'الرسم لا يرتب الطرق بحسب الأمان؛ والضوابط ما تذكره المراجع، لا إجراء موقع',anchor='middle')))
out['fig9-4_decon_methods']=svg(yb+80,'كل طرق إزالة التلوث قد تنشر NORM: تحتاج خطة وتقييم مخاطر',b)
# ---------------- 9-6 ----------------
ids.clear(); s='clean'
b=[MARK(s),t('title',380,30,'نظيف بالعين لا يكفي: القرار بالمسح والمعيار المعتمد',size='15',bold=True,anchor='middle')]
# pipe: x 216..736, walls
px0,px1=216,736; wt,wb=128,232
b.append(g('pipe',f"<rect x='{px0}' y='{wt-16}' width='{px1-px0}' height='16' fill={{quiet}} fillOpacity='0.35' stroke={{edge}} strokeWidth='1.25'/>",
 f"<rect x='{px0}' y='{wb}' width='{px1-px0}' height='16' fill={{quiet}} fillOpacity='0.35' stroke={{edge}} strokeWidth='1.25'/>"))
# scale zone right: x 576..736 deposits on both walls
b.append(g('zone-scale',f"<rect x='576' y='{wt}' width='160' height='22' fill={{warn}} fillOpacity='0.55'/>",f"<rect x='576' y='{wb-26}' width='160' height='26' fill={{warn}} fillOpacity='0.55'/>"))
dots=''.join(f"<circle cx='{x}' cy='{y}' r='3' fill={{crit}}/>" for x in range(404,560,22) for y in (wt+6,wb-6))
b.append(g('zone-removable',dots))
b.append(g('zone-fixed',f"<rect x='{px0}' y='{wt}' width='{560-px0}' height='4' fill={{crit}}/>",f"<rect x='{px0}' y='{wb-4}' width='{560-px0}' height='4' fill={{crit}}/>"))
b.append(g('zone-dividers',f"<line x1='568' y1='{wt}' x2='568' y2='{wb}' stroke='var(--cds-chart-grid)' strokeDasharray='4 4'/>",f"<line x1='392' y1='{wt}' x2='392' y2='{wb}' stroke='var(--cds-chart-grid)' strokeDasharray='4 4'/>"))
# labels above pipe with leaders
b.append(g('lab-scale',f"<line x1='656' y1='88' x2='656' y2='{wt}' stroke={{edge}}/>",t('lab-scale-1',728,62,'قشور وحمأة',size='13',bold=True),t('lab-scale-2',728,80,'تُزال بالتنظيف')))
b.append(g('lab-removable',f"<line x1='480' y1='88' x2='480' y2='{wt+3}' stroke={{edge}}/>",t('lab-rem-1',556,62,'تلوث غير ثابت',size='13',bold=True),t('lab-rem-2',556,80,'يمكن إزالته من السطح'),ref('lab-rem-ref',404,80,R('P27'))))
b.append(g('lab-fixed',f"<line x1='300' y1='88' x2='300' y2='{wt}' stroke={{edge}}/>",t('lab-fix-1',384,62,'تلوث ثابت',size='13',bold=True),t('lab-fix-2',384,80,'قد يحتاج ضوابط أخرى'),ref('lab-fix-ref',224,62,R('P27','O258','O259'))))
b.append(t('inside',476,186,'داخل الأنبوب',fill='quiet',anchor='middle'))
# eye at left
b.append(g('eye',"<ellipse cx='96' cy='180' rx='52' ry='26' fill='none' stroke={edge} strokeWidth='1.5'/>","<circle cx='96' cy='180' r='12' fill={ink}/>",
  "<path d='M152 180H208' fill='none' stroke={edge} strokeWidth='1.25' markerEnd='url(#clean-arrow)'/>",t('eye-1',96,230,'يبدو نظيفًا… هل يكفي؟',size='13',bold=True,anchor='middle'),t('eye-2',96,248,'لا يصلح عادةً للأنابيب',anchor='middle'),ref('eye-ref',84,266,R('N64'))))
# three boxes
bw=224; by=300; bh=104; bxs=[512,268,24]
def box(a,x,name,lines,r):
    p=[rect(x,by,bw,bh),t(a+'-name',x+bw-14,by+24,name,size='13',bold=True)]
    for k,l in enumerate(lines): p.append(t(f'{a}-l{k+1}',x+bw-14,by+44+16*k,l))
    p.append(ref(a+'-ref',x+12,by+94,r)); return g(a,*p)
b.append(g('connectors2',"<g fill='none' stroke={edge} strokeWidth='1.25'>",path(f'M512 {by+bh//2}H492',s),path(f'M268 {by+bh//2}H248',s),"</g>"))
b.append(box('chk-1',bxs[0],'1. خالٍ بصريًا',['شرط أول في IOGP','لا يكفي وحده'],R('I46','N64')))
b.append(box('chk-2',bxs[1],'2. خالٍ من تلوث يمكن كشفه',['يؤكده مسح المختص','والخلفية تتفاوت بين المواقع'],R('I46','Z98')))
b.append(box('chk-3',bxs[2],'3. قرار الإفراج',['للجهة المخولة','لا للعامل'],R('B63')))
b.append(g('note-band',rect(24,420,712,40,fill='tint'),t('note',380,444,'لا أرقام في الرسم؛ والطبقات في المقطع توضيح تدريبي',anchor='middle')))
out['fig9-6_after_cleaning']=svg(484,'نظيف بالعين لا يكفي: القرار بالمسح والمعيار المعتمد',b)
# ---------------- 9-7 ----------------
ids.clear(); s='roles'
cw=164; xs=[572,390,208,26]; y0=60; ch=200
def col(a,x,name,sub,lines,r,acc=False):
    p=[rect(x,y0,cw,ch,fill='accent' if acc else "'none'",stroke='accent' if acc else 'edge',sw='2' if acc else '1.25',extra=" fillOpacity='0.12'" if acc else ''),
       t(a+'-name',x+cw-12,y0+26,name,size='13',bold=True)]
    if sub: p.append(t(a+'-sub',x+cw-12,y0+44,sub,fill='quiet'))
    for k,(l,q) in enumerate(lines): p.append(t(f'{a}-l{k+1}',x+cw-12,y0+72+18*k,l,fill='quiet' if q else 'ink'))
    if r: p.append(ref(a+'-ref',x+10,y0+ch-12,r))
    return g(a,*p)
b=[MARK(s),t('title',380,30,'أربعة أدوار: أنا أعزل وأوسم وأبلّغ',size='15',bold=True,anchor='middle'),
 col('role-worker',xs[0],'العامل (أنا)','',[('أتوقف وأعزل وأوسم',0),('وأبلّغ',0),('لا أنظف ولا أنقل',0),('ولا أقرر الإفراج',0),('(توضيح تدريبي)',1)],R('I43'),acc=True),
 col('role-specialist',xs[1],'المختص','(RSO أو ما يعادله)',[('المسح والتقييم',0),('المراقبة لأجل الإفراج',0),('لمدرَّبين',0),('تختلف التسمية بحسب',1),('نظام الموقع',1)],R('I42','I46','T165')),
 col('role-consignor',xs[2],'المرسِل','(جهة الإرسال)',[('تصنيف الشحنة',0),('التغليف والوسم',0),('مستندات النقل',0),('التدريب وخطة الطوارئ',0)],R('I50','P77','P79')),
 col('role-regulator',xs[3],'الهيئة الرقابية','',[('توافق على ما يجوز',0),('رفع الرقابة عنه',0),('وتضع شروط إزالة',0),('التلوث والتخلص',0)],R('B63','T134')),
 g('report-arrow',f"<path d='M572 {y0+60}H554' fill='none' stroke={{edge}} strokeWidth='1.25' markerEnd='url(#{s}-arrow)'/>"),
 g('note-band',rect(24,284,712,40,fill='tint'),t('note',380,308,'تتفاوت الأدوار بين البلدان والمواقع؛ والرسم لا يعطي مسؤولية قانونية (المحور الثاني عشر)',anchor='middle'))]
out['fig9-7_who_decides']=svg(348,'أربعة أدوار: أنا أعزل وأوسم وأبلّغ',b)
# ---------------- 9-8 ----------------
ids.clear(); s='cls'
b=[MARK(s),t('title',380,30,'شحنة NORM: التصنيف للمختص، والعامل لا يصنف',size='15',bold=True,anchor='middle'),
 g('top',rect(260,48,240,52),t('top-name',486,72,'شحنة فيها NORM',size='13',bold=True),t('top-l1',486,90,'مادة مشعة طبيعية المنشأ'),ref('top-ref',272,90,R('P30'))),
 g('connectors',"<g fill='none' stroke={edge} strokeWidth='1.25'>","<path d='M380 100V124'/><path d='M240 124H608'/>",path('M608 124V156',s),path('M240 124V156',s),path('M352 212V240',s),path('M128 212V240',s),"<path d='M128 212H352'/>","</g>"),
 t('edge-right',600,146,'حتى 10 أضعاف القيم المحددة',fill='quiet',anchor='start'),
 t('edge-left',320,146,'أعلى من ذلك',fill='quiet',anchor='start'),
 g('outside',rect(480,156,256,84),t('out-name',722,180,'خارج نطاق SSR-6',size='13',bold=True),t('out-l1',722,200,'تركيز النشاط لا يتجاوز'),t('out-l2',722,216,'10 أضعاف القيم المحددة'),ref('out-ref',492,232,R('P23'))),
 g('under',rect(24,156,432,56),t('under-name',442,180,'تنطبق اللائحة',size='13',bold=True),t('under-l1',442,200,'ومن فئاتها:'),ref('under-ref',36,200,R('P23'))),
 g('lsa',rect(248,240,208,128),lat('lsa-code',264,264,'LSA',size='13',bold=True),t('lsa-name',442,264,'نشاط نوعي منخفض',size='13',bold=True),t('lsa-l1',442,286,'مادة مشعة نشاطها'),t('lsa-l2',442,302,'النوعي محدود بطبيعتها'),lat('lsa-un',264,330,'UN 2912 (LSA-I)',fill='quiet'),ref('lsa-ref',264,354,R('P29','P41'))),
 g('sco',rect(24,240,208,128),lat('sco-code',40,264,'SCO',size='13',bold=True),t('sco-name',218,264,'جسم ملوث سطحيًا',size='13',bold=True),t('sco-l1',218,286,'جسم صلب ليس مشعًا بذاته'),t('sco-l2',218,302,'وعلى سطحه مادة مشعة'),lat('sco-un',40,330,'UN 2913',fill='quiet'),ref('sco-ref',40,354,R('P32','P42'))),
 g('decision',rect(480,264,256,104,fill='warn',stroke='warn',extra=" fillOpacity='0.15'"),t('dec-name',722,288,'من يصنف؟',size='13',bold=True),t('dec-l1',722,308,'المختص والمرسِل يقرران:'),t('dec-l2',722,324,'LSA أو SCO أو خارج اللائحة'),t('dec-l3',722,340,'بحسب النشاط والكمية والمتطلبات'),ref('dec-ref',492,360,R('P23','P29','P32','I49'))),
 g('note-band',rect(24,388,712,40,fill='tint'),t('note',380,412,'رسم مفاهيمي: لا مجموعات ولا حدود ولا أرقام للحساب',anchor='middle'))]
out['fig9-8_lsa_sco']=svg(452,'شحنة NORM: التصنيف للمختص، والعامل لا يصنف',b)
# ---------------- 9-9 ----------------
ids.clear()
def trefoil(cx,cy,R1=22,r0=6):
    p=[f"<circle cx='{cx}' cy='{cy}' r='4' fill={{ink}}/>"]
    for a in (90,210,330):
        a1,a2=math.radians(a-30),math.radians(a+30)
        P=lambda r,an:(round(cx+r*math.cos(an),1),round(cy+r*math.sin(an),1))
        (x1,y1),(x2,y2),(x3,y3),(x4,y4)=P(r0,a1),P(R1,a1),P(R1,a2),P(r0,a2)
        p.append(f"<path d='M{x1} {y1}L{x2} {y2}A{R1} {R1} 0 0 1 {x3} {y3}L{x4} {y4}A{r0} {r0} 0 0 0 {x1} {y1}Z' fill={{ink}}/>")
    return ''.join(p)
cy=206; r=110
def label(a,cx,n,yellow,tag):
    p=[]
    if yellow: p.append(f"<polygon points='{cx},{cy-r} {cx+r},{cy} {cx-r},{cy}' fill={{warn}} fillOpacity='0.85'/>")
    p.append(f"<polygon points='{cx},{cy-r} {cx+r},{cy} {cx},{cy+r} {cx-r},{cy}' fill='none' stroke={{ink}} strokeWidth='1.5'/>")
    p.append(f"<polygon points='{cx},{cy-r+7} {cx+r-7},{cy} {cx},{cy+r-7} {cx-r+7},{cy}' fill='none' stroke={{ink}} strokeWidth='1'/>")
    p.append(trefoil(cx,cy-46))
    p.append(lat(a+'-word',cx-10,cy+18,'RADIOACTIVE',size='10.5',bold=True,anchor='middle'))
    for k in range(n): p.append(f"<rect x='{cx+40+k*7}' y='{cy+6}' width='4' height='14' fill={{crit}}/>")
    p.append(lat(a+'-contents',cx,cy+36,'CONTENTS',size='10.5',anchor='middle'))
    p.append(lat(a+'-activity',cx,cy+52,'ACTIVITY',size='10.5',anchor='middle'))
    if tag: p.append(f"<rect x='{cx-26}' y='{cy+58}' width='52' height='16' fill='none' stroke={{ink}} strokeWidth='1'/>")
    p.append(lat(a+'-seven',cx,cy+96,'7',size='13',bold=True,anchor='middle'))
    return g(a,*p)
xs=[620,380,140]
b=[t('title',380,30,'ملصق النقل: أتعرف ولا ألمس',size='15',bold=True,anchor='middle'),
 g('redraw-band',rect(24,44,712,36,fill='warn',stroke='warn',extra=" fillOpacity='0.15'"),t('redraw',380,67,'رسم تدريبي أُعيد رسمه من وصف SSR-6؛ لا يُستعمل في الشحن ولا يحمل ألوانًا أو مقاسات معيارية',anchor='middle')),
 label('label-1',xs[0],1,False,False),label('label-2',xs[1],2,True,True),label('label-3',xs[2],3,True,True),
 g('ti-callout',f"<path d='M{xs[2]+26} {cy+66}H{xs[1]-26}' fill='none' stroke={{quiet}} strokeDasharray='3 3'/>",lat('ti-latin',260,cy+86,'TRANSPORT INDEX',fill='quiet',anchor='middle'),t('ti-ar',260,cy+102,'مربع مؤشر النقل',fill='quiet',anchor='middle'))]
desc=[('d1',xs[0],'I-WHITE',['الفئة الأدنى','نصف علوي أبيض؛ شريط أحمر واحد'],R('P67','P72')),
      ('d2',xs[1],'II-YELLOW',['نصف علوي أصفر؛ شريطان أحمران','ومربع مؤشر النقل'],R('P73')),
      ('d3',xs[2],'III-YELLOW',['الفئة الأعلى','نصف علوي أصفر؛ ثلاثة أشرطة حمراء'],R('P68','P74'))]
for a,cx,nm,ls,rr in desc:
    p=[lat(a+'-name',cx,cy+r+28,nm,size='13',bold=True,anchor='middle')]
    for k,l in enumerate(ls): p.append(t(f'{a}-l{k+1}',cx,cy+r+48+16*k,l,anchor='middle'))
    p.append(ref(a+'-ref',cx-16,cy+r+82,rr)); b.append(g(a+'-desc',*p))
b.append(g('place',t('place-1',380,cy+r+112,'يُلصق على جانبين متقابلين من الطرد',anchor='middle'),ref('place-ref',488,cy+r+112,R('P71'))))
yb=cy+r+128
b.append(g('note-band',rect(24,yb,712,40,fill='tint'),t('note',380,yb+24,'لا يُحكم من لون الملصق على أن الطرد آمن أو خطر؛ لا ألمس ولا أفتح، وأبلّغ (توضيح تدريبي)',anchor='middle')))
out['fig9-9_transport_labels']=svg(yb+64,'ملصق النقل: أتعرف ولا ألمس',b)
# ---------------- 9-10 ----------------
ids.clear()
pcx,pcy,pr=176,196,56
b=[t('title',380,30,'الصهاريج والحاويات الكبيرة: لوحات على الجوانب الأربعة',size='15',bold=True,anchor='middle'),
 g('redraw-band',rect(24,44,712,36,fill='warn',stroke='warn',extra=" fillOpacity='0.15'"),t('redraw',380,67,'رسم تدريبي أُعيد رسمه من وصف SSR-6؛ لا يُستعمل في الشحن',anchor='middle')),
 g('vehicle',"<rect x='96' y='112' width='300' height='156' rx='4' fill='none' stroke={edge} strokeWidth='1.5'/>",
   "<path d='M88 268H404V284H88Z' fill={quiet} fillOpacity='0.35' stroke={edge}/>",
   "<path d='M28 284V208L44 176H84V284Z' fill='none' stroke={edge} strokeWidth='1.5'/>",
   ''.join(f"<circle cx='{x}' cy='294' r='16' fill='none' stroke={{edge}} strokeWidth='1.5'/>" for x in (60,150,330,370)),
   t('container-name',380,132,'حاوية كبيرة أو صهريج',fill='quiet')),
 g('placard',f"<polygon points='{pcx},{pcy-pr} {pcx+pr},{pcy} {pcx-pr},{pcy}' fill={{warn}} fillOpacity='0.85'/>",
   f"<polygon points='{pcx},{pcy-pr} {pcx+pr},{pcy} {pcx},{pcy+pr} {pcx-pr},{pcy}' fill='none' stroke={{ink}} strokeWidth='1.5'/>",
   trefoil(pcx,pcy-24,R1=14,r0=4),lat('placard-seven',pcx,pcy+42,'7',size='13',bold=True,anchor='middle')),
 g('un-panel',"<rect x='264' y='174' width='108' height='44' fill={warn} stroke={ink} strokeWidth='2'/>","<rect x='264' y='174' width='108' height='44' fill={crit} fillOpacity='0.35'/>",lat('un-digits',318,203,'2913',size='15',bold=True,anchor='middle'))]
co=[('c1',150,pcx+pr,pcy-20,'اللوحة (placard)','نصف علوي أصفر وسفلي أبيض، والرقم 7',R('P76')),
    ('c2',222,372,196,'لوحة رقم UN البرتقالية','بحدود وأرقام سوداء، بجوار اللوحة',R('P76','P77')),
    ('c3',294,396,240,'على الجوانب الأربعة للصهريج','أو الحاوية الكبيرة',R('P74','P75'))]
for a,y,ax,ay,l1,l2,rr in co:
    b.append(g(a,f"<path d='M{ax} {ay}L432 {y-4}' fill='none' stroke={{quiet}} strokeWidth='1'/>",t(a+'-l1',736,y,l1,size='13',bold=True),t(a+'-l2',736,y+18,l2),ref(a+'-ref',440,y+18,rr)))
b.append(g('c4',lat('c4-latin',440,348,'UN 2913',size='13',bold=True),t('c4-l1',736,348,'مثال توضيحي فقط لرقم SCO',size='13',bold=True),t('c4-l2',736,366,'الرقم يحدده المرسِل، لا العامل'),ref('c4-ref',440,366,R('P42'))))
b.append(g('note-band',rect(24,392,712,40,fill='tint'),t('note',380,416,'لا مقاسات ولا ارتفاعات أرقام في الرسم؛ وأبلّغ ولا ألمس (توضيح تدريبي)',anchor='middle')))
out['fig9-10_placard_un_panel']=svg(456,'الصهاريج والحاويات الكبيرة: لوحات على الجوانب الأربعة',b)
for k,v in out.items(): open(f'/tmp/figs/axis9/{k}.jsx','w',encoding='utf-8').write(v)
print(list(out))
