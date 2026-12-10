export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)';
  const c1 = 'var(--cds-chart-categorical-1)', c2 = 'var(--cds-chart-categorical-2)';
  const xL = 352, W = 386, xr = xL + W - 14, H = 58, g = 16;
  const yS = [56, 130, 204, 318, 392, 466];
  const box = (y, h, strong) => <rect x={xL} y={y} width={W} height={h} rx='8' fill={strong ? c1 : 'none'} fillOpacity={strong ? 0.1 : 1} stroke={strong ? c1 : edge} strokeWidth={strong ? 1.75 : 1.25}/>;
  return <svg viewBox='0 0 760 600' role='img' aria-label='كيف آخذ قراءة؟ الخلفية أولًا ثم المعدة' fontSize='11.5'>
    <defs><marker id='seq-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={edge}/></marker></defs>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>كيف آخذ قراءة؟ الخلفية أولًا ثم المعدة</text>
    <g data-claude-anchor='connectors' fill='none' stroke={edge} strokeWidth='1.25'>
      <path d={`M${xL + W / 2} ${yS.at(0) + H}V${yS.at(1) - 2}`} markerEnd='url(#seq-arrow)'/>
      <path d={`M${xL + W / 2} ${yS.at(1) + H}V${yS.at(2) - 2}`} markerEnd='url(#seq-arrow)'/>
      <path d={`M${xL + W / 2} ${yS.at(2) + 98}V${yS.at(3) - 2}`} markerEnd='url(#seq-arrow)'/>
      <path d={`M${xL + W / 2} ${yS.at(3) + H}V${yS.at(4) - 2}`} markerEnd='url(#seq-arrow)'/>
      <path d={`M${xL + W / 2} ${yS.at(4) + H}V${yS.at(5) - 2}`} markerEnd='url(#seq-arrow)'/>
    </g>
    <g data-claude-anchor='step-1'>
      {box(yS.at(0), H, false)}
      <text data-claude-text-id='s1-head' x={xr} y={yS.at(0) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>1. افحص الجهاز</text>
      <text data-claude-text-id='s1-l1' x={xr} y={yS.at(0) + 44} direction='rtl' textAnchor='start' fill={ink}>البطارية، الاستجابة المألوفة، المجس، المعايرة، التصنيف للمكان [7][16]</text>
    </g>
    <g data-claude-anchor='step-2'>
      {box(yS.at(1), H, false)}
      <text data-claude-text-id='s2-head' x={xr} y={yS.at(1) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>2. اقرأ الخلفية</text>
      <text data-claude-text-id='s2-l1' x={xr} y={yS.at(1) + 44} direction='rtl' textAnchor='start' fill={ink}>في مكان مناسب؛ تتغير بالمكان، ورقمها في المرجع مثال لا حدّ [11][4]</text>
    </g>
    <g data-claude-anchor='step-3'>
      {box(yS.at(2), 98, true)}
      <text data-claude-text-id='s3-head' x={xr} y={yS.at(2) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>3. اقرأ المعدة (بحسب IOGP) [3][4]</text>
      <text data-claude-text-id='s3-a' x={xr} y={yS.at(2) + 46} direction='rtl' textAnchor='start' fill={ink}>(أ) للكشف عن القشور والرواسب: قرب محيط المعدة العاملة</text>
      <text data-claude-text-id='s3-b' x={xr} y={yS.at(2) + 66} direction='rtl' textAnchor='start' fill={ink}>(ب) لتقدير جرعة العامل مسبقًا: على بعد متر وارتفاع متر</text>
      <text data-claude-text-id='s3-b2' x={xr} y={yS.at(2) + 86} direction='rtl' textAnchor='start' fill={quiet}>يجري التقدير المختص أو المسؤول المخوّل، لا العامل (توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='step-4'>
      {box(yS.at(3), H, false)}
      <text data-claude-text-id='s4-head' x={xr} y={yS.at(3) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>4. دع القراءة تستقر</text>
      <text data-claude-text-id='s4-l1' x={xr} y={yS.at(3) + 44} direction='rtl' textAnchor='start' fill={ink}>عند تغيّر المعدل يُؤخذ متوسط لفترة مناسبة [20]</text>
    </g>
    <g data-claude-anchor='step-5'>
      {box(yS.at(4), H, false)}
      <text data-claude-text-id='s5-head' x={xr} y={yS.at(4) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>5. سجّل</text>
      <text data-claude-text-id='s5-l1' x={xr} y={yS.at(4) + 44} direction='rtl' textAnchor='start' fill={ink}>القراءتين مع المكان والجهاز والوقت (توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='step-6'>
      {box(yS.at(5), 78, false)}
      <text data-claude-text-id='s6-head' x={xr} y={yS.at(5) + 22} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>6. قارن وبلّغ</text>
      <text data-claude-text-id='s6-l1' x={xr} y={yS.at(5) + 44} direction='rtl' textAnchor='start' fill={ink}>قارن بالخلفية: الارتفاع عنها مؤشر يستدعي التحقق [4][12]</text>
      <text data-claude-text-id='s6-l2' x={xr} y={yS.at(5) + 64} direction='rtl' textAnchor='start' fill={quiet}>مؤشر لا حدّ؛ الصفر لا يعني نظيفًا؛ التفسير للمختص (توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='sketch'>
      <rect x='22' y='56' width='310' height='248' rx='8' fill='none' stroke={edge} strokeWidth='1'/>
      <text data-claude-text-id='sk-title' x='318' y='78' direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>موضعا القياس في الخطوة 3 (بلا مقياس رسم)</text>
      <rect x='190' y='120' width='120' height='120' rx='26' fill={c2} fillOpacity='0.12' stroke={c2} strokeWidth='1.5'/>
      <text data-claude-text-id='sk-vessel' x='250' y='184' direction='rtl' textAnchor='middle' fill={ink}>معدة عاملة</text>
      <line x1='22' x2='332' y1='272' y2='272' stroke={edge} strokeWidth='1'/>
      <circle cx='172' cy='176' r='7' fill={c1}/>
      <text data-claude-text-id='sk-a' x='166' y='160' direction='rtl' textAnchor='start' fill={ink}>(أ) قرب المحيط</text>
      <circle cx='60' cy='176' r='7' fill='none' stroke={c1} strokeWidth='2'/>
      <path d='M68 196H186' fill='none' stroke={edge} strokeDasharray='4 3' markerEnd='url(#seq-arrow)' markerStart='url(#seq-arrow)'/>
      <text data-claude-text-id='sk-meter' x='128' y='214' textAnchor='middle' fill={quiet}>متر</text>
      <path d='M44 184V266' fill='none' stroke={edge} strokeDasharray='4 3' markerEnd='url(#seq-arrow)' markerStart='url(#seq-arrow)'/>
      <text data-claude-text-id='sk-height' x='52' y='240' direction='rtl' textAnchor='end' fill={quiet}>ارتفاع متر</text>
      <text data-claude-text-id='sk-b' x='176' y='136' direction='rtl' textAnchor='start' fill={ink}>(ب) لتقدير جرعة العامل</text>
      <text data-claude-text-id='sk-note' x='318' y='292' direction='rtl' textAnchor='start' fill={quiet}>المواضع الفعلية يحددها إجراء الموقع (توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='side-notes'>
      <rect x='22' y='318' width='310' height='226' rx='8' fill={tint} stroke={edge} strokeWidth='1'/>
      <text data-claude-text-id='sn-h1' x='318' y='342' direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>معدة عاملة</text>
      <text data-claude-text-id='sn-l1' x='318' y='362' direction='rtl' textAnchor='start' fill={ink}>لا يُكشف من الخارج إلا جاما التي تفلت</text>
      <text data-claude-text-id='sn-l2' x='318' y='380' direction='rtl' textAnchor='start' fill={ink}>من جدار الفولاذ [5]؛ وPb-210 لا يُكشف</text>
      <text data-claude-text-id='sn-l3' x='318' y='398' direction='rtl' textAnchor='start' fill={ink}>بمسح خارجي [5]</text>
      <text data-claude-text-id='sn-h2' x='318' y='430' direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>معدة مفتوحة (بعد التقييم)</text>
      <text data-claude-text-id='sn-l4' x='318' y='450' direction='rtl' textAnchor='start' fill={ink}>ينبغي جهاز معدل جرعة وجهاز تلوث سطحي</text>
      <text data-claude-text-id='sn-l5' x='318' y='468' direction='rtl' textAnchor='start' fill={ink}>للأسطح الداخلية [4]؛ وحيث توجد القشور</text>
      <text data-claude-text-id='sn-l6' x='318' y='486' direction='rtl' textAnchor='start' fill={ink}>يرفع الفتح معدلات الجرعة [29]</text>
      <text data-claude-text-id='sn-l7' x='318' y='518' direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>لا تفتح ولا تنظّف قبل التقييم</text>
    </g>
  </svg>;
};
