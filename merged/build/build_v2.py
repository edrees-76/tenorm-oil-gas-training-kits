#!/usr/bin/env python3
"""V2: merged volume = COMPLETE kit of Axes 1-12 (card, trainee text, full text, trainer notes, slides,
summary sheet, assessment) with unified references, glossary, figure list.
Inputs: /mnt/project-files/merged/src_v2/axN/axN.md (pandoc gfm of the CURRENT exports).
Outputs: merged/full_v2.md, merged/renumber_map_v2.json, build/state_v2.json, build/img_v2/*, build/widgets_v2.json"""
import re, json, os, html, sys, subprocess
from PIL import Image

M = '/mnt/project-files/merged'
SRC = M + '/src_v2'
IMG = M + '/build/img_v2'
os.makedirs(IMG, exist_ok=True)
ORD = ['الأول','الثاني','الثالث','الرابع','الخامس','السادس','السابع','الثامن','التاسع','العاشر','الحادي عشر','الثاني عشر']
NB = ' '
CANON_BY_FILE = {
 'Evaluation_of_radiation_hazard_potential.pdf': 'Egypt 2014',
 'Technologically enhanced naturally occurring radioactive materials.pdf': 'Kuwait 2009',
 'مراجع جديدة/TCS-18-R1_A_web.pdf': 'TCS-18 (العربي)',
 'مراجع جديدة/TE-2071web.pdf': 'TECDOC-2071',
 'مراجع جديدة/p15912-PUB2120_web.pdf': 'SSR-6 (Rev. 2)',
 'مراجع جديدة/Final_strategy_NORM.pdf': 'UK 2014',
}
# sub-parts in order: (source ## heading key, letter, displayed name)
SUBPARTS = [('بطاقة المحور', 'أ', 'بطاقة المحور'),
            ('المحتوى العلمي', 'ب', 'المحتوى العلمي (نص المتدرب)'),
            ('المادة العلمية الكاملة', 'ج', 'المادة العلمية الكاملة (للقراءة والمرجع)'),
            ('ملاحظات المدرب', 'د', 'ملاحظات المدرب'),
            ('مخطط الشرائح', 'هـ', 'مخطط الشرائح'),
            ('ورقة ملخص المتدرب', 'و', 'ورقة ملخص المتدرب'),
            ('أسئلة التقييم', 'ز', 'أسئلة التقييم')]
EXTRA_INTO = {'الخريطة الكاملة': 'ورقة ملخص المتدرب'}   # ax12: extra ## folded (as ###) into the summary sub-part
DROP = ('قائمة الأشكال', 'المراجع')                   # replaced by unified back matter
# cleanups (pointer sentences to per-axis back matter) — exact replacements, counted
CLEAN = [
 (r'قائمة المراجع آخر المحور \(اسم الملف ورقم صفحة PDF\)', 'قائمة «المراجع الموحدة» في آخر الوثيقة (اسم الملف ورقم صفحة PDF)'),
 (r'قائمة المراجع آخر المحور', 'قائمة «المراجع الموحدة» في آخر الوثيقة'),
 (r'«قائمة الأشكال» آخر المحور', '«قائمة الأشكال الموحدة» في آخر الوثيقة'),
 (r'وقائمة الأشكال كاملة قبل المراجع', 'وقائمة الأشكال كاملة في «قائمة الأشكال الموحدة» في آخر الوثيقة'),
]
log = {'cleanups': [], 'warnings': [], 'widgets': [], 'photos': []}
strip_span = lambda s: re.sub(r'</?span[^>]*>', '', s)
head_text = lambda l: strip_span(re.sub(r'^#+\s*', '', l)).strip()

def tok(s, i):
    return re.sub(r'\\\[(\d+)\\\]', lambda m: f'⟦{i}:{m.group(1)}⟧', s)

def rows(tbl_lines):
    res = []
    for l in tbl_lines:
        if not l.startswith('|'): continue
        if re.match(r'^\|[-:| ]+\|$', l.strip()): continue
        res.append([strip_span(c).strip() for c in l.strip()[1:-1].split('|')])
    return res

def html_table_to_md(t):
    t = strip_span(t)
    t = re.sub(r'<colgroup>.*?</colgroup>', '', t, flags=re.S)
    t = re.sub(r'<(td|th)>(.*?)</\1>', lambda m: f'<{m.group(1)}><p>' + re.sub(r'<br\s*/?>\s*', '</p><p>', m.group(2)) + f'</p></{m.group(1)}>', t, flags=re.S)
    o = subprocess.run(['pandoc', '-f', 'html', '-t', 'markdown-smart', '--columns=160'], input=t, capture_output=True, text=True, check=True).stdout
    return o.strip('\n')

def load(i): return open(f'{SRC}/ax{i}/ax{i}.md', encoding='utf-8').read()

AX = {}
for i in range(1, 13):
    md = load(i)
    md = re.sub(r'<table>.*?</table>', lambda m: html_table_to_md(m.group(0)), md, flags=re.S)
    L = md.split('\n')
    t = head_text(L[0])
    m = re.search(r'المحور (?:الحادي عشر|الثاني عشر|\S+)\s*[:—–]\s*(.+)$', t)
    title = m.group(1).strip()
    S = []
    for k, l in enumerate(L):
        if l.startswith('## '): S.append([head_text(l), k, None])
    for j in range(len(S)): S[j][2] = S[j+1][1] if j+1 < len(S) else len(L)
    def sec(key):
        c = [s for s in S if s[0].startswith(key)]
        if len(c) != 1: sys.exit(f'ax{i}: section {key}: {c}')
        return c[0]
    used = set()
    # ---- figure list (types)
    fl = sec('قائمة الأشكال'); used.add(fl[0])
    figrows = rows(L[fl[1]:fl[2]])[1:]
    figtype = {re.sub('الشكل ', '', r[0]).strip(): r for r in figrows}
    orig = {f for f, r in figtype.items() if 'رسم' in r[2] and 'منقول' not in r[2]}
    fig_notes = [strip_span(x).strip() for x in L[fl[1]+1:fl[2]] if x.strip() and not x.startswith('|')]
    for pat, rep in CLEAN:
        fig_notes = [re.sub(pat, rep, x) for x in fig_notes]
    # ---- refs + files
    rf = sec('المراجع'); used.add(rf[0])
    rr = rows(L[rf[1]:rf[2]])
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
    # ---- sub-parts
    subs = []; gloss = []; widgets = []; photos = []
    for key, letter, name in SUBPARTS:
        s = sec(key); used.add(s[0])
        F = L[s[1]+1:s[2]]
        for ek, into in EXTRA_INTO.items():
            if into == key:
                for s2 in S:
                    if s2[0].startswith(ek):
                        used.add(s2[0]); F = F + ['', '### ' + s2[0]] + L[s2[1]+1:s2[2]]
        if key == 'المادة العلمية الكاملة':
            sub = [k for k, x in enumerate(F) if x.startswith('### ')]
            g0 = [k for k in sub if 'مسرد' in F[k]][0]
            g1 = next((k for k in sub if k > g0), len(F))
            gloss = [dict(ar=r[0], en=r[1], defn=r[2], ref=r[3], ax=i) for r in rows(F[g0:g1])[1:]]
            F = F[:g0] + F[g1:]
        out = []; k = 0
        while k < len(F):
            x = F[k]
            if '<img' in x:
                cap = None
                for j in range(k+1, min(k+9, len(F))):
                    mm = re.match(r'\*الشكل (\d+-\d+)', strip_span(F[j]).strip())
                    if mm: cap = (j, mm.group(1)); break
                if cap is None: sys.exit(f'ax{i}: no caption after image line {k}')
                j, fid = cap
                src = re.search(r'src="([^"]+)"', x).group(1)
                alt = html.unescape(re.search(r'alt="([^"]*)"', x).group(1)) if 'alt="' in x else ''
                if fid in orig:
                    between = [strip_span(y).strip() for y in F[k+1:j] if y.strip()]
                    wid = f'{fid}' if fid not in [w['fid'] for w in widgets] else f'{fid}b'
                    widgets.append(dict(fid=fid, ph=f'WIDGETPH-{wid}', embed_caption=(between[0] if between else alt), alt=alt, part=letter, src=src))
                    out += [f'WIDGETPH-{wid}', '']
                    k = j; continue
                w = float(re.search(r'width:([\d.]+)in', x).group(1))
                name_ = f'ax{i}_' + os.path.splitext(os.path.basename(src))[0] + '.jpg'
                im = Image.open(src)
                if im.mode in ('RGBA', 'LA', 'P'):
                    im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[-1]); im = bg
                else: im = im.convert('RGB')
                if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
                im.save(f'{IMG}/{name_}', 'JPEG', quality=85)
                w = min(w, 6.0)
                out.append(f'![]({IMG}/{name_}){{width={w:.2f}in}}')
                photos.append(dict(fid=fid, img=name_, part=letter))
                k += 1; continue
            y = strip_span(x)
            if y.startswith('|'):
                y = re.sub(r' {2,}', ' ', y); y = re.sub(r'-{3,}', '---', y)
            for pat, rep in CLEAN:
                y2 = re.sub(pat, rep, y)
                if y2 != y: log['cleanups'].append([i, letter, pat]); y = y2
            out.append(y)
            k += 1
        while out and not out[0].strip(): out.pop(0)
        while out and not out[-1].strip(): out.pop()
        body = '\n'.join(out)
        if re.search(r'(?<!\\)\[\d+\](?!\()', body): log['warnings'].append(f'ax{i}/{letter}: unescaped [n] in body')
        subs.append((letter, name, body))
    left = [s[0] for s in S if s[0] not in used]
    if left: log['warnings'].append(f'ax{i}: unhandled sections {left}')
    shown = {w['fid'] for w in widgets} | {p['fid'] for p in photos}
    missing = [f for f in figtype if f not in shown]
    if missing: log['warnings'].append(f'ax{i}: figures in list but not shown: {missing}')
    AX[i] = dict(title=title, subs=subs, gloss=gloss, refs=refs, files=files, figrows=figtype,
                 widgets=widgets, photos=photos, fig_notes=fig_notes, orig=sorted(orig, key=lambda s: int(s.split('-')[1])))

# ---------------- Part texts (local, escaped citations)
def subhead(i, letter, name): return f'## الباب {i} · {letter}. {name}'
PART_LOCAL = {}
for i, a in AX.items():
    PART_LOCAL[i] = f'# الباب {i}: {a["title"]}\n\n' + '\n\n'.join(subhead(i, l, n) + '\n\n' + b for l, n, b in a['subs']) + '\n'

# ---------------- glossary merge (as v1)
def en_key(s): return re.sub(r's$', '', re.sub(r'[^a-z0-9]', '', re.sub(r'\(.*?\)', '', s.lower())))
def ar_key(s):
    s = re.sub(r'\(.*?\)', '', s); s = re.sub('[ً-ْـ]', '', s)
    s = re.sub('[أإآ]', 'ا', s).replace('ة', 'ه').replace('ى', 'ي')
    return re.sub(r'[^ء-ي]', '', s)
def dnorm(s): return re.sub(r'\W', '', re.sub(r'\\\[\d+\\\]', '', s))
G = []
for i in range(1, 13):
    for e in AX[i]['gloss']:
        ek, ak = en_key(e['en']), ar_key(e['ar'])
        hit = next((g for g in G if (ek and ek == g['ek']) or (ak and ak in g['aks'])), None)
        e2 = dict(e); e2['ref'] = tok(e['ref'], i)
        if hit is None:
            G.append(dict(ek=ek, aks={ak}, arv=[e['ar']], env=[e['en'].strip()], en=e['en'], ar=e['ar'], defn=tok(e['defn'], i), refs=[e2['ref']], axes=[i], merged=[], dropped_def_cites=[]))
        else:
            if i not in hit['axes']: hit['axes'].append(i)
            hit['aks'].add(ak); hit['merged'].append((i, e['ar'], e['en']))
            nod = lambda z: re.sub('[ً-ْـ]', '', z).strip()
            if all(nod(e['ar']) != nod(v) for v in hit['arv']):
                hit['arv'].append(e['ar']); hit['ar'] += f'؛ وفي الباب {i}: {e["ar"]}'
            hit['env'].append(e['en'].strip())
            if dnorm(e['defn']) != dnorm(hit['defn']):
                hit['defn'] += f' (انظر أيضًا الباب {i})'
                extra = tok(''.join(re.findall(r'\\\[\d+\\\]', e['defn'])), i)
                if extra: hit['dropped_def_cites'].append((i, extra))
                e2['ref'] = e2['ref'] + extra
            hit['refs'].append(e2['ref'])
for g in G:
    v = []
    for x in g['env']:
        if x.lower() not in [y.lower() for y in v]: v.append(x)
    v = [x for x in v if not any(x != y and x.lower() in y.lower() for y in v)]
    g['en'] = ' / '.join(v)
G.sort(key=lambda g: re.sub(r'^[^A-Za-z0-9]+', '', g['en']).lower())

# ---------------- figure list: ALL figures of every axis (all are shown now)
FIG = []
for i in range(1, 13):
    for fid, r in sorted(AX[i]['figrows'].items(), key=lambda x: int(x[0].split('-')[1].split()[0])):
        kind = r[2]
        FIG.append((fid, r[1], kind, tok(r[3], i), i))

# ---------------- global numbering by first appearance
seq = [tok(PART_LOCAL[i], i) for i in range(1, 13)]
# widget citations count at the placeholder position (they are drawn in the picture there)
WSRC = M + '/build/widgets_src'
WCITE = {}
for i in range(1, 13):
    for w in AX[i]['widgets']:
        code = open(f'{WSRC}/ax{i}_{w["fid"]}.jsx', encoding='utf-8').read()
        WCITE[(i, w['ph'])] = [int(x) for x in re.findall(r'\[(\d+)\]', code)]
def expand(s, i):
    return re.sub(r'WIDGETPH-[0-9b-]+', lambda m: m.group(0) + ''.join(f'⟦{i}:{n}⟧' for n in WCITE[(i, m.group(0))]), s)
seq_num = [expand(seq[i-1], i) for i in range(1, 13)]
gl_rows = [f'| {g["en"]} | {g["ar"]} | {g["defn"]} | {"".join(g["refs"])} | {"، ".join(map(str, g["axes"]))} |' for g in G]
fig_rows = [f'| {f} | {d} | {t} | {s} | {i} |' for f, d, t, s, i in FIG]
FIGNOTES = [(i, tok(x, i)) for i in range(1, 13) for x in AX[i]['fig_notes']]
fig_rows += [x for _, x in FIGNOTES]
stream = '\n'.join(seq_num) + '\n'.join(gl_rows) + '\n'.join(fig_rows)
KEY = {}; GL = {}; gdata = {}
for m in re.finditer(r'⟦(\d+):(\d+)⟧', stream):
    i, n = int(m.group(1)), int(m.group(2))
    if n not in AX[i]['refs']: sys.exit(f'ax{i} cites [{n}] not in its list')
    r = AX[i]['refs'][n]; key = (r['canon'], r['page'])
    if key not in GL:
        GL[key] = len(GL) + 1; gdata[key] = dict(descs=[(i, r['desc'])])
    KEY[(i, n)] = GL[key]
    gd = gdata[key]
    if all(dnorm(r['desc']) != dnorm(d) for _, d in gd['descs']):
        gd['descs'].append((i, r['desc']))
def render(s):
    return re.sub(r'⟦(\d+):(\d+)⟧', lambda m: f'\\[{KEY[(int(m.group(1)), int(m.group(2)))]}\\]', s)
def dedup_cites(s):
    seen = []; [seen.append(x) for x in re.findall(r'\\\[(\d+)\\\]', s) if x not in seen]
    return ''.join(f'\\[{x}\\]' for x in seen)
cited_in = {}
for i in range(1, 13):
    for m in re.finditer(r'⟦(\d+):(\d+)⟧', seq_num[i-1]):
        cited_in.setdefault(KEY[(i, int(m.group(2)))], set()).add(i)
for s, src in [('\n'.join(gl_rows), 'المسرد'), ('\n'.join(fig_rows), 'قائمة الأشكال')]:
    for m in re.finditer(r'⟦(\d+):(\d+)⟧', s):
        cited_in.setdefault(KEY[(int(m.group(1)), int(m.group(2)))], set()).add(src)

# ---------------- assemble
TITLE = 'المادة العلمية والحقيبة التدريبية الكاملة — المحاور 1 إلى 12: الوقاية من الإشعاع والتعامل الآمن مع NORM وTENORM في النفط والغاز'
parts_md = [render(s) for s in seq]
toc = []
for i in range(1, 13):
    toc.append(f'- الباب {i}: {AX[i]["title"]}')
    toc.append('    - ' + '، '.join(f'{l}. {n}' for l, n, _ in AX[i]['subs']))
toc += ['- المسرد الموحد (عربي/إنجليزي)', '- قائمة الأشكال الموحدة', '- المراجع الموحدة', '- ملفات المراجع']
front = f'''# {TITLE}

16 ديسمبر 2026 · Edrees

## كيف تُقرأ هذه الوثيقة

- تجمع هذه الوثيقة **الحقيبة التدريبية الكاملة** للمحاور الاثني عشر، كلُّ محور في باب مستقل بالترتيب نفسه (الباب 1 = المحور الأول ... الباب 12 = المحور الثاني عشر).
- في كل باب سبعة أجزاء بالترتيب نفسه، ويحمل عنوانُ كل جزء رقمَ الباب وحرف الجزء: أ. بطاقة المحور؛ ب. المحتوى العلمي (نص المتدرب)؛ ج. المادة العلمية الكاملة (للقراءة والمرجع)؛ د. ملاحظات المدرب؛ هـ. مخطط الشرائح؛ و. ورقة ملخص المتدرب؛ ز. أسئلة التقييم.
- نُقل نص كل جزء كما هو في حقيبة المحور، وبقيت أرقام أقسامه وأشكاله المحلية (مثل «القسم 3» و«الشكل 2-4») كما في المحور.
- الرسوم التوضيحية الأصلية التي أُعدّت للتدريب معروضة في مواضعها، وأُعيد بناؤها بأرقام المراجع الموحدة؛ والصور والأشكال المنقولة من المصادر معروضة مع تعليقاتها ومفاتيحها العربية.
- حلّت محلَّ مسرد كل محور وقائمة أشكاله وقائمة مراجعه وجدول ملفاته أربعةُ ملاحق موحدة في آخر الوثيقة: «المسرد الموحد» و«قائمة الأشكال الموحدة» و«المراجع الموحدة» و«ملفات المراجع».
- **الترقيم موحد:** الأرقام بين القوسين [n] في كل الأبواب وفي الرسوم التوضيحية تشير إلى قائمة «المراجع الموحدة» في آخر الوثيقة (رُقّمت بحسب أول ظهور في هذه الوثيقة)، لا إلى قوائم المحاور الأصلية. وما بقي في النص من إحالة إلى «قائمة المراجع» أو «قائمة الأشكال» فالمقصود به القائمة الموحدة.
- أرقام الصفحات هي أرقام صفحات ملف PDF كما في مجلد المشروع.
- ما كان صياغة تدريبية أو اقتراحًا لا مأخوذًا من الملفات فهو معلَّم بذلك داخل النص («توضيح تدريبي» أو «اقتراح تدريبي، غير مأخوذ من الملفات»).
- قاعدة المصطلحات: الكلمة البسيطة أولًا، ثم المصطلح العربي الرسمي للوكالة الدولية للطاقة الذرية بين قوسين.
- في Claude Docs قُسمت الوثيقة إلى ثلاثة تبويبات لأن للتبويب الواحد حدًّا أقصى من الحجم: «الأبواب 1–6» (وفيه هذه المقدمة)، و«الأبواب 7–12»، و«الملاحق الموحدة» (المسرد والأشكال والمراجع والملفات). أما ملف Word المصدَّر فوثيقة واحدة متصلة.

## المحتويات

''' + '\n'.join(toc) + '\n'

gl_md = '# المسرد الموحد (عربي/إنجليزي)\n\nمرتب أبجديًا بالإنجليزية. عمود «الباب» يذكر الأبواب التي ورد المصطلح في مسردها؛ وعند اختلاف التعريف بين المحاور أُبقي الأول وأُشير إلى غيره بعبارة «انظر أيضًا الباب N».\n\n| English | المصطلح بالعربية | التعريف | المرجع | الباب |\n|---|---|---|---|---|\n' + \
    '\n'.join(f'| {g["en"]} | {g["ar"]} | {render(g["defn"])} | {dedup_cites(render("".join(g["refs"])))} | {"، ".join(map(str, g["axes"]))} |' for g in G) + '\n'
fig_md = '# قائمة الأشكال الموحدة\n\nكل أشكال المحاور الاثني عشر، وكلها معروضة في مواضعها من الأبواب: الرسوم التوضيحية الأصلية التي أُعدّت للتدريب، والصور والأشكال المنقولة من المصادر. رقم الشكل محلي في بابه (الشكل N-M في الباب N).\n\n| الشكل | الوصف | النوع | المصدر | الباب |\n|---|---|---|---|---|\n' + \
    '\n'.join(f'| {f} | {d} | {t} | {render(s)} | {i} |' for f, d, t, s, i in FIG) + '\n' + \
    '\n## ملاحظات قوائم الأشكال في المحاور\n\n' + '\n\n'.join(f'**الباب {i}:** {render(x)}' for i, x in FIGNOTES) + '\n'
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
ref_md = '# المراجع الموحدة\n\nالرقم هو رقم الاستشهاد [n] في الأبواب وفي الرسوم التوضيحية. الصفحة = أول رقم صفحة ملف PDF في الموضع المستشهد به؛ والوصف يحفظ نص الصفحة والبند كما ورد في قائمة المحور، وإذا اختلف الوصف بين المحاور أُضيف وصف الباب الآخر. العمود الأخير يذكر الأبواب (أو المسرد وقائمة الأشكال) التي يُستشهد فيها بالمرجع.\n\n| رقم | المرجع | الصفحة | الوصف | يُستشهد به في |\n|---|---|---|---|---|\n' + '\n'.join(ref_lines) + '\n'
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
open(M + '/full_v2.md', 'w', encoding='utf-8').write(full)
TABS = [front + '\n' + '\n'.join(parts_md[0:6]), '\n'.join(parts_md[6:12]), gl_md + '\n' + fig_md + '\n' + ref_md + '\n' + files_md]
assert '\n'.join([TABS[0], TABS[1], TABS[2]]) .replace('\n','') == full.replace('\n','')
for k, t in enumerate(TABS, 1):
    open(M + f'/build/tab{k}_v2.md', 'w', encoding='utf-8').write(t)
rmap = {f'ax{i}': {str(n): KEY[(i, n)] for n in sorted(AX[i]['refs']) if (i, n) in KEY} for i in range(1, 13)}
json.dump(rmap, open(M + '/renumber_map_v2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
unused_local = {i: sorted(n for n in AX[i]['refs'] if (i, n) not in KEY) for i in range(1, 13)}
W = []
for i in range(1, 13):
    for w in AX[i]['widgets']:
        W.append(dict(axis=i, **{k: v for k, v in w.items()}))
for w in W:
    w['cites_local'] = WCITE[(w['axis'], w['ph'])]; w['cites_global'] = [KEY[(w['axis'], n)] for n in w['cites_local']]
json.dump(W, open(M + '/build/widgets_v2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
state = dict(
    part_local={i: PART_LOCAL[i] for i in PART_LOCAL},
    refs={i: {n: r for n, r in AX[i]['refs'].items()} for i in AX},
    key={f'{i}:{n}': g for (i, n), g in KEY.items()},
    gl={f'{k[0]}|{k[1]}': v for k, v in GL.items()},
    glossary_raw=sum(len(AX[i]['gloss']) for i in AX), glossary_merged=len(G),
    glossary_merges=[(g['en'], g['axes'], g['merged']) for g in G if g['merged']], glossary_dropped_def_cites=[(g['en'], g['dropped_def_cites']) for g in G if g['dropped_def_cites']],
    figs=[(f[0], f[4], f[2]) for f in FIG], photos={i: AX[i]['photos'] for i in AX}, unused_files=unused_files,
    unused_local=unused_local, log=log, titles={i: AX[i]['title'] for i in AX})
json.dump(state, open(M + '/build/state_v2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('unified refs', len(GL), 'raw refs', sum(len(AX[i]['refs']) for i in AX), 'used local', len(KEY),
      'glossary', len(G), 'of', state['glossary_raw'], 'figs', len(FIG), 'widgets', len(W), 'photos', sum(len(AX[i]['photos']) for i in AX))
print('per-axis refs', {i: len(AX[i]['refs']) for i in AX})
print('unused local', {i: v for i, v in unused_local.items() if v})
print('warnings', log['warnings']); print('unused files', unused_files)
print('cleanups', len(log['cleanups']), log['cleanups'])
