"""Apply directed Schur supports to the physical F/R jet boxes, including both signs."""
import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r623_parameter_and_field_skew import dot,sqrt_upper,upper

RAYS=((Q(33,64),Q(1)),(Q(1),-Q(5,8)))
JET='09dcbd76ff31959eb75ba3ca31af451082e70d325d35d305ef343946e4880697'
UP=np.longdouble('1.000001')
TINY=np.longdouble('1e-90')

def bound(g,rhs,p,n,k):
    # The two diagonal restrictions give u,v in [0,1]. Maximize over
    # both signs of the antisymmetric part and unbounded symmetric mixed
    # entry using the original four separately convex corners.
    best=Q(0)
    for sg in (-1,1):
        f=(rhs[0],sg*rhs[1])
        a=g[0]*f[0]/p;b=-g[1]*f[1]/n
        c=abs(g[0]*f[1]-g[1]*f[0])*k/(p*n)
        e=(g[0]*f[1]+g[1]*f[0])**2/(p*n)
        for u,v in itertools.product((0,1),repeat=2):
            d=1-k*k*u*v/(p*n)
            if d<=0:raise ValueError('singular upper comparison')
            h=abs(a*u+b*v)+c*u*v
            best=max(best,(h+sqrt_upper(h*h+d*e*u*v))/(2*d))
    return best

def measure(result,archive):
    with archive.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=JET:raise ValueError('wrong full surface profile')
    with np.load(archive,allow_pickle=False) as z:
        a=z['physical'].astype(np.longdouble)
        sig=z['sigma'].tolist()
        if a.shape!=(4119,5,8,2) or not np.allclose(sig,[0,.0009,.00114,.0012,.005],rtol=0,atol=1e-16) or np.min(a)<0 or not np.isfinite(a).all():
            raise ValueError(('incomplete jets',a.shape,sig))
    complete=result['schur'];ps=[Q(v)*dot(r,r) for v,r in zip(complete['post'],RAYS)]
    skew=Q(complete['skew'])*sqrt_upper(dot(RAYS[0],RAYS[0])*dot(RAYS[1],RAYS[1]))
    rhs=list(map(Q,result['extended']['rawRays']))
    # On each slot the unknown physical test vector has components in the
    # rectangle [-a_F,a_F] x [-a_R,a_R]. Its support is separately convex.
    # Quantize its smaller magnitude upwards and keep the larger one literal.
    count=64
    caps=np.empty((2,count+1),dtype=np.longdouble)
    for dom in (0,1):
        for i in range(count+1):
            cost=Q(0)
            for sg in (-1,1):
                v=(1,sg*Q(i,count)) if dom==0 else (sg*Q(i,count),1)
                g=tuple(dot(v,r) for r in RAYS)
                cost=max(cost,bound(g,rhs,*ps,skew))
            caps[dom,i]=np.longdouble(upper(cost))*UP+TINY
    hi=a.max(axis=-1);lo=a.min(axis=-1)
    ratio=np.divide(lo,hi,out=np.zeros_like(hi),where=hi>0)
    ix=np.minimum(count,np.ceil(count*ratio*UP+TINY).astype(int))
    dom=a.argmax(axis=-1)
    b=hi*caps[dom,ix]*UP+TINY
    # All three bounds enclose the same slot of the same two physical fields.
    b=np.minimum(b,np.sum(a*np.asarray(result['extended']['componentBounds'],dtype=np.longdouble),axis=-1)*UP+TINY)
    b=np.minimum(b,np.sqrt(np.sum(a*a,axis=-1))*np.longdouble(result['extended']['highOriginalNorm'])*UP+TINY)
    greatest=[]
    for k,s in enumerate(sig):
        cell,slot=np.unravel_index(np.argmax(b[:,k]),b[:,k].shape)
        greatest.append(dict(width=s,physicalCell=int(cell),jet=int(slot),bound=float(b[cell,k,slot]*UP+TINY),
             separateJet=[float(x) for x in b[:,k].max(axis=0)*UP+TINY]))
    return greatest

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('result',type=Path);p.add_argument('archive',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();data=json.loads(a.result.read_bytes());r=measure(data,a.archive)
    a.out.write_text(json.dumps({'sourceSHA':hashlib.sha256(a.result.read_bytes()).hexdigest(),'rows':r},
                               sort_keys=True,allow_nan=False)+'\n')
    print('CLOSED_SOURCE_ACTUAL_EIGHT_JETS',a.out.read_text(),flush=True)
