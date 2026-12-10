export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)', warn = 'var(--cds-chart-status-warning)', c1 = 'var(--cds-chart-categorical-1)';
  const bx = 262, by = 64, bx2 = 736, by2 = 344, gapA = 184, gapB = 244;
  const marks = [[420, by], [600, by], [bx2, 150], [bx2, 270], [600, by2], [420, by2], [bx, 110], [bx, 300]];
  const blade = (cx, cy, r, a) => { const t1 = (a - 30) * Math.PI / 180, t2 = (a + 30) * Math.PI / 180, ri = r * 0.3; return `M${cx + ri * Math.cos(t1)} ${cy + ri * Math.sin(t1)}L${cx + r * Math.cos(t1)} ${cy + r * Math.sin(t1)}A${r} ${r} 0 0 1 ${cx + r * Math.cos(t2)} ${cy + r * Math.sin(t2)}L${cx + ri * Math.cos(t2)} ${cy + ri * Math.sin(t2)}A${ri} ${ri} 0 0 0 ${cx + ri * Math.cos(t1)} ${cy + ri * Math.sin(t1)}Z`; };
  const sign = (cx, cy) => <g key={`${cx}-${cy}`}><rect x={cx - 11} y={cy - 11} width='22' height='22' rx='3' fill={warn} fillOpacity='0.9' stroke={ink} strokeWidth='1'/><path d={blade(cx, cy, 8.5, 270)} fill={ink}/><path d={blade(cx, cy, 8.5, 30)} fill={ink}/><path d={blade(cx, cy, 8.5, 150)} fill={ink}/><circle cx={cx} cy={cy} r='1.6' fill={ink}/></g>;
  return <svg viewBox='0 0 760 424' role='img' aria-label='منطقة العمل: حدود بعلامات تحذير ونقطة واحدة للدخول والخروج' fontSize='11.5'>
    <defs><marker id='area-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={edge}/></marker></defs>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>منطقة العمل: حدود بعلامات تحذير ونقطة واحدة للدخول والخروج</text>
    <g data-claude-anchor='boundary'>
      <path d={`M${bx} ${gapA}V${by}H${bx2}V${by2}H${bx}V${gapB}`} fill='none' stroke={warn} strokeWidth='2' strokeDasharray='9 6'/>
      {marks.map(p => sign(p.at(0), p.at(1)))}
      <text data-claude-text-id='boundary-name' x='720' y='94' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>حدود منطقة العمل بعلامات تحذير [1]</text>
      <text data-claude-text-id='boundary-note' x='720' y='112' direction='rtl' textAnchor='start' fill={quiet}>يحددها المختص بحسب الموقع (توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='sign-key'>
      {sign(416, 104)}
      <text data-claude-text-id='sign-key-1' x='398' y='100' direction='rtl' textAnchor='start' fill={ink}>لافتة تحذير</text>
      <text data-claude-text-id='sign-key-2' x='398' y='118' direction='rtl' textAnchor='start' fill={quiet}>(انظر الشكل 7-2)</text>
    </g>
    <g data-claude-anchor='ground-cover'>
      <rect x='440' y='136' width='272' height='164' rx='8' fill={tint} stroke={edge} strokeWidth='1' strokeDasharray='4 3'/>
      <text data-claude-text-id='cover-name' x='700' y='288' direction='rtl' textAnchor='start' fill={ink}>غطاء أرضي تحت المعدة [4]</text>
    </g>
    <g data-claude-anchor='equipment'>
      <rect x='490' y='168' width='170' height='76' rx='8' fill='none' stroke={edge} strokeWidth='1.5'/>
      <text data-claude-text-id='equipment-name' x='575' y='211' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>المعدة المفتوحة</text>
    </g>
    <g data-claude-anchor='essential-only'>
      <text data-claude-text-id='essential' x='426' y='200' direction='rtl' textAnchor='start' fill={ink}>يدخل الأساسيون فقط [4]</text>
    </g>
    <g data-claude-anchor='waste-containers'>
      <rect x='282' y='256' width='30' height='28' rx='4' fill='none' stroke={edge} strokeWidth='1.25'/>
      <rect x='320' y='256' width='30' height='28' rx='4' fill='none' stroke={edge} strokeWidth='1.25'/>
      <text data-claude-text-id='containers-1' x='426' y='266' direction='rtl' textAnchor='start' fill={ink}>حاويات النفايات</text>
      <text data-claude-text-id='containers-2' x='426' y='284' direction='rtl' textAnchor='start' fill={ink}>عند المخرج [4]</text>
    </g>
    <g data-claude-anchor='entry-exit'>
      <path d={`M${bx + 2} ${(gapA + gapB) / 2}H240`} fill='none' stroke={edge} strokeWidth='1.25' markerEnd='url(#area-arrow)'/>
      <text data-claude-text-id='entry-1' x='238' y='120' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>نقطة واحدة للدخول</text>
      <text data-claude-text-id='entry-2' x='238' y='140' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>والخروج والفحص [13]</text>
    </g>
    <g data-claude-anchor='exit-checks'>
      <rect x='24' y='160' width='214' height='104' rx='8' fill={c1} fillOpacity='0.12' stroke={c1} strokeWidth='2'/>
      <text data-claude-text-id='exit-name' x='226' y='184' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>قبل المغادرة</text>
      <text data-claude-text-id='exit-1' x='226' y='206' direction='rtl' textAnchor='start' fill={ink}>نزع الملابس الواقية [10]</text>
      <text data-claude-text-id='exit-2' x='226' y='226' direction='rtl' textAnchor='start' fill={ink}>فحص الأشخاص والأدوات [10]</text>
      <text data-claude-text-id='exit-3' x='226' y='246' direction='rtl' textAnchor='start' fill={ink}>الغسل الجيد [10]</text>
    </g>
    <path d='M131 266V286' fill='none' stroke={edge} strokeWidth='1.25' markerEnd='url(#area-arrow)'/>
    <g data-claude-anchor='clean-area'>
      <rect x='24' y='288' width='214' height='56' rx='8' fill='none' stroke={edge} strokeWidth='1.25'/>
      <text data-claude-text-id='clean-name' x='226' y='311' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>منطقة نظيفة واستراحة</text>
      <text data-claude-text-id='clean-note' x='226' y='331' direction='rtl' textAnchor='start' fill={quiet}>خارج الحدود (ترتيب تدريبي)</text>
    </g>
    <g data-claude-anchor='no-scale-band'>
      <rect x='24' y='360' width='712' height='40' rx='8' fill={tint} stroke={edge} strokeWidth='1.25'/>
      <text data-claude-text-id='no-scale' x='380' y='385' direction='rtl' textAnchor='middle' fill={ink}>الرسم بلا مقياس ولا يحدد مسافة؛ الحدود يحددها المختص بحسب الموقع (توضيح تدريبي)</text>
    </g>
  </svg>;
};
