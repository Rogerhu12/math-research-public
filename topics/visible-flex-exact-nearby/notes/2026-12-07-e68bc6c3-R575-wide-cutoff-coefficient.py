"""Enclose Re(-B_theta_theta) on each whole material strip over the type cutoff."""
from decimal import Decimal
from pathlib import Path
import hashlib
import json
import sys
import numpy as np

notes=Path(__file__).resolve().parent
sys.path.insert(0,str(notes/"r508_physical_material_integral"))
from r508_material_scalar import Ball,ballstack,dot_matrix,root_table
raw=notes/"2026-12-07-e68bc6c3-R567-balanced-angular-strip.py"
data=raw.read_bytes()
if hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()!="2712586654ac950e7fab41bc7e66d476d7cc7388":
    raise ValueError("changed integral Hermite model")
# Only definitions, the frozen dyadic input, and the old real metric boxes.
exec(compile(data.decode().split("keys=['realWCost'")[0],str(raw),"exec"))
u_table=json.loads((root/"cutoff-metric.json").read_text())
idx=np.flatnonzero((hi>=4.29-1e-12)&(lo<=7.11+1e-12))
if len(idx)!=len(u_table) or [int(j[0]) for j in u_table]!=idx.tolist():raise ValueError("metric clock mismatch")
N=1024
cs,_=root_table(N)
K=98
j=np.arange(K+1)
ix=(j[:,None]*np.arange(N//2+1)[None,:])%N
cosine=cs.at(ix)
widths=[".055",".070",".085",".10",".12",".14",".16",".18",".20",".23",".27",".32"]
tables=[]
for w in widths:
    values=np.array([float(((Decimal(w)*int(n)).exp()+(-Decimal(w)*int(n)).exp())/2) for n in j])
    weight=Ball(values[:,None],abs(values[:,None])*8e-15+1e-295)
    tables.append((weight,cosine*weight))
negj=np.arange(-K,K+1)
a=Ball(.43)
J0=3*(1+a*a)/(1-a*a)
J1=3*a/(1-a*a)

def j_times(x):
    left=Ball(np.roll(x.c,1,axis=1),np.roll(x.r,1,axis=1))
    right=Ball(np.roll(x.c,-1,axis=1),np.roll(x.r,-1,axis=1))
    return J0*x+J1*(left+right)

def fourier_even(x):
    n=len(x.c)
    c=np.zeros((n,2*K+1));r=np.zeros_like(c)
    c[:,K]=x.c[:,0];r[:,K]=x.r[:,0]
    for k in range(1,x.c.shape[1]):
        for sign in [-1,1]:
            c[:,K+k*sign]=x.c[:,k]*.5;r[:,K+k*sign]=x.r[:,k]*.5
    return Ball(c,r)

answer=np.full(len(widths),np.inf)
where=np.zeros(len(widths),dtype=int)
for st in range(0,len(idx),32):
    batch=idx[st:st+32]
    vv=[];pp=[];inv2=[]
    for i in batch:
        v,p,h,q=S.data(i)
        dv,dp=corrected_at_left(t[i]);v=v+dv;p=p+dp
        qb=up(sum(a.mag() for a in q))
        if lo[i]<6. and hi[i]>5.05:qb=up(qb+up((S.ca.mag()+S.cb.mag())/64))
        p=p+Ball(0.,up(h.mag()*qb))
        v=v+Ball(0.,up(h.mag()*p.mag()))
        vv.append(v);pp.append(p)
        groups=[r for l,h,r in zip(mid['groups'][:-1],mid['groups'][1:],mid['upper'])
                if l<=hi[i]+1e-12 and h>=lo[i]-1e-12]
        if not groups:raise ValueError("missing metric group")
        low_wi=(1-1e-12)/max(r[7] for r in groups)
        high_wi=up(max(r[8] for r in groups))
        inv2.append(Ball.endpoints(low_wi**2*(1-1e-12),up(high_wi**2)))
    V=fourier_even(ballstack(vv));P=fourier_even(ballstack(pp))
    uu=np.array(u_table[st:st+len(batch)])[:,1:]
    metric=Ball.endpoints(uu[:,0,None],uu[:,1,None])
    winv=ballstack(inv2)
    # cos(ny)=(exp(iny)+exp(-iny))/2. Both differentiations insert i.
    B=j_times(j_times(V*Ball(negj))*Ball(negj))
    # The degree is 96+2, so neither padded roll ever wraps a nonzero endpoint.
    A=(B-metric*P)*Ball(winv.c[:,None],winv.r[:,None])
    plus=A.at((slice(None),slice(K,None)))*Ball(np.r_[1.,np.full(K,2.)])
    for k,(wt,basis) in enumerate(tables):
        sample=dot_matrix(plus,basis)+1
        bound=up(up(plus.mag()@(wt.mag()[:,0]*j*j))*(2*3.141592653589794/N)**2/8)
        lower=np.nextafter(np.min(np.nextafter(sample.c-sample.r,-np.inf),axis=1)-bound,-np.inf)
        p=int(np.argmin(lower))
        if lower[p]<answer[k]:
            answer[k]=lower[p]
            where[k]=int(batch[p])
out=[]
for k,w in enumerate(widths):
    ez=Decimal(w).exp();da=Decimal.from_float(.43)
    phi=np.nextafter(float(((ez+da)/(1+da*ez)).ln()),-np.inf)
    out.append(dict(widthY=w,physicalWidth=phi,realNegativeC=np.nextafter(answer[k],-np.inf),
                    worstScalarCell=int(where[k])))
ans=dict(cells=len(idx),angularGrid=N,domain=[4.29,7.11],rows=out)
(root/"cutoff-negative-c.json").write_text(json.dumps(ans,separators=(",",":"))+"\n")
print("SIGNED_STRIP_C "+json.dumps(ans,separators=(",",":")),flush=True)
