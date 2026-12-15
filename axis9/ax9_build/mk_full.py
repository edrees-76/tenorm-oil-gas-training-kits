B='/tmp/ax9_build/'
parts=['s1_card_doc.md','s2_doc.md','s3_doc.md','s4_trainer_doc.md','s5_slides_doc.md','s6_summary_doc.md','s7_questions_doc.md','s9_figlist.md','s8_doc.md']
s='# الحقيبة التدريبية — المحور التاسع: المعدات الملوثة وإزالة التلوث والنقل\n\n'+'\n\n'.join(open(B+p,encoding='utf-8').read().strip() for p in parts)+'\n'
s=s.replace('<br>','⏎')
open(B+'full.md','w',encoding='utf-8').write(s)
print(len(s), s.count('⏎'))
