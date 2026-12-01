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
    a=p.parse_args();w=a.work;root=a.repo/'topics/visible-flex-exact-nearby/notes'
    dpath=root/'astra-fa7bea82-waist-positive-local-dual.py'
    assert sha(dpath.read_bytes())=='e65a65729137b14f29fcf6df897a288ae009be90370610dd3035a6d9dea9ba1b'
    spec=importlib.util.spec_from_file_location('original_complete_dual',dpath);du=importlib.util.module_from_spec(spec);spec.loader.exec_module(du)
    rates=du.grams(a.repo,a.grams);ends=[x[1] for x in rates]
    base=gzip.decompress((w/'original-37-radial-gram.json.gz').read_bytes());assert (len(base),sha(base))==(1191519,'1d4743e6eb060fdda851e051349cd71837c10062cb4b31c1839c80fe4bbfb380')
    original=json.loads(base);den=1<<80;assert original['denominator']==den and original['cells']==105213
    G0={k:np.array(original[k],dtype=object) for k in ('J2','O2','D')}
    G1={'J2':np.zeros((132,132),dtype=object),'O2':np.zeros((132,132),dtype=object),'D':np.zeros(132,dtype=object)}
    sources={};recs={};mixed=set()
    rb=(w/'positive-original-radii.json').read_bytes();assert sha(rb)=='a8ea89f6a049a413506e36aa78f9b2066119cec622f80b1fbdc7efa19c39bab0'
    rs=list(map(F,json.loads(rb)))
    for s,t,old in ((63,64,True),(192,224,False),(224,256,False),(352,416,False)):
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
    for tag,lock in [('17','07143951accee0e1db3ef6280d77b5162eb19c30c401dc6c32a03fd06efdcfaa'),('4','71dcf215c47100ab13185b321a78c5e1e114a04572f55b7642ce4e9847e22d73'),('next4','b1bacd8f47823d0c25e20cf2ff7344d4ee411edaf45c111620e78b69434e4615')]:
        data=(w/('grid-'+tag+'-admitted.json')).read_bytes();assert sha(data)==lock;jobs.update(json.loads(data)['jobs'])
    keys=('high65','low64','mean','tent','whole')
    for jid in ('142642590759','142642590742','142642590634'):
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
    assert len(sources)==129 and len(mixed)==16509 and all(np.all(m>=0) for m in G0.values())
    data=canon({'source':sha(Path(__file__).read_bytes()),'original':sha(base),'companion_receipts':recs,'denominator':den,
                'original_cells':105213,'changed':len(mixed),'unmodified':{k:v.tolist() for k,v in G0.items()},'modified':{k:v.tolist() for k,v in G1.items()}})
    (w/'modified-37-radial-gram.json.gz').write_bytes(gzip.compress(data,compresslevel=6,mtime=0));print(len(data),sha(data),flush=True)
if __name__=='__main__':main()
