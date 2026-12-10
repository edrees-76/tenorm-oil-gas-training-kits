export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)';
  const cA = 'var(--cds-chart-categorical-1)';
  return <svg viewBox='0 0 760 512' role='img' aria-label='أرقام مرجعية للتعلّم، لا حكم على موقف' fontSize='12'>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>أرقام مرجعية للتعلّم، لا حكم على موقف</text>
    <g data-claude-anchor='limits'>
      <rect x='296' y='52' width='440' height='292' rx='8' fill='none' stroke={edge} strokeWidth='1.25'/>
      <text data-claude-text-id='a-head' x='722' y='76' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>أ: حدود تنظيمية</text>
      <text data-claude-text-id='a-sub' x='722' y='94' direction='rtl' textAnchor='start' fill={quiet}>جرعة فعّالة سنوية؛ حالات التعرض المخطط له</text>
      <g data-claude-anchor='public'>
        <rect x='524' y='110' width='196' height='110' rx='8' fill={cA} fillOpacity='0.08' stroke={cA} strokeWidth='1.5'/>
        <text data-claude-text-id='pub-name' x='622' y='134' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>الجمهور</text>
        <text data-claude-text-id='pub-value' x='622' y='160' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>1 mSv في السنة</text>
        <text data-claude-text-id='pub-ref' x='622' y='182' direction='rtl' textAnchor='middle' fill={quiet}>[12]</text>
      </g>
      <g data-claude-anchor='workers'>
        <rect x='312' y='110' width='196' height='110' rx='8' fill={cA} fillOpacity='0.08' stroke={cA} strokeWidth='1.5'/>
        <text data-claude-text-id='wrk-name' x='410' y='134' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>العاملون</text>
        <text data-claude-text-id='wrk-value' x='410' y='160' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>20 mSv في السنة</text>
        <text direction='rtl' textAnchor='middle' fill={ink}>
          <tspan data-claude-text-id='wrk-l1' x='410' y='180'>بمتوسط خمس سنوات متتالية</tspan>
          <tspan data-claude-text-id='wrk-l2' x='410' y='196'>(و50 mSv في أي سنة</tspan>
          <tspan data-claude-text-id='wrk-l3' x='410' y='212'>منفردة) [12]</tspan>
        </text>
      </g>
      <text direction='rtl' textAnchor='start' fill={quiet}>
        <tspan data-claude-text-id='a-src1' x='722' y='244'>المصدر: «حدود الجرعة في حالات التعرض المخطط له»</tspan>
        <tspan data-claude-text-id='a-src2' x='722' y='260'>‏(TCS-40 الجدول 10) [12]</tspan>
      </text>
      <rect x='312' y='274' width='408' height='60' rx='8' fill='var(--cds-chart-reference-tint)' stroke='none'/>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='a-note1' x='708' y='293'>بحسب IOGP (القسم 4، إرشاد عام؛ اللوائح تختلف بين الدول):</tspan>
        <tspan data-claude-text-id='a-note2' x='708' y='310'>العاملون في النفط والغاز «يُعاملون عادةً» كأفراد من الجمهور</tspan>
        <tspan data-claude-text-id='a-note3' x='708' y='327'>بزمن تعرض محدود (2000 ساعة/سنة) [13]</tspan>
      </text>
    </g>
    <path d='M284 60V336' stroke='var(--cds-chart-grid)' strokeWidth='1.25'/>
    <g data-claude-anchor='background'>
      <rect x='24' y='52' width='248' height='292' rx='8' fill='none' stroke={quiet} strokeWidth='1.25' strokeDasharray='5 4'/>
      <text data-claude-text-id='b-head' x='258' y='76' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>ب: مرجع منفصل</text>
      <text data-claude-text-id='b-sub' x='258' y='94' direction='rtl' textAnchor='start' fill={quiet}>ليس حدًّا ولا مقياس خطر</text>
      <text data-claude-text-id='b-name' x='258' y='130' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>الخلفية الطبيعية</text>
      <text data-claude-text-id='b-value' x='258' y='156' direction='rtl' textAnchor='start' fontSize='14' fontWeight='600' fill={quiet}>متوسط عالمي نحو 2.4 mSv</text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='b-l1' x='258' y='176'>في السنة؛ لا يخص فردًا بعينه.</tspan>
        <tspan data-claude-text-id='b-l2' x='258' y='204'>نحو 65% من السكان بين 1 و3؛</tspan>
        <tspan data-claude-text-id='b-l3' x='258' y='222'>نحو 25% أقل من 1؛</tspan>
        <tspan data-claude-text-id='b-l4' x='258' y='240'>نحو 10% أكثر من 3 [14]</tspan>
      </text>
    </g>
    <g data-claude-anchor='notes'>
      <rect x='24' y='364' width='712' height='124' rx='8' fill='none' stroke={edge} strokeWidth='1'/>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='n1a' x='722' y='388'>• الفئة المنطبقة على مهمتك تحددها المهمة والتقييم واللوائح، ويحددها المسؤول المخوّل</tspan>
        <tspan data-claude-text-id='n1b' x='722' y='406'>(توضيح تدريبي، غير مأخوذ من الملفات.) [13]</tspan>
        <tspan data-claude-text-id='n2' x='722' y='430'>• الحد مرجع تنظيمي لا خطّ بين آمن وغير آمن؛ والمبدأ المصاحب أدنى ما يمكن عمليًا. [12][25]</tspan>
        <tspan data-claude-text-id='n3a' x='722' y='454'>• الخلفية الطبيعية مقياس مرجعي للأرقام، لا يُستعمل للقول بأن جرعة ما مماثلة في الخطر أو مأمونة.</tspan>
        <tspan data-claude-text-id='n3b' x='722' y='472'>(توضيح تدريبي، غير مأخوذ من الملفات؛ [14])</tspan>
      </text>
    </g>
  </svg>;
};
