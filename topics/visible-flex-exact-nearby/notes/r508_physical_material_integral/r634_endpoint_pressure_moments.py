"""Certify the northern/southern endpoint moments of the R607 pressure error."""
import argparse
import gzip
import io
import json
from pathlib import Path
from fractions import Fraction as F
from zipfile import ZipFile
import numpy as np
from r634_complete_physical_pressure_perturbation import actual, f, sha, sqrt_up


def verify(base, rootout):
    clock=gzip.decompress((base/'r607-wave-clock-backup.json.gz').read_bytes())
    assert sha(clock)=='c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599'
    c=sorted(json.loads(clock),key=lambda r:r['l'])
    cuts=np.array([r['r'] for r in c])
    a,b=f(c[0]['l']),f(c[-1]['r'])
    intervals=[(a,F('5.46')),(F('5.44'),b)]
    def dist(side,l,r):
        return r-a if side==0 else b-l
    archive=actual(base/'continuous-material-source-48462499655.zip','0f8993bbf60156b501634d70b0a90788293d3fa2339f509d7df10eccfe9d1024')
    rows=[];hot=set()
    with ZipFile(io.BytesIO(archive)) as z:
        data=z.read('continuous-material-summary.json')
        assert sha(data)=='4f71430800fb06f83fe43ffddae31c11f765287d5c96ba7a4d89109232bf4eac'
        for name,digest in json.loads(data)['parts'].items():
            raw=z.read(name);assert sha(raw)==digest
            with np.load(io.BytesIO(raw)) as v:
                xy=v['material'];cost=v['costs'];idx=np.searchsorted(cuts,xy[:,0],'right')
                if name in ('central-physical-source-001.npz','central-physical-source-003.npz'):
                    w=(xy[:,1]-xy[:,0])[:,None]*cost[:,:2]
                    hot.update(map(int,idx[(w[:,0]>2e-8)|(w[:,1]>2e-7)]))
                for cell,(l,r),v0 in zip(idx,xy,cost[:,0],strict=True):
                    assert c[cell]['l']<=l<r<=c[cell]['r']
                    rows.append((cell,f(l),f(r),(f(r)-f(l))*f(v0)))
    assert len(c)==3483 and len(rows)==13556 and len(hot)==78
    budget=F('.00001701639')-sum(v for i,_,_,v in rows if i not in hot)
    assert budget>=0
    zz=[sqrt_up(max(F(),f(r['q'][1]))) for r in c]
    result=[]
    for side,(left,right) in enumerate(intervals):
        value=F();unknown=[];remaining=budget
        for i,l,r,upper in rows:
            if l>=right or r<=left:continue
            mult=dist(side,l,r)*zz[i]
            if i in hot:unknown.append((mult,upper))
            else:value+=mult*upper
        for mult,upper in sorted(unknown,reverse=True):
            use=min(upper,remaining);value+=mult*use;remaining-=use
        result.append(value)
    allouter=actual(rootout/'retained-held-numerator.npz','cff59e55560dddc492f55868a0ebe386ba5b769468985a6d92e376075c7b79a2')
    def add(l,r,cost):
        l,r,cost=map(f,(l,r,cost))
        for side,(left,right) in enumerate(intervals):
            l0,r0=max(l,left),min(r,right)
            if l0<r0:result[side]+=(r0-l0)*dist(side,l0,r0)*cost
    with np.load(io.BytesIO(allouter)) as z:
        assert len(z['rows'])==7950 and len(z['rootCaps'])==182
        for row,v in zip(z['rows'],z['price'],strict=True):add(row[3],row[4],v)
        for _,__,l,r,v,___ in z['rootCaps']:add(l,r,v)
    inv=F('7.526')*sqrt_up(1/F('.630'))/F('.630')
    bounds=[result[0]*inv*F('144.647'),result[1]*inv*F('47.444')]
    assert bounds[0]<F('.005998749') and bounds[1]<F('.000005317')
    print(json.dumps(dict(endpointMoment=[float(x) for x in bounds],rows=len(rows))))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('base',type=Path);p.add_argument('rootout',type=Path)
    a=p.parse_args();verify(a.base,a.rootout)
