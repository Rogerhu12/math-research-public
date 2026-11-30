"""Whole angular/radial/time Gram and true disk diffeomorphism for the tilted-circle marks."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import hashlib
import math
import json
import argparse
import numpy as np

p=Path(__file__).with_name('3f95_strong_thick_double_enneper.py')
sp=importlib.util.spec_from_file_location('geom',p)
G=importlib.util.module_from_spec(sp)
sp.loader.exec_module(G)
I=G.I
B=Q(9,25)


def polys(c,N):
    n=len(c)-1
    # x*(1-x)^3 = B_{1,4}(x)/4
    ctrl=[Q(0)]*(n+5)
    for j,v in enumerate(c):
        ctrl[j+1]=Q(float(v))*Q(math.comb(n,j),math.comb(n+4,j+1))
    x=I(np.arange(N)*2+1)/(2*N)
    centers=[]
    for d in range(3):
        a=list(map(G.rat,ctrl))
        for k in range(len(a)-1):
            a=[(1-x)*v+x*w for v,w in zip(a,a[1:])]
        centers.append(a[0])
        ctrl=[(len(ctrl)-1)*(w-v) for v,w in zip(ctrl,ctrl[1:])]
    sup=G.rat(max(map(abs,ctrl)))
    h=I(1)/(2*N)
    def widen(q,m):
        radius=(h*m).h
        return q+I(-radius,radius)
    def absmax(v):
        return I(np.maximum(abs(v.h),abs(v.l)))
    a2=widen(centers[2],sup)
    d=widen(centers[1],absmax(a2))
    return widen(centers[0],absmax(d)),d


def audit(path,N,M):
    data=json.loads(path.read_text())
    n=data['degree'];c=data['coefficients']
    amplitude={.36:Q(9,25),.45:Q(9,20),.5:Q(1,2),.52:Q(13,25)}[float(data.get('amplitude',.36))]
    assert len(c)==2*n+2
    target_amplitude={.36:Q(9,25),.45:Q(9,20),.5:Q(1,2),.52:Q(13,25)}[float(data.get('targetAmplitude',amplitude))]
    A,Da=polys(c[:n+1],N)
    H,Dh=polys(c[n+1:],N)
    C,S=G.trig_table(M,1,True),G.trig_table(M,1,False)
    lo=0.;hi=0.;det=10.;rp=10.;ratio=10.;where=None
    def absbox(v):
        return I(np.maximum.reduce([np.zeros_like(v.l),v.l,-v.h]),np.maximum(abs(v.h),abs(v.l)))
    for k0 in range(0,N,16):
        j=np.arange(k0,min(N,k0+16))
        x=(I(j,j+1)/N)[:,None]
        a,da,h,dh=[q[k0:k0+len(j),None] for q in (A,Da,H,Dh)]
        d0=a*C
        d=1+d0
        p0=(a+2*x*da)*C
        P=1+p0
        Q0=2*x*dh*S
        K=-2*a*S
        l0=2*h*C
        L=1+l0
        determinant=P*L-K*Q0
        det=min(det,float(np.min(determinant.l)))
        rp=min(rp,float(np.min(P.l)))
        ratio=min(ratio,float(np.min(d.l)))
        y=x*d.square()
        du=2*h*S
        sin2=(1-C*G.small_trig(du,True)+S*G.small_trig(du))/2
        w0=-6*G.rat(target_amplitude)*x*(1-x).square()
        w=-6*G.rat(amplitude)*y*(1-y).square()
        lam=w.square()*sin2
        lam0=w0.square()/2
        e=1+lam0
        E=(2*p0+p0.square()+lam*P.square()+d.square()*Q0.square()-lam0)/e
        F=((1+lam)*P*K+d.square()*Q0*L)/e.sqrt()
        d2=2*d0+d0.square();l2=2*l0+l0.square()
        GG=(1+lam)*K.square()+d2+l2+d2*l2
        eig=(absbox(E+GG)+((E-GG).square()+4*F.square()).sqrt())/2
        if np.max(eig.l)>lo:
            ix,iy=np.unravel_index(np.argmax(eig.l),eig.l.shape)
            where=[int(j[ix]),int(iy)]
            lo=float(eig.l[ix,iy])
        hi=max(hi,float(np.max(eig.h)))
    assert det>0 and rp>0 and ratio>0
    return dict(degree=n,amplitude=str(amplitude),target_amplitude=str(target_amplitude),field=hashlib.sha256(path.read_bytes()).hexdigest(),source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                radial=N,angular=M,whole_relative_gram_upper=hi,point_lower=lo,point_cell=where,
                polar_jacobian_lower=det,radial_derivative_lower=rp,radius_ratio_lower=ratio)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('file',type=Path)
    ap.add_argument('--radial',type=int,default=1024)
    ap.add_argument('--angular',type=int,default=512)
    a=ap.parse_args()
    print(json.dumps(audit(a.file,a.radial,a.angular),sort_keys=True))
