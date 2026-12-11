export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', tint = 'var(--cds-chart-reference-tint)', c1 = 'var(--cds-chart-categorical-1)', c2 = 'var(--cds-chart-categorical-2)';
  const rx = 735, refX = 478;
  const lead = (x1, y1, x2, y2) => <g><line x1={x1} y1={y1} x2={x2} y2={y2} stroke={edge} strokeWidth='1'/><circle cx={x2} cy={y2} r='3' fill={edge}/></g>;
  const tier = (y, strong) => <rect x='25' y={y} width='190' height='44' rx='8' fill={strong ? c1 : 'none'} fillOpacity={strong ? '0.12' : '1'} stroke={strong ? c1 : edge} strokeWidth={strong ? '2' : '1.25'}/>;
  return <svg viewBox='0 0 760 500' role='img' aria-label='معدات الوقاية الشخصية على العامل: آخر خط حماية' fontSize='11.5'>
    <defs><marker id='tier-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill={edge}/></marker></defs>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>معدات الوقاية الشخصية: آخر خط حماية</text>
    <g data-claude-anchor='worker'>
      <path d='M292 140Q320 128 348 140L362 296H278Z' fill={c1} fillOpacity='0.14' stroke={edge} strokeWidth='1.25'/>
      <path d='M292 146L258 258' stroke={edge} strokeWidth='18' strokeLinecap='round' fill='none' strokeOpacity='0.25'/>
      <path d='M348 146L382 258' stroke={edge} strokeWidth='18' strokeLinecap='round' fill='none' strokeOpacity='0.25'/>
      <line x1='247' y1='250' x2='267' y2='256' stroke={c2} strokeWidth='4'/>
      <line x1='373' y1='256' x2='393' y2='250' stroke={c2} strokeWidth='4'/>
      <circle cx='256' cy='268' r='11' fill={c2} fillOpacity='0.35' stroke={edge} strokeWidth='1.25'/>
      <circle cx='384' cy='268' r='11' fill={c2} fillOpacity='0.35' stroke={edge} strokeWidth='1.25'/>
      <circle cx='320' cy='104' r='30' fill={c1} fillOpacity='0.14' stroke={edge} strokeWidth='1.25'/>
      <circle cx='320' cy='106' r='19' fill='none' stroke={edge} strokeWidth='1.25'/>
      <rect x='306' y='110' width='28' height='15' rx='7' fill={edge} fillOpacity='0.35' stroke={edge} strokeWidth='1.25'/>
      <circle cx='303' cy='121' r='5' fill='none' stroke={edge} strokeWidth='1.25'/>
      <circle cx='337' cy='121' r='5' fill='none' stroke={edge} strokeWidth='1.25'/>
      <rect x='284' y='296' width='32' height='94' fill={c1} fillOpacity='0.14' stroke={edge} strokeWidth='1.25'/>
      <rect x='324' y='296' width='32' height='94' fill={c1} fillOpacity='0.14' stroke={edge} strokeWidth='1.25'/>
      <path d='M280 378H318V414H272Q270 404 280 398Z' fill={edge} fillOpacity='0.3' stroke={edge} strokeWidth='1.25'/>
      <path d='M322 378H360V398Q370 404 368 414H322Z' fill={edge} fillOpacity='0.3' stroke={edge} strokeWidth='1.25'/>
      <line x1='282' y1='384' x2='318' y2='384' stroke={edge} strokeWidth='1.25' strokeDasharray='3 2'/>
      <line x1='322' y1='384' x2='358' y2='384' stroke={edge} strokeWidth='1.25' strokeDasharray='3 2'/>
    </g>
    <g data-claude-anchor='callout-hood'>
      {lead(470, 92, 346, 88)}
      <text data-claude-text-id='hood-name' x={rx} y='90' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>غطاء الرأس مع البدلة</text>
      <text data-claude-text-id='hood-body' x={rx} y='107' direction='rtl' textAnchor='start' fill={quiet}>مدمج أو منفصل ليلائم نوع جهاز التنفس</text>
      <text data-claude-text-id='hood-ref' direction='ltr' x={refX} y='90' textAnchor='start' fill={quiet}>[2]</text>
    </g>
    <g data-claude-anchor='callout-respirator'>
      {lead(470, 148, 336, 118)}
      <text data-claude-text-id='resp-name' x={rx} y='146' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>جهاز التنفس</text>
      <text data-claude-text-id='resp-body' x={rx} y='163' direction='rtl' textAnchor='start' fill={quiet}>يمنع استنشاق المواد المشعة</text>
      <text data-claude-text-id='resp-ref' direction='ltr' x={refX} y='146' textAnchor='start' fill={quiet}>[1]</text>
    </g>
    <g data-claude-anchor='callout-suit'>
      {lead(470, 204, 354, 204)}
      <text data-claude-text-id='suit-name' x={rx} y='202' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>البدلة (الملابس الواقية)</text>
      <text data-claude-text-id='suit-body' x={rx} y='219' direction='rtl' textAnchor='start' fill={quiet}>تمنع غالبًا وصول التلوث إلى الجسم ودخوله</text>
      <text data-claude-text-id='suit-ref' direction='ltr' x={refX} y='202' textAnchor='start' fill={quiet}>[1][2]</text>
    </g>
    <g data-claude-anchor='callout-gloves'>
      {lead(470, 262, 395, 262)}
      <text data-claude-text-id='gloves-name' x={rx} y='258' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>القفازات</text>
      <text data-claude-text-id='gloves-body' x={rx} y='275' direction='rtl' textAnchor='start' fill={quiet}>حاجز ضد التلوث؛ شريط أو كمّ عند المعصم</text>
      <text data-claude-text-id='gloves-ref' direction='ltr' x={refX} y='258' textAnchor='start' fill={quiet}>[3]</text>
    </g>
    <g data-claude-anchor='callout-boots'>
      {lead(470, 386, 362, 386)}
      <text data-claude-text-id='boots-name' x={rx} y='382' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>الأحذية أو أغطيتها</text>
      <text data-claude-text-id='boots-body' x={rx} y='399' direction='rtl' textAnchor='start' fill={quiet}>أطراف البنطال فوق ساق الجزمة</text>
      <text data-claude-text-id='boots-ref' direction='ltr' x={refX} y='382' textAnchor='start' fill={quiet}>[4]</text>
    </g>
    <g data-claude-anchor='hierarchy'>
      <text data-claude-text-id='tiers-title' x='120' y='78' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>أين تقع المعدات؟</text>
      {tier(92, false)}
      <text data-claude-text-id='tier-eng' x='120' y='118' direction='rtl' textAnchor='middle' fill={ink}>ضوابط هندسية أولًا</text>
      <path d='M120 138V156' stroke={edge} strokeWidth='1.25' markerEnd='url(#tier-arrow)'/>
      {tier(160, false)}
      <text data-claude-text-id='tier-admin' x='120' y='186' direction='rtl' textAnchor='middle' fill={ink}>ثم ضوابط إدارية</text>
      <path d='M120 206V224' stroke={edge} strokeWidth='1.25' markerEnd='url(#tier-arrow)'/>
      {tier(228, true)}
      <text data-claude-text-id='tier-ppe' x='120' y='254' direction='rtl' textAnchor='middle' fontWeight='600' fill={ink}>ثم المعدات الشخصية: آخر خط</text>
      <text data-claude-text-id='tier-ref' direction='ltr' x='102' y='292' textAnchor='start' fill={quiet}>[1][7]</text>
      <text data-claude-text-id='tier-note' x='120' y='310' direction='rtl' textAnchor='middle' fill={quiet}>التفاصيل في المحور الخامس</text>
    </g>
    <g data-claude-anchor='limit-band'>
      <rect x='25' y='432' width='710' height='48' rx='8' fill={tint} stroke={edge} strokeWidth='1.25'/>
      <text data-claude-text-id='limit' x='380' y='452' direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>تقلل الخطر ولا نفترض أنها تلغيه (توضيح تدريبي)</text>
      <text data-claude-text-id='limit-note' x='380' y='470' direction='rtl' textAnchor='middle' fill={quiet}>وحمايتها القصوى تتطلب اختيارًا صحيحًا وملاءمة وصيانة وتدريبًا</text>
      <text data-claude-text-id='limit-ref' direction='ltr' x='40' y='470' textAnchor='start' fill={quiet}>[1][14]</text>
    </g>
  </svg>;
};
