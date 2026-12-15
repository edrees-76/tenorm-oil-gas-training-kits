#!/usr/bin/env python3
"""Build the merged volume (Parts 1-12) with unified references, glossary, figure list.
Outputs in /mnt/project-files/merged/: full.md, renumber_map.json, build/state.json, build/img/*"""
import re, json, os, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from PIL import Image

M = '/mnt/project-files/merged'
IMG = M + '/build/img'
os.makedirs(IMG, exist_ok=True)
ORD = ['الأول','الثاني','الثالث','الرابع','الخامس','السادس','السابع','الثامن','التاسع','العاشر','الحادي عشر','الثاني عشر']
NB = '\u00a0'
CANON_BY_FILE = {
 'Evaluation_of_radiation_hazard_potential.pdf': 'Egypt 2014',
 'Technologically enhanced naturally occurring radioactive materials.pdf': 'Kuwait 2009',
 'مراجع جديدة/TCS-18-R1_A_web.pdf': 'TCS-18 (العربي)',
 'مراجع جديدة/TE-2071web.pdf': 'TECDOC-2071',
 'مراجع جديدة/p15912-PUB2120_web.pdf': 'SSR-6 (Rev. 2)',
 'مراجع جديدة/Final_strategy_NORM.pdf': 'UK 2014',
}
log = {'removed_title_lines': [], 'pointer_rewrites': [], 'warnings': []}

def tok(s, i):
    return re.sub(r'\\\[(\d+)\\\]', lambda m: f'⟦{i}:{m.group(1)}⟧', s)

def html_cell(h):
    h = re.sub(r'<br\s*/?>', '\n', h)
    h = re.sub(r'</?strong>', '**', h)
    h = re.sub(r'</?em>', '*', h)
    h = re.sub(r'<[^>]+>', '', h)
    h = html.unescape(h)
    h = re.sub(r'(?<!\\)\[(\d+)\]', r'\\[\1\\]', h)
    return [x.strip() for x in h.split('\n') if x.strip()]

AX = {}
for i in range(1, 13):
    md = load(i)
    L, S = sections(md)
    sec = lambda key: [s for s in S if key in s[0]][0]
    # ---- title
    t = head_text(L[0])
    m = re.search(r'المحور (?:الحادي عشر|الثاني عشر|\S+)\s*[:—–]\s*(.+)$', t)
    title = m.group(1).strip()
    # ---- card
    c = sec('بطاقة'); ctext = '\n'.join(L[c[1]:c[2]])
    if '<table>' in ctext:
        g = re.search(r'الهدف العام</span></strong></td>\s*<td>(.*?)</td>', ctext, re.S).group(1)
        goal = ' '.join(html_cell(g))
        o = re.search(r'الأهداف القابلة للقياس</span></strong></td>\s*<td>(.*?)</td>', ctext, re.S).group(1)
        obj = html_cell(o)
    else:
        cl = [strip_span(x).strip() for x in L[c[1]:c[2]]]
        goal = [x for x in cl if x.startswith('**الغاية:**')][0].replace('**الغاية:**', '').strip()
        k = [j for j, x in enumerate(cl) if 'بعد المحور يستطيع' in x][0]
        obj = [cl[k].replace('**', '')]
        for x in cl[k+1:]:
            if not x: continue
            if re.match(r'\d+\.\s', x): obj.append(re.sub(r'^(\d+\.)\s+', r'\1 ', x))
            else: break
    obj_head = obj[0]; items = [re.sub(r'^(\d+)\.\s*', r'\1. ', x) for x in obj[1:]]
    for x in items:
        if not re.match(r'\d+\. ', x): log['warnings'].append(f'ax{i} objective not numbered: {x[:60]}')
    card_md = f'**الغاية:** {goal}\n\n**الأهداف القابلة للقياس:** {obj_head}\n\n' + '\n'.join(items)
    # ---- figure list (types)
    fl = sec('قائمة الأشكال')
    figrows = rows(L[fl[1]:fl[2]])[1:]
    figtype = {re.sub('الشكل ', '', r[0]): r for r in figrows}
    orig = {f for f, r in figtype.items() if 'رسم' in r[2] and 'منقول' not in r[2]}
    # ---- refs + files
    rf = sec('المراجع'); rr = rows(L[rf[1]:rf[2]])
    kf = [j for j, r in enumerate(rr) if r[0] == 'الرمز'][0]
    files = {r[0].replace(NB, ' '): r for r in rr[kf+1:]}
    refs = {}
    for r in rr[:kf]:
        mm = re.match(r'\\\[(\d+)\\\]', r[0])
        if not mm: continue
        lab = r[1].replace(NB, ' ')
        if lab not in files: sys.exit(f'ax{i} label {lab} not in files table')
        fname = files[lab][2]
        canon = CANON_BY_FILE.get(fname, re.sub(r'\s*\(مثال وطني\)', '', lab))
        page = int(re.match(r'ص\s?(\d+)', r[2]).group(1))
        refs[int(mm.group(1))] = dict(label=lab, canon=canon, page=page, desc=r[2], file=fname, title=files[lab][1])
    # ---- full text
    f = sec('الكاملة'); F = L[f[1]+1:f[2]]
    sub = [k for k, x in enumerate(F) if x.startswith('### ')]
    g0 = [k for k in sub if 'مسرد' in F[k]][0]
    g1 = next((k for k in sub if k > g0), len(F))
    gloss = [dict(ar=r[0], en=r[1], defn=r[2], ref=r[3], ax=i) for r in rows(F[g0:g1])[1:]]
    F = F[:g0] + F[g1:]
    out = []; k = 0; kept_figs = []
    while k < len(F):
        x = F[k]
        if '<img' in x:
            cap = None
            for j in range(k+1, min(k+9, len(F))):
                mm = re.match(r'\*الشكل (\d+-\d+)', strip_span(F[j]).strip())
                if mm: cap = (j, mm.group(1)); break
            if cap is None: sys.exit(f'ax{i}: no caption after image line {k}')
            j, fid = cap
            if fid in orig:
                between = [strip_span(y) for y in F[k+1:j] if y.strip()]
                log['removed_title_lines'].append([i, fid] + between)
                out += [f'*(الرسم التوضيحي في حقيبة المحور {ORD[i-1]})*', '']
                k = j; continue
            src = re.search(r'src="([^"]+)"', x).group(1)
            w = float(re.search(r'width:([\d.]+)in', x).group(1))
            name = f'ax{i}_' + os.path.splitext(os.path.basename(src))[0] + '.jpg'
            im = Image.open(src)
            if im.mode in ('RGBA', 'LA', 'P'):
                im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[-1]); im = bg
            else: im = im.convert('RGB')
            if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
            im.save(f'{IMG}/{name}', 'JPEG', quality=85)
            w = min(w, 6.0)
            out.append(f'![]({IMG}/{name}){{width={w:.2f}in}}')
            kept_figs.append(fid)
            k += 1; continue
        y = strip_span(x)
        if y.startswith('#'): y = y[1:]
        if y.startswith('|'):
            y = re.sub(r' {2,}', ' ', y); y = re.sub(r'-{3,}', '---', y)
        def ptr(mm):
            log['pointer_rewrites'].append([i, mm.group(0)])
            return f'(الرسم التوضيحي في حقيبة المحور {ORD[i-1]}: المحتوى العلمي، {mm.group(1)} {mm.group(2)})'
        if re.search(r'الشكل', y):
            y = re.sub(r'في المحتوى العلمي \((القسمان|القسم) ([^)]*)\)', ptr, y)
        out.append(y)
        k += 1
    while out and not out[0].strip(): out.pop(0)
    while out and not out[-1].strip(): out.pop()
    body = '\n'.join(out)
    if re.search(r'(?<!\\)\[\d+\](?!\()', body): log['warnings'].append(f'ax{i}: unescaped [n] in body')
    AX[i] = dict(title=title, card=card_md, body=body, gloss=gloss, refs=refs, files=files,
                 figrows=figtype, kept_figs=sorted(set(kept_figs), key=lambda s: int(s.split('-')[1])))

# ---------------- Part texts (local, escaped citations)
PART_LOCAL = {}
for i, a in AX.items():
    PART_LOCAL[i] = f'# الباب {i}: {a["title"]}\n\n' + a['card'] + '\n\n' + a['body'] + '\n'

# ---------------- glossary merge
def en_key(s): return re.sub(r's$', '', re.sub(r'[^a-z0-9]', '', re.sub(r'\(.*?\)', '', s.lower())))
def ar_key(s):
    s = re.sub(r'\(.*?\)', '', s); s = re.sub('[\u064B-\u0652\u0640]', '', s)
    s = re.sub('[أإآ]', 'ا', s).replace('ة', 'ه').replace('ى', 'ي')
    return re.sub(r'[^\u0621-\u064A]', '', s)
def dnorm(s): return re.sub(r'\W', '', re.sub(r'\\\[\d+\\\]', '', s))
G = []
for i in range(1, 13):
    for e in AX[i]['gloss']:
        ek, ak = en_key(e['en']), ar_key(e['ar'])
        hit = next((g for g in G if (ek and ek == g['ek']) or (ak and ak in g['aks'])), None)
        e2 = dict(e); e2['ref'] = tok(e['ref'], i)
        if hit is None:
            G.append(dict(ek=ek, aks={ak}, arv=[e['ar']], env=[e['en'].strip()], en=e['en'], ar=e['ar'], defn=tok(e['defn'], i), refs=[e2['ref']], axes=[i], merged=[]))
        else:
            if i not in hit['axes']: hit['axes'].append(i)
            hit['aks'].add(ak); hit['merged'].append((i, e['ar'], e['en']))
            nod = lambda z: re.sub('[\u064B-\u0652\u0640]', '', z).strip()
            if all(nod(e['ar']) != nod(v) for v in hit['arv']):
                hit['arv'].append(e['ar']); hit['ar'] += f'؛ وفي الباب {i}: {e["ar"]}'
            hit['env'].append(e['en'].strip())
            if dnorm(e['defn']) != dnorm(hit['defn']):
                hit['defn'] += f' (انظر أيضًا الباب {i})'
            hit['refs'].append(e2['ref'])
for g in G:
    v = []
    for x in g['env']:
        if x.lower() not in [y.lower() for y in v]: v.append(x)
    v = [x for x in v if not any(x != y and x.lower() in y.lower() for y in v)]
    g['en'] = ' / '.join(v)
G.sort(key=lambda g: re.sub(r'^[^A-Za-z0-9]+', '', g['en']).lower())

# ---------------- figure list (only figures present)
FIG = []
for i in range(1, 13):
    for fid in AX[i]['kept_figs']:
        r = AX[i]['figrows'][fid]
        FIG.append((fid, r[1], r[2], tok(r[3], i), i))

# ---------------- global numbering by first appearance
seq = [tok(PART_LOCAL[i], i) for i in range(1, 13)]
gl_rows = [f'| {g["en"]} | {g["ar"]} | {g["defn"]} | {"".join(g["refs"])} | {"، ".join(map(str, g["axes"]))} |' for g in G]
fig_rows = [f'| {f} | {d} | {t} | {s} | {i} |' for f, d, t, s, i in FIG]
stream = '\n'.join(seq) + '\n'.join(gl_rows) + '\n'.join(fig_rows)
KEY = {}; GL = {}; order = []; gdata = {}
for m in re.finditer(r'⟦(\d+):(\d+)⟧', stream):
    i, n = int(m.group(1)), int(m.group(2))
    if n not in AX[i]['refs']: sys.exit(f'ax{i} cites [{n}] not in its list')
    r = AX[i]['refs'][n]; key = (r['canon'], r['page'])
    if key not in GL:
        GL[key] = len(GL) + 1; gdata[key] = dict(descs=[(i, r['desc'])], parts=[])
    KEY[(i, n)] = GL[key]
    gd = gdata[key]
    if i not in [p for p, _ in gd['descs']] or True:
        if all(dnorm(r['desc']) != dnorm(d) for _, d in gd['descs']):
            gd['descs'].append((i, r['desc']))
def render(s):
    return re.sub(r'⟦(\d+):(\d+)⟧', lambda m: f'\\[{KEY[(int(m.group(1)), int(m.group(2)))]}\\]', s)
def dedup_cites(s):
    seen = []; [seen.append(x) for x in re.findall(r'\\\[(\d+)\\\]', s) if x not in seen]
    return ''.join(f'\\[{x}\\]' for x in seen)
# parts per key: where cited in parts/glossary/figure list (by axis of origin)
for (i, n), g in KEY.items():
    pass
cited_in = {}
for i in range(1, 13):
    for m in re.finditer(r'⟦(\d+):(\d+)⟧', seq[i-1]):
        cited_in.setdefault(KEY[(i, int(m.group(2)))], set()).add(i)
for s, src in [('\n'.join(gl_rows), 'المسرد'), ('\n'.join(fig_rows), 'قائمة الأشكال')]:
    for m in re.finditer(r'⟦(\d+):(\d+)⟧', s):
        cited_in.setdefault(KEY[(int(m.group(1)), int(m.group(2)))], set()).add(src)

# ---------------- assemble
TITLE = 'المادة العلمية الكاملة — الوقاية من الإشعاع والتعامل الآمن مع NORM وTENORM في صناعة النفط والغاز'
parts_md = [render(s) for s in seq]
toc = []
for i in range(1, 13):
    toc.append(f'- الباب {i}: {AX[i]["title"]}')
    for h in re.findall(r'^## (.+)$', parts_md[i-1], re.M):
        toc.append(f'    - {h}')
toc += ['- المسرد الموحد (عربي/إنجليزي)', '- قائمة الأشكال الموحدة', '- المراجع الموحدة', '- ملفات المراجع']
front = f'''# {TITLE}

15 ديسمبر 2026 · Edrees

## كيف تُقرأ هذه الوثيقة

- تجمع هذه الوثيقة «المادة العلمية الكاملة» للمحاور الاثني عشر في الحقيبة التدريبية، كلُّ محور في باب مستقل بالترتيب نفسه (الباب 1 = المحور الأول ... الباب 12 = المحور الثاني عشر). وفي أول كل باب غاية المحور وأهدافه القابلة للقياس كما في بطاقته.
- نُقل نص المادة العلمية الكاملة لكل محور كما هو، وبقيت أرقام أقسامه وأشكاله المحلية (مثل «القسم 3» و«الشكل 2-4») كما في المحور.
- لا تتضمن الوثيقة: نص المتدرب (المحتوى العلمي المبسط)، وملاحظات المدرب، ومخطط الشرائح، وورقة الملخص، وأسئلة التقييم؛ فهذه تبقى في حقيبة كل محور. وكذلك الرسوم التوضيحية الأصلية التي أُعدّت للتدريب: يُشار إلى مكانها بعبارة «الرسم التوضيحي في حقيبة المحور ...»، ويبقى تعليقها المكتوب. أما الصور والأشكال المنقولة من المصادر فمعروضة مع تعليقاتها ومفاتيحها العربية.
- جُمعت مسارد المحاور في «المسرد الموحد» آخر الوثيقة، وجُمعت قوائم مراجعها في «المراجع الموحدة».
- الأرقام بين القوسين [n] في كل الأبواب تشير إلى قائمة «المراجع الموحدة» في آخر الوثيقة (رُقّمت بحسب أول ظهور)، لا إلى قوائم المحاور الأصلية.
- أرقام الصفحات هي أرقام صفحات ملف PDF كما في مجلد المشروع.
- ما كان صياغة تدريبية أو اقتراحًا لا مأخوذًا من الملفات فهو معلَّم بذلك داخل النص («توضيح تدريبي» أو «اقتراح تدريبي، غير مأخوذ من الملفات»).
- قاعدة المصطلحات: الكلمة البسيطة أولًا، ثم المصطلح العربي الرسمي للوكالة الدولية للطاقة الذرية بين قوسين.

## المحتويات

''' + '\n'.join(toc) + '\n'

gl_md = '# المسرد الموحد (عربي/إنجليزي)\n\nمرتب أبجديًا بالإنجليزية. عمود «الباب» يذكر الأبواب التي ورد المصطلح في مسردها؛ وعند اختلاف التعريف بين المحاور أُبقي الأول وأُشير إلى غيره بعبارة «انظر أيضًا الباب N».\n\n| English | المصطلح بالعربية | التعريف | المرجع | الباب |\n|---|---|---|---|---|\n' + \
    '\n'.join(dedup_render for dedup_render in [
        f'| {g["en"]} | {g["ar"]} | {render(g["defn"])} | {dedup_cites(render("".join(g["refs"])))} | {"، ".join(map(str, g["axes"]))} |' for g in G]) + '\n'
fig_md = '# قائمة الأشكال الموحدة\n\nالأشكال المعروضة فعلًا في هذه الوثيقة (صور وأشكال منقولة من المصادر). أما الرسوم التوضيحية الأصلية فهي في حقيبة كل محور.\n\n| الشكل | الوصف | النوع | المصدر | الباب |\n|---|---|---|---|---|\n' + \
    '\n'.join(f'| {f} | {d} | {t} | {render(s)} | {i} |' for f, d, t, s, i in FIG) + '\n'
inv = sorted(GL.items(), key=lambda x: x[1])
def parts_str(n):
    c = cited_in.get(n, set())
    nums = sorted(x for x in c if isinstance(x, int)); oth = sorted(x for x in c if not isinstance(x, int))
    return '، '.join([str(x) for x in nums] + oth)
ref_lines = []
for key, n in inv:
    gd = gdata[key]
    d = gd['descs'][0][1]
    for ax, dd in gd['descs'][1:]:
        d += f'؛ وفي الباب {ax}: {dd}'
    ref_lines.append(f'| \\[{n}\\] | {key[0]} | {key[1]} | {d} | {parts_str(n)} |')
ref_md = '# المراجع الموحدة\n\nالرقم هو رقم الاستشهاد [n] في الأبواب. الصفحة = أول رقم صفحة ملف PDF في الموضع المستشهد به؛ والوصف يحفظ نص الصفحة والبند كما ورد في قائمة المحور، وإذا اختلف الوصف بين المحاور أُضيف وصف الباب الآخر. العمود الأخير يذكر الأبواب (أو المسرد وقائمة الأشكال) التي يُستشهد فيها بالمرجع.\n\n| رقم | المرجع | الصفحة | الوصف | يُستشهد به في |\n|---|---|---|---|---|\n' + '\n'.join(ref_lines) + '\n'
# files table
FILES = {}
for i in range(1, 13):
    for n, r in AX[i]['refs'].items():
        fe = FILES.setdefault(r['canon'], dict(title=r['title'], file=r['file'], labels=set(), pages=set(), parts=set()))
        fe['labels'].add(r['label'])
        if (i, n) in KEY:
            fe['pages'].add(r['page']); fe['parts'].add(i)
canon_order = []
for key, n in inv:
    if key[0] not in canon_order: canon_order.append(key[0])
files_md = '# ملفات المراجع\n\nالملفات القديمة في مجلد المشروع «الحقائب التدريبية فى مجال الوقاية من الاشعاع»، والجديدة في مجلد «مراجع جديدة» (يظهر اسمها مسبوقًا بـ«مراجع جديدة/»). عمود «التسمية في المحاور» يجمع الرموز التي استعملتها المحاور للملف نفسه.\n\n| الرمز | المرجع | اسم الملف | التسمية في المحاور | الأبواب | الصفحات المستشهد بها |\n|---|---|---|---|---|---|\n'
for c in canon_order:
    fe = FILES[c]
    files_md += f'| {c} | {fe["title"]} | {fe["file"]} | {"، ".join(sorted(fe["labels"]))} | {"، ".join(map(str, sorted(fe["parts"])))} | {"، ".join(map(str, sorted(fe["pages"])))} |\n'
unused_files = [c for c in FILES if c not in canon_order]

full = front + '\n' + '\n'.join(parts_md) + '\n' + gl_md + '\n' + fig_md + '\n' + ref_md + '\n' + files_md
open(M + '/full.md', 'w', encoding='utf-8').write(full)
json.dump({f'ax{i}': {str(n): KEY[(i, n)] for n in sorted(AX[i]['refs']) if (i, n) in KEY} for i in range(1, 13)},
          open(M + '/renumber_map.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
state = dict(
    part_local={i: PART_LOCAL[i] for i in PART_LOCAL},
    refs={i: {n: r for n, r in AX[i]['refs'].items()} for i in AX},
    key={f'{i}:{n}': g for (i, n), g in KEY.items()},
    gl={f'{k[0]}|{k[1]}': v for k, v in GL.items()},
    glossary_raw=sum(len(AX[i]['gloss']) for i in AX), glossary_merged=len(G),
    glossary_merges=[(g['en'], g['axes'], g['merged']) for g in G if g['merged']],
    figs=[f[0] for f in FIG], unused_files=unused_files, log=log,
    titles={i: AX[i]['title'] for i in AX})
json.dump(state, open(M + '/build/state.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('unified refs', len(GL), 'raw refs', sum(len(AX[i]['refs']) for i in AX), 'glossary', len(G), 'of', state['glossary_raw'], 'figs', len(FIG))
print('warnings', log['warnings']); print('unused files', unused_files)
for x in log['removed_title_lines']: print('removed', x)
print('pointer rewrites', len(log['pointer_rewrites']))
