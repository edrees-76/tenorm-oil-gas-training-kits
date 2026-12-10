import re
A='/tmp/ax4'; F='/tmp/ax4_build/figures_num.md'; O='/tmp/ax4_build/chunks'
s3=open(f'{A}/s3_full.md',encoding='utf-8').read().rstrip('\n')
fig=open(F,encoding='utf-8').read()
def key(n):
    sec=fig.split(f'## الشكل {n} ')[1].split('\n## ')[0]
    t=[l for l in sec.split('\n') if l.startswith('|')]
    return '\n'.join(t)
cap43='*الشكل 4-3: التأثيرات الحتمية (Deterministic effects): حتى جرعة معينة يكون الأثر ضئيلًا، ثم تزيد شدته بزيادة الجرعة حتى أقصى أثر [10]. المصدر: TCS-40 ص35، FIG. 8 [16]. (صورة منقولة من المصدر لأغراض التدريب؛ قد يلزم إذن من صاحب الحقوق لنشرها خارج التدريب. مفتاح عربي مضاف؛ تسمية المحورين مأخوذة من نص المصدر لا من الصورة. يُعرض للمدرب أو للمتدربين بإيجاز؛ العبارة عن NORM في النفط من [8] ولا تغني عن تقييم المهمة.)*'
cap44='*الشكل 4-4: التأثيرات العشوائية (Stochastic effects): شكل علاقة الجرعة بالاستجابة غير مؤكد؛ وغالبًا يُفترض بتحفظ خطًّا مستقيمًا يمر بنقطة الأصل (LNT) [16]. المصدر: TCS-40 ص36، FIG. 9 [17]. (صورة منقولة من المصدر لأغراض التدريب؛ قد يلزم إذن من صاحب الحقوق لنشرها خارج التدريب. مفتاح عربي مضاف؛ ربط الألوان بالتفسير من قراءة الصورة ونص المصدر؛ العتبة غير مؤكدة: LNT افتراض محافظ للوقاية [24].)*'
lines=s3.split('\n'); out=[]
for l in lines:
    m=re.match(r'<<FIG (4-\d):',l)
    if not m: out.append(l); continue
    n=m.group(1)
    if n=='4-3': out.append(cap43+'\n\n'+key('4-3'))
    elif n=='4-4': out.append(cap44+'\n\n'+key('4-4'))
    else: out.append('<?claude block fig'+n.replace('-','')+'?>')
txt='\n'.join(out)
# split at ### boundaries
heads=[m.start() for m in re.finditer(r'^### ',txt,re.M)]
def at(title): return txt.index('\n### '+title)+1
cuts=[0,at('4. '),at('7. '),at('أشكال المحور'),len(txt)]
for i in range(4):
    c=txt[cuts[i]:cuts[i+1]].strip('\n'); open(f'{O}/s3_{i+1}.md','w',encoding='utf-8').write(c)
for n in ['s1_card','s2_trainee','s4_trainer','s5_slides','s6_summary','s7_questions','s8_refs']:
    open(f'{O}/{n}.md','w',encoding='utf-8').write(open(f'{A}/{n}.md',encoding='utf-8').read().strip('\n'))
