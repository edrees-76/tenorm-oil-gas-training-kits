export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)', rule = 'var(--cds-chart-grid)';
  const c1 = 'var(--cds-chart-categorical-1)', c2 = 'var(--cds-chart-categorical-2)', c3 = 'var(--cds-chart-categorical-3)', c4 = 'var(--cds-chart-categorical-4)';
  const W = 170, y0 = 52, H = 268;
  const xA = 568, xB = 386, xC = 204, xD = 22;
  const card = (x, c) => <g><rect x={x} y={y0} width={W} height={H} rx='8' fill={c} fillOpacity='0.05' stroke={c} strokeWidth='1.25'/><rect x={x} y={y0} width={W} height='50' rx='8' fill={c} fillOpacity='0.16'/><line x1={x + 12} x2={x + W - 12} y1={y0 + 124} y2={y0 + 124} stroke={rule}/><line x1={x + 12} x2={x + W - 12} y1={y0 + 180} y2={y0 + 180} stroke={rule}/></g>;
  return <svg viewBox='0 0 760 432' role='img' aria-label='أربعة أجهزة لأربعة أسئلة' fontSize='11.5'>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>أربعة أجهزة لأربعة أسئلة</text>
    <g data-claude-anchor='card-dose-rate'>
      {card(xA, c1)}
      <text data-claude-text-id='a-name' x={xA + W / 2} y={y0 + 22} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>جهاز معدل الجرعة</text>
      <text data-claude-text-id='a-en' x={xA + W / 2} y={y0 + 40} textAnchor='middle' fill={quiet}>Dose rate meter</text>
      <text data-claude-text-id='a-q1' x={xA + W - 12} y={y0 + 72} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>ماذا يقيس؟</text>
      <text data-claude-text-id='a-q1-l1' x={xA + W - 12} y={y0 + 90} direction='rtl' textAnchor='start' fill={ink}>معدل كمية تشغيلية خارجية</text>
      <text data-claude-text-id='a-q1-l2' x={xA + W - 12} y={y0 + 108} direction='rtl' textAnchor='start' fill={ink}>في موضع القياس [2][27]</text>
      <text data-claude-text-id='a-q2' x={xA + W - 12} y={y0 + 146} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>بأي وحدة؟</text>
      <text data-claude-text-id='a-q2-l1' x={xA + W - 12} y={y0 + 166} direction='rtl' textAnchor='start' fill={ink}>µSv/h  [2]</text>
      <text data-claude-text-id='a-q3' x={xA + W - 12} y={y0 + 202} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>ما لا يخبرنا به</text>
      <text data-claude-text-id='a-q3-l1' x={xA + W - 12} y={y0 + 220} direction='rtl' textAnchor='start' fill={ink}>ليست جرعتي الشخصية [27]</text>
      <text data-claude-text-id='a-q3-l2' x={xA + W - 12} y={y0 + 238} direction='rtl' textAnchor='start' fill={ink}>ولا التلوث داخل المعدة</text>
      <text data-claude-text-id='a-q3-l3' x={xA + W - 12} y={y0 + 256} direction='rtl' textAnchor='start' fill={ink}>[3][6]</text>
    </g>
    <g data-claude-anchor='card-dosimeter'>
      {card(xB, c2)}
      <text data-claude-text-id='b-name' x={xB + W / 2} y={y0 + 22} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>مقياس الجرعة الشخصي</text>
      <text data-claude-text-id='b-en' x={xB + W / 2} y={y0 + 40} textAnchor='middle' fill={quiet}>Personal dosimeter</text>
      <text data-claude-text-id='b-q1' x={xB + W - 12} y={y0 + 72} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>ماذا يقيس؟</text>
      <text data-claude-text-id='b-q1-l1' x={xB + W - 12} y={y0 + 90} direction='rtl' textAnchor='start' fill={ink}>الجرعة الخارجية المتراكمة</text>
      <text data-claude-text-id='b-q1-l2' x={xB + W - 12} y={y0 + 108} direction='rtl' textAnchor='start' fill={ink}>خلال مدة الارتداء [1][10]</text>
      <text data-claude-text-id='b-q2' x={xB + W - 12} y={y0 + 146} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>بأي وحدة؟</text>
      <text data-claude-text-id='b-q2-l1' x={xB + W - 12} y={y0 + 166} direction='rtl' textAnchor='start' fill={ink}>µSv أو mSv لمدة التعرض [1]</text>
      <text data-claude-text-id='b-q3' x={xB + W - 12} y={y0 + 202} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>ما لا يخبرنا به</text>
      <text data-claude-text-id='b-q3-l1' x={xB + W - 12} y={y0 + 220} direction='rtl' textAnchor='start' fill={ink}>لا يحمي، ولا يقيس التلوث</text>
      <text data-claude-text-id='b-q3-l2' x={xB + W - 12} y={y0 + 238} direction='rtl' textAnchor='start' fill={quiet}>(توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='card-surface'>
      {card(xC, c3)}
      <text data-claude-text-id='c-name' x={xC + W / 2} y={y0 + 22} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>جهاز التلوث السطحي</text>
      <text data-claude-text-id='c-en' x={xC + W / 2} y={y0 + 40} textAnchor='middle' fill={quiet}>Surface contamination meter</text>
      <text data-claude-text-id='c-q1' x={xC + W - 12} y={y0 + 72} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>ماذا يقيس؟</text>
      <text data-claude-text-id='c-q1-l1' x={xC + W - 12} y={y0 + 90} direction='rtl' textAnchor='start' fill={ink}>المادة المشعة الموزعة</text>
      <text data-claude-text-id='c-q1-l2' x={xC + W - 12} y={y0 + 108} direction='rtl' textAnchor='start' fill={ink}>على سطح [1][17]</text>
      <text data-claude-text-id='c-q2' x={xC + W - 12} y={y0 + 146} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>بأي وحدة؟</text>
      <text data-claude-text-id='c-q2-l1' x={xC + W - 12} y={y0 + 166} direction='rtl' textAnchor='start' fill={ink}>عدّات في الثانية أو الدقيقة [1]</text>
      <text data-claude-text-id='c-q3' x={xC + W - 12} y={y0 + 202} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>ما لا يخبرنا به</text>
      <text data-claude-text-id='c-q3-l1' x={xC + W - 12} y={y0 + 220} direction='rtl' textAnchor='start' fill={ink}>العدّات لا تتحول بدقة</text>
      <text data-claude-text-id='c-q3-l2' x={xC + W - 12} y={y0 + 238} direction='rtl' textAnchor='start' fill={ink}>إلى نشاط لكل مساحة [11]</text>
      <text data-claude-text-id='c-q3-l3' x={xC + W - 12} y={y0 + 256} direction='rtl' textAnchor='start' fill={ink}>ولا يرى ما وراء الفولاذ [22]</text>
    </g>
    <g data-claude-anchor='card-air'>
      {card(xD, c4)}
      <text data-claude-text-id='d-name' x={xD + W / 2} y={y0 + 22} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>جهاز تلوث الهواء والغاز</text>
      <text data-claude-text-id='d-en' x={xD + W / 2} y={y0 + 40} textAnchor='middle' fill={quiet}>Airborne / gas monitor</text>
      <text data-claude-text-id='d-q1' x={xD + W - 12} y={y0 + 72} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>ماذا يقيس؟</text>
      <text data-claude-text-id='d-q1-l1' x={xD + W - 12} y={y0 + 90} direction='rtl' textAnchor='start' fill={ink}>مادة عالقة في الهواء</text>
      <text data-claude-text-id='d-q1-l2' x={xD + W - 12} y={y0 + 108} direction='rtl' textAnchor='start' fill={ink}>أو تركيز الرادون [1]</text>
      <text data-claude-text-id='d-q2' x={xD + W - 12} y={y0 + 146} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>بأي وحدة؟</text>
      <text data-claude-text-id='d-q2-l1' x={xD + W - 12} y={y0 + 166} direction='rtl' textAnchor='start' fill={ink}>يقيّمها المختص غالبًا</text>
      <text data-claude-text-id='d-q3' x={xD + W - 12} y={y0 + 202} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>ما لا يخبرنا به</text>
      <text data-claude-text-id='d-q3-l1' x={xD + W - 12} y={y0 + 220} direction='rtl' textAnchor='start' fill={ink}>المرشح السلبي يُقيَّم</text>
      <text data-claude-text-id='d-q3-l2' x={xD + W - 12} y={y0 + 238} direction='rtl' textAnchor='start' fill={ink}>بأثر رجعي فقط [28]</text>
      <text data-claude-text-id='d-q3-l3' x={xD + W - 12} y={y0 + 256} direction='rtl' textAnchor='start' fill={ink}>ونادر الاستعمال [12]</text>
    </g>
    <g data-claude-anchor='bottom-band'>
      <rect x='22' y='336' width='716' height='72' rx='8' fill={tint} stroke={edge} strokeWidth='1'/>
      <text data-claude-text-id='band-l1' x='722' y='364' direction='rtl' textAnchor='start' fontSize='12.5' fontWeight='600' fill={ink}>لا جهاز واحد يكشف كل أنواع الإشعاع وطاقاته؛ نختار الجهاز المناسب للمهمة [26]</text>
      <text data-claude-text-id='band-l2' x='722' y='388' direction='rtl' textAnchor='start' fontSize='12.5' fill={ink}>القراءة مؤشر لا حكم، والتفسير النهائي للمختص (توضيح تدريبي)</text>
    </g>
  </svg>;
};
