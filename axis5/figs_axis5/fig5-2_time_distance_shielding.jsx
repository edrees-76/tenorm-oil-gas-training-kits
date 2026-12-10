export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)';
  const c1 = 'var(--cds-chart-categorical-1)', c2 = 'var(--cds-chart-categorical-2)', c3 = 'var(--cds-chart-categorical-3)';
  const W = 234, y0 = 52, H = 392, step = 17;
  const xT = 506, xD = 263, xS = 20;
  const mY = 200, lY = 338;
  const panel = (x, c) => <rect x={x} y={y0} width={W} height={H} rx='8' fill={c} fillOpacity='0.06' stroke={c} strokeWidth='1.25'/>;
  const head = (x, c) => <rect x={x} y={y0} width={W} height='36' rx='8' fill={c} fillOpacity='0.16'/>;
  const rule = (x) => <line x1={x + 12} x2={x + W - 12} y1='304' y2='304' stroke={edge} strokeDasharray='3 3'/>;
  const person = (cx, base) => <g fill='none' stroke={ink} strokeWidth='1.5'><circle cx={cx} cy={base - 34} r='6'/><path d={`M${cx} ${base - 28}V${base - 12}M${cx - 9} ${base - 22}H${cx + 9}M${cx} ${base - 12}L${cx - 7} ${base}M${cx} ${base - 12}L${cx + 7} ${base}`}/></g>;
  return <svg viewBox='0 0 760 512' role='img' aria-label='الزمن والمسافة والحجب: ما معناها في المعدة وما حدّها' fontSize='12'>
    <defs><marker id='tds-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={edge}/></marker></defs>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>الزمن والمسافة والحجب: ما معناها في المعدة وما حدّها</text>
    <g data-claude-anchor='time'>
      {panel(xT, c1)}{head(xT, c1)}{rule(xT)}
      <text data-claude-text-id='t-name' x={xT + W / 2} y={y0 + 24} direction='rtl' textAnchor='middle' fontSize='14' fontWeight='600' fill={ink}>الزمن</text>
      <g data-claude-anchor='icon-clock' fill='none' stroke={c1} strokeWidth='2'>
        <circle cx={xT + W / 2} cy='130' r='30'/>
        <path d={`M${xT + W / 2} 130V108M${xT + W / 2} 130H${xT + W / 2 + 16}`}/>
      </g>
      <text data-claude-text-id='t-mean' x={xT + W - 12} y={mY - 20} direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>ما تعنيه</text>
      <text data-claude-text-id='t-m1' x={xT + W - 12} y={mY} direction='rtl' textAnchor='start' fill={ink}>تقليل المدة قرب المصدر يقلل الجرعة؛</text>
      <text data-claude-text-id='t-m2' x={xT + W - 12} y={mY + step} direction='rtl' textAnchor='start' fill={ink}>الجرعة = معدل الجرعة × الزمن [2]</text>
      <text data-claude-text-id='t-limit' x={xT + W - 12} y={lY - 18} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>حدّها</text>
      <text data-claude-text-id='t-l1' x={xT + W - 12} y={lY} direction='rtl' textAnchor='start' fill={quiet}>العلاقة بهذه الصورة تفترض معدلًا</text>
      <text data-claude-text-id='t-l2' x={xT + W - 12} y={lY + step} direction='rtl' textAnchor='start' fill={quiet}>ثابتًا معروفًا في المكان (توضيح تدريبي)؛</text>
      <text data-claude-text-id='t-l3' x={xT + W - 12} y={lY + 2 * step} direction='rtl' textAnchor='start' fill={quiet}>حيث توجد القشور يرفع فتح المعدة</text>
      <text data-claude-text-id='t-l4' x={xT + W - 12} y={lY + 3 * step} direction='rtl' textAnchor='start' fill={quiet}>المعدل [13]؛ تقدير الزمن عمل المختص</text>
      <text data-claude-text-id='t-l5' x={xT + W - 12} y={lY + 4 * step} direction='rtl' textAnchor='start' fill={quiet}>(توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='distance'>
      {panel(xD, c2)}{head(xD, c2)}{rule(xD)}
      <text data-claude-text-id='d-name' x={xD + W / 2} y={y0 + 24} direction='rtl' textAnchor='middle' fontSize='14' fontWeight='600' fill={ink}>المسافة</text>
      <g data-claude-anchor='icon-distance'>
        <rect x={xD + W - 74} y='100' width='48' height='62' rx='14' fill={c2} fillOpacity='0.18' stroke={c2} strokeWidth='2'/>
        {person(xD + 50, 160)}
        <path d={`M${xD + W - 86} 130H${xD + 66}`} fill='none' stroke={edge} strokeWidth='1.5' markerEnd='url(#tds-arrow)'/>
      </g>
      <text data-claude-text-id='d-mean' x={xD + W - 12} y={mY - 20} direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>ما تعنيه</text>
      <text data-claude-text-id='d-m1' x={xD + W - 12} y={mY} direction='rtl' textAnchor='start' fill={ink}>ينخفض معدل الجرعة عادةً بالابتعاد</text>
      <text data-claude-text-id='d-m2' x={xD + W - 12} y={mY + step} direction='rtl' textAnchor='start' fill={ink}>عن المصدر [15]</text>
      <text data-claude-text-id='d-limit' x={xD + W - 12} y={lY - 18} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>حدّها</text>
      <text data-claude-text-id='d-l1' x={xD + W - 12} y={lY} direction='rtl' textAnchor='start' fill={quiet}>التربيع العكسي نموذج لمصدر نقطي</text>
      <text data-claude-text-id='d-l2' x={xD + W - 12} y={lY + step} direction='rtl' textAnchor='start' fill={quiet}>فقط، وNORM تُصادَف عمومًا على</text>
      <text data-claude-text-id='d-l3' x={xD + W - 12} y={lY + 2 * step} direction='rtl' textAnchor='start' fill={quiet}>مساحة كبيرة (الشكل 2-5) [15][2]؛</text>
      <text data-claude-text-id='d-l4' x={xD + W - 12} y={lY + 3 * step} direction='rtl' textAnchor='start' fill={quiet}>ولا مسافة ثابتة كافية (توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='shielding'>
      {panel(xS, c3)}{head(xS, c3)}{rule(xS)}
      <text data-claude-text-id='s-name' x={xS + W / 2} y={y0 + 24} direction='rtl' textAnchor='middle' fontSize='14' fontWeight='600' fill={ink}>الحجب</text>
      <g data-claude-anchor='icon-shield'>
        <circle cx={xS + W - 50} cy='132' r='12' fill={c3} fillOpacity='0.3' stroke={c3} strokeWidth='2'/>
        <path d={`M${xS + W - 64} 132H${xS + 136}`} fill='none' stroke={edge} strokeWidth='1.5' strokeDasharray='4 3'/>
        <rect x={xS + 116} y='98' width='16' height='68' rx='2' fill={edge} fillOpacity='0.55'/>
        {person(xS + 60, 160)}
      </g>
      <text data-claude-text-id='s-mean' x={xS + W - 12} y={mY - 20} direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>ما تعنيه</text>
      <text data-claude-text-id='s-m1' x={xS + W - 12} y={mY} direction='rtl' textAnchor='start' fill={ink}>جاما: مواد كثيفة (رصاص، فولاذ) [2].</text>
      <text data-claude-text-id='s-m2' x={xS + W - 12} y={mY + step} direction='rtl' textAnchor='start' fill={ink}>بيتا: قطعة رقيقة من الألومنيوم أو</text>
      <text data-claude-text-id='s-m3' x={xS + W - 12} y={mY + 2 * step} direction='rtl' textAnchor='start' fill={ink}>الفولاذ أو البلاستيك [16]؛ وبواعث بيتا</text>
      <text data-claude-text-id='s-m4' x={xS + W - 12} y={mY + 3 * step} direction='rtl' textAnchor='start' fill={ink}>الصلبة قد تولّد إشعاع كبح [17].</text>
      <text data-claude-text-id='s-m5' x={xS + W - 12} y={mY + 4 * step} direction='rtl' textAnchor='start' fill={ink}>في المعدات: جدار المعدة نفسه</text>
      <text data-claude-text-id='s-m6' x={xS + W - 12} y={mY + 5 * step} direction='rtl' textAnchor='start' fill={ink}>ما دامت المادة داخله [18].</text>
      <text data-claude-text-id='s-limit' x={xS + W - 12} y={lY - 18} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>حدّها</text>
      <text data-claude-text-id='s-l1' x={xS + W - 12} y={lY} direction='rtl' textAnchor='start' fill={quiet}>إضافة حجب لتراكم كبير «ليس من</text>
      <text data-claude-text-id='s-l2' x={xS + W - 12} y={lY + step} direction='rtl' textAnchor='start' fill={quiet}>المحتمل» [18]؛ والبدلة والقفاز لا</text>
      <text data-claude-text-id='s-l3' x={xS + W - 12} y={lY + 2 * step} direction='rtl' textAnchor='start' fill={quiet}>يحجبان بيتا كليًا [16]؛ ولإشعاع الكبح قد</text>
      <text data-claude-text-id='s-l4' x={xS + W - 12} y={lY + 3 * step} direction='rtl' textAnchor='start' fill={quiet}>يُفضَّل أحيانًا البدء بمادة خفيفة كالبلاستيك،</text>
      <text data-claude-text-id='s-l5' x={xS + W - 12} y={lY + 4 * step} direction='rtl' textAnchor='start' fill={quiet}>والاختيار للمختص (توضيح تدريبي، غير</text>
      <text data-claude-text-id='s-l6' x={xS + W - 12} y={lY + 5 * step} direction='rtl' textAnchor='start' fill={quiet}>مأخوذ من الملفات؛ ولا ترتيب معيّن فيها)</text>
    </g>
    <g data-claude-anchor='bottom-internal'>
      <rect x='20' y='456' width='720' height='46' rx='8' fill={tint} stroke={edge} strokeWidth='1'/>
      <text data-claude-text-id='b-l1' x='380' y='476' direction='rtl' textAnchor='middle' fontWeight='600' fill={ink}>وسائل الزمن والمسافة والحجب المستخدمة للتعرض الخارجي لا تكفي لتقليل الجرعة الداخلية؛</text>
      <text data-claude-text-id='b-l2' x='380' y='493' direction='rtl' textAnchor='middle' fill={ink}>فالأولوية لمنع دخول المادة وتقييم المختص (المحور الرابع) [4]</text>
    </g>
  </svg>;
};
