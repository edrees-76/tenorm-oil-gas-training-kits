export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)';
  const cE = 'var(--cds-chart-categorical-1)', cC = 'var(--cds-chart-categorical-3)';
  const cell = (x, y0, w, h, c, op) => <rect x={x} y={y0} width={w} height={h} rx='8' fill={c} fillOpacity={op} stroke={c} strokeWidth='1.25'/>;
  const lab = (y0, h) => <rect x='620' y={y0} width='116' height={h} rx='8' fill='var(--cds-chart-reference-tint)' stroke={edge} strokeWidth='1'/>;
  const r1 = 100, r2 = 162, r3 = 224, r4 = 303, r5 = 382;
  const xe = 590, xc = 292;
  return <svg viewBox='0 0 760 617' role='img' aria-label='التعرض للإشعاع ليس هو التلوث' fontSize='12'>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>التعرض للإشعاع ليس هو التلوث</text>
    <g data-claude-anchor='col-exposure'>
      {cell(322, 52, 282, 40, cE, 0.16)}
      <text data-claude-text-id='head-exposure' x='463' y='77' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>التعرض الخارجي (Irradiation)</text>
      {cell(322, r1, 282, 54, cE, 0.06)}
      {cell(322, r2, 282, 54, cE, 0.06)}
      {cell(322, r3, 282, 71, cE, 0.06)}
      {cell(322, r4, 282, 71, cE, 0.06)}
      {cell(322, r5, 282, 88, cE, 0.06)}
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='e1a' x={xe} y={r1 + 22}>إشعاع: جسيمات أو طاقة صادرة</tspan>
        <tspan data-claude-text-id='e1b' x={xe} y={r1 + 39}>عن مادة مشعة [2]</tspan>
      </text>
      <text data-claude-text-id='e2a' x={xe} y={r2 + 31} direction='rtl' textAnchor='start' fill={ink}>خارج الجسم [1]</text>
      <text direction='rtl' textAnchor='start' fill={quiet}>
        <tspan data-claude-text-id='e3a' x={xe} y={r3 + 22}>(توضيح تدريبي، غير مأخوذ من الملفات:</tspan>
        <tspan data-claude-text-id='e3b' x={xe} y={r3 + 39}>لا يجعل الجسم مشعًّا ويتوقف بالابتعاد</tspan>
        <tspan data-claude-text-id='e3c' x={xe} y={r3 + 56}>أو الحجب)</tspan>
      </text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='e4a' x={xe} y={r4 + 30}>ينخفض معدل الجرعة عادةً</tspan>
        <tspan data-claude-text-id='e4b' x={xe} y={r4 + 47}>بالابتعاد [1]</tspan>
      </text>
      <text data-claude-text-id='e5a' x={xe} y={r5 + 48} direction='rtl' textAnchor='start' fill={ink}>الزمن والمسافة والحجب [37]</text>
    </g>
    <g data-claude-anchor='col-contamination'>
      {cell(24, 52, 282, 40, cC, 0.16)}
      <text data-claude-text-id='head-contamination' x='165' y='77' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>التلوث (Contamination)</text>
      {cell(24, r1, 282, 54, cC, 0.06)}
      {cell(24, r2, 282, 54, cC, 0.06)}
      {cell(24, r3, 282, 71, cC, 0.06)}
      {cell(24, r4, 282, 71, cC, 0.06)}
      {cell(24, r5, 282, 88, cC, 0.06)}
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='c1a' x={xc} y={r1 + 22}>مادة مشعة في مكان لا نريدها فيه:</tspan>
        <tspan data-claude-text-id='c1b' x={xc} y={r1 + 39}>غبار أو سائل أو غاز [2]</tspan>
      </text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='c2a' x={xc} y={r2 + 22}>على الأسطح أو اليدين أو الملابس،</tspan>
        <tspan data-claude-text-id='c2b' x={xc} y={r2 + 39}>أو داخل الجسم إن دخلت [2][1]</tspan>
      </text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='c3a' x={xc} y={r3 + 30}>قد ينتشر «بسرعة وسهولة» إذا خرج</tspan>
        <tspan data-claude-text-id='c3b' x={xc} y={r3 + 47}>من احتوائه [2]</tspan>
      </text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='c4a' x={xc} y={r4 + 22}>خارج الجسم: «إزعاج أكثر منه خطر»</tspan>
        <tspan data-claude-text-id='c4b' x={xc} y={r4 + 39}>ويجب تحديده وتنظيفه؛ داخل الجسم:</tspan>
        <tspan data-claude-text-id='c4c' x={xc} y={r4 + 56}>الخطر أكبر بكثير [2]</tspan>
      </text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='c5a' x={xc} y={r5 + 22}>إبقاء المادة في مكان معروف؛ وبعد الدخول</tspan>
        <tspan data-claude-text-id='c5b' x={xc} y={r5 + 39}>لا تكفي وسائل الزمن والمسافة والحجب لتقليل</tspan>
        <tspan data-claude-text-id='c5c' x={xc} y={r5 + 56}>الجرعة الداخلية [2]؛ فالأولوية لمنع الدخول</tspan>
        <tspan data-claude-text-id='c5d' x={xc} y={r5 + 73}>وتقييم المختص (توضيح تدريبي)</tspan>
      </text>
    </g>
    <g data-claude-anchor='row-labels'>
      {lab(r1, 54)}{lab(r2, 54)}{lab(r3, 71)}{lab(r4, 71)}{lab(r5, 88)}
      <text data-claude-text-id='row-what' x='678' y={r1 + 31} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>ما هو؟</text>
      <text data-claude-text-id='row-where' x='678' y={r2 + 31} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>أين المصدر؟</text>
      <text data-claude-text-id='row-moves' x='678' y={r3 + 40} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>هل ينتقل؟</text>
      <text data-claude-text-id='row-effect' x='678' y={r4 + 40} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>الأثر</text>
      <text data-claude-text-id='row-helps' x='678' y={r5 + 48} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>ما يفيد</text>
    </g>
    <g data-claude-anchor='examples'>
      <rect x='24' y='486' width='712' height='80' rx='8' fill='none' stroke={edge} strokeWidth='1' strokeDasharray='4 3'/>
      <text data-claude-text-id='ex-head' x='722' y='509' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={quiet}>مثالان (توضيح تدريبي، غير مأخوذ من الملفات):</text>
      <text data-claude-text-id='ex-1' x='722' y='531' direction='rtl' textAnchor='start' fill={ink}>«وقفتُ قرب معدة تُصدر جاما» ← تعرض خارجي.</text>
      <text data-claude-text-id='ex-2' x='722' y='552' direction='rtl' textAnchor='start' fill={ink}>«لمستُ حمأة ثم لمستُ وجهي» ← تلوث ينقل المادة إلى الوجه.</text>
    </g>
    <text data-claude-text-id='note' x='736' y='595' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>ويمكن أن يجتمعا. وقراءة الجهاز من الخارج لا تعني أن الداخل نظيف [23].</text>
  </svg>;
};
