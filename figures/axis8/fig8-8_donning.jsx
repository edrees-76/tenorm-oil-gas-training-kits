export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', warn = 'var(--cds-chart-status-warning)', tint = 'var(--cds-chart-reference-tint)';
  const W = 224, H = 96, xA = 504, xB = 264, xC = 24, rowA = 96, rowB = 240;
  const card = (x, y) => <rect x={x} y={y} width={W} height={H} rx='8' fill='none' stroke={edge} strokeWidth='1.25'/>;
  const tx = x => x + W - 14;
  return <svg viewBox='0 0 760 420' role='img' aria-label='اللبس: ترتيب مقترح للتدريب في ست خطوات' fontSize='11.5'>
    <defs><marker id='don-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={edge}/></marker></defs>
    <text data-claude-text-id='title' x='380' y='28' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>اللبس: ترتيب مقترح للتدريب في ست خطوات</text>
    <g data-claude-anchor='suggestion-band'>
      <rect x='24' y='42' width='712' height='34' rx='8' fill={warn} fillOpacity='0.15' stroke={warn} strokeWidth='1.25'/>
      <text data-claude-text-id='suggestion' x='380' y='64' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>اقتراح تدريبي: إجراء موقعك هو المرجع</text>
    </g>
    <g data-claude-anchor='connectors' fill='none' stroke={edge} strokeWidth='1.25'>
      <path d={`M${xA} ${rowA + H / 2}H${xB + W}`} markerEnd='url(#don-arrow)'/>
      <path d={`M${xB} ${rowA + H / 2}H${xC + W}`} markerEnd='url(#don-arrow)'/>
      <path d={`M${xC + W / 2} ${rowA + H}V${rowA + H + 24}H${xA + W / 2}V${rowB}`} markerEnd='url(#don-arrow)'/>
      <path d={`M${xA} ${rowB + H / 2}H${xB + W}`} markerEnd='url(#don-arrow)'/>
      <path d={`M${xB} ${rowB + H / 2}H${xC + W}`} markerEnd='url(#don-arrow)'/>
    </g>
    <g data-claude-anchor='step-1'>
      {card(xA, rowA)}
      <text data-claude-text-id='s1-name' x={tx(xA)} y={rowA + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>1. التصريح والمعدات</text>
      <text data-claude-text-id='s1-a' x={tx(xA)} y={rowA + 44} direction='rtl' textAnchor='start' fill={ink}>تصريح ومعدات محددة؛ فحص بصري؛</text>
      <text data-claude-text-id='s1-b' x={tx(xA)} y={rowA + 60} direction='rtl' textAnchor='start' fill={ink}>تضميد الجروح بضماد مانع للماء</text>
      <text data-claude-text-id='s1-ref' direction='ltr' x={xA + 12} y={rowA + 84} textAnchor='start' fill={quiet}>[2][26][28]</text>
    </g>
    <g data-claude-anchor='step-2'>
      {card(xB, rowA)}
      <text data-claude-text-id='s2-name' x={tx(xB)} y={rowA + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>2. الأحذية أو أغطيتها</text>
      <text data-claude-text-id='s2-a' x={tx(xB)} y={rowA + 44} direction='rtl' textAnchor='start' fill={ink}>تُلبس قبل عبور الحاجز</text>
      <text data-claude-text-id='s2-ref' direction='ltr' x={xB + 12} y={rowA + 84} textAnchor='start' fill={quiet}>[8]</text>
    </g>
    <g data-claude-anchor='step-3'>
      {card(xC, rowA)}
      <text data-claude-text-id='s3-name' x={tx(xC)} y={rowA + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>3. البدلة</text>
      <text data-claude-text-id='s3-a' x={tx(xC)} y={rowA + 44} direction='rtl' textAnchor='start' fill={ink}>وأطراف البنطال فوق ساق الجزمة</text>
      <text data-claude-text-id='s3-ref' direction='ltr' x={xC + 12} y={rowA + 84} textAnchor='start' fill={quiet}>[4]</text>
    </g>
    <g data-claude-anchor='step-4'>
      {card(xA, rowB)}
      <text data-claude-text-id='s4-name' x={tx(xA)} y={rowB + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>4. جهاز التنفس</text>
      <text data-claude-text-id='s4-a' x={tx(xA)} y={rowB + 44} direction='rtl' textAnchor='start' fill={ink}>وفق التدريب؛ مع فحص المستعمل</text>
      <text data-claude-text-id='s4-ref' direction='ltr' x={xA + 12} y={rowB + 84} textAnchor='start' fill={quiet}>[26]</text>
    </g>
    <g data-claude-anchor='step-5'>
      {card(xB, rowB)}
      <text data-claude-text-id='s5-name' x={tx(xB)} y={rowB + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>5. القفازات</text>
      <text data-claude-text-id='s5-a' x={tx(xB)} y={rowB + 44} direction='rtl' textAnchor='start' fill={ink}>وإغلاق المعصم بكمّ أو شريط</text>
      <text data-claude-text-id='s5-ref' direction='ltr' x={xB + 12} y={rowB + 84} textAnchor='start' fill={quiet}>[3]</text>
    </g>
    <g data-claude-anchor='step-6'>
      {card(xC, rowB)}
      <text data-claude-text-id='s6-name' x={tx(xC)} y={rowB + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>6. تحقق من زميل</text>
      <text data-claude-text-id='s6-a' x={tx(xC)} y={rowB + 44} direction='rtl' textAnchor='start' fill={ink}>نظرة ثانية قبل الدخول</text>
      <text data-claude-text-id='s6-b' x={tx(xC)} y={rowB + 60} direction='rtl' textAnchor='start' fill={quiet}>(توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='note-band'>
      <rect x='24' y='356' width='712' height='40' rx='8' fill={tint} stroke={edge} strokeWidth='1.25'/>
      <text data-claude-text-id='note' x='380' y='380' direction='rtl' textAnchor='middle' fill={ink}>الترتيب اقتراح تدريبي، غير مأخوذ من الملفات؛ والمراجع تسند العناصر لا الترتيب</text>
    </g>
  </svg>;
};
