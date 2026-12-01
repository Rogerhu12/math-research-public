"""Use exact radial-Gram subtraction to retain all original and signed four-companion sources."""
import argparse
import bisect
from fractions import Fraction as F
import gzip,hashlib,importlib.util,json
from pathlib import Path
import numpy as np

def sha(b):return hashlib.sha256(b).hexdigest()
def canon(v):return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()
def main():
    p=argparse.ArgumentParser()
    for n in ('repo','work','grams'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--changed-cells',choices=(257,321),type=int,required=True)
    p.add_argument('--base-sha',required=True)
    a=p.parse_args();w=a.work;root=a.repo/'topics/visible-flex-exact-nearby/notes'
    dpath=root/'astra-fa7bea82-waist-positive-local-dual.py'
    assert sha(dpath.read_bytes())=='e65a65729137b14f29fcf6df897a288ae009be90370610dd3035a6d9dea9ba1b'
    spec=importlib.util.spec_from_file_location('original_complete_dual',dpath);du=importlib.util.module_from_spec(spec);spec.loader.exec_module(du)
    rates=du.grams(a.repo,a.grams);ends=[x[1] for x in rates]
    plan={257:(193,24701,64,128,'142642590706'),321:(257,32893,416,480,'142642590823')}
    previous,prior_count,lo_cell,hi_cell,job=plan[a.changed_cells]
    base=gzip.decompress((w/f'modified-{previous}-radial-gram.json.gz').read_bytes())
    assert sha(base)==a.base_sha and (previous!=193 or a.base_sha=='9174b164dbb4af85a76effa127d3b7fcafdcdf0bb2d5a53b6b97dd65fd001073')
    original=json.loads(base);den=1<<80;assert original['denominator']==den and original['original_cells']==105213 and original['changed']==prior_count
    G0={k:np.array(original['unmodified'][k],dtype=object) for k in ('J2','O2','D')}
    G1={k:np.array(original['modified'][k],dtype=object) for k in ('J2','O2','D')}
    sources={};recs={};mixed=set()
    rb=(w/'positive-original-radii.json').read_bytes();assert sha(rb)=='a8ea89f6a049a413506e36aa78f9b2066119cec622f80b1fbdc7efa19c39bab0'
    rs=list(map(F,json.loads(rb)))
    for s,t,old in ((lo_cell,hi_cell,False),):
        name=('positive' if old else 'continued')+f'-{s}-{t}';dir=w/'four-grid'
        raw=(dir/(name+'.jsonl')).read_bytes();receipt=(dir/(name+'.receipt.json')).read_bytes();rr=json.loads(receipt)
        assert rr['directions']=='adc3f8ed995eac3a2da7ffc73dc2befc68867e15567086723b878ac5d286b357'
        assert rr['range']==[s,t] and rr['bytes']==len(raw) and rr['rows']==sha(raw)
        assert rr['source']==('4c57bc45813bcfc6917bedeaf1a19e7493fc7481994e2b08b8d663e8d720a59e' if old else 'd429252f324c567d9cf973383ee7bcb238f875547207e6e4dd3cb52180c40d3f')
        assert rr['radial']==list(map(str,(rs[s],rs[t])))
        rows=raw.splitlines(keepends=True);assert len(rows)==t-s;chain=rr['midpoint_ends'][0]
        for i,line in enumerate(rows,s):
            row=json.loads(line);assert row['cell']==i and row['r']==list(map(str,rs[i:i+2]))
            assert row['left']==chain and line==canon(row) and i not in sources;chain=row['right'];sources[i]=row['bands']
        assert chain==rr['midpoint_ends'][1];recs[name]=[sha(raw),sha(receipt)]
    def up(z):return int(-((-z*den)//1))
    def receive(v,dr,i,j,bands,scale):
        H,L,M,T,O=bands;gh,gl,h,l,z,d=scale;assert min(bands)>=0
        v[:,i,j]=[up(gh*H),up(gl*L),up(h*(l*L+z*M)),up(h*O)];dr[j]+=up(d*T)
    am=F(2383968743003,10**13);bm=F(1192029371497,5000000000000)+F(3,32)
    jobs={}
    for tag,lock in [('third8-positive','3875addd58b50c239ede85e5c040fa27a3467bfaa3573a7b1dff8bd09a48dd1b')]:
        data=(w/('grid-'+tag+'-admitted.json')).read_bytes();assert sha(data)==lock;jobs.update(json.loads(data)['jobs'])
    keys=('high65','low64','mean','tent','whole')
    for jid in (job,):
        j=jobs[jid];raw=gzip.decompress((w/'grid-logs'/(jid+'.log.gz')).read_bytes());assert (len(raw),sha(raw))==(j['bytes'],j['sha256'])
        groups=j['terminal']['groups'];s,t=groups[0]['range'];assert all(g['range']==[s,t] for g in groups)
        v=np.zeros((4,t-s,132),dtype=object);dr=np.zeros(132,dtype=object);rows={};scales={}
        for i in range(s,t):
            lo,hi=rs[i:i+2];h=hi-lo;l,r,gh,gl,e,z=rates[bisect.bisect_right(ends,lo)];assert l<=lo<hi<=r
            active=min(hi,bm);tt=0 if active<=lo else ((bm-lo)**3-(bm-active)**3)/(3*(bm-am)**2)
            scales[i]=(du.sqrt_up(h*gh),du.sqrt_up(h*gl),du.sqrt_up(h),e,z,du.sqrt_up(h*tt))
            src=sources[i];assert all(len(src[k])==4 for k in keys)
            for b,zv in enumerate(zip(*(map(F,src[k]) for k in keys),strict=True)):receive(v,dr,i-s,128+b,zv,scales[i])
        key=b' WAIST_POSGRID_ROW '
        for line in raw.splitlines():
            if key not in line:continue
            y=json.loads(line.split(key,1)[1]);i=y['cell'];b,e=y['columns'];src=y['source']
            assert s<=i<t and y['r']==list(map(str,rs[i:i+2])) and set(src)==set(keys) and all(len(src[k])==e-b for k in keys)
            for ci in range(b,e):assert (i,ci) not in mixed;mixed.add((i,ci))
            rows.setdefault((b,e),hashlib.sha256()).update(canon(y))
            for j,zv in enumerate(zip(*(map(F,src[k]) for k in keys),strict=True),b):receive(v,dr,i-s,j,zv,scales[i])
        assert {g['row_chain'] for g in groups}=={x.hexdigest() for x in rows.values()}
        V=v[:3].reshape(3*(t-s),132);O=v[3]
        for k,x in dict(J2=V.T@V,O2=O.T@O,D=dr).items():
            G1[k]+=x;G0[k]-=x[:128,:128] if x.ndim==2 else x[:128]
    assert len(sources)==64 and len(mixed)==8192 and all(np.all(m>=0) for m in G0.values())
    data=canon({'source':sha(Path(__file__).read_bytes()),'original':sha(base),'companion_receipts':recs,'denominator':den,
                'original_cells':105213,'changed':prior_count+len(mixed),'unmodified':{k:v.tolist() for k,v in G0.items()},'modified':{k:v.tolist() for k,v in G1.items()}})
    (w/f'modified-{a.changed_cells}-radial-gram.json.gz').write_bytes(gzip.compress(data,compresslevel=6,mtime=0));print(len(data),sha(data),flush=True)
if __name__=='__main__':main()
