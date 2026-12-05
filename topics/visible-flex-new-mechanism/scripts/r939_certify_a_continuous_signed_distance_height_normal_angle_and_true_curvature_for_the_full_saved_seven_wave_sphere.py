"""Certify signed distance transfer against actual smooth moving reference surfaces; never fit a coefficient."""
from pathlib import Path
import itertools
import json
import sys

import numpy as np
from flint import arb,ctx

SCALE=10**6
SIG=np.array(list(itertools.product([-1,1],repeat=7)))
FREQ=np.array([[.62,.19,0],[.13,.52,.23],[-.43,.15,.42],[.25,.21,-.49],[.71,-.33,.34],[-.16,.37,.76],[.23,.71,-.31]])
P0=np.array([[1,0,0],[.5,.5,0],[1/6,2/3,1/6],[0,.5,.5],[0,0,1]])


def ar(x):
    a,b=float(x).as_integer_ratio();return arb(a)/b


def matrix(c):
    a,b,d,e,f,g=c[:6]
    return np.array([[1+a,e,f],[e,1+b,g],[f,g,1+d]],object)


def pos(A):
    return (A[0,0]>0 and A[0,0]*A[1,1]-A[0,1]*A[1,0]>0 and
        sum(A[0,i]*(A[1,(i+1)%3]*A[2,(i+2)%3]-A[1,(i+2)%3]*A[2,(i+1)%3]) for i in range(3))>0)


def choose(v,upper=True):
    return int(np.ceil(v*SCALE))+4 if upper else int(np.floor(v*SCALE))-4


def split(cc):
    levels=[cc]
    while len(levels[-1])>1:
        old=levels[-1];levels.append((old[:-1]+old[1:])/2)
    return np.stack([q[0] for q in levels]),np.stack([q[-1] for q in levels][::-1])


def parts(c,depth):
    if depth==0:return [c]
    a,b=split(c);return parts(a,depth-1)+parts(b,depth-1)


class Bounds:
    def __init__(self):self.rows=[];self.m=100.;self.M=self.H=self.h=self.der=0.

    def add(self,A,V,dV,DA,oldbase):
        name='xyz';freq=np.array([[ar(x) for x in row] for row in FREQ],object)
        ff=FREQ;af=A.astype(float);vf=V.astype(float);df=dV.astype(float);da=DA.astype(float)
        raw=af[None]+np.einsum('cj,ji,jk->cik',SIG,vf,ff);vfD=da[None]+np.einsum('cj,ji,jk->cik',SIG,df,ff)
        m=choose(np.linalg.eigvalsh((raw+raw.transpose(0,2,1))/2)[:,0].min(),False)
        M=choose(np.linalg.svd(raw,compute_uv=False)[:,0].max())
        vh=np.einsum('j,ji,jk->ik',np.linalg.norm(vf,axis=1),ff,ff)
        H=choose(np.linalg.eigvalsh(vh)[-1]);dd=choose(np.linalg.svd(vfD,compute_uv=False)[:,0].max())
        daU=choose(np.linalg.svd(da,compute_uv=False)[0])
        v=lambda a:arb(int(a))/SCALE
        def norm_upper(row):
            return sum(abs(q).upper()**2 for q in row).sqrt().upper()
        height_upper=sum(norm_upper(row) for row in dV)+v(daU)*oldbase
        amp=choose(float(height_upper.upper()))
        I=np.diag([arb(1)]*3);Hs=np.array([[sum(norm_upper(row)*xi[i]*xi[j] for row,xi in zip(V,freq))
                                           for j in range(3)] for i in range(3)],object)
        assert pos(I*v(H)-Hs) and pos(I*v(daU)**2-DA.T@DA)
        assert height_upper<v(amp), (str(height_upper),amp,oldbase,daU)
        # All signs act on the same spatial derivative and all parameter values use the same true time Bernstein form.
        for sign in SIG.tolist():
            D=A.copy();DD=DA.copy()
            for j,s in enumerate(sign):
                D=D+s*np.outer(V[j],freq[j]);DD=DD+s*np.outer(dV[j],freq[j])
            assert pos((D+D.T)/2-I*v(m)) and pos(I*v(M)**2-D.T@D)
            assert pos(I*v(dd)**2-DD.T@DD)
        self.m=min(self.m,m/SCALE);self.M=max(self.M,M/SCALE);self.H=max(self.H,H/SCALE)
        self.h=max(self.h,amp/SCALE);self.der=max(self.der,dd/SCALE)
        self.rows.append([m,M,H,amp,dd])

    def get(self):
        b=np.array(self.rows,dtype=int);f=lambda x:arb(int(x))/SCALE
        return f(b[:,0].min()),f(b[:,1].max()),f(b[:,2].max()),f(b[:,3].max()),f(b[:,4].max())


def calc(final,old,depth):
    ctx.prec=110
    new=np.array([[ar(x) for x in row] for row in final],object)
    par=np.array([[ar(x) for x in row] for row in old],object)
    nl=parts(new,depth);ol=parts(par,depth);total=[]
    for i,(g,p) in enumerate(zip(nl,ol)):
        names=['native','affine','previous-waves-final-affine','midpoint-waves-final-affine','complete']
        groups={name:Bounds() for name in names}
        for c,o in zip(g,p):
            A=matrix(c);V=c[6:].reshape(7,3);W=o[6:].reshape(7,3);I=np.diag([arb(1)]*3)
            for name,C,Z,rad in [('native',I,V*0,10),('affine',A,V*0,0),('previous-waves-final-affine',A,W,0),
                            ('midpoint-waves-final-affine',A,(V+W)/2,0),('complete',A,V,0)]:
                groups[name].add(C,Z,V-Z,A-C,rad)
        m,M,S,_,_=groups['complete'].get();K=(M+S)/(m*m)
        out={}
        for name in names[:-1]:
            ml,mu,B,h,der=groups[name].get()
            R=arb(1) if name=='native' else ml**2/(mu+B)
            delta=der/ml
            row=dict(reference_R=str(R),h=str(h),relative_derivative=str(delta),K=str(K),
                 control_integers=groups[name].rows)
            if h<R and delta<1:
                alpha=delta.asin()-(1-h/R).log()
                if alpha<arb.pi()/2:
                    ang=alpha.cos();tube=(R-h)*ang;tube=min(tube,1/K)
                    row.update(alpha=str(alpha),m=str(ang),whole_r=str(tube),thousandths=int(float(tube.lower())*1000)-1)
                    assert (R-h)*ang>arb(row['thousandths'])/1000 and 1/K>arb(row['thousandths'])/1000
            out[name]=row
        out['complete_controls']=groups['complete'].rows
        print('SIGNED_TUBE_SLAB',i,json.dumps({k:{j:v for j,v in row.items() if j!='control_integers'} for k,row in out.items() if isinstance(row,dict)}),flush=True)
        total.append(out)
    return total


def main():
    cfg=json.load(open(sys.argv[1]));path=Path(sys.argv[2])
    final=np.load('world/recover.npz')['controls'][:-7].reshape(5,27)
    d=np.load('old/recover.npz')['controls'][:-7].reshape(3,18);a=np.zeros((3,27));a[:,:18]=d
    # Match the exact dyadic rows saved by the parent workflow after its documented degree elevation.
    old=P0@a
    whole=calc(final,old,cfg['time_bisections'])
    saved=json.load(open('world/summary.json'));I=saved['final_certificate']['integer_thresholds']
    D0=arb('7.03')*arb(int(I[4]))/int(saved['final_certificate']['denominator'])
    best={}
    for key in ['native','affine','previous-waves-final-affine','midpoint-waves-final-affine']:
        rows=[q[key] for q in whole]
        ok=all('thousandths' in q for q in rows);rr=min(q['thousandths'] for q in rows) if ok else None
        best[key]=dict(r_over_thousand=rr,above_one_tenth=bool(ok and arb(rr)/1000>D0/10))
    result=dict(time_depth=cfg['time_bisections'],D0=str(D0),slabs=whole,whole_time_bounds=best,
                coefficient_count=final.size,candidate_source=cfg['zip_sha256'])
    (path/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print('SIGNED_TUBE_ALL',json.dumps(best),str(D0),flush=True)

if __name__=='__main__':main()
