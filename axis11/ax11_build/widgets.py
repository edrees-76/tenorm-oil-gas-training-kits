import json
N=json.load(open('/tmp/ax11_build/num.json'))
def R(*ks): return ''.join(f'[{n}]' for n in sorted(N[k] for k in ks))
HEAD="const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', crit = 'var(--cds-chart-status-critical)', tint = 'var(--cds-chart-reference-tint)', c1 = 'var(--cds-chart-categorical-1)', c2 = 'var(--cds-chart-categorical-2)', c3 = 'var(--cds-chart-categorical-3)', c4 = 'var(--cds-chart-categorical-4)', grid = 'var(--cds-chart-grid)';"
ids=set()
RX=736  # right edge of content
def t(i,x,y,w,size=None,bold=False,fill='ink',anchor='start'):
    """every text is rtl; anchor 'start' = right-aligned at x"""
    assert i not in ids,i; ids.add(i)
    a=f"<text data-claude-text-id='{i}' x='{x}' y='{y}' direction='rtl' textAnchor='{anchor}'"
    if size: a+=f" fontSize='{size}'"
    if bold: a+=" fontWeight='600'"
    return a+f" fill={{{fill}}}>{w}</text>"
def ref(i,x,y,w):
    """Latin-only citation label in its own text element, rtl, placed at the left side (anchor end)"""
    return t(i,x,y,w,fill='quiet',anchor='end') if w else ''
def rect(x,y,w,h,fill="'none'",stroke='edge',sw='1.25',extra=''):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='8' fill={fill if fill.startswith(chr(39)) else '{'+fill+'}'} stroke={{{stroke}}} strokeWidth='{sw}'{extra}/>"
MARK=lambda s:f"<defs><marker id='{s}-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={{edge}}/></marker></defs>"
def svg(H,label,body,fs='11.5'):
    return "export default () => {\n  "+HEAD+"\n  return <svg viewBox='0 0 760 "+str(H)+"' role='img' aria-label='"+label+"' fontSize='"+fs+"'>\n"+'\n'.join('    '+b for b in body if b)+"\n  </svg>;\n};\n"
def g(anchor,*parts): return f"<g data-claude-anchor='{anchor}'>"+''.join(p for p in parts if p)+"</g>"
def path(d,s): return f"<path d='{d}' markerEnd='url(#{s}-arrow)'/>"
def CON(*ps): return g('connectors',"<g fill='none' stroke={edge} strokeWidth='1.25'>",*ps,"</g>")
AC=lambda c: dict(fill=c,stroke=c,sw='2',extra=" fillOpacity='0.12'")
FOOT='رسم توضيحي؛ إجراء موقعك المكتوب مقدَّم'
def footer(y): return t('footer',RX,y,FOOT,fill='quiet')
def title(w): return t('title',RX,32,w,size='15',bold=True)
out={}
# ================= 11-1 =================
ids.clear(); s='ev'
W=216;H=124;xs=[520,272,24];rA,rB=100,260
COL={1:'c1',2:'c1',3:'c2',4:'c2',5:'c3',6:'c3'}
def card(a,k,x,y,name,lines,roles,r):
    p=[rect(x,y,W,H,**AC(COL[k])),t(a+'-name',x+W-12,y+24,name,size='13',bold=True)]
    for j,l in enumerate(lines): p.append(t(f'{a}-l{j+1}',x+W-12,y+44+16*j,l))
    for j,l in enumerate(roles): p.append(t(f'{a}-role{j+1}',x+W-12,y+80+16*j,l,fill='quiet'))
    p.append(ref(a+'-ref',x+W-12-150 if False else x+10,y+H-8,r)); return g(a,*p)
T1='من الحدث غير المتوقع إلى قرار المختص'
b=[MARK(s),title(T1),
 g('legend',rect(716,50,20,14,**AC('c1')),t('legend-worker',708,62,'الحدث ودور العامل'),
            rect(560,50,20,14,**AC('c2')),t('legend-trained',552,62,'مكلَّفون مدرَّبون ومسؤول الوقاية'),
            rect(326,50,20,14,**AC('c3')),t('legend-org',318,62,'جهة مأذون لها والمنظمة والجهة الرقابية')),
 CON(path(f'M{xs[0]} {rA+H//2}H{xs[1]+W}',s),path(f'M{xs[1]} {rA+H//2}H{xs[2]+W}',s),
     path(f'M{xs[2]+W//2} {rA+H}V{rA+H+18}H{xs[0]+W//2}V{rB}',s),
     path(f'M{xs[0]} {rB+H//2}H{xs[1]+W}',s),path(f'M{xs[1]} {rB+H//2}H{xs[2]+W}',s)),
 card('box-1',1,xs[0],rA,'1. يقع حدث غير متوقع',['انسكاب، قراءة، جسم مشبوه،','طرد تالف، زميل مصاب'],['في الموقع'],R('T169','T175')),
 card('box-2',2,xs[1],rA,'2. أتوقف وأبتعد وأبلّغ',['أتوقف بأمان وأبتعد','وأمنع الاقتراب وأبلّغ'],['العامل'],R('T171','T84','T63')),
 card('box-3',3,xs[2],rA,'3. تقييد الدخول والتأمين',['تأمين المكان ومنع الدخول'],['مكلَّفون مدرَّبون','بحسب إجراء الموقع'],R('T176','S44')),
 card('box-4',4,xs[0],rB,'4. تقييم وقياس واستجابة',['يحدد ما الحدث وما يلزم'],['مسؤول الوقاية الإشعاعية','(تختلف التسمية بحسب الموقع)'],R('S97','S98')),
 card('box-5',5,xs[1],rB,'5. تنظيف وإزالة تلوث',['بعد التقييم فقط'],['جهة مأذون لها'],R('T175')),
 card('box-6',6,xs[2],rB,'6. تحقيق ودروس مستفادة',['وإبلاغ الجهات المعنية'],['المنظمة وصاحب الترخيص','والجهة الرقابية'],R('T59','T175','B74')),
 g('note-band',rect(24,rB+H+20,712,58,fill='tint'),
   t('note-1',RX-12,rB+H+42,'لا يعني الرسم أن كل حدث «طارئ إشعاعي»: أغلب الانحرافات الصغيرة تُدار بإجراءات الموقع'),
   t('note-2',RX-12,rB+H+62,'ولا يعني أن العامل يؤدي الخانات 3 إلى 6 (توضيح تدريبي)'),ref('note-ref',34,rB+H+62,R('R40'))),
 footer(rB+H+102)]
out['fig11-1_event_to_specialist']=svg(rB+H+116,T1,b)
# ================= 11-2 =================
ids.clear(); s='st'
cw=132;gap=13;ch=176;cy=60
cx=[RX-cw-i*(cw+gap) for i in range(5)]
def step(a,x,name,lines,r):
    p=[rect(x,cy,cw,ch,**AC('c1')),t(a+'-name',x+cw-10,cy+26,name,size='13',bold=True)]
    for j,l in enumerate(lines): p.append(t(f'{a}-l{j+1}',x+cw-10,cy+50+17*j,l))
    p.append(ref(a+'-ref',x+8,cy+ch-10,r)); return g(a,*p)
T2='خطوات العامل الخمس وما لا أفعله'
yb=cy+ch+24
b=[MARK(s),title(T2),
 CON(*[path(f'M{cx[i]} {cy+ch//2}H{cx[i+1]+cw}',s) for i in range(4)]),
 step('s-stop',cx[0],'1. أوقف بأمان',['أنهي ما بيدي إلى','حالة مأمونة بحسب','الإجراء ثم أتوقف'],R('T171','T61','S98')),
 step('s-away',cx[1],'2. ابتعد',['بهدوء وبحسب مسار','الإخلاء في موقعي','ولا توجد مسافة','ثابتة «آمنة»'],R('T84')),
 step('s-keep',cx[2],'3. امنع الاقتراب',['أنبّه من حولي','وأحافظ على العزل','القائم؛ والتسوير','للمكلَّفين','المدرَّبين'],R('T176','S44','T174')),
 step('s-report',cx[3],'4. أبلّغ',['فورًا لمن حدده','الموقع، وأقول','ما رأيت بالضبط'],R('T63','S99')),
 step('s-follow',cx[4],'5. اتبع المسؤول',['أنفذ تعليمات','مسؤول الوقاية','ولا أعود قبل','تصريحه'],R('T65','S122')),
 g('dont-band',rect(24,yb,712,92,**AC('crit')),
   t('dont-title',RX-12,yb+26,'✕ لا أفعل',size='14',bold=True),
   t('dont-1',RX-12,yb+50,'لا ألمس · لا أنظف · لا أعود · لا أنقل · لا أدخن ولا آكل'),
   t('dont-2',RX-12,yb+70,'لا أفحص بجهازي إلا إن كُلّفت · لا أؤجل الإبلاغ'),
   ref('dont-ref',34,yb+82,R('T47','Z60','T175','T176','O262'))),
 t('slogan',RX,yb+122,'لا أفتح ولا أنظف قبل التقييم',size='13',bold=True),
 t('note-1',RX,yb+146,'اقتراح تدريبي، ليس نصًّا من المراجع: الترتيب مرن، وأقرب النصوص من سياق المصادر المغلقة (المختومة)',fill='quiet'),
 t('note-2',RX,yb+164,'وتختلف تسمية مسؤول الوقاية بحسب الموقع',fill='quiet'),
 footer(yb+186)]
out['fig11-2_five_steps']=svg(yb+200,T2,b)
# ================= 11-3 =================
ids.clear(); s='tr'
cw=224;xs=[512,268,24]
ry=52;rh=40
hy=ry+rh+30;hh=58
qy=hy+hh+26;qh=78
ey=qy+qh+26;eh=78
cy3=ey+eh+30;chh=58
mid=lambda x:x+cw//2
def box(a,x,y,h,name,lines,r='',col=None,nsize='13'):
    p=[rect(x,y,cw,h,**(AC(col) if col else {}))]
    yy=y+22
    if name: p.append(t(a+'-name',x+cw-12,yy,name,size=nsize,bold=True)); yy+=18
    for j,l in enumerate(lines): p.append(t(f'{a}-l{j+1}',x+cw-12,yy+16*j,l))
    p.append(ref(a+'-ref',x+10,y+h-8,r)); return g(a,*p)
T3='شجرة قرار: انسكاب أو قراءة غير متوقعة أو جسم مشبوه'
b=[MARK(s),title(T3),
 g('root',rect(250,ry,260,rh,**AC('c2')),t('root-t',498,ry+25,'ما الذي أراه أو أسمعه؟',size='13',bold=True)),
 CON(path(f'M380 {ry+rh}V{ry+rh+14}H{mid(xs[0])}V{hy}',s),path(f'M380 {ry+rh}V{hy}',s),path(f'M380 {ry+rh+14}H{mid(xs[2])}V{hy}',s),
     *[path(f'M{mid(x)} {hy+hh}V{qy}',s) for x in xs],*[path(f'M{mid(x)} {qy+qh}V{ey}',s) for x in xs],*[path(f'M{mid(x)} {ey+eh}V{cy3}',s) for x in xs]),
 box('h-spill',xs[0],hy,hh,'انسكاب',['حمأة أو قشور أو سائل']),
 box('h-reading',xs[1],hy,hh,'قراءة غير متوقعة',['أو إنذار جهاز']),
 box('h-object',xs[2],hy,hh,'جسم يشبه مصدرًا',['أو ملصق إشعاع أو طرد تالف']),
 box('q-spill',xs[0],qy,qh,'خطر فوري غير إشعاعي؟',['(حريق، تسرب غاز، ضغط)','نعم: طوارئ الموقع العامة أولًا'],nsize='12.5'),
 box('q-reading',xs[1],qy,qh,'هل أستطيع الجزم بما أراه؟',['لا: القراءة مؤشر لا حكم'],nsize='12.5'),
 box('q-object',xs[2],qy,qh,'هل لمسته أو حملته؟',['نعم: أخبر المسؤول فورًا','ولا أخفي ذلك'],nsize='12.5'),
 box('e-spill',xs[0],ey,eh,'',['أتوقف بأمان وأبتعد','وأنبّه وأبلّغ؛ ولا أنظف'],R('T142','S80','Z60','T176'),col='c1'),
 box('e-reading',xs[1],ey,eh,'',['أبتعد وأبلّغ؛ لا أبقى «لأتأكد»','والصفر ليس دليل أمان'],R('S103','T156','T157'),col='c1'),
 box('e-object',xs[2],ey,eh,'',['لا ألمسه ولا أحمله','أبتعد وأمنع الاقتراب وأبلّغ'],R('T170','S40','T171','P59'),col='c1'),
 g('common',rect(24,cy3,712,chh,**AC('c2')),
   t('common-1',RX-12,cy3+24,'أتبع تعليمات مسؤول الوقاية',size='13',bold=True),
   t('common-2',RX-12,cy3+44,'والتمييز بين مادة مشعة طبيعية المنشأ ومصدر مغلق (مختوم) بقياس مختص'),
   ref('common-ref',34,cy3+44,R('S101','T157'))),
 t('note',RX,cy3+chh+24,'لا قيم قراءة ولا مسافات في الرسم؛ وكل فرع ينتهي بالإبلاغ (توضيح تدريبي)',fill='quiet'),
 footer(cy3+chh+44)]
out['fig11-3_decision_tree']=svg(cy3+chh+58,T3,b)
# ================= 11-4 =================
ids.clear(); s='who'
cw=166;gap=16;cy=56;ch=236
cxs=[RX-cw-i*(cw+gap) for i in range(4)]
def col(a,x,c,names,lines,r):
    p=[rect(x,cy,cw,ch,stroke='edge'),f"<rect x='{x}' y='{cy}' width='{cw}' height='58' rx='8' fill={{{c}}} fillOpacity='0.14' stroke={{{c}}} strokeWidth='2'/>"]
    for j,n in enumerate(names): p.append(t(f'{a}-name{j+1}',x+cw-12,cy+24+18*j,n,size='13',bold=True))
    for j,l in enumerate(lines): p.append(t(f'{a}-l{j+1}',x+cw-12,cy+84+20*j,('• ' if not l.startswith('(') else '')+l))
    p.append(ref(a+'-ref',x+10,cy+ch-10,r)); return g(a,*p)
T4='من يفعل ماذا عند حدث غير متوقع؟'
b=[title(T4),
 col('col-me',cxs[0],'c1',['أنا (العامل)'],['أتوقف بأمان','أبتعد','أمنع الاقتراب','أبلّغ','أتبع التعليمات'],R('T63','T65')),
 col('col-rpo',cxs[1],'c2',['مسؤول الوقاية','الإشعاعية'],['يقيّم ويقيس','يتولى الاستجابة','يوقف العمل عند خطر','يحقّق في الحادث'],R('S97','S98','T61')),
 col('col-team',cxs[2],'c3',['مكلَّفون مدرَّبون','وجهة مأذون لها'],['تأمين المكان','تقييد الدخول','تنظيف وإزالة تلوث','بعد التقييم فقط'],R('T175','T176')),
 col('col-fire',cxs[3],'c4',['الإطفاء والمستجيبون','الأوائل'],['يُبلَّغون بالمواد المشعة','يحمون أنفسهم','يمنعون الانتشار'],R('T177','S57')),
 t('note-1',RX,cy+ch+28,'تختلف التسمية والمسؤوليات المحددة بحسب نظام الموقع؛ تحقّق ممن يتولى هذه المهام لديك',fill='quiet'),
 footer(cy+ch+50)]
out['fig11-4_who_does_what']=svg(cy+ch+64,T4,b)
# ================= 11-5 =================
ids.clear(); s='inj'
cw=164;ch=124;cy=56
cx=[572,390,208,26]
def st(a,x,name,lines,r,c='c1'):
    p=[rect(x,cy,cw,ch,**AC(c)),t(a+'-name',x+cw-10,cy+26,name,size='13',bold=True)]
    for j,l in enumerate(lines): p.append(t(f'{a}-l{j+1}',x+cw-10,cy+50+17*j,l,fill='quiet' if l.startswith('(') else 'ink'))
    p.append(ref(a+'-ref',x+8,cy+ch-10,r)); return g(a,*p)
T5='العامل المصاب: الإسعاف أولًا'
by=cy+ch+28;bh=86
b=[MARK(s),title(T5),
 CON(*[path(f'M{cx[i]} {cy+ch//2}H{cx[i+1]+cw}',s) for i in range(3)]),
 st('s-aid',cx[0],'1. الإسعاف فورًا',['العلاج الطبي مقدَّم','على الاعتبارات','الإشعاعية'],R('O264'),'crit'),
 st('s-tell',cx[1],'2. أخبر المسعف',['بالتلوث المحتمل','وبالمادة في المكان','(توضيح تدريبي)'],''),
 st('s-rpo',cx[2],'3. أبلّغ المسؤول',['مسؤول الوقاية يُبلَّغ','عند احتمال التلوث'],R('O263')),
 st('s-decon',cx[3],'4. تقييم وإزالة تلوث',['بإجراءات المختصين','وتبدأ مع العلاج'],R('O264','Y69'),'c2'),
 g('bubble-helper',rect(390,by,346,bh,fill='tint'),
   t('helper-1',724,by+24,'المسعف لا يمتنع:',size='13',bold=True),
   t('helper-2',724,by+46,'وسائل الاحتياط العامة (قفازات وأقنعة)'),
   t('helper-3',724,by+64,'توفر عمومًا وقاية كافية للمسعف'),ref('helper-ref',400,by+bh-8,R('Y70'))),
 g('bubble-wound',rect(24,by,346,bh,fill='tint'),
   t('wound-1',358,by+24,'قبل العمل:',size='13',bold=True),
   t('wound-2',358,by+46,'أضمّد أي جرح بضماد مانع للماء'),
   t('wound-3',358,by+64,'فالتلوث قد يدخل الجسم عبر الجروح'),ref('wound-ref',34,by+bh-8,R('O262','T47'))),
 footer(by+bh+28)]
out['fig11-5_injured_worker']=svg(by+bh+42,T5,b)
for k,v in out.items():
    open(f'/tmp/figs/axis11/{k}.jsx','w',encoding='utf-8').write(v)
json.dump(out,open('/tmp/ax11_build/wcode.json','w',encoding='utf-8'),ensure_ascii=False)
print({k:len(v) for k,v in out.items()})
