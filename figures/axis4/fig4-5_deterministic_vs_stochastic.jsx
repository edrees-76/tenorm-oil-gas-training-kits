export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)';
  const cD = 'var(--cds-chart-categorical-4)', cS = 'var(--cds-chart-categorical-5)';
  const cell = (x, y0, w, h, c, op) => <rect x={x} y={y0} width={w} height={h} rx='8' fill={c} fillOpacity={op} stroke={c} strokeWidth='1.25'/>;
  const lab = (y0, h) => <rect x='620' y={y0} width='116' height={h} rx='8' fill='var(--cds-chart-reference-tint)' stroke={edge} strokeWidth='1'/>;
  const r1 = 100, r2 = 152, r3 = 214, r4 = 276, r5 = 338;
  const xd = 590, xs = 292;
  return <svg viewBox='0 0 760 534' role='img' aria-label='نوعان من الآثار الصحية: حتمي وعشوائي' fontSize='12'>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>نوعان من الآثار الصحية</text>
    <g data-claude-anchor='col-deterministic'>
      {cell(322, 52, 282, 40, cD, 0.16)}
      <text data-claude-text-id='head-det' x='463' y='77' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>حتمي (Deterministic)</text>
      {cell(322, r1, 282, 44, cD, 0.06)}
      {cell(322, r2, 282, 54, cD, 0.06)}
      {cell(322, r3, 282, 54, cD, 0.06)}
      {cell(322, r4, 282, 54, cD, 0.06)}
      {cell(322, r5, 282, 88, cD, 0.06)}
      <text data-claude-text-id='d1' x={xd} y={r1 + 26} direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>الشدة [10]</text>
      <text data-claude-text-id='d2' x={xd} y={r2 + 31} direction='rtl' textAnchor='start' fill={ink}>نعم: دونها لا أثر سريري ملحوظ [10]</text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='d3a' x={xd} y={r3 + 22}>تلف أنسجة، مرض إشعاعي بعد</tspan>
        <tspan data-claude-text-id='d3b' x={xd} y={r3 + 39}>جرعات عالية [8][16]</tspan>
      </text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='d4a' x={xd} y={r4 + 22}>حوادث ومصادر عالية النشاط</tspan>
        <tspan data-claude-text-id='d4b' x={xd} y={r4 + 39}>ونحوها [8]</tspan>
      </text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='d5a' x={xd} y={r5 + 22}>لم تُسجَّل في أعمال NORM النفطية ضمن</tspan>
        <tspan data-claude-text-id='d5b' x={xd} y={r5 + 39}>السيناريوهات التي تناولها المرجع، لانخفاض</tspan>
        <tspan data-claude-text-id='d5c' x={xd} y={r5 + 56}>الوفرة والامتصاص الذاتي [8]؛ ولا يغني ذلك</tspan>
        <tspan data-claude-text-id='d5d' x={xd} y={r5 + 73}>عن تقييم كل مهمة (توضيح تدريبي)</tspan>
      </text>
    </g>
    <g data-claude-anchor='col-stochastic'>
      {cell(24, 52, 282, 40, cS, 0.16)}
      <text data-claude-text-id='head-sto' x='165' y='77' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>عشوائي (Stochastic)</text>
      {cell(24, r1, 282, 44, cS, 0.06)}
      {cell(24, r2, 282, 54, cS, 0.06)}
      {cell(24, r3, 282, 54, cS, 0.06)}
      {cell(24, r4, 282, 54, cS, 0.06)}
      {cell(24, r5, 282, 88, cS, 0.06)}
      <text data-claude-text-id='s1' x={xs} y={r1 + 26} direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>الاحتمال لا الشدة [9]</text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='s2a' x={xs} y={r2 + 22}>قد لا توجد؛ شكل العلاقة</tspan>
        <tspan data-claude-text-id='s2b' x={xs} y={r2 + 39}>غير مؤكد [16]</tspan>
      </text>
      <text data-claude-text-id='s3' x={xs} y={r3 + 31} direction='rtl' textAnchor='start' fill={ink}>سرطان؛ أثر وراثي [8]</text>
      <text data-claude-text-id='s4' x={xs} y={r4 + 31} direction='rtl' textAnchor='start' fill={ink}>تعرض منخفض المستوى طويل الأمد [8]</text>
      <text data-claude-text-id='s5' x={xs} y={r5 + 48} direction='rtl' textAnchor='start' fill={ink}>هذا هو موضوع الوقاية في NORM‏ [9]</text>
    </g>
    <g data-claude-anchor='row-labels'>
      {lab(r1, 44)}{lab(r2, 54)}{lab(r3, 54)}{lab(r4, 54)}{lab(r5, 88)}
      <text direction='rtl' textAnchor='middle' fontSize='12.5' fontWeight='600' fill={ink}>
        <tspan data-claude-text-id='row-grows-a' x='678' y={r1 + 18}>ما الذي يزيد</tspan>
        <tspan data-claude-text-id='row-grows-b' x='678' y={r1 + 34}>بالجرعة؟</tspan>
      </text>
      <text data-claude-text-id='row-threshold' x='678' y={r2 + 31} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>العتبة</text>
      <text data-claude-text-id='row-examples' x='678' y={r3 + 31} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>أمثلة</text>
      <text data-claude-text-id='row-when' x='678' y={r4 + 31} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>متى يرتبط؟</text>
      <text data-claude-text-id='row-norm' x='678' y={r5 + 48} direction='rtl' textAnchor='middle' fontSize='12' fontWeight='600' fill={ink}>في NORM النفط</text>
    </g>
    <g data-claude-anchor='band'>
      <rect x='24' y='446' width='712' height='64' rx='8' fill='var(--cds-chart-reference-tint)' stroke={edge} strokeWidth='1'/>
      <text data-claude-text-id='band-l1' x='722' y='472' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>والعبارة عن الحتمي لا تغني عن تقييم كل مهمة (توضيح تدريبي، غير مأخوذ من الملفات).</text>
      <text data-claude-text-id='band-l2' x='722' y='494' direction='rtl' textAnchor='start' fontSize='13' fill={ink}>LNT افتراض محافظ للوقاية لا إثبات لأثر كل جرعة صغيرة [16][24].</text>
    </g>
  </svg>;
};
