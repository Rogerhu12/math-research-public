"""Exact dyadic physical spline jets on all cells, including compact support edges."""
import json
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import numpy as np
from finite_window_tube_interval import I,dyad

def band_controls(path,n,child=None):
    records=json.loads(Path(path).read_text());Y=np.arange(n+1)/n
    assert all(F(float(y))==F(i,n) for i,y in enumerate(Y))
    if child is not None:
        from hashlib import sha256
        p=Path(child)
        assert sha256(p.read_bytes()).hexdigest()=='cbd0802bf2d99531a4ae5f222a0a1997ea0cdcd100ef8a1a36451458e1fe1ba1'
        raw=np.load(p);z=int(raw['zero_controls']);assert z>=3
        assert str(raw['parabolic_sha'])==sha256(Path(path).read_bytes()).hexdigest()
        assert sha256(raw['coeff'].astype('<f8').tobytes()).hexdigest()=='ea21a270f37a5c05c6343bf63e2e8f8baeee1479894317f779d7ea3eb5ed4762'
        terms=[]
        for j,(m,c,pol) in enumerate(raw['desc']):
            terms.append(dict(m=int(m),component=int(c),pol=int(pol),coefficients=np.pad(raw['coeff'][:,j],(z-3,z-3))))
        records.append(dict(left=0,right=1,knots=raw['knots'],terms=terms))
    states={};deg0=5
    for rec in records:
        left,right=F(float(rec['left'])),F(float(rec['right']))
        t=[F(float(x)) for x in rec['knots']]
        assert t[:6]==[left]*6 and t[-6:]==[right]*6
        ts=t[5:-5]
        data=rec.get('terms') or [dict(m=0,pol=0,component=c,coefficients=rec[k]) for k,c in [('radial',0),('vertical',2)]]
        for term in data:
            key=(term['m'],term['component'],term['pol'])
            if key not in states:states[key]=[I(np.zeros(n),np.zeros(n)) for _ in range(3)]
            coef=[F(0)]*3+[F(float(x)) for x in term['coefficients']]+[F(0)]*3
            assert len(coef)+6==len(t)
            seq=[];dd=coef;kn=t
            for d in range(5,-1,-1):
                seq.append((kn,dd))
                if d:
                    dd=[d*(v-u)/(kn[j+d+1]-kn[j+1]) for j,(u,v) in enumerate(zip(dd,dd[1:]))];kn=kn[1:-1]
            out=[np.full((2,n),np.nan) for _ in range(3)]
            for i,(a,b) in enumerate(zip(ts,ts[1:])):
                H=b-a;mid=(a+b)/2
                ids=np.where((Y[:-1]<=float(b))&(Y[1:]>=float(a)))[0]
                vv=(I(np.maximum(Y[ids],float(a)),np.minimum(Y[ids+1],float(b)))-dyad(mid))/dyad(H)
                ders=[]
                for order in range(6):
                    p=5-order;kn,cf=seq[order];s=i+p;v=cf[s-p:s+1]
                    for h in range(1,p+1):
                        for k in range(p,h-1,-1):
                            mu=(mid-kn[k+s-p])/(kn[k+1+s-h]-kn[k+s-p])
                            v[k]=(1-mu)*v[k-1]+mu*v[k]
                    ders.append(v[-1])
                for d in range(3):
                    v=I(0.)
                    for j in range(5-d,-1,-1):v=v*vv+dyad(ders[d+j]*H**j/factorial(j))
                    out[d][0,ids]=np.fmin(out[d][0,ids],v.a);out[d][1,ids]=np.fmax(out[d][1,ids],v.b)
            outside=(Y[:-1]<float(left))|(Y[1:]>float(right))
            for d in range(3):
                arr=out[d]
                arr[0,outside]=np.fmin(arr[0,outside],0.);arr[1,outside]=np.fmax(arr[1,outside],0.)
                assert np.all(np.isfinite(arr))
                states[key][d]=states[key][d]+I(arr[0],arr[1])
    desc=np.array(list(states))
    bands=[I(np.column_stack([states[tuple(k)][d].a for k in desc]),np.column_stack([states[tuple(k)][d].b for k in desc])) for d in range(3)]
    return desc,bands
