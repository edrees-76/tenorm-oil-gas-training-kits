# الحقائب التدريبية: الوقاية من الإشعاع في مواقع NORM/TENORM بقطاع النفط والغاز

حقيبة تدريبية عربية موجّهة لعاملي النفط والغاز الذين ليست لديهم خلفية إشعاعية، مبنية حصراً على المصادر المرجعية المذكورة أدناه، مع إحالة رقمية [n] لكل معلومة إلى (الملف + رقم صفحة PDF).

## بنية المستودع

| المسار | المحتوى |
|---|---|
| `exports/` | ملفات Word النهائية للمحاور 1–7 (الأفضل للقراءة الكاملة) |
| `axisN/axN/` | النسخة النهائية لكل محور بصيغة Markdown، مقسّمة إلى أقسام موحّدة |
| `axisN/axN_src/` | المسودات قبل ترقيم المراجع (إحالات بصيغة `[[I33]]`) + `refs_map.py` + تقارير التحقق `verify_report.md` |
| `axisN/axN_build/` | سكربتات البناء وأجزاء النص المجمّعة للمستند |
| `figures/` و`axisN/figs*` | الأشكال التوضيحية الأصلية (React/JSX) وقائمة الأشكال `figures/inventory.md` |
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

## مهمة المراجعة المقترحة
قارن كل إحالة [n] في `axisN/axN/s3_full.md` بما في قائمة `s8_refs.md` (الملف + الصفحة)، وتحقق من أن النص يطابق المصدر في تلك الصفحة، ونبّه إلى أي معلومة بلا مصدر أو منسوبة إلى صفحة خاطئة.
