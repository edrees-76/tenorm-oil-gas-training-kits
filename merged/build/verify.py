#!/usr/bin/env python3
import re, json, sys, random, os
sys.path.insert(0, os.path.dirname(__file__))
from common import *
M = '/mnt/project-files/merged'
st = json.load(open(M + '/build/state.json', encoding='utf-8'))
full = open(M + '/full.md', encoding='utf-8').read()
KEY = st['key']; out = []
CIT = re.compile(r'\\\[(\d+)\\\]')
heads = [(m.start(), m.group(0)) for m in re.finditer(r'^# .*$', full, re.M)]
def block(prefix):
    for j, (p, h) in enumerate(heads):
        if h.startswith(prefix):
            e = heads[j+1][0] if j+1 < len(heads) else len(full)
            return full[p:e]
ok_all = True; per_axis = {}
for i in range(1, 13):
    g = block(f'# الباب {i}:').rstrip('\n'); l = st['part_local'][str(i)].rstrip('\n')
    sg, sl = CIT.split(g), CIT.split(l)
    txt_ok = sg[0::2] == sl[0::2]
    pairs = list(zip(sl[1::2], sg[1::2]))
    map_ok = len(sg) == len(sl) and all(KEY.get(f'{i}:{a}') == int(b) for a, b in pairs)
    # back-mapped text identical?
    inv = {}
    for a, b in pairs: inv.setdefault(b, set()).add(a)
    back = CIT.sub(lambda m: '\\[' + str(sorted(inv[m.group(1)])[0] if len(inv[m.group(1)]) == 1 else 'AMB') + '\\]', g)
    amb = {b: sorted(v) for b, v in inv.items() if len(v) > 1}
    back_ok = back == l if not amb else None
    # original citation sequence (card + full text without glossary)
    L, S = sections(load(i))
    full_s = [s for s in S if 'الكاملة' in s[0]][0]; F = L[full_s[1]+1:full_s[2]]
    sub = [k for k, x in enumerate(F) if x.startswith('### ')]
    g0 = [k for k in sub if 'مسرد' in F[k]][0]; g1 = next((k for k in sub if k > g0), len(F))
    orig_seq = re.findall(r'\\\[(\d+)\\\]', '\n'.join(F[:g0] + F[g1:]))
    card = [s for s in S if 'بطاقة' in s[0]][0]; ct = '\n'.join(L[card[1]:card[2]])
    m1 = re.search(r'الأهداف القابلة للقياس</span></strong></td>\s*<td>(.*?)</td>', ct, re.S)
    m0 = re.search(r'الهدف العام</span></strong></td>\s*<td>(.*?)</td>', ct, re.S)
    card_seq = (re.findall(r'\[(\d+)\]', m0.group(1)) if m0 else []) + (re.findall(r'\[(\d+)\]', m1.group(1)) if m1 else [])
    seq_ok = sl[1::2] == card_seq + orig_seq
    per_axis[i] = dict(citations=len(pairs), distinct_local=len(set(sl[1::2])), text_identical=txt_ok, map_ok=map_ok,
                       backmap_identical=back_ok, ambiguous_globals=amb, seq_matches_original=seq_ok)
    ok_all &= txt_ok and map_ok and seq_ok and back_ok is not False
# list checks
rr = block('# المراجع الموحدة')
listed = [int(x) for x in re.findall(r'^\| \\\[(\d+)\\\] \|', rr, re.M)]
body = full.replace(rr, '')
cited = [int(x) for x in CIT.findall(body)]
first = []
for c in cited:
    if c not in first: first.append(c)
res = dict(n_listed=len(listed), consecutive=listed == list(range(1, len(listed)+1)),
           missing_from_list=sorted(set(cited) - set(listed)), unused_in_list=sorted(set(listed) - set(cited)),
           first_appearance_monotonic=first == sorted(first), per_axis=per_axis, all_ok=ok_all)
# spot check
random.seed(15)
refs = st['refs']; spot = []
rows_by_n = {int(m.group(1)): m.group(0) for m in re.finditer(r'^\| \\\[(\d+)\\\] \| ([^|]+) \| (\d+) \| ([^|]*) \|', rr, re.M)}
for k in random.sample(sorted(KEY), 15):
    i, n = k.split(':'); r = refs[i][n]; g = KEY[k]
    row = rows_by_n[g]; parts = [x.strip() for x in row.split('|')]
    spot.append(dict(axis=int(i), local=int(n), axis_row=f"{r['label']} | {r['desc'][:70]}", global_n=g,
                     unified=f"{parts[2]} | p{parts[3]} | {parts[4][:70]}",
                     match=(parts[2] == r['canon'] and int(parts[3]) == r['page'] and r['desc'] in parts[4])))
res['spot_check'] = spot
res['br_leaks'] = full.count('<br'); res['span_leaks'] = full.count('<span'); res['img_html'] = full.count('<img')
res['double_bracket'] = full.count('[[')
json.dump(res, open(M + '/build/verify_result.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ('per_axis', 'spot_check')}, ensure_ascii=False))
for i, v in per_axis.items(): print(i, v)
for s in spot: print(s['match'], s['axis'], s['local'], '->', s['global_n'], '|', s['axis_row'][:60], '||', s['unified'][:60])
