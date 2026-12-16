#!/usr/bin/env python3
"""Round-trip verification of full_v2.md against the axis sources (src_v2) and renumber_map_v2.json."""
import re, json, random
M = '/mnt/project-files/merged'
st = json.load(open(M + '/build/state_v2.json', encoding='utf-8'))
W = json.load(open(M + '/build/widgets_v2.json', encoding='utf-8'))
rmap = json.load(open(M + '/renumber_map_v2.json', encoding='utf-8'))
full = open(M + '/full_v2.md', encoding='utf-8').read()
KEY = st['key']
CIT = re.compile(r'\\\[(\d+)\\\]')
heads = [(m.start(), m.group(0)) for m in re.finditer(r'^# .*$', full, re.M)]
def block(prefix):
    for j, (p, h) in enumerate(heads):
        if h.startswith(prefix):
            e = heads[j+1][0] if j+1 < len(heads) else len(full)
            return full[p:e]
INCLUDED = ('بطاقة المحور', 'المحتوى العلمي', 'المادة العلمية الكاملة', 'ملاحظات المدرب', 'مخطط الشرائح', 'ورقة ملخص المتدرب', 'الخريطة الكاملة', 'أسئلة التقييم')
def raw_seq(i):
    """independent: citation sequence of the included sections in the raw pandoc source (glossary removed)"""
    L = open(f'{M}/src_v2/ax{i}/ax{i}.md', encoding='utf-8').read().split('\n')
    secs = []
    for k, l in enumerate(L):
        if l.startswith('## '): secs.append([re.sub(r'<[^>]+>', '', l[3:]).strip(), k])
    secs = [(t, k, secs[j+1][1] if j+1 < len(secs) else len(L)) for j, (t, k) in enumerate(secs)]
    order = {'ورقة ملخص المتدرب': 5, 'الخريطة الكاملة': 5.5}
    out = []
    for t, a, b in secs:
        if not t.startswith(INCLUDED): continue
        F = L[a+1:b]
        if t.startswith('المادة العلمية الكاملة'):
            sub = [k for k, x in enumerate(F) if x.startswith('### ')]
            g0 = [k for k in sub if 'مسرد' in F[k]][0]; g1 = next((k for k in sub if k > g0), len(F))
            F = F[:g0] + F[g1:]
        txt = '\n'.join(F)
        out += re.findall(r'\\?\[(\d+)\\?\](?!\()', re.sub(r'<img[^>]*>', '', txt))
    return out
ok_all = True; per_axis = {}
for i in range(1, 13):
    g = block(f'# الباب {i}:').rstrip('\n'); l = st['part_local'][str(i)].rstrip('\n')
    sg, sl = CIT.split(g), CIT.split(l)
    txt_ok = sg[0::2] == sl[0::2]
    pairs = list(zip(sl[1::2], sg[1::2]))
    map_ok = len(sg) == len(sl) and all(KEY.get(f'{i}:{a}') == int(b) and rmap[f'ax{i}'][a] == int(b) for a, b in pairs)
    inv = {}
    for a, b in pairs: inv.setdefault(b, set()).add(a)
    amb = {b: sorted(v) for b, v in inv.items() if len(v) > 1}
    # back-map: replace each global with its local (ambiguous ones resolved by position)
    back = CIT.sub(lambda m: '\\[' + (next(iter(inv[m.group(1)])) if len(inv[m.group(1)]) == 1 else 'AMB') + '\\]', g)
    lnorm = CIT.sub(lambda m: '\\[' + ('AMB' if len(inv[str(KEY[f'{i}:{m.group(1)}'])]) > 1 else m.group(1)) + '\\]', l)
    back_ok = back == lnorm
    seq_ok = sl[1::2] == raw_seq(i)
    per_axis[i] = dict(citations=len(pairs), distinct_local=len(set(sl[1::2])), text_identical=txt_ok, map_ok=map_ok,
                       backmap_identical=back_ok, ambiguous_globals=amb, seq_matches_raw_source=seq_ok)
    ok_all &= txt_ok and map_ok and seq_ok and back_ok
# widgets: every remapped label exists and equals the map
wok = all(len(w['cites_local']) == len(w['cites_global']) and all(rmap[f'ax{w["axis"]}'][str(a)] == b for a, b in zip(w['cites_local'], w['cites_global'])) for w in W)
# list checks
rr = block('# المراجع الموحدة')
listed = [int(x) for x in re.findall(r'^\| \\\[(\d+)\\\] \|', rr, re.M)]
body = full.replace(rr, '')
wg = {w['ph']: w['cites_global'] for w in W}
body_w = re.sub(r'WIDGETPH-[0-9b-]+', lambda m: ''.join(f'\\[{n}\\]' for n in wg[m.group(0)]), body)
cited = [int(x) for x in CIT.findall(body_w)]
first = []
for c in cited:
    if c not in first: first.append(c)
local_total = sum(len(v) for v in st['refs'].values())
res = dict(n_listed=len(listed), consecutive=listed == list(range(1, len(listed)+1)),
           missing_from_list=sorted(set(cited) - set(listed)), unused_in_list=sorted(set(listed) - set(cited)),
           first_appearance_monotonic=first == sorted(first), local_refs_total=local_total, local_refs_used=len(KEY),
           local_unused=st['unused_local'], widgets_ok=wok, n_widgets=len(W), per_axis=per_axis, all_ok=ok_all)
random.seed(2026); refs = st['refs']; spot = []
rows_by_n = {int(m.group(1)): m.group(0) for m in re.finditer(r'^\| \\\[(\d+)\\\] \| ([^|]+) \| (\d+) \| ([^|]*) \|', rr, re.M)}
for k in random.sample(sorted(KEY), 20):
    i, n = k.split(':'); r = refs[i][n]; g = KEY[k]
    parts = [x.strip() for x in rows_by_n[g].split('|')]
    spot.append(dict(axis=int(i), local=int(n), axis_row=f"{r['label']} | ص{r['page']} | {r['desc'][:60]}", global_n=g,
                     unified=f"{parts[2]} | p{parts[3]} | {parts[4][:60]}",
                     match=(parts[2] == r['canon'] and int(parts[3]) == r['page'] and r['desc'] in parts[4])))
res['spot_check'] = spot
for k, pat in [('br', '<br'), ('span', '<span'), ('img_html', '<img'), ('double_bracket', '[['), ('dotmd', '.md'), ('s2_trainee', 's2_trainee'),
               ('figures_md', 'figures.md'), ('notes_md', 'notes.md'), ('old_pointer', 'آخر المحور'), ('old_kit_ref', 'في حقيبة المحور')]:
    res['leak_' + k] = full.count(pat)
res['placeholders'] = len(re.findall(r'^WIDGETPH-', full, re.M))
json.dump(res, open(M + '/build/verify_result_v2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ('per_axis', 'spot_check')}, ensure_ascii=False))
for i, v in per_axis.items(): print(i, v)
for s in spot: print(s['match'], s['axis'], s['local'], '->', s['global_n'], '|', s['axis_row'][:50], '||', s['unified'][:50])
