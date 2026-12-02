"""Affine equatorial Gaussian-curvature repair with a zero-position/zero-tangent physical spline."""
import argparse
import hashlib
import importlib
from fractions import Fraction
from pathlib import Path

import numpy as np

M=importlib.import_module('2f975-structure-mean-gauss-arclength')
C=M.C
P=C.P
A=P.A


def equator(f,s,phy,c,nang,b):
    u=np.r_[0.,(np.arange(nang)+.5)*np.pi/(3*nang),np.pi/3]
    v=np.array([0.]); j=0
    raw=f._jets(j,v,u,0.,None,False)[0]
    data=f._data(j,v)
    speed=np.hypot(data[4],data[5])[0]
    speedp=(data[4]*data[8]+data[5]*data[9])[0]/speed
    qv=speed/s.L
    radial=[s.bs(.5),s.bs(.5,1)*qv,s.bs(.5,2)*qv**2+s.bs(.5,1)*(speedp/s.L)]
    harm=[phy.angular(u,k) for k in range(3)]
    Y=np.stack([raw[:,i,:]+np.einsum('k,ukd->ud',r@c,harm[v],optimize=True)
                for i,((a,v),r) in enumerate(zip(A.W.JET,[radial[a] for a,b_ in A.W.JET]))],axis=1)
    _,V,U,VV,VU,UU=np.moveaxis(Y,1,0)
    def avg(z):return np.mean(z[1:-1],axis=0)
    e=avg(A.dd(V,V)); g=avg(A.dd(U,U)); ep=2*avg(A.dd(V,VV));gp=2*avg(A.dd(U,VU))
    gpp=2*avg(A.dd(VU,VU)-A.dd(VV,UU))
    kg=-gpp/(2*e*g)+gp**2/(4*e*g**2)+gp*ep/(4*e**2*g)
    n=-np.cross(V,U);det=A.dd(n,n);n/=np.sqrt(det)[:,None]
    l=A.dd(n,VV);m=A.dd(n,VU);n2=A.dd(n,UU);ks=(l*n2-m*m)/det
    effect=(radial[2]@b)*harm[0]
    jp=np.einsum('ud,ukd->uk',n,effect)*(n2/det)[:,None]
    jm=avg(np.einsum('ud,ukd->uk',UU,effect))/(e*g)+gp*avg(np.einsum('ud,ukd->uk',V,effect))/(2*e**2*g)
    return ks,kg,jp-jm[None,:]


def main():
    parser=argparse.ArgumentParser()
    for key in ('parent','ref','field','out'):parser.add_argument(key,type=Path)
    parser.add_argument('--fit',type=int,default=139);parser.add_argument('--monitor',type=int,default=319)
    parser.add_argument('--max-curvature',type=float,default=2.70)
    a=parser.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    f=A.W.Waist(a.parent,a.ref)
    if f.field_id!=P.EXPECTED:raise ValueError('wrong baseline')
    s=A.N.Eq.space(A.N.A,f.m,256,np.arange(1,92),3);phy=A.N.Physical(s)
    base=A.N.Eq.load(a.field,s); c=A.unpack(phy,base)
    if not np.array_equal(phy.pack(c),base):raise ValueError('lost parity')
    b=np.zeros(len(c));mid=len(c)//2
    b[mid-1:mid+2]=np.array([2.,-1.,2.])/(20*s.spans**2)
    if max(abs(s.bs(.5,d)@b-(d==2)) for d in range(3))>2e-15:raise ValueError('waist jet')
    phys,mean,J=equator(f,s,phy,c,a.fit,b)
    ks,kg,Jind=equator(f,s,phy,c,a.monitor,b)
    obs=A.Grid(f,s,phy,731,123,.5)
    init=P.score(obs,c);geom=obs.score(c)[0]
    P.emit(stage='initial',field=P.digest(base),gram=init,geom=geom,
           Kmean=kg,range_K=[float(ks.min()),float(ks.max())],equator_peak=float(np.max(abs(ks-kg))))
    # Minimize the true affine Gauss discrepancy, with a scaled Tikhonov penalty
    # on physical second-jet amplitude. This retains every fit equation.
    best=None
    for reg in [.1,.01,.001,.0001,1e-6]:
        delta=np.linalg.lstsq(np.vstack([J,reg*np.eye(c.shape[1])]),
                              np.r_[mean-phys,np.zeros(c.shape[1])],rcond=1e-12)[0]
        full=c+np.outer(b,delta)
        testp,testm,_=equator(f,s,phy,full,a.monitor,b)
        prediction=(ks-kg)+Jind@delta
        affine=float(np.max(abs((testp-testm)-prediction)))
        if affine>3e-10:raise ValueError(('affine identity failed',affine))
        for scale in [1.,.65,.4,.25,.15,.1,.06,.035,.02,.01,.005]:
            trial=c+scale*np.outer(b,delta)
            g=obs.score(trial)[0];z=P.score(obs,trial)
            measured=(ks-kg)+scale*(Jind@delta);pk=float(np.max(abs(measured)))
            if g['K']>=a.max_curvature or g['D']>=3.70 or g['support']<=.370 or g['offset']>=1.8:continue
            # A restoration candidate may worsen Gram; both quantities are emitted.
            if best is None or pk<best[0]:best=(pk,reg,scale,trial,g,z,affine)
            break
    if best is None: P.emit(stage='no-accepted-restore');return
    pk,reg,scale,trial,g,z,affine=best
    path=a.out/'restored.npz'
    np.savez(path,c=phy.pack(trial),spans=s.spans,ks=s.ks,eps=f.m.eps,roots=f.m.bs,equator_multiplicity=3)
    witness=A.Witness.compute(path)['triangle_rms_lower']
    if Fraction(witness)<=Fraction('.1852'):raise ValueError('material threshold')
    chk,m,_=equator(f,s,phy,trial,a.monitor,b)
    P.emit(stage='restoration',reg=reg,scale=scale,independent_equator_peak=pk,affine_check=affine,
           Kmean=m,range_K=[float(chk.min()),float(chk.max())],gram=z,geometry=g,material=witness,
           field=P.digest(phy.pack(trial)),archive=hashlib.sha256(path.read_bytes()).hexdigest())


if __name__=='__main__':main()
