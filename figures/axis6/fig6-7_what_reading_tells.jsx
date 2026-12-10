export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)';
  const c1 = 'var(--cds-chart-categorical-1)', c2 = 'var(--cds-chart-categorical-2)', c3 = 'var(--cds-chart-categorical-3)';
  const PW = 350, y0 = 52, PH = 168, xR = 388, xLp = 22;
  const cw = 160, cy = 280, ch = 64;
  const cx = i => 726 - (i + 1) * cw - i * 17.33;
  const cause = (i, dashed) => <rect x={cx(i)} y={cy} width={cw} height={ch} rx='8' fill='none' stroke={c3} strokeWidth='1.25' strokeDasharray={dashed ? '5 4' : 'none'}/>;
  return <svg viewBox='0 0 760 488' role='img' aria-label='القراءة مؤشر لا حكم' fontSize='11.5'>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>القراءة مؤشر لا حكم</text>
    <g data-claude-anchor='panel-tells'>
      <rect x={xR} y={y0} width={PW} height={PH} rx='8' fill={c1} fillOpacity='0.06' stroke={c1} strokeWidth='1.25'/>
      <text data-claude-text-id='t-head' x={xR + PW - 14} y={y0 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>ما تخبرنا به القراءة</text>
      <text data-claude-text-id='t-l1' x={xR + PW - 14} y={y0 + 52} direction='rtl' textAnchor='start' fill={ink}>• معدل الجرعة الخارجي عند نقطة القياس [2]</text>
      <text data-claude-text-id='t-l2' x={xR + PW - 14} y={y0 + 78} direction='rtl' textAnchor='start' fill={ink}>• ارتفاعًا عن الخلفية يستدعي التحقق [4][9][12]</text>
      <text data-claude-text-id='t-l3' x={xR + PW - 14} y={y0 + 104} direction='rtl' textAnchor='start' fill={ink}>• مؤشرًا على الحاجة إلى تدابير وقاية</text>
      <text data-claude-text-id='t-l3b' x={xR + PW - 24} y={y0 + 122} direction='rtl' textAnchor='start' fill={ink}>وإلى تحقق بأخذ العينات (قياسات بيتا) [22]</text>
    </g>
    <g data-claude-anchor='panel-does-not-tell'>
      <rect x={xLp} y={y0} width={PW} height={PH} rx='8' fill={c2} fillOpacity='0.06' stroke={c2} strokeWidth='1.25'/>
      <text data-claude-text-id='n-head' x={xLp + PW - 14} y={y0 + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>ما لا تخبرنا به</text>
      <text data-claude-text-id='n-l1' x={xLp + PW - 14} y={y0 + 52} direction='rtl' textAnchor='start' fill={ink}>• ليست جرعتي الشخصية [27]</text>
      <text data-claude-text-id='n-l2' x={xLp + PW - 14} y={y0 + 74} direction='rtl' textAnchor='start' fill={ink}>• لا تحدد التلوث داخل المعدة [3][6]</text>
      <text data-claude-text-id='n-l3' x={xLp + PW - 14} y={y0 + 96} direction='rtl' textAnchor='start' fill={ink}>• العدّات لا تتحول بدقة إلى نشاط لكل مساحة [11]</text>
      <text data-claude-text-id='n-l4' x={xLp + PW - 14} y={y0 + 118} direction='rtl' textAnchor='start' fill={ink}>• لا تحدد تركيز النشاط في المادة؛ ذلك للمختبر [8]</text>
      <text data-claude-text-id='n-l5' x={xLp + PW - 14} y={y0 + 140} direction='rtl' textAnchor='start' fill={ink}>• لا تقرر الإفراج ولا التنظيف (توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='zero-box'>
      <rect x='22' y='236' width='716' height='124' rx='8' fill='none' stroke={edge} strokeWidth='1'/>
      <text data-claude-text-id='z-head' x='722' y='262' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>لماذا قد يقرأ الجهاز صفرًا مع وجود إشعاع؟</text>
      {cause(0, false)}{cause(1, false)}{cause(2, false)}{cause(3, true)}
      <text data-claude-text-id='z1-a' x={cx(0) + cw - 12} y={cy + 26} direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>كفاءة كشف ضعيفة</text>
      <text data-claude-text-id='z1-b' x={cx(0) + cw - 12} y={cy + 46} direction='rtl' textAnchor='start' fill={ink}>عند طاقة الإشعاع [1][6]</text>
      <text data-claude-text-id='z2-a' x={cx(1) + cw - 12} y={cy + 26} direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>حجب</text>
      <text data-claude-text-id='z2-b' x={cx(1) + cw - 12} y={cy + 46} direction='rtl' textAnchor='start' fill={ink}>جدار، قشرة، زيت [6][3]</text>
      <text data-claude-text-id='z3-a' x={cx(2) + cw - 12} y={cy + 26} direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>تحميل زائد</text>
      <text data-claude-text-id='z3-b' x={cx(2) + cw - 12} y={cy + 46} direction='rtl' textAnchor='start' fill={ink}>تجاوز أقصى النطاق [2][14]</text>
      <text data-claude-text-id='z4-a' x={cx(3) + cw - 12} y={cy + 26} direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>جهاز غير سليم</text>
      <text data-claude-text-id='z4-b' x={cx(3) + cw - 12} y={cy + 46} direction='rtl' textAnchor='start' fill={quiet}>(توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='bottom-bands'>
      <rect x='22' y='376' width='716' height='60' rx='8' fill={tint} stroke={edge} strokeWidth='1'/>
      <text data-claude-text-id='b1-l1' x='722' y='400' direction='rtl' textAnchor='start' fontSize='12.5' fontWeight='600' fill={ink}>ضعف الخلفية أو أكثر: مؤشر يستدعي التحقق والإبلاغ، لا حدّ ثابت (توضيح تدريبي)</text>
      <text data-claude-text-id='b1-l2' x='722' y='422' direction='rtl' textAnchor='start' fill={ink}>وتذكر IOGP أن الجهة المنظمة تطلب غالبًا تحليلًا مخبريًا [12]</text>
      <rect x='22' y='444' width='716' height='36' rx='8' fill='none' stroke={c3} strokeWidth='1.5'/>
      <text data-claude-text-id='b2' x='380' y='467' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>الصفر لا يعني نظيفًا</text>
    </g>
  </svg>;
};
