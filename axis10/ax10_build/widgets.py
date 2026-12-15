import json
N=json.load(open('/tmp/ax10_build/num.json'))
def R(*ks): return ''.join(f'[{n}]' for n in sorted(N[k] for k in ks))
HEAD="const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', warn = 'var(--cds-chart-status-warning)', crit = 'var(--cds-chart-status-critical)', tint = 'var(--cds-chart-reference-tint)', accent = 'var(--cds-chart-categorical-1)', grid = 'var(--cds-chart-grid)';"
ids=set()
def t(i,x,y,w,size=None,bold=False,fill='ink',anchor='start',rtl=True):
    assert i not in ids,i; ids.add(i)
    a=f"<text data-claude-text-id='{i}' x='{x}' y='{y}' direction='{'rtl' if rtl else 'ltr'}' textAnchor='{anchor}'"
    if size: a+=f" fontSize='{size}'"
    if bold: a+=" fontWeight='600'"
    return a+f" fill={{{fill}}}>{w}</text>"
def ref(i,x,y,w): return t(i,x,y,w,fill='quiet',rtl=False)
def rect(x,y,w,h,fill="'none'",stroke='edge',sw='1.25',extra=''): return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='8' fill={fill if fill.startswith(chr(39)) else '{'+fill+'}'} stroke={{{stroke}}} strokeWidth='{sw}'{extra}/>"
MARK=lambda s:f"<defs><marker id='{s}-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={{edge}}/></marker></defs>"
def svg(H,label,body,fs='11.5'):
    return "export default () => {\n  "+HEAD+"\n  return <svg viewBox='0 0 760 "+str(H)+"' role='img' aria-label='"+label+"' fontSize='"+fs+"'>\n"+'\n'.join('    '+b for b in body)+"\n  </svg>;\n};\n"
def g(anchor,*parts): return f"<g data-claude-anchor='{anchor}'>"+''.join(parts)+"</g>"
def path(d,s): return f"<path d='{d}' markerEnd='url(#{s}-arrow)'/>"
ACC=lambda: dict(fill='accent',stroke='accent',sw='2',extra=" fillOpacity='0.12'")
out={}
# ---------------- 10-1 ----------------
ids.clear(); s='path'
W=216;H=104;xs=[520,272,24];rA,rB=84,236
def card(a,x,y,name,lines,r,acc=False):
    p=[rect(x,y,W,H,**(ACC() if acc else {}))]
    p.append(t(a+'-name',x+W-12,y+24,name,size='13',bold=True))
    for k,(l,q) in enumerate(lines): p.append(t(f'{a}-l{k+1}',x+W-12,y+44+16*k,l,fill='quiet' if q else 'ink'))
    p.append(ref(a+'-ref',x+10,y+94,r)); return g(a,*p)
title='النفاية: العامل يفصل ويحتوي ويوسم ويسجّل، والمسار يقرره غيره'
b=[MARK(s),t('title',380,30,title,size='15',bold=True,anchor='middle'),
 g('legend',rect(706,46,30,16,**ACC()),t('legend-worker',698,59,'دور العامل بحسب الإجراء'),rect(470,46,30,16),t('legend-specialist',462,59,'المختص والجهة المشغِّلة والجهة الرقابية')),
 g('connectors',"<g fill='none' stroke={edge} strokeWidth='1.25'>",
   path(f'M{xs[0]} {rA+H//2}H{xs[1]+W}',s),path(f'M{xs[1]} {rA+H//2}H{xs[2]+W}',s),
   path(f'M{xs[2]+W//2} {rA+H}V{rA+H+24}H{xs[0]+W//2}V{rB}',s),
   path(f'M{xs[0]} {rB+H//2}H{xs[1]+W}',s),path(f'M{xs[1]} {rB+H//2}H{xs[2]+W}',s),"</g>"),
 card('step-1',xs[0],rA,'1. تتولّد النفاية',[('صيانة، تنظيف، تفكيك',0),('بحسب خطة الموقع',1)],R('I42'),True),
 card('step-2',xs[1],rA,'2. أفصل وأحتوي وأوسم وأسجّل',[('أفعل ما يقوله الإجراء المكتوب',0),('العامل المكلَّف',1)],R('I41','N66'),True),
 card('step-3',xs[2],rA,'3. تخزين مؤقت',[('في منطقة مخصصة فقط',0),('العامل المكلَّف والموقع',1)],R('I42','T144'),True),
 card('step-4',xs[0],rB,'4. التوصيف',[('قياس أو عينات',0),('مختصون ومختبر مؤهل',1)],R('T131','E48')),
 card('step-5',xs[1],rB,'5. اختيار المسار',[('تخلص أو إعادة استخدام أو تدوير',0),('الجهة المشغِّلة بتقييم مخاطر',1)],R('T145','S81')),
 card('step-6',xs[2],rB,'6. موافقة الجهة الرقابية',[('تربط المراجع المسار بها',0),('والمتطلبات تختلف بحسب البلد',1)],R('T145','S81','I54')),
 g('note-band',rect(24,rB+H+20,712,40,fill='tint'),t('note',380,rB+H+44,'أبلّغ عند أي شك (توضيح تدريبي)؛ والرسم لا يحدد حدودًا ولا يعني مسارًا واحدًا لكل نفاية',anchor='middle'))]
out['fig10-1_waste_path']=svg(rB+H+84,title,b)
# ---------------- 10-2 ----------------
ids.clear(); s='steps'
cw=164;ch=150;cy=60;cx=[572,390,208,26]
def step(a,x,name,lines,r):
    p=[rect(x,cy,cw,ch,**ACC()),t(a+'-name',x+cw-12,cy+26,name,size='14',bold=True)]
    for k,(l,q) in enumerate(lines): p.append(t(f'{a}-l{k+1}',x+cw-12,cy+50+17*k,l,fill='quiet' if q else 'ink'))
    p.append(ref(a+'-ref',x+10,cy+ch-10,r)); return g(a,*p)
title='خطوات العامل: أفصل، أحتوي، أوسم، أسجّل، وأبلّغ'
yb=cy+ch+20
b=[MARK(s),t('title',380,30,title,size='15',bold=True,anchor='middle'),
 g('connectors',"<g fill='none' stroke={edge} strokeWidth='1.25'>",path(f'M{cx[0]} {cy+ch//2}H{cx[1]+cw}',s),path(f'M{cx[1]} {cy+ch//2}H{cx[2]+cw}',s),path(f'M{cx[2]} {cy+ch//2}H{cx[3]+cw}',s),
   path(f'M{cx[0]+cw//2} {cy+ch}V{yb}',s),path(f'M{cx[1]+cw//2} {cy+ch}V{yb}',s),path(f'M{cx[2]+cw//2} {cy+ch}V{yb}',s),path(f'M{cx[3]+cw//2} {cy+ch}V{yb}',s),"</g>"),
 step('s-segregate',cx[0],'1. أفصل',[('بحسب المصدر ونوع',0),('النفاية كما في الإجراء',0),('ولا أخلط حزمًا مختلفة',0)],R('I42','R59','N64')),
 step('s-contain',cx[1],'2. أحتوي',[('برميل أو حاوية',0),('كما يحدد الإجراء',0),('غطاء أرضي تحت الأجزاء',0),('قبل فتح الفتحات',0)],R('I40','I41')),
 step('s-label',cx[2],'3. أوسم',[('بطاقة الوعاء بحسب',0),('الإجراء',0),('ووسم المناطق',1),('للمكلَّفين المدرَّبين',1)],R('I41')),
 step('s-record',cx[3],'4. أسجّل',[('ما يطلبه الإجراء: ما',0),('النفاية، ومن أين، ومتى،',0),('وأين وُضعت',0),('(توضيح تدريبي)',1)],R('I43','N66')),
 g('report-band',rect(24,yb,712,44,fill='tint'),t('report',724,yb+20,'أبلّغ: من حدده الموقع، وعند أي شك أو وعاء تالف أو بلا بطاقة',size='13',bold=True),t('report-sub',724,yb+37,'تختلف التسمية والمسؤوليات بحسب نظام الموقع؛ تحقّق ممن يتولى هذه المهام لديك (توضيح تدريبي)',fill='quiet')),
 g('dont-band',rect(24,yb+60,712,48,fill='crit',stroke='crit',extra=" fillOpacity='0.1'"),t('dont-name',724,yb+82,'لا أفعل',size='13',bold=True),
   t('dont-list',650,yb+82,'لا أفتح ولا أنظف قبل التقييم · لا أخلط · لا أخفّف · لا أختار مسار التخلص'),
   t('dont-note',650,yb+99,'هذه قرارات المختص والجهة الرقابية',fill='quiet'),ref('dont-ref',36,yb+90,R('N64','C29','T145')))]
out['fig10-2_worker_steps']=svg(yb+132,title,b)
# ---------------- 10-4 ----------------
ids.clear()
W=224;H=112;xs=[512,268,24];ys=[60,188]
def form(a,x,y,name,lines,r):
    p=[rect(x,y,W,H),t(a+'-name',x+W-12,y+24,name,size='13',bold=True)]
    for k,(l,q) in enumerate(lines): p.append(t(f'{a}-l{k+1}',x+W-12,y+46+16*k,l,fill='quiet' if q else 'ink'))
    p.append(ref(a+'-ref',x+10,y+H-10,r)); return g(a,*p)
title='نفايات NORM في النفط والغاز: أشكال كثيرة، وبعضها يبدو نظيفًا'
b=[t('title',380,30,title,size='15',bold=True,anchor='middle'),
 form('f-scale',xs[0],ys[0],'قشور',[('رواسب صلبة في الأنابيب والمعدات',0),('تتكوّن بتغير الحرارة والضغط',0),('ونظام الجريان',1)],R('I18','N26')),
 form('f-sludge',xs[1],ys[0],'حمأة',[('رواسب في قيعان الخزانات والفواصل',0),('قد تحمل هيدروكربونات',0),('ومعادن ثقيلة',1)],R('I19','T142')),
 form('f-water',xs[2],ys[0],'مياه مصاحبة',[('حجم كبير وتركيز منخفض',0),('تخرج مع النفط والغاز',0),('ومسارها ليس قرار العامل',1)],R('I17','S75')),
 form('f-items',xs[0],ys[1],'أشياء وأدوات ملوثة',[('أنابيب وصمامات وأدوات',0),('قد تبدو نظيفة بالعين',0),('وتحمل نشاطًا',1)],R('N64','Z99')),
 form('f-decon',xs[1],ys[1],'نفايات إزالة التلوث',[('حمأة وقشور وسوائل',0),('بحسب طريقة التنظيف',0),('(المحور التاسع)',1)],R('T133')),
 form('f-packages',xs[2],ys[1],'كيف تُحزم؟',[('براميل، أنابيب، خردة، أكياس',0),('حاويات مفتوحة، أو سائبة',0),('وتُعامل بحسب الإجراء',1)],R('N63')),
 g('note-band',rect(24,ys[1]+H+20,712,40,fill='tint'),t('note',380,ys[1]+H+44,'بلا أرقام نشاط؛ والترتيب لا يدل على الخطورة؛ وليست مشعة فقط: فيها مكونات غير مشعة أيضًا',anchor='middle'))]
out['fig10-4_waste_forms']=svg(ys[1]+H+84,title,b)
# ---------------- 10-5 ----------------
ids.clear(); s='tree'
title='خيارات التخلص: أسماء نعرفها، والقرار ليس للعامل'
rx0,rw=280,200; ry=74
RB=(452,284); LB=(24,404); by=136; bh=36
cy0=196; chh=28; cg=8
def chip(a,x,w,i,txt,r):
    y=cy0+i*(chh+cg)
    return g(a,f"<path d='M{x+w+12} {y+chh//2}H{x+w}' fill='none' stroke={{edge}} strokeWidth='1.25'/>",rect(x,y,w,chh),t(a+'-t',x+w-10,y+19,txt),ref(a+'-ref',x+8,y+19,r))
b=[MARK(s),t('title',380,30,title,size='15',bold=True,anchor='middle'),
 t('old-frame',380,52,'أمثلة TCS-40 وSRS-34 (إطار أقدم: 2010 و2003)',fill='quiet',anchor='middle'),
 ref('old-frame-ref',512,52,R('S127','T190')),
 g('root',rect(rx0,ry,rw,40,**ACC()),t('root-t',380,ry+25,'نفاية NORM',size='13',bold=True,anchor='middle')),
 g('connectors',"<g fill='none' stroke={edge} strokeWidth='1.25'>",path(f'M380 {ry+40}V{ry+50}H{RB[0]+RB[1]//2}V{by}',s),path(f'M380 {ry+50}H{LB[0]+LB[1]//2}V{by}',s),
   f"<path d='M{RB[0]+RB[1]-12} {by+bh}V{cy0+2*(chh+cg)+chh//2}'/>",f"<path d='M{LB[0]+LB[1]-12} {by+bh}V{cy0+6*(chh+cg)+chh//2}'/>","</g>"),
 g('branch-water',rect(RB[0],by,RB[1],bh),t('branch-water-t',RB[0]+RB[1]-12,by+23,'مياه مصاحبة',size='13',bold=True)),
 g('branch-solid',rect(LB[0],by,LB[1],bh),t('branch-solid-t',LB[0]+LB[1]-12,by+23,'قشور وحمأة (نفايات صلبة)',size='13',bold=True)),
 chip('w-reinject',RB[0],RB[1]-24,0,'إعادة الحقن في المكمن',R('T146')),
 chip('w-sea',RB[0],RB[1]-24,1,'التصريف في المياه البحرية',R('T146','S84')),
 chip('w-pond',RB[0],RB[1]-24,2,'برك التسرب',R('T146','T147')),
 chip('s-sea',LB[0],LB[1]-24,0,'تصريف بحري من منشآت بحرية',R('T148','T149')),
 chip('s-frac',LB[0],LB[1]-24,1,'الحقن في تكوينات مشققة',R('T149')),
 chip('s-wells',LB[0],LB[1]-24,2,'التخلص في آبار مهجورة',R('T149','T150')),
 chip('s-spread',LB[0],LB[1]-24,3,'النثر على الأرض',R('T150')),
 chip('s-burial',LB[0],LB[1]-24,4,'الدفن الضحل',R('T150','T151')),
 chip('s-melt',LB[0],LB[1]-24,5,'التدوير بالصهر',R('T151','T152')),
 chip('s-deep',LB[0],LB[1]-24,6,'التخلص العميق (لا يُمارَس حاليًا بحسب المصدر)',R('T148','T152')),
]
yb=cy0+7*(chh+cg)+8
b.append(g('decision-band',rect(24,yb,712,56,fill='warn',stroke='warn',extra=" fillOpacity='0.15'"),
  t('decision',724,yb+22,'يقررها المختص والجهة المشغِّلة بتقييم مخاطر، لا العامل',size='13',bold=True),
  t('decision-sub',724,yb+42,'وتربطها المراجع بموافقة الجهة الرقابية؛ والمتطلبات تختلف بحسب الطريقة والبلد'),
  ref('decision-ref',36,yb+42,R('T145','S81','I54','T153'))))
b.append(t('not-all',380,yb+80,'لا يعني الرسم أن كل خيار متاح في بلدك أو موصى به، ولا يعرض أرقامًا (توضيح تدريبي)',fill='quiet',anchor='middle'))
out['fig10-5_disposal_map']=svg(yb+100,title,b)
# ---------------- 10-6 ----------------
ids.clear(); s='hier'
title='هرم النفايات: التخلص هو الخيار الأخير (مثال وطني)'
top0=96; bh=40; gap=6; w0=540; dw=76
levels=[('lv-prevent','1. المنع'),('lv-reduce','2. التقليل'),('lv-reuse','3. إعادة الاستعمال'),('lv-recycle','4. التدوير'),('lv-volume','5. خفض الحجم'),('lv-dispose','6. التخلص')]
b=[MARK(s),t('title',380,30,title,size='15',bold=True,anchor='middle'),
 g('badge',rect(220,44,320,30,fill='warn',stroke='warn',extra=" fillOpacity='0.15'"),t('badge-t',380,64,'مثال من المملكة المتحدة، 2014؛ لا قاعدة دولية',size='13',bold=True,anchor='middle'))]
cx=360
for i,(a,lab) in enumerate(levels):
    y=top0+i*(bh+gap); wt=w0-i*dw; wb=wt-dw+12
    pts=f"{cx-wt/2:.0f},{y} {cx+wt/2:.0f},{y} {cx+wb/2:.0f},{y+bh} {cx-wb/2:.0f},{y+bh}"
    acc= i==0
    poly=f"<polygon points='{pts}' fill={{{'accent' if acc else ('crit' if i==5 else 'tint')}}} fillOpacity='{0.12 if acc or i==5 else 1}' stroke={{{'accent' if acc else ('crit' if i==5 else 'edge')}}} strokeWidth='{2 if acc or i==5 else 1.25}'/>"
    b.append(g(a,poly,t(a+'-t',cx,y+25,lab,size='13',bold=True,anchor='middle')))
yl=top0+6*(bh+gap)
ax=704
b.append(g('pref-arrow',f"<path d='M{ax} {top0+4}V{yl-8}' fill='none' stroke={{edge}} strokeWidth='1.25' markerEnd='url(#{s}-arrow)'/>",
  t('pref-top',ax,top0-8,'الأفضل',bold=True,anchor='middle'),t('pref-bottom',ax,yl+12,'الخيار الأخير',bold=True,anchor='middle')))
b.append(g('note-recycle',f"<path d='M160 {top0+3*(bh+gap)+14}H214' fill='none' stroke={{edge}} strokeWidth='1' strokeDasharray='3 3'/>",t('note-recycle-t',152,top0+3*(bh+gap)+18,'ليس خيارًا لكل',fill='quiet'),t('note-recycle-t2',152,top0+3*(bh+gap)+34,'أنواع نفايات NORM',fill='quiet')))
b.append(g('note-band',rect(24,yl+24,712,58,fill='tint'),
  t('note-1',724,yl+46,'تحت بند المنع في الاستراتيجية: تقليل النفاية يتحقق بوسائل منها فصل النفايات قبل أن تمتزج'),
  t('note-2',724,yl+66,'إعادة رسم لقائمة نصية، لا نسخ لشكل الاستراتيجية؛ والقرار في موقعك للمختص والجهة الرقابية',fill='quiet'),
  ref('note-ref',36,yl+66,R('U6','U65'))))
out['fig10-6_waste_hierarchy_uk']=svg(yl+106,title,b)
# ---------------- 10-9 ----------------
ids.clear()
title='دراستان لا تُعمَّمان: ماذا فُعل، وما حدوده'
c0=(596,140); c1=(316,280); c2=(24,292)
y0=56; hh=40; rh=50
rows=[('r-material','المادة',['حمأة رواسب خزانات نفطية'],R('G2'),['خبث قصدير (ليس نفطًا)'],R('J1','J2')),
('r-work','نوع العمل',['معالجة كيميائية مخبرية أولية'],R('G1','G2'),['نمذجة حاسوبية (RESRAD OFFSITE)','لمكب من الفئة 3'],R('J2','J4')),
('r-sample','العينات أو السيناريو',['30 عينة من حقل واحد'],R('G1','G2'),['سيناريو مقيم مزارع افتراضي'],R('J1','J2')),
('r-result','النتيجة كما في الورقة',['إزالة جزئية؛ وما بقي أعلى من','المستويات المسموح بها بحسب الورقة'],R('G4','G5'),['انخفاض الجرعة المحسوبة بعد المكب','في السيناريو'],R('J1')),
('r-limit','ما لا يجوز تعميمه',['نسب إزالة مخبرية من حقل واحد'],R('G4'),['جرعة نمذجة لا قياس؛ وصناعة أخرى'],R('J4'))]
b=[t('title',380,30,title,size='15',bold=True,anchor='middle'),
 g('header',rect(24,y0,712,hh,fill='tint'),t('h-item',c0[0]+c0[1]-10,y0+25,'البند',size='13',bold=True),
   t('h-egypt',c1[0]+c1[1]-10,y0+25,'مصر (Hilal وآخرون 2014)',size='13',bold=True),t('h-indo',c2[0]+c2[1]-10,y0+25,'إندونيسيا (Anggraini وآخرون 2021)',size='13',bold=True))]
for i,(a,lab,e,er,n,nr) in enumerate(rows):
    y=y0+hh+i*rh; p=[]
    p.append(f"<line x1='24' y1='{y+rh}' x2='736' y2='{y+rh}' stroke={{grid}}/>")
    p.append(t(a+'-lab',c0[0]+c0[1]-10,y+20,lab,bold=True))
    for k,l in enumerate(e): p.append(t(f'{a}-e{k}',c1[0]+c1[1]-10,y+20+16*k,l))
    p.append(ref(a+'-eref',c1[0]+8,y+rh-8,er))
    for k,l in enumerate(n): p.append(t(f'{a}-n{k}',c2[0]+c2[1]-10,y+20+16*k,l))
    p.append(ref(a+'-nref',c2[0]+8,y+rh-8,nr))
    b.append(g(a,*p))
ye=y0+hh+len(rows)*rh
b.insert(1,g('grid',f"<rect x='24' y='{y0}' width='712' height='{ye-y0}' rx='8' fill='none' stroke={{edge}} strokeWidth='1.25'/>",f"<line x1='{c0[0]}' y1='{y0}' x2='{c0[0]}' y2='{ye}' stroke={{grid}}/>",f"<line x1='{c1[0]}' y1='{y0}' x2='{c1[0]}' y2='{ye}' stroke={{grid}}/>"))
b.append(g('note-band',rect(24,ye+16,712,40,fill='tint'),t('note',380,ye+40,'لا تُنقل أرقام الدراستين إلى حدود عمل؛ ولا تعنيان للعامل أن يعالج حمأة أو يختار مكبًّا (توضيح تدريبي)',anchor='middle')))
out['fig10-9_case_studies']=svg(ye+80,title,b)
for k,v in out.items():
    open(f'/tmp/figs/axis10/{k}.jsx','w',encoding='utf-8').write(v)
print({k:len(v) for k,v in out.items()})
