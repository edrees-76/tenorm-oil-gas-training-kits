export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)', c1 = 'var(--cds-chart-categorical-1)', warn = 'var(--cds-chart-status-warning)';
  const xD = 408, xK = 40, W = 312, H = 60, xS = 236, WS = 288, HS = 80, bx = 380;
  const r1 = 116, r2 = 196, r3 = 276, r4 = 356, r5 = 456, r6 = 536;
  const box = (x, y, w, h) => <rect x={x} y={y} width={w} height={h} rx='8' fill='none' stroke={edge} strokeWidth='1.25'/>;
  return <svg viewBox='0 0 760 704' role='img' aria-label='الخلع عند الحاجز: ترتيب مقترح للتدريب' fontSize='11.5'>
    <defs><marker id='doff-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={edge}/></marker></defs>
    <text data-claude-text-id='title' x='380' y='26' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>الخلع عند الحاجز (اقتراح تدريبي): جهاز التنفس آخرًا</text>
    <g data-claude-anchor='zone-dirty'>
      <rect x='392' y='60' width='344' height='576' rx='8' fill={warn} fillOpacity='0.08' stroke='none'/>
      <text data-claude-text-id='zone-dirty-name' x='724' y='76' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>المنطقة القذرة</text>
      <text data-claude-text-id='zone-dirty-note' x='724' y='96' direction='rtl' textAnchor='start' fill={quiet}>الأغطية المتسخة لا تغادر هذه المنطقة</text>
      <text data-claude-text-id='zone-dirty-ref' direction='ltr' x='404' y='96' textAnchor='start' fill={quiet}>[8]</text>
    </g>
    <g data-claude-anchor='zone-clean'>
      <rect x='24' y='60' width='344' height='576' rx='8' fill={tint} stroke='none'/>
      <text data-claude-text-id='zone-clean-name' x='356' y='76' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>المنطقة النظيفة</text>
    </g>
    <g data-claude-anchor='barrier' stroke={edge} strokeWidth='4'>
      <line x1={bx} y1='60' x2={bx} y2={r4 - 8}/>
      <line x1={bx} y1={r4 + HS + 8} x2={bx} y2='636'/>
    </g>
    <text data-claude-text-id='barrier-name' x={bx} y='54' direction='rtl' textAnchor='middle' fontSize='11.5' fontWeight='600' fill={ink}>الحاجز</text>
    <g data-claude-anchor='connectors' fill='none' stroke={edge} strokeWidth='1.25'>
      <path d={`M564 ${r1 + H}V${r2}`} markerEnd='url(#doff-arrow)'/>
      <path d={`M564 ${r2 + H}V${r3}`} markerEnd='url(#doff-arrow)'/>
      <path d={`M460 ${r3 + H}V${r4}`} markerEnd='url(#doff-arrow)'/>
      <path d={`M300 ${r4 + HS}V${r5}`} markerEnd='url(#doff-arrow)'/>
      <path d={`M196 ${r5 + H}V${r6}`} markerEnd='url(#doff-arrow)'/>
    </g>
    <g data-claude-anchor='step-1'>
      {box(xD, r1, W, H)}
      <text data-claude-text-id='d1-name' x={xD + W - 14} y={r1 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>1. تنظيف السطح أو رشّ مثبّت</text>
      <text data-claude-text-id='d1-a' x={xD + W - 14} y={r1 + 44} direction='rtl' textAnchor='start' fill={ink}>إن طلب الإجراء، قبل خلع البدلة</text>
      <text data-claude-text-id='d1-ref' direction='ltr' x={xD + 12} y={r1 + 44} textAnchor='start' fill={quiet}>[9]</text>
    </g>
    <g data-claude-anchor='step-2'>
      {box(xD, r2, W, H)}
      <text data-claude-text-id='d2-name' x={xD + W - 14} y={r2 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>2. القفازات</text>
      <text data-claude-text-id='d2-a' x={xD + W - 14} y={r2 + 44} direction='rtl' textAnchor='start' fill={ink}>تُخلع بقلبها إلى الداخل</text>
      <text data-claude-text-id='d2-ref' direction='ltr' x={xD + 12} y={r2 + 44} textAnchor='start' fill={quiet}>[4]</text>
    </g>
    <g data-claude-anchor='step-3'>
      {box(xD, r3, W, H)}
      <text data-claude-text-id='d3-name' x={xD + W - 14} y={r3 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>3. البدلة</text>
      <text data-claude-text-id='d3-a' x={xD + W - 14} y={r3 + 44} direction='rtl' textAnchor='start' fill={ink}>دون لمس سطحها الخارجي؛ والمرمّى في الحاويات</text>
      <text data-claude-text-id='d3-ref' direction='ltr' x={xD + 12} y={r3 + 24} textAnchor='start' fill={quiet}>[9][52]</text>
    </g>
    <g data-claude-anchor='step-4'>
      {box(xS, r4, WS, HS)}
      <text data-claude-text-id='d4-name' x={xS + WS - 14} y={r4 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>4. الأحذية عند الحاجز، ثم العبور</text>
      <text data-claude-text-id='d4-a' x={xS + WS - 14} y={r4 + 44} direction='rtl' textAnchor='start' fill={ink}>جلوس؛ غطاء واحد ثم تمرير القدم؛ ثم الآخر</text>
      <text data-claude-text-id='d4-b' x={xS + WS - 14} y={r4 + 60} direction='rtl' textAnchor='start' fill={ink}>دون أن تلمس القدم الأرض القذرة</text>
      <text data-claude-text-id='d4-ref' direction='ltr' x={xS + 12} y={r4 + 24} textAnchor='start' fill={quiet}>[8]</text>
    </g>
    <g data-claude-anchor='step-5'>
      <rect x={xK} y={r5} width={W} height={H} rx='8' fill={c1} fillOpacity='0.12' stroke={c1} strokeWidth='2'/>
      <text data-claude-text-id='d5-name' x={xK + W - 14} y={r5 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>5. جهاز التنفس آخرًا</text>
      <text data-claude-text-id='d5-a' x={xK + W - 14} y={r5 + 44} direction='rtl' textAnchor='start' fill={ink}>في الجهة النظيفة، وفق التدريب والإجراء</text>
      <text data-claude-text-id='d5-ref' direction='ltr' x={xK + 12} y={r5 + 24} textAnchor='start' fill={quiet}>[26][44]</text>
    </g>
    <g data-claude-anchor='step-6'>
      {box(xK, r6, W, H)}
      <text data-claude-text-id='d6-name' x={xK + W - 14} y={r6 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>6. غسل اليدين والوجه</text>
      <text data-claude-text-id='d6-a' x={xK + W - 14} y={r6 + 44} direction='rtl' textAnchor='start' fill={ink}>ثم فحص الخروج</text>
      <text data-claude-text-id='d6-ref' direction='ltr' x={xK + 12} y={r6 + 44} textAnchor='start' fill={quiet}>[16][22]</text>
    </g>
    <g data-claude-anchor='note-band'>
      <rect x='24' y='648' width='712' height='48' rx='8' fill='none' stroke={edge} strokeWidth='1.25'/>
      <text data-claude-text-id='note-a' x='724' y='668' direction='rtl' textAnchor='start' fill={ink}>نزع جهاز التنفس آخرًا اقتراح تدريبي أكثر وقاية: يبقى الوجه مغطى بينما تُخلع القطع الملوثة.</text>
      <text data-claude-text-id='note-b' x='724' y='686' direction='rtl' textAnchor='start' fill={quiet}>المراجع لا تحدد موضعه؛ والترتيب كله اقتراح تدريبي، وإجراء الموقع هو المرجع.</text>
    </g>
  </svg>;
};
