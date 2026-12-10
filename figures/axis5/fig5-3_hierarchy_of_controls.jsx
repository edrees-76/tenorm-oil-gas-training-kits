export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)';
  const c1 = 'var(--cds-chart-categorical-1)', c2 = 'var(--cds-chart-categorical-2)', c3 = 'var(--cds-chart-categorical-3)';
  const R = 708, xr = R - 16;
  const rowA = 56, rowB = 160, rowC = 284;
  const step = (x0, y0, h, c, op) => <rect x={x0} y={y0} width={R - x0} height={h} rx='8' fill={c} fillOpacity={op} stroke={c} strokeWidth='1.5'/>;
  return <svg viewBox='0 0 760 368' role='img' aria-label='من الأولى إلى الأخيرة: ترتيب وسائل الحماية' fontSize='12'>
    <defs><marker id='hoc-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={edge}/></marker></defs>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>من الأولى إلى الأخيرة: ترتيب وسائل الحماية</text>
    <g data-claude-anchor='order-arrow' fill='none' stroke={edge} strokeWidth='1.5'>
      <path d={`M732 ${rowA + 4}V${rowC + 60}`} markerEnd='url(#hoc-arrow)'/>
    </g>
    <g data-claude-anchor='step-source'>
      {step(274, rowA, 92, c1, 0.16)}
      <text data-claude-text-id='s1-head' x={xr} y={rowA + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>1. عند المصدر: الاحتواء والضوابط الهندسية (الأولوية) [5]</text>
      <text data-claude-text-id='s1-l1' x={xr} y={rowA + 48} direction='rtl' textAnchor='start' fill={ink}>إبقاء NORM داخل جدار المعدة؛ غطاء أرضي وسدّ الفتحات؛</text>
      <text data-claude-text-id='s1-l2' x={xr} y={rowA + 66} direction='rtl' textAnchor='start' fill={ink}>حفر رطب أو مستخلصات في نظام مغلق؛ تهوية استخلاصية وHEPA</text>
      <text data-claude-text-id='s1-ref' x={xr} y={rowA + 84} direction='rtl' textAnchor='start' fill={quiet}>[5][18][14][22]</text>
    </g>
    <g data-claude-anchor='step-admin'>
      {step(300, rowB, 112, c2, 0.1)}
      <text data-claude-text-id='s2-head' x={xr} y={rowB + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>2. الضوابط الإدارية</text>
      <text data-claude-text-id='s2-sub1' x={xr} y={rowB + 44} direction='rtl' textAnchor='start' fill={quiet}>(قد تكون أقل فعالية من الهندسية لاعتمادها</text>
      <text data-claude-text-id='s2-sub2' x={xr} y={rowB + 61} direction='rtl' textAnchor='start' fill={quiet}>على تعاون الأفراد ووعيهم) [5]</text>
      <text data-claude-text-id='s2-l1' x={xr} y={rowB + 83} direction='rtl' textAnchor='start' fill={ink}>الأشخاص الأساسيون فقط [14]؛ تقييد الدخول وزمن البقاء [6]؛</text>
      <text data-claude-text-id='s2-l2' x={xr} y={rowB + 101} direction='rtl' textAnchor='start' fill={ink}>نظام عمل آمن [3]</text>
    </g>
    <g data-claude-anchor='step-ppe'>
      {step(326, rowC, 64, c3, 0.06)}
      <text data-claude-text-id='s3-head' x={xr} y={rowC + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>3. معدات الوقاية الشخصية: خط الدفاع الأخير [6]</text>
      <text data-claude-text-id='s3-l1' x={xr} y={rowC + 47} direction='rtl' textAnchor='start' fill={ink}>بدلة، قفازات، جهاز تنفس [3] (المحور الثامن)</text>
    </g>
    <g data-claude-anchor='side-dust'>
      <rect x='20' y={rowA} width='238' height='134' rx='8' fill={tint} stroke={edge} strokeWidth='1'/>
      <text data-claude-text-id='sd-l1' x='246' y={rowA + 22} direction='rtl' textAnchor='start' fill={ink}>في ضبط الغبار المحمول بالهواء في</text>
      <text data-claude-text-id='sd-l2' x='246' y={rowA + 40} direction='rtl' textAnchor='start' fill={ink}>ممارسات NORM: الضوابط الهندسية</text>
      <text data-claude-text-id='sd-l3' x='246' y={rowA + 58} direction='rtl' textAnchor='start' fill={ink}>الخيار المفضل؛ ولا يُلجأ إلى إجراءات</text>
      <text data-claude-text-id='sd-l4' x='246' y={rowA + 76} direction='rtl' textAnchor='start' fill={ink}>العمل ثم معدات الحماية التنفسية إلا</text>
      <text data-claude-text-id='sd-l5' x='246' y={rowA + 94} direction='rtl' textAnchor='start' fill={ink}>حين لا تكون ضوابط هندسية إضافية</text>
      <text data-claude-text-id='sd-l6' x='246' y={rowA + 112} direction='rtl' textAnchor='start' fill={ink}>فعّالة أو ممكنة عمليًا [11]</text>
    </g>
    <g data-claude-anchor='side-planning'>
      <rect x='20' y='206' width='238' height='96' rx='8' fill='none' stroke={edge} strokeWidth='1.25'/>
      <text data-claude-text-id='sp-l1' x='246' y='228' direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>ترتيب أولوية في التخطيط، وليس</text>
      <text data-claude-text-id='sp-l2' x='246' y='246' direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>خيارًا للعامل: ما يطلبه التقييم</text>
      <text data-claude-text-id='sp-l2b' x='246' y='264' direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>يُنفَّذ كله</text>
      <text data-claude-text-id='sp-l3' x='246' y='286' direction='rtl' textAnchor='start' fill={quiet}>(توضيح تدريبي)</text>
    </g>
  </svg>;
};
