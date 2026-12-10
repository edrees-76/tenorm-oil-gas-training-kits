export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)', rule = 'var(--cds-chart-grid)', c1 = 'var(--cds-chart-categorical-1)';
  const W = 221, y0 = 72, H = 232, xR = 515, xM = 270, xL = 25;
  const card = x => <g><rect x={x} y={y0} width={W} height={H} rx='8' fill='none' stroke={edge} strokeWidth='1.25'/><rect x={x} y={y0} width={W} height='44' rx='8' fill={tint}/><line x1={x} x2={x + W} y1={y0 + 44} y2={y0 + 44} stroke={rule}/></g>;
  const rx = x => x + W - 14;
  const ly = n => y0 + 72 + 22 * n;
  return <svg viewBox='0 0 760 396' role='img' aria-label='ثلاث مراحل لكل مهمة: قبل العمل وأثناءه وبعده' fontSize='11.5'>
    <defs><marker id='phase-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={edge}/></marker></defs>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>ثلاث مراحل لكل مهمة: قبل العمل وأثناءه وبعده</text>
    <text data-claude-text-id='subtitle' x='380' y='52' direction='rtl' textAnchor='middle' fill={quiet}>ترتيب تدريبي للحفظ؛ والإجراءات أساسية من IOGP ولا تغني عن إجراءات موقعك [1]</text>
    <g data-claude-anchor='phase-arrows' fill='none' stroke={edge} strokeWidth='1.25'><path d={`M${xR - 2} ${y0 + 22}H${xM + W + 3}`} markerEnd='url(#phase-arrow)'/><path d={`M${xM - 2} ${y0 + 22}H${xL + W + 3}`} markerEnd='url(#phase-arrow)'/></g>
    <g data-claude-anchor='phase-before'>
      {card(xR)}
      <text data-claude-text-id='before-name' x={xR + W / 2} y={y0 + 28} direction='rtl' textAnchor='middle' fontSize='14' fontWeight='600' fill={ink}>قبل العمل</text>
      <text data-claude-text-id='before-1' x={rx(xR)} y={ly(0)} direction='rtl' textAnchor='start' fill={ink}>أعرف المسؤول وكيف أتصل به [1]</text>
      <text data-claude-text-id='before-2' x={rx(xR)} y={ly(1)} direction='rtl' textAnchor='start' fill={ink}>يقيّم المختص ويقدّر الجرعة [2][3]</text>
      <text data-claude-text-id='before-3' x={rx(xR)} y={ly(2)} direction='rtl' textAnchor='start' fill={ink}>خطة عمل وإشراف مختص [3]</text>
      <text data-claude-text-id='before-4' x={rx(xR)} y={ly(3)} direction='rtl' textAnchor='start' fill={ink}>حدود وعلامات تحذير [1]</text>
      <text data-claude-text-id='before-5' x={rx(xR)} y={ly(4)} direction='rtl' textAnchor='start' fill={ink}>الدخول للأساسيين فقط [4]</text>
      <text data-claude-text-id='before-6' x={rx(xR)} y={ly(5)} direction='rtl' textAnchor='start' fill={ink}>اجتماع سلامة قبل البدء [4]</text>
      <text data-claude-text-id='before-7' x={rx(xR)} y={ly(6)} direction='rtl' textAnchor='start' fill={ink}>غطاء أرضي وحاويات عند المخرج [4]</text>
    </g>
    <g data-claude-anchor='phase-during'>
      {card(xM)}
      <text data-claude-text-id='during-name' x={xM + W / 2} y={y0 + 28} direction='rtl' textAnchor='middle' fontSize='14' fontWeight='600' fill={ink}>أثناء العمل</text>
      <text data-claude-text-id='during-1' x={rx(xM)} y={ly(0)} direction='rtl' textAnchor='start' fill={ink}>لا أكل ولا شرب [5]</text>
      <text data-claude-text-id='during-2' x={rx(xM)} y={ly(1)} direction='rtl' textAnchor='start' fill={ink}>لا تدخين ولا مضغ [5]</text>
      <text data-claude-text-id='during-3' x={rx(xM)} y={ly(2)} direction='rtl' textAnchor='start' fill={ink}>أرطّب المادة الجافة [4]</text>
      <text data-claude-text-id='during-4' x={rx(xM)} y={ly(3)} direction='rtl' textAnchor='start' fill={ink}>أسد الفتحات أو ألفّها [4]</text>
      <text data-claude-text-id='during-5' x={rx(xM)} y={ly(4)} direction='rtl' textAnchor='start' fill={ink}>وسم النفايات [10]</text>
      <text data-claude-text-id='during-6' x={rx(xM)} y={ly(5)} direction='rtl' textAnchor='start' fill={ink}>أبلّغ عن أي مخالفة أو حادث [15]</text>
      <text data-claude-text-id='during-7' x={rx(xM)} y={ly(6)} direction='rtl' textAnchor='start' fill={quiet}>ألتزم بالحدود وأتوقف عند الشك</text>
      <text data-claude-text-id='during-7b' x={rx(xM)} y={ly(6) + 16} direction='rtl' textAnchor='start' fill={quiet}>(توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='phase-after'>
      {card(xL)}
      <text data-claude-text-id='after-name' x={xL + W / 2} y={y0 + 28} direction='rtl' textAnchor='middle' fontSize='14' fontWeight='600' fill={ink}>بعد العمل</text>
      <text data-claude-text-id='after-1' x={rx(xL)} y={ly(0)} direction='rtl' textAnchor='start' fill={ink}>أنزع الملابس الواقية وتُقيَّم [10]</text>
      <text data-claude-text-id='after-2' x={rx(xL)} y={ly(1)} direction='rtl' textAnchor='start' fill={ink}>أغتسل جيدًا [10][5]</text>
      <text data-claude-text-id='after-3' x={rx(xL)} y={ly(2)} direction='rtl' textAnchor='start' fill={ink}>فحص المواد والأدوات [10]</text>
      <text data-claude-text-id='after-4' x={rx(xL)} y={ly(3)} direction='rtl' textAnchor='start' fill={ink}>فحص المنطقة لتلوث سائب [10]</text>
      <text data-claude-text-id='after-5' x={rx(xL)} y={ly(4)} direction='rtl' textAnchor='start' fill={ink}>رفع الحدود بعد التحقق [10]</text>
      <text data-claude-text-id='after-6' x={rx(xL)} y={ly(5)} direction='rtl' textAnchor='start' fill={quiet}>والقرار للمسؤول (توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='slogan-band'>
      <rect x='25' y={y0 + H + 16} width='710' height='56' rx='8' fill={c1} fillOpacity='0.12' stroke={c1} strokeWidth='2'/>
      <text data-claude-text-id='slogan' x='380' y={y0 + H + 40} direction='rtl' textAnchor='middle' fontSize='14' fontWeight='600' fill={ink}>لا تفتح ولا تنظّف قبل التقييم</text>
      <text data-claude-text-id='slogan-note' x='380' y={y0 + H + 60} direction='rtl' textAnchor='middle' fill={quiet}>شعار البرنامج (توضيح تدريبي)، يستند إلى [3][4]</text>
    </g>
  </svg>;
};
