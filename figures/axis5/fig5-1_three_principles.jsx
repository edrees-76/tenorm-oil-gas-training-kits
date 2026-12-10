export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)';
  const c1 = 'var(--cds-chart-categorical-1)', c2 = 'var(--cds-chart-categorical-2)', c3 = 'var(--cds-chart-categorical-3)';
  const W = 220, y0 = 52, H = 236;
  const xJ = 520, xO = 270, xL = 20;
  const box = (x, c) => <rect x={x} y={y0} width={W} height={H} rx='8' fill={c} fillOpacity='0.06' stroke={c} strokeWidth='1.25'/>;
  const head = (x, c) => <rect x={x} y={y0} width={W} height='48' rx='8' fill={c} fillOpacity='0.16'/>;
  const rule = (x) => <line x1={x + 12} x2={x + W - 12} y1={y0 + 142} y2={y0 + 142} stroke={edge} strokeDasharray='3 3'/>;
  return <svg viewBox='0 0 760 412' role='img' aria-label='المبادئ الثلاثة للوقاية من الإشعاع' fontSize='12'>
    <defs><marker id='p3-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={edge}/></marker></defs>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>المبادئ الثلاثة للوقاية من الإشعاع</text>
    <g data-claude-anchor='connectors' fill='none' stroke={edge} strokeWidth='1.5'>
      <path d={`M${xJ - 2} 170H${xO + W + 3}`} markerEnd='url(#p3-arrow)'/>
      <path d={`M${xO - 2} 170H${xL + W + 3}`} markerEnd='url(#p3-arrow)'/>
    </g>
    <g data-claude-anchor='justification'>
      {box(xJ, c1)}{head(xJ, c1)}{rule(xJ)}
      <text data-claude-text-id='j-name' x={xJ + W / 2} y={y0 + 22} direction='rtl' textAnchor='middle' fontSize='14' fontWeight='600' fill={ink}>التبرير</text>
      <text data-claude-text-id='j-en' x={xJ + W / 2} y={y0 + 39} textAnchor='middle' fill={quiet}>Justification</text>
      <text data-claude-text-id='j-l1' x={xJ + W - 12} y={y0 + 72} direction='rtl' textAnchor='start' fill={ink}>أي قرار يغيّر وضع التعرض ينبغي</text>
      <text data-claude-text-id='j-l2' x={xJ + W - 12} y={y0 + 90} direction='rtl' textAnchor='start' fill={ink}>أن يحقق خيرًا أكثر من الضرر [9]</text>
      <text data-claude-text-id='j-field' x={xJ + W - 12} y={y0 + 164} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>في الميدان</text>
      <text data-claude-text-id='j-f1' x={xJ + W - 12} y={y0 + 184} direction='rtl' textAnchor='start' fill={quiet}>الفتح والتنظيف يتمّان بعد تقييم</text>
      <text data-claude-text-id='j-f2' x={xJ + W - 12} y={y0 + 201} direction='rtl' textAnchor='start' fill={quiet}>لا بالعادة</text>
    </g>
    <g data-claude-anchor='optimization'>
      {box(xO, c2)}{head(xO, c2)}{rule(xO)}
      <text data-claude-text-id='o-name' x={xO + W / 2} y={y0 + 22} direction='rtl' textAnchor='middle' fontSize='14' fontWeight='600' fill={ink}>التحسين</text>
      <text data-claude-text-id='o-en' x={xO + W / 2} y={y0 + 39} textAnchor='middle' fill={quiet}>Optimization / ALARA</text>
      <text data-claude-text-id='o-l1' x={xO + W - 12} y={y0 + 72} direction='rtl' textAnchor='start' fill={ink}>إبقاء احتمال التعرض وعدد المعرَّضين</text>
      <text data-claude-text-id='o-l2' x={xO + W - 12} y={y0 + 90} direction='rtl' textAnchor='start' fill={ink}>ومقدار الجرعة أدنى ما يمكن عمليًا،</text>
      <text data-claude-text-id='o-l3' x={xO + W - 12} y={y0 + 108} direction='rtl' textAnchor='start' fill={ink}>مع مراعاة العوامل الاقتصادية</text>
      <text data-claude-text-id='o-l4' x={xO + W - 12} y={y0 + 126} direction='rtl' textAnchor='start' fill={ink}>والمجتمعية [9][1]</text>
      <text data-claude-text-id='o-field' x={xO + W - 12} y={y0 + 164} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>في الميدان</text>
      <text data-claude-text-id='o-f1' x={xO + W - 12} y={y0 + 184} direction='rtl' textAnchor='start' fill={quiet}>كم أبقى؟ كم شخصًا يلزم؟</text>
      <text data-claude-text-id='o-f2' x={xO + W - 12} y={y0 + 201} direction='rtl' textAnchor='start' fill={quiet}>ما الذي قد يزيد التعرض</text>
      <text data-claude-text-id='o-f3' x={xO + W - 12} y={y0 + 218} direction='rtl' textAnchor='start' fill={quiet}>على المتوقع؟</text>
    </g>
    <g data-claude-anchor='dose-limitation'>
      {box(xL, c3)}{head(xL, c3)}{rule(xL)}
      <text data-claude-text-id='l-name' x={xL + W / 2} y={y0 + 22} direction='rtl' textAnchor='middle' fontSize='14' fontWeight='600' fill={ink}>تحديد الجرعة</text>
      <text data-claude-text-id='l-en' x={xL + W / 2} y={y0 + 39} textAnchor='middle' fill={quiet}>Dose limitation</text>
      <text data-claude-text-id='l-l1' x={xL + W - 12} y={y0 + 72} direction='rtl' textAnchor='start' fill={ink}>الجرعات الفردية تخضع لحدود الجرعة.</text>
      <text data-claude-text-id='l-l2' x={xL + W - 12} y={y0 + 90} direction='rtl' textAnchor='start' fill={ink}>(الأرقام في المحور الرابع.) [1][34]</text>
      <text data-claude-text-id='l-field' x={xL + W - 12} y={y0 + 164} direction='rtl' textAnchor='start' fontWeight='600' fill={quiet}>في الميدان</text>
      <text data-claude-text-id='l-f1' x={xL + W - 12} y={y0 + 184} direction='rtl' textAnchor='start' fill={quiet}>الحد سقف؛ لا نعامله على أنه هدف</text>
      <text data-claude-text-id='l-f2' x={xL + W - 12} y={y0 + 201} direction='rtl' textAnchor='start' fill={quiet}>ولا خط بين «آمن» و«غير آمن»</text>
    </g>
    <g data-claude-anchor='side-justified'>
      <rect x={xO} y='300' width={xJ + W - xO} height='36' rx='8' fill={tint} stroke={edge} strokeWidth='1'/>
      <text data-claude-text-id='side-justified' x={(xO + xJ + W) / 2} y='323' direction='rtl' textAnchor='middle' fill={ink}>التحسين يُطبَّق على ما حُكم بأنه مبرَّر [9]</text>
    </g>
    <g data-claude-anchor='bottom-note'>
      <rect x='20' y='350' width='720' height='46' rx='8' fill='none' stroke={edge} strokeWidth='1.25'/>
      <text data-claude-text-id='bottom-l1' x='380' y='371' direction='rtl' textAnchor='middle' fontWeight='600' fill={ink}>المبادئ توجّه الإجراء ولا تحلّ محله؛ وتقييم المهمة والمسؤول المخوّل يحددان ما يُنفَّذ</text>
      <text data-claude-text-id='bottom-l2' x='380' y='388' direction='rtl' textAnchor='middle' fill={quiet}>(توضيح تدريبي)</text>
    </g>
  </svg>;
};
