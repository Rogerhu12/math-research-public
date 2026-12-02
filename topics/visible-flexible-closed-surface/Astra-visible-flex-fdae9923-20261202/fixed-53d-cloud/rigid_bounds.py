"""Weighted material alignment lower bound and an explicit full-band rigid alignment upper bound."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.spatial.transform import Rotation

import curvature_witness as kw
import material_bounds as mb

I=mb.I


def stack(items):
    return I(np.stack([s.l for s in items]),np.stack([s.h for s in items]))


def exact_orth(a):
    d=np.linalg.det(a)<0
    if d:a=a@np.diag([1.,1.,-1.])
    q=Rotation.from_matrix(a).as_quat()
    x,y,z,w=map(I,q);den=x.square()+y.square()+z.square()+w.square()
    vals=((1-2*(y.square()+z.square())/den,2*(x*y-z*w)/den,2*(x*z+y*w)/den),
          (2*(x*y+z*w)/den,1-2*(x.square()+z.square())/den,2*(y*z-x*w)/den),
          (2*(x*z-y*w)/den,2*(y*z+x*w)/den,1-2*(x.square()+y.square())/den))
    if d:vals=[(u,v,-t) for u,v,t in vals]
    return stack([stack(row) for row in vals]),dict(quaternion=q.tolist(),last_column_reflect=bool(d))


def rotated(z,Q):
    v=[sum(z[...,j]*Q[j,k] for j in range(3)) for k in range(3)]
    return I(np.stack([q.l for q in v],axis=-1),np.stack([q.h for q in v],axis=-1))


def interval_rms(X,Y,w):
    take=w>0.;X,Y=I(X[take]),I(Y[take]);v=I(w[take]);v=v/kw.isum(v)
    A=[X[:,j]-kw.isum(v*X[:,j]) for j in range(3)]
    B=[Y[:,j]-kw.isum(v*Y[:,j]) for j in range(3)]
    energy=sum(kw.isum(v*(x.square()+y.square())) for x,y in zip(A,B))
    C=stack([stack([kw.isum(v*a*b) for a in A]) for b in B])
    u,s,vt=np.linalg.svd((C.l+C.h)/2)
    U,_=exact_orth(u);V,_=exact_orth(vt.T)
    D=stack([stack([sum(U[i,k]*C[i,j]*V[j,l] for i in range(3) for j in range(3))
                   for l in range(3)]) for k in range(3)])
    def absmax(x):return max(abs(float(x.l)),abs(float(x.h)))
    diag=sum(I(absmax(D[i,i])) for i in range(3))
    off=(sum(D[i,j].square() for i in range(3) for j in range(3) if i!=j)).sqrt()
    object_bound=energy-2*(diag+I(3).sqrt()*off)
    return float(I(max(float(object_bound.l),0.)).sqrt().l)


def estimate(X,Y,w):
    mx=w@X;my=w@Y;C=(Y-my).T@(w[:,None]*(X-mx))
    U,_,V=np.linalg.svd(C);Q=U@V;t=mx-my@Q
    err=np.sum((X-Y@Q-t)**2,axis=1)
    return float(w@err),err,Q,t


def fw(X,Y,iterations):
    n=len(X);w=np.zeros(n);ix=np.unique(np.linspace(0,n-1,16,dtype=int));w[ix]=1/len(ix)
    for _ in range(iterations):
        F,r,_,_=estimate(X,Y,w);i=int(np.argmax(r))
        if r[i]-F<1e-10:break
        e=np.zeros(n);e[i]=1.
        h=minimize_scalar(lambda a:-estimate(X,Y,(1-a)*w+a*e)[0],
                          bounds=(0.,1.),method="bounded",options={"xatol":1e-9}).x
        w=(1-h)*w+h*e
    return w,estimate(X,Y,w)


def diameter_low(x):
    m=0.
    for start in range(0,len(x),32):
        v=np.linalg.norm(x[start:start+32,None]-x[None,:],axis=2)
        i,j=np.unravel_index(np.argmax(v),v.shape)
        if v[i,j]>m:m=v[i,j];idx=(start+i,j)
    return float(mb.norm(I(x[idx[0]])-I(x[idx[1]])).l),list(map(int,idx))


def union_error(first,last,Q,T):
    with np.load(first,allow_pickle=False) as z:p=z["p"];x=z["cartesian_jets"]
    with np.load(last,allow_pickle=False) as z:
        if not np.array_equal(z["p"],p):raise ValueError("unmatched radial labels")
        y=z["cartesian_jets"]
    if x.shape!=y.shape:raise ValueError("unmatched angular labels")
    N=x.shape[2];M=M4=0.
    for i in range(0,len(p)-1,8):
        j=min(i+8,len(p)-1)
        h=I(p[i+1:j+1,None,None])-I(p[i:j,None,None])
        def controls(data):
            lo,hi=I(data[i:j]),I(data[i+1:j+1]);v,w=h*lo[:,1]/5,h*hi[:,1]/5
            return (lo[:,0],lo[:,0]+v,lo[:,0]+2*v+h.square()*lo[:,2]/20,
                    hi[:,0]-2*w+h.square()*hi[:,2]/20,hi[:,0]-w,hi[:,0])
        for a,b in zip(controls(x),controls(y)):
            z=a-rotated(b,Q)-T
            M=max(M,float(np.max(mb.norm(z).h)))
            for _ in range(4):z=mb.roll(z,1)-z
            M4=max(M4,float(np.max(mb.norm(z).h)))
    best=float("inf");best_k=None
    for k in range(8,min(N//4,130)):
        tail=(I(M4)*N*N*N*N)/(384*k**3)
        radius=((I(M)+tail)/(1-(I(22)*k/(7*N)).square()/2)+tail).h
        if float(radius)<best:best=float(radius);best_k=k
    return dict(first=mb.digest(first),last=mb.digest(last),M=M,M4=M4,
                N=N,cutoff=best_k,full_chart_alignment_error_upper=best)


def main():
    c=argparse.ArgumentParser(description=__doc__);c.add_argument("first",type=Path,nargs=2);c.add_argument("last",type=Path,nargs=2)
    c.add_argument("--out",type=Path,required=True);c.add_argument("--iterations",type=int,default=320)
    a=c.parse_args();pair=[]
    for ends in (a.first,a.last):
        rows=[]
        for path in ends:
            with np.load(path,allow_pickle=False) as z:
                p=z["p"];data=z["cartesian_jets"]
            indices=np.unique(np.linspace(0,len(p)-1,20,dtype=int));ang=np.arange(36)*data.shape[2]//36
            rows.append(data[indices,0][:,ang].reshape(-1,3))
        pair.append(np.vstack(rows))
    X,Y=pair;w,(F,err,Q,t)=fw(X,Y,a.iterations)
    lo=interval_rms(X,Y,w);Qi,rotation=exact_orth(Q)
    out=[union_error(x,y,Qi,I(t)) for x,y in zip(a.first,a.last)]
    diameter=[diameter_low(z) for z in pair]
    # Either temporal orientation may select F0. This lower bound applies to both.
    d=min(q[0] for q in diameter)
    upper=max(q["full_chart_alignment_error_upper"] for q in out)
    result=dict(source=mb.digest(Path(__file__)),lower=lo,upper=upper,
                endpoint_upper_ratio=float((I(upper)/I(d)).h),shared_endpoint_diameter_lower=d,diameter_witness=diameter,
                support_indices=np.flatnonzero(w).tolist(),support_weights=w[w>0].tolist(),
                rotation=rotation,translation=t.tolist(),end_chart_bounds=out,
                sampled_F=float(F),sampled_worst=float(np.max(err)**.5))
    tmp=a.out.with_suffix(".tmp");tmp.write_text(json.dumps(result,allow_nan=False)+"\n");tmp.replace(a.out)
    print(json.dumps(result,allow_nan=False),flush=True)


if __name__=="__main__":main()
