"""Locate the features that actually prevent the requested exterior rolling estimate.
The integer leaf cover is an input. The real-valued station diagnostics do not certify a tube."""
from pathlib import Path
import gzip, sys
import numpy as np
from collections import Counter
import json
inp=Path('input')
rows=np.loadtxt(next(inp.rglob('hard-edges.txt')),dtype=np.int64)
# Locate the directed 8192-interval bank, rather than a different coarser edge bank.
for f in inp.rglob('*.txt'):
    if 'edge' in f.name:
        test=np.loadtxt(f,dtype=np.int64)
        if test.ndim==2 and test.shape[1]==17 and sum(test[:,8]==20)==8192:
            rows=test;break
assert sum(rows[:,8]==20)==8192
O=np.array([.08,-1.965,.525]);M=np.array([-.0672071,-1.5809357,1.3798040]);Q=10**7;B=.98
sites=rows[:,:3]/Q;d=sites-O
terr=rows[:,7]/Q;berr=rows[:,3]/Q;tan=rows[:,4:7]/Q
dtype=np.dtype([('p','<i8',(3,)),('h','<i8'),('lev','<i4'),('mask','<u4')])
def unpack(file):return np.frombuffer(gzip.open(file,'rb').read(),dtype=dtype)
def per_record(raw):
    p=raw['p']/Q;u=p-O;t=np.clip((d@u)/(u@u),0,1);w=d-t[:,None]*u;nr=np.linalg.norm(w,axis=1);em=np.minimum(nr-B+berr,1)
    h=raw['h']/Q;mask=int(raw['mask']);record=[]
    for edge in range(21):
        if not(mask>>edge&1):continue
        ids=np.flatnonzero(rows[:,8]==edge)
        # Discard certified interior curve intervals that cannot be stationary at this specific p.
        possible=ids[(rows[ids,9]==0)|(np.abs(np.sum(tan[ids]*w[ids],axis=1))<B*terr[ids]+2.1*berr[ids]+4*h)]
        if not len(possible): possible=ids
        k=possible[np.argmin(np.abs(nr[possible]-B))]
        j=ids[np.argmin(nr[ids])]
        record.append(dict(edge=edge,station=rows[k,10:12].tolist(),t=round(t[k],7),foot=(O+t[k]*u).round(7).tolist(),b=sites[k].round(7).tolist(),normal=(w[k]/nr[k]).round(7).tolist(),distance=round(nr[k],7),rigorous_point_exclusion_margin=round(float(B-nr[j]-berr[j]-h*np.sqrt(3)),8)))
    return dict(p=p.round(7).tolist(),level=int(raw['lev']),mask=mask,rows=record)
out=Path('diagnosis');out.mkdir()
for f in sorted(inp.rglob('*.bin.gz')):
    a=unpack(f);assert len(a) in (9053,23)
    ranges={}
    for l in sorted(set(a['lev'])):
        for m in sorted(set(a['mask'][a['lev']==l])):
            g=a[(a['lev']==l)&(a['mask']==m)];p=g['p']/Q;lo=p.min(axis=0);hi=p.max(axis=0);mid=(lo+hi)/2
            rec=per_record(g[np.argmin(np.linalg.norm(p-mid,axis=1))])
            ranges[f'{l}-{m}']=dict(count=len(g),lower=lo.tolist(),upper=hi.tolist(),middle=rec)
            if l>=8 or len(a)==23:print('extremum',l,m,len(g),'range',lo,hi,'witness',json.dumps(rec,separators=(',',':')),flush=True)
    data=[per_record(g) for g in a if g['lev']>=8]
    (out/(f.name+'.json')).write_text(json.dumps(dict(source=f.name,count=len(a),ranges=ranges,worst=data),separators=(',',':')))
    print('total',f,len(a),'classes',len(ranges),flush=True)
