"""Directed local normal curvature and diameter lower bounds on an actual Cartesian band."""
import argparse
import json
from pathlib import Path

import numpy as np

import material_bounds as mb

I,S=mb.I,mb.S


def isum(z):
    while len(z.l)>1:
        if len(z.l)%2:
            z=I(np.concatenate((z.l,np.zeros_like(z.l[:1]))),np.concatenate((z.h,np.zeros_like(z.h[:1]))))
        z=z[::2]+z[1::2]
    return z[0]


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))


def weights(n,k):
    ix=np.arange(n);use=ix!=k
    # j-k modulo n for rows of the trigonometric spectral derivative matrix.
    v=(k-ix[use])%n
    alpha=I(np.minimum(v,n-v))*S.D.PI/n
    sn=S.D.small_trig(alpha)
    cos=S.D.small_trig(alpha,True)*I(np.where(v<=n//2,1.,-1.))
    parity=I(np.where(v%2,-1.,1.))
    return use,parity*cos/(2*sn),-parity/(2*sn.square())


def witness(path):
    with np.load(path,allow_pickle=False) as z:
        p=z["p"];raw=z["cartesian_jets"]
    n=raw.shape[2];best=0.
    for start in range(1,len(p)-1,6):
        part=raw[start:min(start+6,len(p)-1)]
        X,V,D=np.moveaxis(part,1,0)
        k=np.fft.rfftfreq(n)*n
        c=np.fft.rfft(X,axis=1);U=np.fft.irfft(c*(1j*k[None,:,None]),n=n,axis=1)
        H=np.fft.irfft(c*(-k[None,:,None]**2),n=n,axis=1)
        M=np.fft.irfft(np.fft.rfft(V,axis=1)*(1j*k[None,:,None]),n=n,axis=1)
        normal=np.cross(V,U);normal/=np.linalg.norm(normal,axis=2)[:,:,None]
        dotn=lambda a,b:np.sum(a*b,axis=2)
        E,F,G=dotn(V,V),dotn(V,U),dotn(U,U)
        L,B,N=dotn(D,normal),dotn(M,normal),dotn(H,normal)
        for j in range(32):
            a,b=np.cos(np.pi*j/32),np.sin(np.pi*j/32)
            ray=abs(a*a*L+2*a*b*B+b*b*N)/(a*a*E+2*a*b*F+b*b*G)
            i,t=np.unravel_index(np.argmax(ray),ray.shape)
            if ray[i,t]>best:best=ray[i,t];idx=(start+i,t);dr=(a,b)
    i,t=idx;a,b=map(I,dr)
    use,w1,w2=weights(n,t)
    X,V0,D0=I(raw[i])
    def derivative(P,w):
        delta=P[use]-P[t]
        return [isum(w*delta[:,j]) for j in range(3)]
    V=[V0[t,j] for j in range(3)];D=[D0[t,j] for j in range(3)]
    U,H,M=derivative(X,w1),derivative(X,w2),derivative(V0,w1)
    tangent=[a*x+b*y for x,y in zip(V,U)]
    acc=[a*a*x+2*a*b*y+b*b*z for x,y,z in zip(D,M,H)]
    normal=cross(V,U);length=(sum(z.square() for z in normal)).sqrt()
    kappa=dot(normal,acc)/(length*sum(z.square() for z in tangent))
    low=max(float(kappa.l),float(-kappa.h),0.)
    select=np.linspace(0,len(p)-1,23,dtype=int)
    nodes=(np.arange(36)*n)//36
    points=raw[select,0][:,nodes].reshape(-1,3)
    return dict(archive=mb.digest(path),radial_index=int(i),radius=float(p[i]),angular_index=int(t),
                direction=[float(a.l),float(b.l)],curvature_lower=low,node_count=n),points


def main():
    q=argparse.ArgumentParser(description=__doc__);q.add_argument("archives",type=Path,nargs=2);q.add_argument("--out",type=Path,required=True)
    a=q.parse_args();data=[witness(p) for p in a.archives]
    points=np.vstack([r[1] for r in data]);best=0.
    for i in range(0,len(points),32):
        v=np.linalg.norm(points[i:i+32,None]-points[None,:],axis=2)
        t,j=np.unravel_index(np.argmax(v),v.shape)
        if v[t,j]>best:best=v[t,j];which=(i+t,j)
    dist=mb.norm(I(points[which[0]])-I(points[which[1]]))
    curv=max(z[0]["curvature_lower"] for z in data)
    bound=I(1)/(I(curv)*I(float(dist.l)))
    out=dict(charts=[z[0] for z in data],diameter_lower=float(dist.l),curvature_lower=curv,
             reach_over_diameter_upper=float(bound.h),source=mb.digest(Path(__file__)))
    tmp=a.out.with_suffix(".tmp");tmp.write_text(json.dumps(out,allow_nan=False)+"\n");tmp.replace(a.out)
    print(json.dumps(out,allow_nan=False),flush=True)


if __name__=="__main__":main()
