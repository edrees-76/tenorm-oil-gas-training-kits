import json
N=None
def R(*ns): return ''.join(f'[{n}]' for n in sorted(ns))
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
FOOT2='رسم توضيحي أُعِدّ للتدريب؛ ليس منقولًا من المصدر؛ إجراء موقعك المكتوب مقدَّم'
def footer(y): return t('footer',RX,y,FOOT2,fill='quiet')
def tline(i,x,y,w,**k): return t(i,x,y,w,**k)
out={}
# ================= 12-1 ladder =================
ids.clear(); s='lad'
bx,bw,bh=276,460,58; ys=[56,130,204,278,352]
def stepbox(a,k,y,name,line,r,acc=False):
    p=[rect(bx,y,bw,bh,**(AC('c1') if acc else {})),t(a+'-name',RX-12,y+24,name,size='13',bold=True),t(a+'-l1',RX-12,y+44,line,fill='quiet' if '(' in line else 'ink')]
    p.append(ref(a+'-ref',bx+10,y+bh-10,r)); return g(a,*p)
T1='من أين تأتي القواعد؟ ما يلزمني هو قانون بلدي وإجراءات موقعي'
cxm=bx+bw//2
ny=56;nh=132
b=[MARK(s),title(T1),
 CON(*[path(f'M{cxm} {ys[i]+bh}V{ys[i+1]}',s) for i in range(4)],
     path(f'M134 {ny+nh}V{ys[4]+bh//2}H{bx}',s)),
 stepbox('step-iaea',1,ys[0],'1. معايير IAEA (الوكالة الدولية للطاقة الذرية)','مبادئ أساسية؛ متطلبات بصيغة «يجب»؛ أدلة بصيغة «ينبغي»',R(47,48)),
 stepbox('step-gsr3',2,ys[1],'2. المعايير الأساسية GSR Part 3','صدرت عام 2014 وحلّت محل معايير 1996',R(7)),
 stepbox('step-law',3,ys[2],'3. قانون البلد ولوائحه','تستعمل الدول المعايير مرجعًا للوائحها',R(8)),
 stepbox('step-regulator',4,ys[3],'4. الجهة الرقابية','تصاريح وتفتيش',R(9)),
 stepbox('step-site',5,ys[4],'5. رخصة الموقع وإجراءاته المكتوبة ← أنا','هي المقدَّمة عند الاختلاف (توضيح تدريبي)','',acc=True),
 g('side-note',rect(24,ny,220,nh,fill='tint'),
   t('note-1',232,ny+24,'المعايير الدولية لا تنطبق',size='13',bold=True),
   t('note-2',232,ny+44,'على العامل مباشرة.',size='13',bold=True),
   t('note-3',232,ny+68,'ما يلزمه هو قانون بلده'),
   t('note-4',232,ny+86,'وإجراءات موقعه.'),
   t('note-5',232,ny+110,'(توضيح تدريبي)',fill='quiet')),
 footer(ys[4]+bh+32)]
out['fig12-1_where_rules_come_from']=svg(ys[4]+bh+46,T1,b)
# ================= 12-2 three situations =================
ids.clear(); s='sit'
cw,gap=224,20; cx=[RX-cw-i*(cw+gap) for i in range(3)]; cy=56; ch=150
def sit(a,x,c,name,lines,ex,r):
    p=[rect(x,cy,cw,ch,**AC(c)),t(a+'-name',x+cw-12,cy+26,name,size='13',bold=True)]
    for j,l in enumerate(lines): p.append(t(f'{a}-l{j+1}',x+cw-12,cy+50+17*j,l))
    for j,l in enumerate(ex): p.append(t(f'{a}-ex{j+1}',x+cw-12,cy+100+16*j,l,fill='quiet'))
    p.append(ref(a+'-ref',x+10,cy+ch-10,r)); return g(a,*p)
T2='ثلاث حالات للتعرض، ونشاط NORM يقع عادةً بين المخطط له والقائم'
by=cy+ch+40; bh2=62
bl=cx[1]; br=RX
b=[MARK(s),title(T2),
 sit('box-planned',cx[0],'c1','مخطط لها',['نشاط يُدار من البداية'],['مثال (توضيح تدريبي):','نشاط خاضع لتسجيل أو ترخيص'],R(10)),
 sit('box-existing',cx[1],'c2','قائمة',['موجودة أصلًا حين يُقرَّر الضبط'],['مثال (توضيح تدريبي):','مواد متخلفة من ممارسات سابقة'],R(11)),
 sit('box-emergency',cx[2],'crit','طارئة',['حدث غير متوقع يتطلب إجراءً','عاجلًا (المحور الحادي عشر)'],['في إدارة بقايا NORM:','سيناريوهات قليلة جدًا'],R(11,13)),
 CON(path(f'M{(cx[0]+cw//2)} {by}V{cy+ch+4}',s),path(f'M{(cx[1]+cw//2)} {by}V{cy+ch+4}',s)),
 g('band-norm',rect(bl,by,br-bl,bh2,fill='tint'),
   t('band-1',RX-12,by+24,'يقع نشاط NORM الصناعي عادةً بين المخطط له والقائم',bold=True),
   t('band-2',RX-12,by+46,'بحسب التصنيف الرقابي؛ والتصنيف للجهة الرقابية لا للعامل.'),ref('band-ref',bl+10,by+46,R(20))),
 t('no-numbers',RX,by+bh2+26,'لا حدود أرقام في الرسم.',fill='quiet'),
 footer(by+bh2+48)]
out['fig12-2_exposure_situations']=svg(by+bh2+62,T2,b)
# ================= 12-3 graded approach =================
ids.clear(); s='grd'
bw3,gap3=150,24; base=300
xs3=[RX-bw3-i*(bw3+gap3) for i in range(4)]
hs=[70,110,150,190]
def bar(a,i,name,sub,r):
    x=xs3[i]; h=hs[i]; y=base-h
    p=[rect(x,y,bw3,h,**AC('c1')) if i==3 else rect(x,y,bw3,h,fill='c1',stroke='c1',sw='1.25',extra=f" fillOpacity='{0.06+0.04*i:.2f}'"),
       t(a+'-name',x+bw3-12,y+26,name,size='13',bold=True)]
    if sub: p.append(t(a+'-sub',x+bw3-12,y+46,sub,fill='quiet'))
    p.append(ref(a+'-ref',x+10,base-10,r)); return g(a,*p)
T3='كلما زاد الخطر اشتدت الرقابة؛ والقرار للهيئة الرقابية'
ay=base+34
b=[MARK(s),title(T3),
 bar('step-exempt',0,'إعفاء','(رقابة أقل)',R(16)),
 bar('step-notify',1,'إخطار','',R(16,18)),
 bar('step-register',2,'تسجيل','',R(16,18)),
 bar('step-license',3,'ترخيص','(رقابة أشد)',R(16,18,51)),
 CON(path(f'M{RX} {ay}H{xs3[3]}',s)),
 t('arrow-label',RX,ay+24,'تتناسب الرقابة مع الخطر (النهج المتدرج)',bold=True),ref('arrow-ref',xs3[3],ay+24,R(15,19)),
 g('decider',rect(436,56,300,64,fill='tint'),
   t('decider-1',724,80,'من يختار الدرجة؟',size='13',bold=True),
   t('decider-2',724,102,'الهيئة الرقابية، لا العامل'),ref('decider-ref',446,102,R(17))),
 t('no-doses',RX,ay+50,'لا تُرسم قيم جرعات (توضيح تدريبي).',fill='quiet'),
 footer(ay+72)]
out['fig12-3_graded_approach']=svg(ay+86,T3,b)
# ================= 12-4 1/10 Bq/g =================
ids.clear(); s='bq'
T4='قيمتا النطاق: حدّ للنطاق لا حدّ جرعة'
# banner
y0b=50
q1x,q1w,q1y,q1h=200,360,y0b+84,58
dx,dw,dy,dh=200,360,q1y+q1h+28,100
ry=dy+dh+40; rh=74; rw=260
rxr=RX-rw; rxl=24
cy3=ry+rh+30; ch3=96
b=[MARK(s),title(T4),
 g('banner',rect(24,y0b,712,62,fill='tint',stroke='crit',sw='2'),
   t('banner-1',RX-12,y0b+26,'للمختصين وللوائح؛ ليست حدّ جرعة ولا يطبقها العامل بنفسه',size='13',bold=True),
   t('banner-2',RX-12,y0b+48,'ولا تعني «آمن» أو «خطر».')),
 g('q-measure',rect(q1x,q1y,q1w,q1h),
   t('q1-1',q1x+q1w-12,q1y+24,'قيمة تركيز النشاط في مادة العملية',size='13',bold=True),
   t('q1-2',q1x+q1w-12,q1y+44,'يحددها المختصون بالقياس',fill='quiet')),
 g('q-compare',rect(dx,dy,dw,dh,extra=" strokeDasharray='5 4'"),
   t('q2-1',dx+dw-12,dy+24,'هل تزيد أي نويدة عن القيمة المقابلة لها؟',size='13',bold=True),
   t('q2-u',dx+dw-12,dy+48,'نويدات سلسلتي اليورانيوم والثوريوم'),
   t('q2-u-unit',dx+120,dy+48,'Bq/g',bold=True),t('q2-u-val',dx+84,dy+48,'1',bold=True),
   t('q2-k',dx+dw-12,dy+70,'البوتاسيوم-40'),
   t('q2-k-unit',dx+120,dy+70,'Bq/g',bold=True),t('q2-k-val',dx+84,dy+70,'10',bold=True),
   ref('q2-ref',dx+10,dy+dh-8,R(20,21,22))),
 CON(path(f'M{q1x+q1w//2} {q1y+q1h}V{dy}',s),
     path(f'M{dx+dw} {dy+dh//2}H{rxr+rw//2}V{ry}',s),
     path(f'M{dx} {dy+dh//2}H{rxl+rw//2}V{ry}',s)),
 t('yes',dx+dw+40,dy+dh//2-8,'نعم',fill='quiet'),
 t('no',dx-4,dy+dh//2-8,'لا',fill='quiet'),
 g('out-planned',rect(rxr,ry,rw,rh,**AC('c1')),
   t('planned-1',RX-12,ry+26,'ممارسة',size='13',bold=True),
   t('planned-2',RX-12,ry+48,'تنطبق متطلبات حالة التعرض المخطط لها')),
 g('out-existing',rect(rxl,ry,rw,rh,**AC('c2')),
   t('existing-1',rxl+rw-12,ry+26,'دون ذلك',size='13',bold=True),
   t('existing-2',rxl+rw-12,ry+48,'يُعامَل عمومًا حالة تعرض قائمة')),
 g('clearance',rect(24,cy3,712,ch3,stroke='edge',extra=" strokeDasharray='5 4'"),
   t('clear-1',RX-12,cy3+26,'قرار منفصل: رفع الرقابة عن مادة',size='13',bold=True),
   t('clear-2',RX-12,cy3+48,'تقرره الهيئة الرقابية، وتُقارن فيه كل نويدة على حدة،'),
   t('clear-3',RX-12,cy3+68,'ولا يُقبل التخفيف المتعمد للمادة عمومًا.'),
   ref('clear-ref',34,cy3+ch3-10,R(26,27,53,54))),
 t('practical',RX,cy3+ch3+26,'القيمتان مبنيتان على اعتبارات عملية لا على الجرعة.',fill='quiet'),ref('practical-ref',24,cy3+ch3+26,R(52)),
 footer(cy3+ch3+50)]
out['fig12-4_bqg_scope_values']=svg(cy3+ch3+64,T4,b)
# ================= 12-5 who is responsible =================
ids.clear(); s='rsp'
cw5,gap5=166,16; cxs=[RX-cw5-i*(cw5+gap5) for i in range(4)]
ry0,rh0=56,62; oy,oh=ry0+rh0+30,62; cy5=oy+oh+30; ch5=126
def card5(a,x,c,name,lines,r,q=None):
    p=[rect(x,cy5,cw5,ch5),f"<rect x='{x}' y='{cy5}' width='{cw5}' height='40' rx='8' fill={{{c}}} fillOpacity='0.14' stroke={{{c}}} strokeWidth='2'/>",
       t(a+'-name',x+cw5-12,cy5+26,name,size='13',bold=True)]
    for j,l in enumerate(lines): p.append(t(f'{a}-l{j+1}',x+cw5-12,cy5+62+18*j,l,fill='quiet' if l.startswith('(') else 'ink'))
    p.append(ref(a+'-ref',x+10,cy5+ch5-10,r)); return g(a,*p)
T5='من المسؤول عن ماذا؟ المسؤولية الأولى للمشغّل ولا تُفوَّض'
b=[MARK(s),title(T5),
 g('box-regulator',rect(24,ry0,712,rh0),
   t('reg-1',RX-12,ry0+26,'الحكومة والهيئة الرقابية',size='13',bold=True),
   t('reg-2',RX-12,ry0+46,'لوائح وتصاريح وتفتيش'),ref('reg-ref',34,ry0+46,R(9))),
 g('box-operator',rect(24,oy,712,oh,**AC('c1')),
   t('op-1',RX-12,oy+26,'المشغّل (المسجِّل أو المرخَّص له)',size='13',bold=True),
   t('op-2',RX-12,oy+46,'عليه المسؤولية الأولى عن الحماية، ولا تُفوَّض'),ref('op-ref',34,oy+46,R(1))),
 CON(path(f'M380 {ry0+rh0}V{oy}',s),*[path(f'M{x+cw5//2} {oy+oh}V{cy5}',s) for x in cxs]),
 card5('card-employer',cxs[0],'c2','صاحب العمل',['يحمي عماله'],R(28)),
 card5('card-contractor',cxs[1],'c2','المقاول',['مسؤول عن عماله','ويتعاون مع إدارة','المرفق'],R(60)),
 card5('card-rpo',cxs[2],'c3','مسؤول الوقاية',['يرصد وينصح','وله إيقاف العمل','عند الخطر'],R(30)),
 card5('card-worker',cxs[3],'c4','العامل (أنا)',['يتبع القواعد','ويبلّغ'],R(2)),
 t('note-1',RX,cy5+ch5+26,'تختلف التسمية والمسؤوليات المحددة بحسب نظام الموقع؛ تحقّق ممن يتولى هذه المهام لديك',fill='quiet'),
 footer(cy5+ch5+48)]
out['fig12-5_who_is_responsible']=svg(cy5+ch5+62,T5,b)
# ================= 12-6 whom to ask =================
ids.clear(); s='ask'
cw6,gap6=166,16; cx6=[RX-cw6-i*(cw6+gap6) for i in range(4)]; cy6=56; ch6=128
def ask(a,x,name,lines,acc=False):
    p=[rect(x,cy6,cw6,ch6,**(AC('c1') if acc else {})),t(a+'-name',x+cw6-12,cy6+26,name,size='13',bold=True)]
    for j,l in enumerate(lines): p.append(t(f'{a}-l{j+1}',x+cw6-12,cy6+46+16*j,l,fill='quiet'))
    p.append(f"<rect x='{x+10}' y='{cy6+ch6-44}' width='{cw6-20}' height='34' rx='4' fill='none' stroke={{grid}} strokeWidth='1' strokeDasharray='4 3'/>")
    p.append(t(a+'-blank',x+cw6-12,cy6+ch6-52,'اسم من يتولاها في موقعي:',fill='quiet'))
    return g(a,*p)
T6='من أسأل عند الشك؟ أسأل ولا أقرر وحدي'
by6=cy6+ch6+30; bh6=104
b=[MARK(s),title(T6),
 CON(*[path(f'M{cx6[i]} {cy6+ch6//2-20}H{cx6[i+1]+cw6}',s) for i in range(3)]),
 ask('step-supervisor',cx6[0],'1. مشرفي',[],True),
 ask('step-rpo',cx6[1],'2. مسؤول الوقاية',['أو من يتولى مهامه']),
 ask('step-operator',cx6[2],'3. المشغّل / الإدارة',[]),
 ask('step-regulator',cx6[3],'4. الجهة الرقابية',['عادة عبر صاحب الترخيص']),
 g('rules',rect(24,by6,712,bh6,fill='tint'),
   t('rule-1',RX-12,by6+26,'أتوقف إن لزم؛ لا أقرر وحدي؛ أبلّغ بما رأيت.',size='13',bold=True),ref('rule-ref',34,by6+26,R(5,33,44)),
   t('rule-2',RX-12,by6+52,'المسؤولية الأولى للمشغّل.'),ref('rule2-ref',34,by6+52,R(1)),
   t('rule-3',RX-12,by6+76,'قرارات الإعفاء ورفع الرقابة للهيئة الرقابية.'),ref('rule3-ref',34,by6+76,R(17))),
 t('suggested',RX,by6+bh6+26,'السلسلة اقتراح تدريبي لا نص من المراجع؛ اكتب الأسماء في الخانات المتقطعة.',fill='quiet'),
 footer(by6+bh6+48)]
out['fig12-6_whom_to_ask']=svg(by6+bh6+62,T6,b)
for k,v in out.items():
    open(f'/tmp/figs/axis12/{k}.jsx','w',encoding='utf-8').write(v)
json.dump(out,open('/tmp/ax12_build/wcode.json','w',encoding='utf-8'),ensure_ascii=False)
print({k:len(v) for k,v in out.items()})
