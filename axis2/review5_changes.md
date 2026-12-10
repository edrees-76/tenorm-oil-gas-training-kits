# Axis 2 — review 5 changes (doc rev 140 -> 142)

## 1. Dose-coefficient detail moved to Axis 4
State found at rev 140: the IOGP-412 Annex C (p59) Sv/Bq table for Ra-226/Ra-228/Pb-210/Po-210 was no longer in the doc
(no Sv/Bq values, no "Annex C" table, no slide/trainer note or question using those values). Two remaining passages
still gave coefficient detail; both replaced with the short summary:

- Block .31112 (section 7, "لا تحويل مباشر بين النشاط والجرعة"):
  OLD: أما تقدير الجرعة من نشاط مستنشَق أو مبلوع فيحتاج «معاملات تحويل الجرعة» التي تختلف بحسب النويدة ومسار الدخول [49]؛ وجدول هذه المعاملات وطريقة استعمالها في المحور الرابع.
  NEW: أما تحويل النشاط الذي يدخل الجسم (Bq) إلى جرعة (Sv) فيتوقف على النويدة ومسار الدخول (بلعًا أو استنشاقًا) [49]، ويقدّره المختص؛ والتفاصيل في المحور الرابع.
- Block .46241 (FAQ س2):
  OLD: وعند الاستنشاق أو البلع تتغير معاملات التحويل (Sv/Bq) بحسب النويدة ومسار الدخول وحجم الجسيمات [49]. هذا عمل المختص.
  NEW: أما تحويل النشاط الذي يدخل الجسم (Bq) إلى جرعة (Sv) فيتوقف على النويدة ومسار الدخول [49]، ويقدّره المختص؛ والتفاصيل في المحور الرابع.

Citation kept: [49] = IOGP-412 p59 (Appendix C, Table C.1). Checked against the PDF: the page gives worker DCC (Sv/Bq)
per nuclide in separate ingestion and inhalation columns, so it supports "depends on nuclide and route of intake".
"Estimated by a specialist" is the programme's training message (no citation attached to it).

Left unchanged (not coefficient detail): .29334 (wT note: [48] says BSS dose coefficients remain valid), .30703
(committed dose, 50 years [48]), T/F question .53557 and the summary/slide lines saying Bq->Sv needs extra info [1][4].

## 2. Reference renumbering
Full first-appearance scan (body text, tables, captions, «قائمة الأشكال», and the widget labels of figure 2-2 =
[15][21] and figure 2-3 = [18][20][15][17][22][12][21][6][26]) at rev 142:
- 53 distinct citations; the first-appearance order is already 1, 2, 3 … 53 (663 citation occurrences).
- [53] (IOGP-412 p2, rights note) is first cited in the figures-list note (.75090), after [52] (FAQ س6), so it is already in place.
- Old->new map = identity (1->1 … 53->53). No edits to the body, refs table or widgets were needed.
- No orphans (every row [1]–[53] of the refs table is cited), no missing numbers (no citation beyond 53).
- No comma-style citations ([1، 2]) found; «جاما»/«غراي» untouched.

## 3. «ملفات المراجع» pages column (verified, unchanged)
- TCS-40: 19–34, 36, 44, 46, 47, 90
- IOGP-412: 2, 9–16, 22–27, 31–34, 36, 37, 56–60
- SRS-34: 63, 69, 101, 135, 136
- TECDOC-1712: 25
Each list matches exactly the pages of the refs still in use (p59 stays because [49] is kept).

## 4. Widgets
No widget edits (citation numbers unchanged), so no screenshot taken.
