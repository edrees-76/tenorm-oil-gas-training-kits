export default () => {
  const edge = 'var(--cds-chart-axis)', ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)';
  const ext = 'var(--cds-chart-categorical-1)', intl = 'var(--cds-chart-categorical-2)';
  const box = (x, y0, w, h, c) => <rect x={x} y={y0} width={w} height={h} rx='8' fill={c} fillOpacity='0.08' stroke={c} strokeWidth='1.5'/>;
  const L = (n) => 40 + 16 * n;
  const rowB = 196, hB = 216, w3 = 226;
  const xA = 510, xB = 268, xC = 26;
  return <svg viewBox='0 0 760 560' role='img' aria-label='كيف يصل الإشعاع أو المادة المشعة إلى الجسم؟' fontSize='12'>
    <text data-claude-text-id='title' x='380' y='30' direction='rtl' textAnchor='middle' fontSize='15' fontWeight='600' fill={ink}>كيف يصل الإشعاع أو المادة المشعة إلى الجسم؟</text>
    <g data-claude-anchor='external'>
      {box(26, 48, 710, 100, ext)}
      <text data-claude-text-id='ext-name' x='722' y='72' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>1. تشعيع خارجي (External irradiation)</text>
      <text data-claude-text-id='ext-l1' x='722' y='96' direction='rtl' textAnchor='start' fill={ink}>المصدر خارج الجسم؛ الخطر الأساسي: جاما (لطول مداها في الهواء). ينخفض معدل الجرعة عادةً بالابتعاد عن المصدر.</text>
      <text data-claude-text-id='ext-l2' x='722' y='116' direction='rtl' textAnchor='start' fill={ink}>للحد منه: تقليل الزمن، الابتعاد، الحجب؛ وتقييد الدخول والمدة.</text>
      <text data-claude-text-id='ext-refs' x='722' y='136' direction='rtl' textAnchor='start' fill={quiet}>[1][18][3][37]</text>
    </g>
    <text data-claude-text-id='internal-head' x='736' y='180' direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={quiet}>دخول المادة إلى الجسم (تعرض داخلي):</text>
    <g data-claude-anchor='inhalation'>
      {box(xA, rowB, w3, hB, intl)}
      <text data-claude-text-id='inh-name' x={xA + w3 - 12} y={rowB + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>2. استنشاق (Inhalation)</text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='inh-l1' x={xA + w3 - 12} y={rowB + L(0)}>غبار أو غازات أو دخان؛</tspan>
        <tspan data-claude-text-id='inh-l2' x={xA + w3 - 12} y={rowB + L(1)}>ومنها الرادون ونواتجه.</tspan>
        <tspan data-claude-text-id='inh-l3' x={xA + w3 - 12} y={rowB + L(2)}>يحدث عند العمل في المعدة</tspan>
        <tspan data-claude-text-id='inh-l4' x={xA + w3 - 12} y={rowB + L(3)}>المفتوحة ومناولة النفايات</tspan>
        <tspan data-claude-text-id='inh-l5' x={xA + w3 - 12} y={rowB + L(4)}>وتنظيف المعدات (خاصة</tspan>
        <tspan data-claude-text-id='inh-l6' x={xA + w3 - 12} y={rowB + L(5)}>بالكشط الجاف)؛ قد يصبح ذا</tspan>
        <tspan data-claude-text-id='inh-l7' x={xA + w3 - 12} y={rowB + L(6)}>شأن إذا غابت الحماية.</tspan>
        <tspan data-claude-text-id='inh-l8' x={xA + w3 - 12} y={rowB + L(7)}>للحد منه: ضبط الغبار، إبقاء</tspan>
        <tspan data-claude-text-id='inh-l9' x={xA + w3 - 12} y={rowB + L(8)}>المادة رطبة أو محصورة،</tspan>
        <tspan data-claude-text-id='inh-l10' x={xA + w3 - 12} y={rowB + L(9)}>حماية تنفسية مناسبة.</tspan>
      </text>
      <text data-claude-text-id='inh-refs' x={xA + w3 - 12} y={rowB + L(10) + 4} direction='rtl' textAnchor='start' fill={quiet}>[2][19][20][21][4][5]</text>
    </g>
    <g data-claude-anchor='ingestion'>
      {box(xB, rowB, w3, hB, intl)}
      <text data-claude-text-id='ing-name' x={xB + w3 - 12} y={rowB + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>3. ابتلاع (Ingestion)</text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='ing-l1' x={xB + w3 - 12} y={rowB + L(0)}>عبر الفم بأيدٍ ملوثة أو بأكل</tspan>
        <tspan data-claude-text-id='ing-l2' x={xB + w3 - 12} y={rowB + L(1)}>وشرب وتدخين. خطره «على</tspan>
        <tspan data-claude-text-id='ing-l3' x={xB + w3 - 12} y={rowB + L(2)}>الأرجح منخفض جدًا» مع</tspan>
        <tspan data-claude-text-id='ing-l4' x={xB + w3 - 12} y={rowB + L(3)}>الاحتياطات المعتادة.</tspan>
        <tspan data-claude-text-id='ing-l5' x={xB + w3 - 12} y={rowB + L(4)}>للحد منه: لا أكل ولا شرب ولا</tspan>
        <tspan data-claude-text-id='ing-l6' x={xB + w3 - 12} y={rowB + L(5)}>تدخين ولا مضغ في مناطق</tspan>
        <tspan data-claude-text-id='ing-l7' x={xB + w3 - 12} y={rowB + L(6)}>العمل؛ غسل اليدين والملابس</tspan>
        <tspan data-claude-text-id='ing-l8' x={xB + w3 - 12} y={rowB + L(7)}>الواقية.</tspan>
      </text>
      <text data-claude-text-id='ing-refs' x={xB + w3 - 12} y={rowB + L(10) + 4} direction='rtl' textAnchor='start' fill={quiet}>[2][21][5][7]</text>
    </g>
    <g data-claude-anchor='wounds'>
      {box(xC, rowB, w3, hB, intl)}
      <text data-claude-text-id='wnd-name' x={xC + w3 - 12} y={rowB + 24} direction='rtl' textAnchor='start' fontSize='13' fontWeight='600' fill={ink}>4. جروح (Wounds)</text>
      <text direction='rtl' textAnchor='start' fill={ink}>
        <tspan data-claude-text-id='wnd-l1' x={xC + w3 - 12} y={rowB + L(0)}>دخول عبر الجروح أو الخدوش</tspan>
        <tspan data-claude-text-id='wnd-l2' x={xC + w3 - 12} y={rowB + L(1)}>أو الجروح القاطعة [2].</tspan>
      </text>
      <text direction='rtl' textAnchor='start' fill={quiet}>
        <tspan data-claude-text-id='wnd-l3' x={xC + w3 - 12} y={rowB + L(3)}>(توضيح تدريبي، غير مأخوذ من</tspan>
        <tspan data-claude-text-id='wnd-l4' x={xC + w3 - 12} y={rowB + L(4)}>الملفات: أبلغ المسؤول عن أي</tspan>
        <tspan data-claude-text-id='wnd-l5' x={xC + w3 - 12} y={rowB + L(5)}>جرح مكشوف قبل العمل وغطِّه</tspan>
        <tspan data-claude-text-id='wnd-l6' x={xC + w3 - 12} y={rowB + L(6)}>وفق إجراءات الموقع.)</tspan>
      </text>
    </g>
    <g data-claude-anchor='ties' stroke={edge} strokeWidth='1.25'>
      <path d={`M${xA + w3 / 2} ${rowB + hB}V${rowB + hB + 16}`}/>
      <path d={`M${xB + w3 / 2} ${rowB + hB}V${rowB + hB + 16}`}/>
      <path d={`M${xC + w3 / 2} ${rowB + hB}V${rowB + hB + 16}`}/>
    </g>
    <g data-claude-anchor='band'>
      <rect x='26' y={rowB + hB + 16} width='710' height='60' rx='8' fill='var(--cds-chart-reference-tint)' stroke={edge} strokeWidth='1'/>
      <text data-claude-text-id='band-line' x='381' y={rowB + hB + 39} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>بعد دخول المادة إلى الجسم: وسائل الزمن والمسافة والحجب المستخدمة للتعرض الخارجي</text>
      <text data-claude-text-id='band-line2' x='381' y={rowB + hB + 61} direction='rtl' textAnchor='middle' fontSize='13' fontWeight='600' fill={ink}>لا تكفي لتقليل الجرعة الداخلية؛ فالأولوية لمنع الدخول [2] وتقييم المختص (توضيح تدريبي)</text>
    </g>
    <g data-claude-anchor='footer'>
      <text data-claude-text-id='foot-l1' x='736' y='518' direction='rtl' textAnchor='start' fill={quiet}>هذا الشكل تلخيص تعليمي. لمخطط التعرض الخارجي والتلوث الداخلي انظر الشكل 1-6 في المحور الأول.</text>
      <text data-claude-text-id='foot-l2' x='736' y='538' direction='rtl' textAnchor='start' fill={quiet}>تفاصيل الضوابط في المحور السابع، والمعدات في المحور الثامن.</text>
    </g>
  </svg>;
};
