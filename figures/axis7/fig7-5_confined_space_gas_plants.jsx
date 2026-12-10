export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', warn = 'var(--cds-chart-status-warning)', c1 = 'var(--cds-chart-categorical-1)';
  const bx = 208, W = 528, H = 56, step = 76, y0 = 64, xr = 720;
  const by = n => y0 + step * n;
  const box = (n, dashed) => <rect x={bx} y={by(n)} width={W} height={H} rx='8' fill={n === 0 ? c1 : 'none'} fillOpacity={n === 0 ? 0.12 : 1} stroke={n === 0 ? c1 : edge} strokeWidth={n === 0 ? 2 : 1.25} strokeDasharray={dashed ? '6 4' : 'none'}/>;
  const links = [0, 1, 2, 3, 4, 5];
  return <svg viewBox='0 0 760 632' role='img' aria-label='قبل دخول وعاء في محطة غاز: التقييم الكامل أولًا، والرادون ليس أهم خطر' fontSize='11.5'>
    <defs><marker id='entry-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={edge}/></marker></defs>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>قبل دخول وعاء في محطة غاز: التقييم الكامل أولًا، والرادون ليس أهم خطر</text>
    <g data-claude-anchor='connectors' fill='none' stroke={edge} strokeWidth='1.25'>{links.map(n => <path key={n} d={`M${bx + W / 2} ${by(n) + H + 2}V${by(n + 1) - 2}`} markerEnd='url(#entry-arrow)'/>)}</g>
    <g data-claude-anchor='step-assess'>
      {box(0, false)}
      <text data-claude-text-id='s1-name' x={xr} y={by(0) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>1. تقييم المخاطر الكامل [9]</text>
      <text data-claude-text-id='s1-line' x={xr} y={by(0) + 42} direction='rtl' textAnchor='start' fill={ink}>NORM جزء منه، والرادون ليس أهم خطر؛ وتُستكمل كل فحوص الوقاية الأخرى [9]</text>
    </g>
    <g data-claude-anchor='step-drain'>
      {box(1, false)}
      <text data-claude-text-id='s2-name' x={xr} y={by(1) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>2. تفريغ الوعاء [9]</text>
      <text data-claude-text-id='s2-line' x={xr} y={by(1) + 42} direction='rtl' textAnchor='start' fill={ink}>قبل الدخول، في محطات الغاز</text>
    </g>
    <g data-claude-anchor='step-ventilate'>
      {box(2, false)}
      <text data-claude-text-id='s3-name' x={xr} y={by(2) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>3. تهوية قسرية قد تلزم أربع ساعات على الأقل [9]</text>
      <text data-claude-text-id='s3-line' x={xr} y={by(2) + 42} direction='rtl' textAnchor='start' fill={ink}>تطرد الرادون المحبوس وتتيح تحلل نواتجه قصيرة العمر [9]</text>
    </g>
    <g data-claude-anchor='step-site-plan'>
      {box(3, true)}
      <text data-claude-text-id='s4-name' x={xr} y={by(3) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>4. خطة الدخول وفحوص الجو والتصريح</text>
      <text data-claude-text-id='s4-line' x={xr} y={by(3) + 42} direction='rtl' textAnchor='start' fill={quiet}>من إجراءات الموقع (توضيح تدريبي)؛ مع لوائح الأماكن المحصورة [9]</text>
    </g>
    <g data-claude-anchor='step-protect'>
      {box(4, false)}
      <text data-claude-text-id='s5-name' x={xr} y={by(4) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>5. حماية العاملين [5]</text>
      <text data-claude-text-id='s5-line' x={xr} y={by(4) + 42} direction='rtl' textAnchor='start' fill={ink}>مسؤول سلامة إشعاعية، تدريب، تسجيل الجرعة، معدات وقاية، لا أكل، الأساسيون فقط</text>
    </g>
    <g data-claude-anchor='step-enter'>
      {box(5, true)}
      <text data-claude-text-id='s6-name' x={xr} y={by(5) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>6. الدخول ضمن الخطة</text>
      <text data-claude-text-id='s6-line' x={xr} y={by(5) + 42} direction='rtl' textAnchor='start' fill={quiet}>أتوقف وأبلّغ إذا تغيّر شيء (توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='step-exit'>
      {box(6, false)}
      <text data-claude-text-id='s7-name' x={xr} y={by(6) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>7. فحص كل شخص ومعدة عند الخروج [9]</text>
      <text data-claude-text-id='s7-line' x={xr} y={by(6) + 42} direction='rtl' textAnchor='start' fill={ink}>ومن وُجد ملوّثًا يُعزل ويُنظَّف [9]</text>
    </g>
    <g data-claude-anchor='gas-plants-only'>
      <path d={`M${bx - 6} ${by(1)}H${bx - 14}V${by(2) + H}H${bx - 6}`} fill='none' stroke={warn} strokeWidth='2'/>
      <rect x='24' y={by(1)} width='162' height={step + H} rx='8' fill={warn} fillOpacity='0.14' stroke={warn} strokeWidth='1.5'/>
      <path d={`M186 ${by(1) + (step + H) / 2}H${bx - 14}`} fill='none' stroke={warn} strokeWidth='2'/>
      <text data-claude-text-id='g1' x='176' y={by(1) + 20} direction='rtl' textAnchor='start' fontSize='12.5' fontWeight='600' fill={ink}>في محطات الغاز فقط</text>
      <text data-claude-text-id='g2' x='176' y={by(1) + 38} direction='rtl' textAnchor='start' fill={ink}>خاصة البروبان والميثان</text>
      <text data-claude-text-id='g3' x='176' y={by(1) + 54} direction='rtl' textAnchor='start' fill={ink}>وبصيغة «قد يلزم»</text>
      <text data-claude-text-id='g4' x='176' y={by(1) + 70} direction='rtl' textAnchor='start' fill={ink}>ضمن التقييم الكامل [9]</text>
      <text data-claude-text-id='g5' x='176' y={by(1) + 88} direction='rtl' textAnchor='start' fill={quiet}>وخارجها يحدد التقييم</text>
      <text data-claude-text-id='g6' x='176' y={by(1) + 104} direction='rtl' textAnchor='start' fill={quiet}>المعتمد ما يلزم</text>
      <text data-claude-text-id='g7' x='176' y={by(1) + 120} direction='rtl' textAnchor='start' fill={quiet}>(توضيح تدريبي)</text>
    </g>
    <text data-claude-text-id='dashed-note' x={xr} y={by(6) + H + 28} direction='rtl' textAnchor='start' fill={quiet}>الإطار المتقطع (4 و6): ترتيب تدريبي من إجراءات الموقع، لا من IOGP</text>
  </svg>;
};
