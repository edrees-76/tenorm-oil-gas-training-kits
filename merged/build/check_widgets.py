#!/usr/bin/env python3
"""check_widgets.py RESULTFILE FIG1,FIG2,... : compare live merged-doc widget code (batch read, cyclic order) to widgets_v2_code"""
import json,sys,glob
f,figs=sys.argv[1],sys.argv[2].split(',')
raw=open(f).read()
try:
    d=json.loads(raw); t=[x['text'] for x in d if '"acks"' in x['text']][0] if isinstance(d,list) else raw
except Exception: t=raw
j=json.JSONDecoder().raw_decode(t)[0]
for k,a in enumerate(j['acks']):
    fig=figs[k%len(figs)]
    c=a['value']['code']
    exp=open(glob.glob(f'widgets_v2_code/ax*_{fig}.jsx')[0]).read()
    print(fig,'IDENTICAL' if c.rstrip()==exp.rstrip() else 'DIFF', len(c),len(exp))
