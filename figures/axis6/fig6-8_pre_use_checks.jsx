export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)', rule = 'var(--cds-chart-grid)';
  const c1 = 'var(--cds-chart-categorical-1)';
  const xr = 690, rowH = 62, y0 = 52;
  const ry = i => y0 + i * rowH;
  const row = i => <g><rect x='22' y={ry(i)} width='716' height={rowH - 8} rx='8' fill='none' stroke={edge} strokeWidth='1'/><circle cx='712' cy={ry(i) + 27} r='14' fill={c1} fillOpacity='0.14' stroke={c1} strokeWidth='1.5'/><rect x='36' y={ry(i) + 17} width='20' height='20' rx='4' fill='none' stroke={edge} strokeWidth='1.25'/></g>;
  return <svg viewBox='0 0 760 444' role='img' aria-label='قبل أن تقرأ: افحص جهازك' fontSize='11.5'>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>قبل أن تقرأ: افحص جهازك</text>
    <g data-claude-anchor='item-battery'>
      {row(0)}
      <text data-claude-text-id='n1' x='712' y={ry(0) + 32} textAnchor='middle' fontWeight='600' fill={ink}>1</text>
      <text data-claude-text-id='i1-h' x={xr} y={ry(0) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>البطارية</text>
      <text data-claude-text-id='i1-l' x={xr} y={ry(0) + 42} direction='rtl' textAnchor='start' fill={ink}>تُختبر عند كل تشغيل للجهاز وبانتظام أثناء استعماله [7]</text>
    </g>
    <g data-claude-anchor='item-response'>
      {row(1)}
      <text data-claude-text-id='n2' x='712' y={ry(1) + 32} textAnchor='middle' fontWeight='600' fill={ink}>2</text>
      <text data-claude-text-id='i2-h' x={xr} y={ry(1) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>الاستجابة المألوفة</text>
      <text data-claude-text-id='i2-l' x={xr} y={ry(1) + 42} direction='rtl' textAnchor='start' fill={ink}>قرب مصدر اختبار منخفض النشاط، أو في موضع معروف قرب مصدر مغلق محجوب [7]</text>
    </g>
    <g data-claude-anchor='item-probe'>
      {row(2)}
      <text data-claude-text-id='n3' x='712' y={ry(2) + 32} textAnchor='middle' fontWeight='600' fill={ink}>3</text>
      <text data-claude-text-id='i3-h' x={xr} y={ry(2) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>المجس والنافذة</text>
      <text data-claude-text-id='i3-l' x={xr} y={ry(2) + 42} direction='rtl' textAnchor='start' fill={ink}>بعض مجسات التلوث غير متينة، ونوافذ كواشف بيتا رقيقة سهلة التلف [7][12]</text>
    </g>
    <g data-claude-anchor='item-calibration'>
      {row(3)}
      <text data-claude-text-id='n4' x='712' y={ry(3) + 32} textAnchor='middle' fontWeight='600' fill={ink}>4</text>
      <text data-claude-text-id='i4-h' x={xr} y={ry(3) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>المعايرة</text>
      <text data-claude-text-id='i4-l' x={xr} y={ry(3) + 42} direction='rtl' textAnchor='start' fill={ink}>يُختبر الجهاز على فترات تحددها الجهة المنظمة، مع شهادة؛ ويُستعمل ضمن فترة المعايرة [7][15]</text>
    </g>
    <g data-claude-anchor='item-classification'>
      {row(4)}
      <text data-claude-text-id='n5' x='712' y={ry(4) + 32} textAnchor='middle' fontWeight='600' fill={ink}>5</text>
      <text data-claude-text-id='i5-h' x={xr} y={ry(4) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>التصنيف للمكان</text>
      <text data-claude-text-id='i5-l' x={xr} y={ry(4) + 42} direction='rtl' textAnchor='start' fill={ink}>في الأجواء القابلة للاشتعال: جهاز آمن جوهريًا أو مضاد للانفجار، أو إجراءات؛ وقد يلزم إذن عمل ساخن [11][16]</text>
    </g>
    <g data-claude-anchor='bottom-band'>
      <rect x='22' y={ry(5) + 4} width='716' height='68' rx='8' fill={tint} stroke={c1} strokeWidth='1.5'/>
      <text data-claude-text-id='band-l1' x='722' y={ry(5) + 30} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>إذا فشل أي بند: لا تستعمل الجهاز، وأبلّغ</text>
      <text data-claude-text-id='band-l2' x='722' y={ry(5) + 54} direction='rtl' textAnchor='start' fill={ink}>لا أعاير الجهاز ولا أضبطه بنفسي (توضيح تدريبي)</text>
    </g>
  </svg>;
};
