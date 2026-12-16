import json,re,os
M=json.load(open('../renumber_map_v2.json'))
W=json.load(open('widgets_v2.json'))
os.makedirs('widgets_v2_code',exist_ok=True)
out=[]
for w in W:
    ax=w['axis']; f=w['fid']
    code=open(f'widgets_src/ax{ax}_{f}.jsx').read()
    m=M[f'ax{ax}']
    loc=[int(x) for x in re.findall(r'\[(\d+)\]',code)]
    new=re.sub(r'\[(\d+)\]',lambda mo:'['+str(m[mo.group(1)])+']',code)
    glob=[int(x) for x in re.findall(r'\[(\d+)\]',new)]
    ok = loc==w['cites_local'] and glob==w['cites_global'] and all(1<=g<=586 for g in glob)
    # widening: per text line chars added
    grow=max([len(str(m[str(l)]))-len(str(l)) for l in loc] or [0])
    open(f'widgets_v2_code/ax{ax}_{f}.jsx','w').write(new)
    out.append((f,ok,len(loc),grow,len(new)))
    print(f,ok,len(loc),'grow',grow,len(new))
print('ALL OK',all(o[1] for o in out))
