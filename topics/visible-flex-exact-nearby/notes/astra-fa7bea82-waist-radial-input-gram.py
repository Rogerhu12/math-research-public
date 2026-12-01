"""Form the full original-column joint radial Gram majorants on the 37-job mask."""
import argparse
import bisect
from fractions import Fraction as F
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

def sha(b):return hashlib.sha256(b).hexdigest()
def canon(v):return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()

def main():
    p=argparse.ArgumentParser()
    for n in ('repo','work','grams'):p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args();w=a.work;notes=a.repo/'topics/visible-flex-exact-nearby/notes'
    dpath=notes/'astra-fa7bea82-waist-positive-local-dual.py'
    assert sha(dpath.read_bytes())=='e65a65729137b14f29fcf6df897a288ae009be90370610dd3035a6d9dea9ba1b'
    spec=importlib.util.spec_from_file_location('original_complete_dual',dpath);du=importlib.util.module_from_spec(spec);spec.loader.exec_module(du)
    rates=du.grams(a.repo,a.grams);ends=[x[1] for x in rates]
    names=('17','4','next4','third4-negative','third8-positive')
    hashes=('07143951accee0e1db3ef6280d77b5162eb19c30c401dc6c32a03fd06efdcfaa','71dcf215c47100ab13185b321a78c5e1e114a04572f55b7642ce4e9847e22d73','b1bacd8f47823d0c25e20cf2ff7344d4ee411edaf45c111620e78b69434e4615','feb6738fe17107ad73dd869743c1908949fdef423a5c868df1f841ae1db7ea79','3875addd58b50c239ede85e5c040fa27a3467bfaa3573a7b1dff8bd09a48dd1b')
    jobs={}
    for n,h in zip(names,hashes,strict=True):
        b=(w/('grid-'+n+'-admitted.json')).read_bytes();assert sha(b)==h
        v=json.loads(b)['jobs'];assert not jobs.keys()&v.keys();jobs.update(v)
    assert len(jobs)==37
    rb=(w/'positive-original-radii.json').read_bytes();assert sha(rb)=='a8ea89f6a049a413506e36aa78f9b2066119cec622f80b1fbdc7efa19c39bab0'
    rs=list(map(F,json.loads(rb)));den=1<<80
    D=[0]*128;AJ=np.zeros((128,128),dtype=object);AO=AJ.copy();mask=set();nrow=0
    def up(z):return int(-((-z*den)//1))
    am=F(2383968743003,10**13);bm=F(1192029371497,5000000000000)+F(3,32)
    for job,k in sorted(jobs.items()):
        if k['side']!='positive_state_192':continue
        raw=gzip.decompress((w/'grid-logs'/(job+'.log.gz')).read_bytes())
        assert (len(raw),sha(raw))==(k['bytes'],k['sha256'])
        groups=k['terminal']['groups'];s,t=groups[0]['range'];assert all(g['range']==[s,t] for g in groups)
        v=np.zeros((4,t-s,128),dtype=object);vectors={};scales={}
        for i in range(s,t):
            lo,hi=rs[i:i+2];h=hi-lo;l,r,gH,gL,ell,z=rates[bisect.bisect_right(ends,lo)]
            assert l<=lo<hi<=r
            hi2=min(hi,bm);tent2=0 if hi2<=lo else ((bm-lo)**3-(bm-hi2)**3)/(3*(bm-am)**2)
            scales[i]=(du.sqrt_up(h*gH),du.sqrt_up(h*gL),du.sqrt_up(h),ell,z,du.sqrt_up(h*tent2))
        key=b' WAIST_POSGRID_ROW '
        for line in raw.splitlines():
            if key not in line:continue
            y=json.loads(line.split(key,1)[1]);i=y['cell'];c,e=y['columns'];src=y['source']
            assert s<=i<t and y['r']==list(map(str,rs[i:i+2])) and set(src)=={'high65','low64','mean','tent','whole'}
            assert not mask.intersection((i,j) for j in range(c,e));mask.update((i,j) for j in range(c,e))
            buf=vectors.setdefault((c,e),hashlib.sha256());buf.update(canon(y))
            gH,gL,root,ell,z,spsi=scales[i]
            for j,(H,L,M,T,O) in enumerate(zip(*(map(F,src[l]) for l in ('high65','low64','mean','tent','whole')),strict=True),c):
                assert j<e and min(H,L,M,T,O)>=0
                v[:,i-s,j]=[up(gH*H),up(gL*L),up(root*(ell*L+z*M)),up(root*O)]
                D[j]+=up(spsi*T)
        assert {g['row_chain'] for g in groups}=={h.hexdigest() for h in vectors.values()}
        aJ=v[:3].reshape(3*(t-s),128);aO=v[3];AJ+=aJ.T@aJ;AO+=aO.T@aO;nrow+=t-s
    assert (nrow,len(mask))==(832,105213)
    data=canon({'source':sha(Path(__file__).read_bytes()),'admissions':hashes,'denominator':den,'cells':len(mask),
                'J2':AJ.tolist(),'O2':AO.tolist(),'D':D})
    (w/'original-37-radial-gram.json.gz').write_bytes(gzip.compress(data,compresslevel=6,mtime=0))
    print(len(data),sha(data),flush=True)
if __name__=='__main__':main()
