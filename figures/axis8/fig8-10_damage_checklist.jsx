export default () => {
  const edge = 'var(--cds-chart-axis)', grid = 'var(--cds-chart-grid)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)', crit = 'var(--cds-chart-status-critical)';
  const xP = 724, xM = 584, xR = 36, h0 = 64, ra = 100, rb = 156, rc = 196, rd = 236, re = 292, rf = 332, rg = 372;
  const rule = y => <line x1='24' x2='736' y1={y} y2={y} stroke={grid}/>;
  return <svg viewBox='0 0 760 460' role='img' aria-label='أفحص قبل اللبس وبعد الخلع، وإذا شككت أتوقف وأبلّغ' fontSize='11.5'>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>أفحص قبل اللبس وبعد الخلع: وإذا شككت أتوقف وأبلّغ</text>
    <g data-claude-anchor='table-frame'>
      <rect x='24' y={h0} width='712' height={rg - h0} rx='8' fill='none' stroke={edge} strokeWidth='1.25'/>
      <rect x='24' y={h0} width='712' height='36' rx='8' fill={tint}/>
      {rule(ra)}{rule(rb)}{rule(rc)}{rule(rd)}{rule(re)}{rule(rf)}
      <line x1='596' x2='596' y1={h0} y2={rg} stroke={grid}/>
      <line x1='136' x2='136' y1={h0} y2={rg} stroke={grid}/>
    </g>
    <g data-claude-anchor='header'>
      <text data-claude-text-id='h-piece' x={xP} y={h0 + 23} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>القطعة</text>
      <text data-claude-text-id='h-look' x={xM} y={h0 + 23} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>ماذا أبحث عنه</text>
      <text data-claude-text-id='h-ref' x='124' y={h0 + 23} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>المرجع</text>
    </g>
    <g data-claude-anchor='row-suit'>
      <text data-claude-text-id='suit' x={xP} y={ra + 23} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>البدلة</text>
      <text data-claude-text-id='suit-a' x={xM} y={ra + 23} direction='rtl' textAnchor='start' fill={ink}>تمزق، لحامات مفتوحة، ثقوب؛ والضرر الطفيف يُصلح وفق تعليمات الجهة المصنِّعة</text>
      <text data-claude-text-id='suit-b' x={xM} y={ra + 41} direction='rtl' textAnchor='start' fill={quiet}>(ومن يصلحه يحدده الموقع: توضيح تدريبي)</text>
      <text data-claude-text-id='suit-ref' direction='ltr' x={xR} y={ra + 23} textAnchor='start' fill={quiet}>[9]</text>
    </g>
    <g data-claude-anchor='row-glove'>
      <text data-claude-text-id='glove' x={xP} y={rb + 25} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>القفاز</text>
      <text data-claude-text-id='glove-a' x={xM} y={rb + 25} direction='rtl' textAnchor='start' fill={ink}>ثقب أو تلف أو تلوث: ينبغي رميه</text>
      <text data-claude-text-id='glove-ref' direction='ltr' x={xR} y={rb + 25} textAnchor='start' fill={quiet}>[3]</text>
    </g>
    <g data-claude-anchor='row-footwear'>
      <text data-claude-text-id='footwear' x={xP} y={rc + 25} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>الحذاء أو الغطاء</text>
      <text data-claude-text-id='footwear-a' x={xM} y={rc + 25} direction='rtl' textAnchor='start' fill={ink}>تمزق أو فقدان الإحكام؛ والمتسخ لا يغادر المنطقة</text>
      <text data-claude-text-id='footwear-ref' direction='ltr' x={xR} y={rc + 25} textAnchor='start' fill={quiet}>[8]</text>
    </g>
    <g data-claude-anchor='row-respirator'>
      <text data-claude-text-id='respirator' x={xP} y={rd + 23} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>جهاز التنفس</text>
      <text data-claude-text-id='respirator-a' x={xM} y={rd + 23} direction='rtl' textAnchor='start' fill={ink}>الحزام والختم؛ مقاومة تنفس مرتفعة أو منخفضة جدًا؛ المروحة والبطارية</text>
      <text data-claude-text-id='respirator-b' x={xM} y={rd + 41} direction='rtl' textAnchor='start' fill={ink}>وفحص المستعمل قبل الاستعمال</text>
      <text data-claude-text-id='respirator-ref' direction='ltr' x={xR} y={rd + 23} textAnchor='start' fill={quiet}>[17][26][43]</text>
    </g>
    <g data-claude-anchor='row-charcoal'>
      <text data-claude-text-id='charcoal' x={xP} y={re + 25} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>مرشح الفحم</text>
      <text data-claude-text-id='charcoal-a' x={xM} y={re + 25} direction='rtl' textAnchor='start' fill={ink}>لا يُختبر؛ ولا طريقة لتقدير سعته المتبقية بعد الاستعمال</text>
      <text data-claude-text-id='charcoal-ref' direction='ltr' x={xR} y={re + 25} textAnchor='start' fill={quiet}>[17]</text>
    </g>
    <g data-claude-anchor='row-all'>
      <text data-claude-text-id='all' x={xP} y={rf + 25} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>الجميع</text>
      <text data-claude-text-id='all-a' x={xM} y={rf + 25} direction='rtl' textAnchor='start' fill={ink}>بطاقة التعريف والنوع والغرض؛ المقاس؛ والتدريب</text>
      <text data-claude-text-id='all-ref' direction='ltr' x={xR} y={rf + 25} textAnchor='start' fill={quiet}>[6][9]</text>
    </g>
    <g data-claude-anchor='stop-band'>
      <rect x='24' y='388' width='712' height='48' rx='8' fill={crit} fillOpacity='0.12' stroke={crit} strokeWidth='2'/>
      <text data-claude-text-id='stop' x='380' y='410' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>التلف أو التلوث أو الشك: أتوقف وأبلّغ</text>
      <text data-claude-text-id='stop-note' x='380' y='428' direction='rtl' textAnchor='middle' fill={quiet}>(اقتراح تدريبي)</text>
      <text data-claude-text-id='stop-ref' direction='ltr' x={xR} y='418' textAnchor='start' fill={quiet}>[10][29]</text>
    </g>
  </svg>;
};
