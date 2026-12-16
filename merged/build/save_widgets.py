#!/usr/bin/env python3
"""save_widgets.py RESULTFILE AXIS FIG1,FIG2,...  (batch read result; reads repeated in that fig order cyclically)"""
import json,sys,re,os
f,ax,figs=sys.argv[1],sys.argv[2],sys.argv[3].split(',')
raw=open(f).read()
try:
    d=json.loads(raw); t=d[0]['text'] if isinstance(d,list) else raw
except Exception: t=raw
j=json.JSONDecoder().raw_decode(t)[0]
acks=j['acks']
out='/mnt/project-files/merged/build/widgets_src'
codes={}
for k,a in enumerate(acks):
    fig=figs[k%len(figs)]
    c=a['value']['code']; codes.setdefault(fig,set()).add(c)
for fig,cs in codes.items():
    assert len(cs)==1,(fig,len(cs))
    c=cs.pop(); p=f'{out}/ax{ax}_{fig}.jsx'; open(p,'w').write(c)
    print(fig,len(c),'cites',len(re.findall(r'\[(\d+)\]',c)),'pub',[a['value'].get('pub') for a in acks][:1])
