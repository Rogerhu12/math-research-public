"""Full first- and second-order Gauss equations as local targets for genuine closed-wall positions."""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np


path=Path(__file__).with_name('3f95_strong_waist_twofold_relocated_projection.py')
spec=importlib.util.spec_from_file_location('pose',path)
R=importlib.util.module_from_spec(spec);spec.loader.exec_module(R)
S=R.S;H=S.H;W=S.W


def hyperbola(principal,kg,cap):
    """Select realizable two eigenvalues at the target Gauss curvature.

    The finite scalar search only chooses a proposal. Every candidate pair
    has the required product. Both possible signs and labelings are allowed.
    """
    curve=np.broadcast_to(kg,principal.shape[:-1])
    high=np.maximum(cap,np.sqrt(abs(curve)))
    zero=curve==0
    safe=np.where(zero,1.,abs(curve))
    low=safe/high
    logratio=np.log(np.maximum(high/low,1))
    first=np.clip(principal[...,0],-high,high)
    second=np.clip(principal[...,1],-high,high)
    keep=abs(first)>=abs(second)
    l=np.where(keep,first,0.)
    r=np.where(keep,0.,second)
    best=np.full_like(curve,np.inf)
    for sign in (-1.,1.):
        candidates=[sign*np.clip(sign*principal[...,0],low,high)]
        reciprocal=np.divide(curve,principal[...,1],out=np.zeros_like(curve),where=principal[...,1]!=0)
        candidates.append(sign*np.clip(sign*reciprocal,low,high))
        candidates.extend(sign*low*np.exp(logratio*f) for f in np.linspace(0,1,33))
        for a in candidates:
            b=curve/a
            cost=(a-principal[...,0])**2+(b-principal[...,1])**2
            take=(cost<best)&~zero
            l=np.where(take,a,l);r=np.where(take,b,r)
            best=np.minimum(best,cost)
    return np.stack([l,r],axis=-1)


def complete_target(jets,e,g,gamma,kg,cap):
    V,U,A,D,C=jets
    frame=np.stack([V/np.sqrt(e)[...,None],U/np.sqrt(g)[...,None]],axis=-1)
    spectrum,axes=np.linalg.eigh(frame.swapaxes(-2,-1)@frame)
    if np.min(spectrum)<=0:raise ArithmeticError('singular physical metric')
    inverse=S.spectral(axes,1/np.sqrt(spectrum))
    polar=frame@inverse
    n=np.cross(polar[...,0],polar[...,1])
    tv=polar[...,0]*np.sqrt(e)[...,None];tu=polar[...,1]*np.sqrt(g)[...,None]
    l,m,k=(S.B.dot(n,x)/w for x,w in zip((A,D,C),(e,np.sqrt(e*g),g)))
    II=np.stack([np.stack([l,m],axis=-1),np.stack([m,k],axis=-1)],axis=-2)
    val,vec=np.linalg.eigh(inverse@II@inverse)
    h=S.spectral(vec,hyperbola(val,kg,cap))
    second=[]
    for i,(a,b),w in zip(range(3),((0,0),(0,1),(1,1)),(e,np.sqrt(e*g),g)):
        second.append(tv*gamma[...,i,0,None]+tu*gamma[...,i,1,None]+n*(h[...,a,b]*w)[...,None])
    return np.stack([tv,tu,*second])-jets


def connection(p,outer,q):
    _,v,d,dd=W.coords(q)
    ref=p.original
    g,old,kg=ref.geometry(5 if outer else 2,v,np.zeros(1))
    old=old[:,0]; gamma=np.zeros_like(old)
    gamma[:,0,0]=old[:,0,0]*d+dd/d
    gamma[:,0,1]=old[:,0,1]*d*d
    gamma[:,1,0]=old[:,1,0]
    gamma[:,1,1]=old[:,1,1]*d
    gamma[:,2,0]=old[:,2,0]/d
    gamma[:,2,1]=old[:,2,1]
    return gamma[:,None],kg


def proposals(p,outer,g,jets,peaks):
    gamma,kg=connection(p,outer,g.v)
    rhs=complete_target(jets,g.e,g.g,gamma,kg,2.64)
    return [S.integral(g,rhs,eta) for eta in (.0003,.002,.015,.09)]
    

def fixture():
    # A cylinder in non-arclength coordinates has nonzero Christoffel term,
    # zero Gaussian curvature and a nonzero transverse principal curvature.
    v=.27;u=.51;a=1.4
    er=np.array([np.cos(u),np.sin(u),0.]);et=np.array([-np.sin(u),np.cos(u),0.])
    ez=np.array([0.,0.,1.])
    V=2*(1+v)*ez;U=a*et
    jets=np.stack([V,U,2*ez,0*er,-a*er])[:,None,None,:]
    e=np.array([[V@V]]);g=np.array([[a*a]])
    gamma=np.zeros((1,1,3,2));gamma[...,0,0]=1/(1+v)
    dy=complete_target(jets,e,g,gamma,np.array([[0.]]),2.7)
    if np.max(abs(dy))>1e-12:raise ArithmeticError('nonstationary exact cylinder')
    rng=np.random.default_rng(3147)
    defects=[]
    for k in (-2.,.7,1.9):
        old=jets+rng.normal(scale=.27,size=jets.shape)
        val=old+complete_target(old,e,g,gamma,np.array([[k]]),2.7)
        x,y,A,D,C=val[:,0,0];n=np.cross(x,y);n/=np.linalg.norm(n)
        gg=np.array([[x@x,x@y],[y@x,y@y]])
        ii=np.array([[n@A,n@D],[n@D,n@C]])
        err=max(abs(np.linalg.det(ii)/np.linalg.det(gg)-k),abs(x@y),
                abs((A-x/(1+v))@x),abs((A-x/(1+v))@y),abs(D@x),abs(C@y))
        defects.append(err)
    if max(defects)>2e-12:raise ArithmeticError(defects)
    print(json.dumps(dict(stage='compatible-Gauss-jet-fixture',cylinder=float(abs(dy).max()),defects=defects)))


def main():
    a=argparse.ArgumentParser()
    a.add_argument('paths',type=Path,nargs='*');a.add_argument('--fixture',action='store_true')
    a.add_argument('--height',type=float,default=-.30);a.add_argument('--yaw-change',type=float,default=0.)
    a.add_argument('--after-pose',type=Path,action='append',default=[])
    a.add_argument('--spans',type=int,default=64);a.add_argument('--modes',type=int,default=16)
    a.add_argument('--rad',type=int,default=57);a.add_argument('--angles',type=int,default=119)
    a.add_argument('--steps',type=int,default=10);a.add_argument('--contacts',type=int,default=35)
    o=a.parse_args()
    if o.fixture:fixture();return
    if len(o.paths)<6:a.error('shoulder, original, yaw, initial contacts, lowered, optional parents, output')
    shoulder,base,yaw,contacts,lowered,*rest=o.paths
    p=R.mount(shoulder,base,yaw,contacts,lowered,rest[:-1],o.height,o.yaw_change)
    for cp in o.after_pose:p.append(*H.pair(cp))
    out=rest[-1];out.mkdir(parents=True,exist_ok=True)
    for side,name in ((True,'outer.npz'),(False,'inner.npz')):
        S.run(p,side,o,out/name,extra_projections=proposals)
    p.append(*H.pair(out))
    seams=H.B.seams(p)
    if max(seams)>5e-11:raise ArithmeticError('terminal C2 interface')
    print(json.dumps(dict(stage='independent-full-Gauss-equation-jet-field',seams=seams,**H.M.observe(p,73,157,7))),flush=True)


if __name__=='__main__':main()
