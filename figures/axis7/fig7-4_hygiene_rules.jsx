export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)', stop = 'var(--cds-chart-status-critical)', c1 = 'var(--cds-chart-categorical-1)';
  const W = 221, H = 136, xR = 515, xM = 270, xL = 25, rowA = 52, rowB = 204;
  const card = (x, y) => <rect x={x} y={y} width={W} height={H} rx='8' fill='none' stroke={edge} strokeWidth='1.25'/>;
  const ring = (cx, cy, bad) => <g fill='none' strokeWidth='2.5'><circle cx={cx} cy={cy} r='24' stroke={bad ? stop : c1}/>{bad ? <line x1={cx - 17} y1={cy - 17} x2={cx + 17} y2={cy + 17} stroke={stop}/> : null}</g>;
  const drop = (cx, cy, s) => <path d={`M${cx} ${cy - 14 * s}C${cx + 10 * s} ${cy - 2 * s} ${cx + 10 * s} ${cy + 12 * s} ${cx} ${cy + 12 * s}C${cx - 10 * s} ${cy + 12 * s} ${cx - 10 * s} ${cy - 2 * s} ${cx} ${cy - 14 * s}Z`} fill={c1} fillOpacity='0.3' stroke={c1} strokeWidth='1.25'/>;
  const mid = x => x + W / 2;
  return <svg viewBox='0 0 760 420' role='img' aria-label='ست قواعد للنظافة في منطقة العمل' fontSize='11.5'>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>ست قواعد للنظافة في منطقة العمل</text>
    <g data-claude-anchor='rule-eat'>
      {card(xR, rowA)}
      <g stroke={edge} strokeWidth='1.5' fill='none'><path d={`M${mid(xR) - 7} ${rowA + 31}V${rowA + 57}M${mid(xR) - 11} ${rowA + 31}V${rowA + 39}M${mid(xR) - 3} ${rowA + 31}V${rowA + 39}M${mid(xR) - 11} ${rowA + 39}H${mid(xR) - 3}M${mid(xR) + 7} ${rowA + 31}V${rowA + 57}`}/></g>
      {ring(mid(xR), rowA + 44, true)}
      <text data-claude-text-id='eat' x={mid(xR)} y={rowA + 96} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>لا آكل في منطقة العمل</text>
      <text data-claude-text-id='eat-ref' x={mid(xR)} y={rowA + 118} textAnchor='middle' fill={quiet}>[5][6]</text>
    </g>
    <g data-claude-anchor='rule-drink'>
      {card(xM, rowA)}
      <path d={`M${mid(xM) - 9} ${rowA + 33}H${mid(xM) + 9}L${mid(xM) + 7} ${rowA + 56}H${mid(xM) - 7}Z`} fill='none' stroke={edge} strokeWidth='1.5'/>
      {ring(mid(xM), rowA + 44, true)}
      <text data-claude-text-id='drink' x={mid(xM)} y={rowA + 96} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>لا أشرب في منطقة العمل</text>
      <text data-claude-text-id='drink-ref' x={mid(xM)} y={rowA + 118} textAnchor='middle' fill={quiet}>[5][6]</text>
    </g>
    <g data-claude-anchor='rule-smoke'>
      {card(xL, rowA)}
      <rect x={mid(xL) - 15} y={rowA + 41} width='30' height='6' rx='1' fill='none' stroke={edge} strokeWidth='1.5'/>
      {ring(mid(xL), rowA + 44, true)}
      <text data-claude-text-id='smoke' x={mid(xL)} y={rowA + 96} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>لا أدخن ولا أمضغ</text>
      <text data-claude-text-id='smoke-ref' x={mid(xL)} y={rowA + 118} textAnchor='middle' fill={quiet}>[5][6]</text>
    </g>
    <g data-claude-anchor='rule-face'>
      {card(xR, rowB)}
      <g fill='none' stroke={edge} strokeWidth='1.5'><circle cx={mid(xR)} cy={rowB + 44} r='12'/></g>
      <circle cx={mid(xR) - 4} cy={rowB + 41} r='1.6' fill={edge}/>
      <circle cx={mid(xR) + 4} cy={rowB + 41} r='1.6' fill={edge}/>
      {ring(mid(xR), rowB + 44, true)}
      <text data-claude-text-id='face' x={mid(xR)} y={rowB + 96} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>لا أنقل المادة إلى وجهي</text>
      <text data-claude-text-id='face-ref' x={mid(xR)} y={rowB + 118} direction='rtl' textAnchor='middle' fill={quiet}>لا تجميل ولا لعق ملصقات [6]</text>
    </g>
    <g data-claude-anchor='rule-wash'>
      {card(xM, rowB)}
      {drop(mid(xM), rowB + 46, 1)}
      {ring(mid(xM), rowB + 44, false)}
      <text data-claude-text-id='wash' x={mid(xM)} y={rowB + 96} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>أغتسل بالماء والصابون</text>
      <text data-claude-text-id='wash-ref' x={mid(xM)} y={rowB + 118} direction='rtl' textAnchor='middle' fill={quiet}>بعد العمل وقبل الأكل [5]</text>
    </g>
    <g data-claude-anchor='rule-wet'>
      {card(xL, rowB)}
      {drop(mid(xL) - 9, rowB + 40, 0.55)}
      {drop(mid(xL) + 9, rowB + 40, 0.55)}
      {drop(mid(xL), rowB + 54, 0.55)}
      {ring(mid(xL), rowB + 44, false)}
      <text data-claude-text-id='wet' x={mid(xL)} y={rowB + 96} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>أرطّب بدل الكنس الجاف</text>
      <text data-claude-text-id='wet-ref' x={mid(xL)} y={rowB + 118} direction='rtl' textAnchor='middle' fill={quiet}>حيثما أمكن [4][7]</text>
    </g>
    <g data-claude-anchor='together-band'>
      <rect x='25' y='356' width='710' height='40' rx='8' fill={tint} stroke={edge} strokeWidth='1.25'/>
      <text data-claude-text-id='together' x='380' y='381' direction='rtl' textAnchor='middle' fill={ink}>النظافة جزء من إجراءات تعمل معًا: التقييم والحدود والترطيب والمعدات [7] (توضيح تدريبي)</text>
    </g>
  </svg>;
};
