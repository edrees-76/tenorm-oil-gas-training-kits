# الحقائب التدريبية: الوقاية من الإشعاع في مواقع NORM/TENORM بقطاع النفط والغاز

حقيبة تدريبية عربية موجّهة لعاملي النفط والغاز الذين ليست لديهم خلفية إشعاعية، مبنية حصراً على المصادر المرجعية المذكورة أدناه، مع إحالة رقمية [n] لكل معلومة إلى (الملف + رقم صفحة PDF).

## بنية المستودع

| المسار | المحتوى |
|---|---|
| `exports/` | ملفات Word النهائية للمحاور 1–10 (الأفضل للقراءة الكاملة) |
| `axisN/axN/` | النسخة النهائية لكل محور بصيغة Markdown، مقسّمة إلى أقسام موحّدة |
| `axisN/axN_src/` | المسودات قبل ترقيم المراجع (إحالات بصيغة `[[I33]]`) + `refs_map.py` + تقارير التحقق `verify_report.md` |
| `axisN/axN_build/` | سكربتات البناء وأجزاء النص المجمّعة للمستند |
| `figures/` و`axisN/figs*` | الأشكال التوضيحية الأصلية (React/JSX) وقائمة الأشكال `figures/inventory.md` |
| `tools/fix_rtl_docx.py` | يضبط اتجاه الفقرات العربية (يمين إلى يسار) والجداول في ملفات Word بعد التصدير |
| `sources/` | المصادر المرجعية المسموح بإعادة نشرها (انظر الجدول أدناه) |

ملاحظة: المحور الأول متاح في `exports/` فقط (كُتب مباشرة في المستند).

### الأقسام الموحّدة لكل محور
`s1_card` بطاقة المحور (الغاية، الأهداف، الرسالة الأساسية) · `s2_trainee` ورقة المتدرب · `s3_full` المادة العلمية الكاملة · `s4_trainer` ملاحظات المدرب · `s5_slides` مخطط الشرائح · `s6_summary` الملخص · `s7_questions` بنك الأسئلة · `s8_refs` قائمة المراجع المرقّمة (ملف + صفحة).

## المصادر المرجعية

أرقام الصفحات في الإحالات هي أرقام صفحات ملف PDF (وليست الأرقام المطبوعة إلا إذا ذُكر غير ذلك). في المسودات يرمز الحرف الأول إلى المصدر: I = IOGP-412، T = TCS-40، S = SRS-34، E = TECDOC-1712.

| الرمز | المرجع | الملف |
|---|---|---|
| IOGP-412 | IOGP Report 412, Managing NORM in the oil and gas industry, v3.0 (2025) | `sources/IOGP-412_Managing-NORM-in-oil-and-gas_v3-2025.pdf` |
| TCS-40 | IAEA Training Course Series 40 (2010), Radiation Protection and the Management of Radioactive Waste in the Oil and Gas Industry | غير مرفق؛ رابط رسمي: https://www-pub.iaea.org/MTCD/Publications/PDF/TCS-40_web.pdf |
| SRS-34 | IAEA Safety Reports Series No. 34 (Pub1171) | غير مرفق؛ رابط رسمي: https://www-pub.iaea.org/mtcd/publications/PDF/Pub1171_web.pdf |
| TECDOC-1712 | IAEA-TECDOC-1712, Management of NORM Residues | غير مرفق؛ رابط رسمي: https://www-pub.iaea.org/MTCD/Publications/PDF/TE-1712_web.pdf |
| TECDOC-1484 | IAEA-TECDOC-1484, Regulatory and management approaches for the control of environmental residues containing NORM | غير مرفق؛ رابط رسمي: https://www-pub.iaea.org/MTCD/Publications/PDF/te_1484_web.pdf |
| Kuwait 2009 | Bou-Rabee et al., TENORM in the oil industry: a review, Nukleonika 54(1) 2009 | `sources/Bou-Rabee-2009_TENORM-oil-industry-review_Nukleonika.pdf` |
| Indonesia 2021 | Anggraini et al., Radiological impact assessment of Class 3 landfill of TENORM waste, EnNRJ 2021, doi:10.32526/ennrj/19/2021020 | `sources/Anggraini-2021_TENORM-landfill-RESRAD_EnNRJ.pdf` |
| Egypt 2014 | Evaluation of radiation hazard potential of TENORM waste from oil and gas production, J. Environ. Radioact. 136 (2014) 121–126, doi:10.1016/j.jenvrad.2014.05.016 | غير مرفق (حقوق Elsevier محفوظة) |

حقوق جميع المصادر لأصحابها (IAEA وIOGP والناشرين)، والمرفق منها هنا للمراجعة فقط. نُشر تقرير IOGP وفق إذنه بإعادة النشر لأغراض غير تجارية مع ذكر المصدر: © International Association of Oil & Gas Producers (IOGP). منشورات IAEA تشترط إذناً مسبقاً لإعادة النشر، لذا تُحال إلى روابطها الرسمية المجانية بالأسماء نفسها.

الأشكال المنقولة من منشورات IAEA داخل ملفات Word استُبدلت بإطار يشير إلى أنها محذوفة من النسخة العامة، مع بقاء تعليق الشكل ورقمه وصفحته. الأشكال المنقولة من IOGP-412 باقية مع نسبتها إليه.

### المراجع الإضافية (أُضيفت في ديسمبر 2026، غير مرفقة)
استُعملت للتحديث والإسناد التنظيمي في المحاور 1–7، ولا تُرفع هنا بسبب شروط النشر (IAEA تشترط الإذن؛ الدلائل الكندية والأسترالية للاستعمال الشخصي أو الداخلي). تُطلب من مواقع ناشريها. الدلائل الوطنية (كندا، المملكة المتحدة، أستراليا) تُعرض في المحاور أمثلةً وطنية لا متطلبات دولية.

| المرجع | الملف في مجلد المؤلف «مراجع جديدة» |
|---|---|
| IAEA GSR Part 3 (2014), Radiation Protection and Safety of Radiation Sources: International Basic Safety Standards | `pub1578_web-57265295.pdf` |
| IAEA GSG-7 (2018), Occupational Radiation Protection | `pub1785_web.pdf` |
| IAEA GSG-17 (2023), Application of the Concept of Exemption | `PUB2060_web.pdf` |
| IAEA GSG-18 (2023), Application of the Concept of Clearance | `PUB2058_web.pdf` |
| IAEA SSG-60 (2021), Management of Residues Containing NORM | `PUB1883_web.pdf` |
| IAEA SSR-6 Rev. 2 (2025), Regulations for the Safe Transport of Radioactive Material | `p15912-PUB2120_web.pdf` |
| IAEA Safety Reports Series No. 49 (2006) | `Pub1257_web.pdf` |
| IAEA-TECDOC-2071, Holistic Approach to Management of NORM (Brazil) | `TE-2071web.pdf` |
| IAEA-TECDOC-2136, Developing a National Level Inventory of NORM Residues and Waste | `TE-2136web.pdf` |
| IAEA TCS-18 Rev.1 (بالعربية)، دورة تعليمية جامعية عليا في الوقاية من الإشعاعات | `TCS-18-R1_A_web.pdf` |
| IAEA GSR Part 7 (بالعربية)، التأهب والتصدي للطوارئ | `P1708_A_web.pdf` |
| Canadian NORM Guidelines (2011) | `norm-mrn-eng.pdf` |
| Canadian NORM Guidelines Vol. III: Transportation (2021) | `27-20-2790-norm-guidelines-eng-final.pdf` |
| UK NORM Waste Strategy (2014) | `Final_strategy_NORM.pdf` |
| ARPANSA RPS-15 (2008)، NORM in exploration and mining (Annex 1: oil and gas) | `rps15.pdf` |

المصطلحات: تبقى الكلمة المبسطة في النص، ويُذكر المصطلح العربي الرسمي للوكالة (TCS-18) بين قوسين عند أول ذكر وفي المسرد، مثل: الحجب (التدريع)، الحتمي (القطعي)، الملتزمة (المودعة).

### أسماء الملفات في جداول «ملفات المراجع»
جداول «ملفات المراجع» داخل المحاور تذكر أسماء الملفات كما هي في مجلد المؤلف المحلي، لا كما سُمّيت في `sources/`. المقابلة:

| الاسم في المحاور | الاسم في المستودع |
|---|---|
| `Managing naturally occurring.pdf` | `sources/IOGP-412_Managing-NORM-in-oil-and-gas_v3-2025.pdf` |
| `Technologically enhanced naturally occurring radioactive materials.pdf` | `sources/Bou-Rabee-2009_TENORM-oil-industry-review_Nukleonika.pdf` |
| `Radiological Impact Assessment of Class 3 Landfill of TENORM Waste.pdf` | `sources/Anggraini-2021_TENORM-landfill-RESRAD_EnNRJ.pdf` |
| `Evaluation_of_radiation_hazard_potential.pdf` (بحث مصر 2014) | غير مرفق؛ لذا لا يمكن التحقق من إحالاته من المستودع |

### أي النسخ هي المعتمدة؟
ملفات Word في `exports/` هي النسخة المعتمدة والأحدث. ملفات Markdown في `axisN/` نسخ عمل قد تتأخر عن آخر تعديلات المستند في بعض المواضع (خاصة المحور الثاني).

## قواعد إعداد المحتوى (للمراجِع)
1. كل معلومة علمية مأخوذة من المصادر أعلاه فقط، مع إحالة رقمية [n] إلى قائمة المراجع في نهاية المحور.
2. أي شرح ليس من الملفات مُعلَّم صراحةً: «(توضيح تدريبي، غير مأخوذ من الملفات)».
3. لا تكرار بين المحاور: الوحدات وأنواع الإشعاع ← المحور 2، التأثيرات الصحية وحدود الجرعة ← المحور 4، مبادئ الوقاية ← المحور 5، الأجهزة والقراءات ← المحور 6، معيار 1 Bq/g ← محور التشريعات.
4. الإملاء الموحّد: «جاما» و«غراي».

## تعليمات المراجعة (لـ Gemini Neon أو أي مراجِع آلي)

المطلوب: التحقق من أن كل معلومة في المحاور تطابق المصدر في الصفحة المحال إليها.

### مصادر يجب فتحها من خارج المستودع
منشورات IAEA غير مرفقة هنا لأسباب حقوق النشر. **افتحها من روابطها الرسمية المجانية** قبل المراجعة:
- TCS-40: https://www-pub.iaea.org/MTCD/Publications/PDF/TCS-40_web.pdf
- SRS-34: https://www-pub.iaea.org/mtcd/publications/PDF/Pub1171_web.pdf
- TECDOC-1712: https://www-pub.iaea.org/MTCD/Publications/PDF/TE-1712_web.pdf
- TECDOC-1484: https://www-pub.iaea.org/MTCD/Publications/PDF/te_1484_web.pdf

إن تعذّر فتح أي رابط، اذكر ذلك صراحةً، ولا تحكم على الإحالات إلى ذلك المصدر. يمكن أن يرفق المستخدم الملف في المحادثة بدلاً من الرابط.

### خطوات المراجعة لكل محور (2 إلى 7)
1. افتح `axisN/axN/s3_full.md` (المادة العلمية الكاملة) و`axisN/axN/s8_refs.md` (قائمة المراجع).
2. لكل إحالة [n] في النص، حدّد في `s8_refs.md` الملف ورقم صفحة PDF (رقم صفحة الملف، لا الرقم المطبوع).
3. افتح تلك الصفحة في المصدر وتحقق من:
   - أن المعلومة موجودة فعلاً في الصفحة، وأن الرقم أو الوحدة أو الشرط منقول بدقة.
   - أن الصياغة لا تقوّي أو تعمّم ما في المصدر (مثلاً: «يجب» مقابل «يُوصى»، أو تعميم ما يخص محطات الغاز على كل المنشآت).
4. راجع بالطريقة نفسها `s2_trainee.md` و`s4_trainer.md` و`s7_questions.md` (إجابات الأسئلة).
5. المحور الأول موجود فقط بصيغة Word في `exports/`؛ راجعه من هناك.

### ما لا يُعدّ خطأ
- النص الموسوم «(توضيح تدريبي، غير مأخوذ من الملفات)» أو «(اقتراح تدريبي)» مقصود أنه بلا مصدر؛ قيّم وضوحه وصحته العلمية فقط.
- الإحالة إلى محور آخر بدل تكرار المعلومة مقصودة (انظر قاعدة عدم التكرار أعلاه).
- الإطارات الرمادية في ملفات Word مكان أشكال IAEA مقصودة.

### صيغة التقرير المطلوبة
جدول لكل محور بالأعمدة: الملف | رقم الإحالة [n] | النص في المحور | ما في المصدر (ملف + صفحة) | نوع الملاحظة (غير موجود في الصفحة / صفحة خاطئة / نقل غير دقيق / تعميم / بلا مصدر) | التصحيح المقترح.
ثم قائمة منفصلة بما لم تتمكن من التحقق منه وسبب ذلك.
