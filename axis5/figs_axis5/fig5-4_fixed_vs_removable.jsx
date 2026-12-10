export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)';
  const cF = 'var(--cds-chart-categorical-1)', cR = 'var(--cds-chart-categorical-3)';
  const xF = 392, xR = 20, W = 348, pY = 120, pH = 120;
  const fixedDot = (cx) => <circle cx={cx} cy='90' r='5' fill={cF} fillOpacity='0.8'/>;
  const looseDot = (cx, cy) => <circle cx={cx} cy={cy} r='5' fill={cR} fillOpacity='0.8'/>;
  return <svg viewBox='0 0 760 360' role='img' aria-label='تلوث ثابت أم قابل للإزالة؟' fontSize='12'>
    <defs><marker id='fr-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={edge}/></marker></defs>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>تلوث ثابت أم قابل للإزالة؟</text>
    <g data-claude-anchor='surface'>
      <rect x='20' y='80' width='720' height='24' rx='4' fill={edge} fillOpacity='0.22' stroke={edge} strokeWidth='1'/>
      {fixedDot(470)}{fixedDot(520)}{fixedDot(575)}{fixedDot(630)}{fixedDot(690)}
      {looseDot(80, 73)}{looseDot(150, 73)}{looseDot(230, 73)}{looseDot(300, 73)}
      <g fill='none' stroke={edge} strokeWidth='1.25'>
        <path d='M86 66L112 50' markerEnd='url(#fr-arrow)'/>
        <path d='M236 66L262 50' markerEnd='url(#fr-arrow)'/>
      </g>
    </g>
    <g data-claude-anchor='fixed'>
      <rect x={xF} y={pY} width={W} height={pH} rx='8' fill={cF} fillOpacity='0.08' stroke={cF} strokeWidth='1.25'/>
      <text data-claude-text-id='f-name' x={xF + W - 14} y={pY + 26} direction='rtl' textAnchor='start' fontSize='14' fontWeight='600' fill={ink}>تلوث ثابت</text>
      <text data-claude-text-id='f-l1' x={xF + W - 14} y={pY + 52} direction='rtl' textAnchor='start' fill={ink}>أصبح كله أو بعضه غير قابل للإزالة من السطح؛</text>
      <text data-claude-text-id='f-l2' x={xF + W - 14} y={pY + 70} direction='rtl' textAnchor='start' fill={ink}>لم يعد خطر تلوث بل خطر إشعاع؛</text>
      <text data-claude-text-id='f-l3' x={xF + W - 14} y={pY + 88} direction='rtl' textAnchor='start' fill={ink}>الحدود تُعبَّر بمعدل جرعة [4]</text>
    </g>
    <g data-claude-anchor='removable'>
      <rect x={xR} y={pY} width={W} height={pH} rx='8' fill={cR} fillOpacity='0.08' stroke={cR} strokeWidth='1.25'/>
      <text data-claude-text-id='r-name' x={xR + W - 14} y={pY + 26} direction='rtl' textAnchor='start' fontSize='14' fontWeight='600' fill={ink}>تلوث قابل للإزالة</text>
      <text data-claude-text-id='r-l1' x={xR + W - 14} y={pY + 52} direction='rtl' textAnchor='start' fill={ink}>غير ثابت؛ حدوده تُعبَّر بالنشاط لكل وحدة مساحة [4]</text>
      <text data-claude-text-id='r-l2' x={xR + W - 14} y={pY + 70} direction='rtl' textAnchor='start' fill={quiet}>يمكن أن ينتقل باليد والأداة والملابس</text>
      <text data-claude-text-id='r-l3' x={xR + W - 14} y={pY + 88} direction='rtl' textAnchor='start' fill={quiet}>(توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='who-decides'>
      <rect x='20' y='256' width='720' height='90' rx='8' fill={tint} stroke={edge} strokeWidth='1'/>
      <text data-claude-text-id='w-name' x='726' y='280' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>من يحدد؟ وما الحذر؟</text>
      <text data-claude-text-id='w-l1' x='726' y='302' direction='rtl' textAnchor='start' fill={ink}>المختص يحدد بالقياس ولا نحكم بالنظر (توضيح تدريبي)؛</text>
      <text data-claude-text-id='w-l2' x='726' y='320' direction='rtl' textAnchor='start' fill={ink}>تنظيف الأسطح، خاصة بتقنيات كاشطة جافة، قد يولّد مادة محمولة بالهواء [23]؛</text>
      <text data-claude-text-id='w-l3' x='726' y='338' direction='rtl' textAnchor='start' fontWeight='600' fill={ink}>لا كشط قبل التقييم (توضيح تدريبي)</text>
    </g>
  </svg>;
};
