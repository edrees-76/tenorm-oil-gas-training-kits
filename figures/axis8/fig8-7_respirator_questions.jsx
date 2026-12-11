export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)', c1 = 'var(--cds-chart-categorical-1)';
  const W = 340, H = 88, xR = 395, xL = 25, r1 = 66, r2 = 168, r3 = 270;
  const box = (x, y) => <rect x={x} y={y} width={W} height={H} rx='8' fill='none' stroke={edge} strokeWidth='1.25'/>;
  const tx = x => x + W - 14;
  return <svg viewBox='0 0 760 548' role='img' aria-label='قبل اختيار جهاز التنفس: ستة أسئلة، والقرار للمختص' fontSize='11.5'>
    <defs><marker id='q-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={edge}/></marker></defs>
    <text data-claude-text-id='title' x='380' y='28' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>قبل اختيار جهاز التنفس: ستة أسئلة، والقرار للمختص</text>
    <text data-claude-text-id='subtitle' x='380' y='50' direction='rtl' textAnchor='middle' fill={quiet}>الرسم يعرض أسئلة الاختيار لا نتيجته؛ ولا يربط مهمة بجهاز ولا يذكر معاملات حماية</text>
    <g data-claude-anchor='q1'>
      {box(xR, r1)}
      <text data-claude-text-id='q1-name' x={tx(xR)} y={r1 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>1. ما الملوِّث؟ جسيمات أم غاز أو بخار؟</text>
      <text data-claude-text-id='q1-a' x={tx(xR)} y={r1 + 44} direction='rtl' textAnchor='start' fill={ink}>مع الجسيمات تتسع الخيارات؛</text>
      <text data-claude-text-id='q1-b' x={tx(xR)} y={r1 + 60} direction='rtl' textAnchor='start' fill={ink}>والغازات والأبخرة تحصر الاختيار في أنواع بعينها</text>
      <text data-claude-text-id='q1-ref' direction='ltr' x={xR + 12} y={r1 + 78} textAnchor='start' fill={quiet}>[5]</text>
    </g>
    <g data-claude-anchor='q2'>
      {box(xL, r1)}
      <text data-claude-text-id='q2-name' x={tx(xL)} y={r1 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>2. ما التركيز المتوقع في الجو؟</text>
      <text data-claude-text-id='q2-a' x={tx(xL)} y={r1 + 44} direction='rtl' textAnchor='start' fill={ink}>عند التراكيز العالية قد تكون معدات التنفس</text>
      <text data-claude-text-id='q2-b' x={tx(xL)} y={r1 + 60} direction='rtl' textAnchor='start' fill={ink}>بمصدر هواء مستقل الخيار الوحيد</text>
      <text data-claude-text-id='q2-ref' direction='ltr' x={xL + 12} y={r1 + 78} textAnchor='start' fill={quiet}>[5]</text>
    </g>
    <g data-claude-anchor='q3'>
      {box(xR, r2)}
      <text data-claude-text-id='q3-name' x={tx(xR)} y={r2 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>3. هل يناسب الجهاز وجه العامل؟</text>
      <text data-claude-text-id='q3-a' x={tx(xR)} y={r2 + 44} direction='rtl' textAnchor='start' fill={ink}>ختم الوجه؛ واللحية ولو نمت خلال اليوم ترفع القناع؛</text>
      <text data-claude-text-id='q3-b' x={tx(xR)} y={r2 + 60} direction='rtl' textAnchor='start' fill={ink}>والنظارات الطبية؛ والبدائل: خوذ أو أغطية أو بدلات</text>
      <text data-claude-text-id='q3-ref' direction='ltr' x={xR + 12} y={r2 + 78} textAnchor='start' fill={quiet}>[5]</text>
    </g>
    <g data-claude-anchor='q4'>
      {box(xL, r2)}
      <text data-claude-text-id='q4-name' x={tx(xL)} y={r2 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>4. ما الجهد ومدة العمل؟</text>
      <text data-claude-text-id='q4-a' x={tx(xL)} y={r2 + 44} direction='rtl' textAnchor='start' fill={ink}>الأجهزة بمروحة مرغوبة عند زيادة الجهد؛</text>
      <text data-claude-text-id='q4-b' x={tx(xL)} y={r2 + 60} direction='rtl' textAnchor='start' fill={ink}>ولا تطول مدد الاستعمال حتى تثبّط الاستعمال الصحيح</text>
      <text data-claude-text-id='q4-ref' direction='ltr' x={xL + 12} y={r2 + 78} textAnchor='start' fill={quiet}>[26][43]</text>
    </g>
    <g data-claude-anchor='q5'>
      {box(xR, r3)}
      <text data-claude-text-id='q5-name' x={tx(xR)} y={r3 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>5. هل الاستعمال لمدة محددة ومحدودة؟</text>
      <text data-claude-text-id='q5-a' x={tx(xR)} y={r3 + 44} direction='rtl' textAnchor='start' fill={ink}>لا يُعتمد على أجهزة التنفس للامتثال لحدود الجرعة</text>
      <text data-claude-text-id='q5-b' x={tx(xR)} y={r3 + 60} direction='rtl' textAnchor='start' fill={ink}>إلا في ظروف مؤقتة وغير متوقعة</text>
      <text data-claude-text-id='q5-ref' direction='ltr' x={xR + 12} y={r3 + 78} textAnchor='start' fill={quiet}>[27]</text>
    </g>
    <g data-claude-anchor='q6'>
      {box(xL, r3)}
      <text data-claude-text-id='q6-name' x={tx(xL)} y={r3 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>6. هل هناك خطر آخر؟</text>
      <text data-claude-text-id='q6-a' x={tx(xL)} y={r3 + 44} direction='rtl' textAnchor='start' fill={ink}>حرارة أو كيماويات أو قطع بالقوس الهوائي؛</text>
      <text data-claude-text-id='q6-b' x={tx(xL)} y={r3 + 60} direction='rtl' textAnchor='start' fill={ink}>تؤخذ كلها مع الخطر الإشعاعي</text>
      <text data-claude-text-id='q6-ref' direction='ltr' x={xL + 12} y={r3 + 78} textAnchor='start' fill={quiet}>[11][42]</text>
    </g>
    <g data-claude-anchor='merge' fill='none' stroke={edge} strokeWidth='1.25'>
      <path d={`M${xL + W / 2} ${r3 + H}V${r3 + H + 18}H${xR + W / 2}V${r3 + H}`}/>
      <path d={`M380 ${r3 + H + 18}V${r3 + H + 38}`} markerEnd='url(#q-arrow)'/>
    </g>
    <g data-claude-anchor='decision'>
      <rect x='25' y='400' width='710' height='64' rx='8' fill={c1} fillOpacity='0.12' stroke={c1} strokeWidth='2'/>
      <text data-claude-text-id='decision-name' x='380' y='426' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>القرار للمختص: من تقييم المهمة وخطة العمل والتصريح</text>
      <text data-claude-text-id='decision-note' x='380' y='448' direction='rtl' textAnchor='middle' fill={ink}>ثم تدريب واختبار ملاءمة وفحص قبل الاستعمال (توضيح تدريبي)</text>
      <text data-claude-text-id='decision-ref' direction='ltr' x='37' y='448' textAnchor='start' fill={quiet}>[1][2][7]</text>
    </g>
    <g data-claude-anchor='types-band'>
      <rect x='25' y='480' width='710' height='44' rx='8' fill={tint} stroke={edge} strokeWidth='1.25'/>
      <text data-claude-text-id='types' x='380' y='507' direction='rtl' textAnchor='middle' fill={ink}>نوعان: أجهزة ترشيح تنقي هواء الجو، وأجهزة تمد هواءً نظيفًا من مصدر مستقل</text>
      <text data-claude-text-id='types-ref' direction='ltr' x='37' y='507' textAnchor='start' fill={quiet}>[5][8]</text>
    </g>
  </svg>;
};
