"""Produce actual global spline positions with prescribed polar tangent changes at separated measured points."""
import argparse
import hashlib
import importlib.util
import inspect
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np


HERE=Path(__file__).resolve().parent
def mod(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"));m=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


ring=mod("3f95_strong_marked_ring_continuation")
if ring.SRC()!="502f69609332635d1092679ba33447827e9926f90eba828e75ee41a37cfc06a6":
    raise ValueError("Different complete marked physical acceptance equations")
R=ring.R
S=ring.S
HALF=np.pi/3
T0=.1033203125
PH=tuple((2*j+1)*np.pi/(6*4096) for j in (374,97))


def lift(s):return float(np.minimum(s%(2*HALF),2*HALF-s%(2*HALF)))


def add_true_sites():
    old=ring.augment_observer
    def augment():
        old()
        actual=S.actual_field
        def build(o):
            F=actual(o);prev=F.grids
            def grids():
                out=prev()
                t,z=np.asarray(out[-1][0]),np.asarray(out[-1][1])
                tt=[];uu=[]
                for fixed,phases in [(T0,PH),(.35636798336798337,(3.7204433082753194,)),
                                    (.359375,(.631123717940594,)),(.005741772151898734,(.4616501,))]:
                    for dt in (-.00054,-.00018,0.,.00018,.00054):
                        for u in phases:
                            for du in (-.0008,0.,.0008):tt.append(fixed+dt);uu.append(u+du)
                out[-1]=(np.r_[t,tt],np.r_[z,uu])
                return out
            F.grids=grids
            return F
        S.actual_field=build
    ring.augment_observer=augment


def landmarks(D,q,region,n):
    wall=ring.spectrum(q)
    region=np.asarray(region,dtype=bool)
    active=np.flatnonzero(region)
    if not len(active):return []
    top=float(wall[active].max())
    chosen=[]
    def take(i):
        if not region[i] or (np.max(np.abs(D.r[i]))+np.max(np.abs(D.dr[i])))==0:return
        if any(abs(D.t[i]-D.t[j])<.0011 and abs(lift(D.ph[i])-lift(D.ph[j]))<.010 for j in chosen):return
        chosen.append(int(i))
    # Keep both physical phases from the actual directed record even if a new
    # member has a different maximum. These are precisely evaluated real sites.
    off=D.bounds[-2]
    for u in PH:
        ix=np.flatnonzero((D.t[off:]==T0)&(D.u[off:]==u))
        if len(ix):take(off+int(ix[0]))
    for start,stop in zip(D.bounds,D.bounds[1:]):
        ids=active[(active>=start)&(active<stop)]
        if len(ids):take(ids[np.argmax(wall[ids])])
    # Divide by native D3 angular sector and marked radius for selection only.
    # The derivative at each selected point below uses the original full angle.
    ids=active[wall[active]>=.65*top]
    fold=np.minimum(D.ph[ids]%(2*HALF),2*HALF-D.ph[ids]%(2*HALF))
    bins=np.floor(D.t[ids]/.0025).astype(np.int64)*300+np.floor(fold/.017).astype(np.int64)
    sort=np.lexsort((-wall[ids],bins));ids=ids[sort[np.r_[True,np.diff(bins[sort])!=0]]]
    for ix in ids[np.argsort(-wall[ids],kind="stable")]:
        if len(chosen)>=n:break
        take(int(ix))
    return chosen[:n]


def operator(D,ids):
    F=D.F;ids=np.asarray(ids,dtype=int)
    nc=len(F.desc);nr=len(F.W);m=len(ids)
    A=np.zeros((m,9,nr,nc))
    angle=F.br.angular(F.desc,D.ph[ids],0);da=F.br.angular(F.desc,D.ph[ids],1)
    for i,j in enumerate(ids):
        p,q,r,z=D.J[j]
        seg=slice(D.lo[j],D.lo[j]+6)
        val=D.r[j][None,:,None]*angle[i,:,None,:]
        ds=D.dr[j][None,:,None]*angle[i,:,None,:]
        du=D.r[j][None,:,None]*da[i,:,None,:]
        # Three position rows keep the chosen material point anchored.
        # The other six rows are the actual marked and whitened tangents.
        A[i,:3,seg]=val
        A[i,3:6,seg]=p*ds+q*du
        A[i,6:,seg]=r*ds+z*du
    return A


def polar_target(V,U):
    X=np.stack((V,U),axis=-1)
    g=np.einsum("pki,pkj->pij",X,X)
    lam,v=np.linalg.eigh(g)
    if lam.min()<=0:raise ValueError("A measured physical tangent frame has lost rank")
    # Stable (lambda^-1/2-1) for the small physical displacement.
    w=(1.-lam)/(np.sqrt(lam)*(1.+np.sqrt(lam)))
    delta=X@((v*w[:,None,:])@v.transpose(0,2,1))
    return np.column_stack((np.zeros_like(V),delta[:,:,0],delta[:,:,1]))


def regularized_interpolant(resolvable,spec,V,rhs,diag,green,limit):
    positive=spec[resolvable]
    vectors=V[:,resolvable]
    coeff=vectors.T@rhs
    scale=max(float(spec[-1]),1.)
    unconstrained=0.
    for regularizer in (0.,1e-10,1e-8,1e-6,1e-4,.01,1.,100.,1e4,1e6,1e8,1e10,1e12):
        multipliers=vectors@(coeff/(positive+scale*regularizer))
        C=np.einsum("m,mnk->nk",multipliers/diag,green,optimize=False)
        maximum=float(np.max(abs(C)))
        if regularizer==0.:unconstrained=maximum
        if not np.isfinite(maximum):raise ArithmeticError("Nonfinite clamped polar interpolation controls")
        if maximum<=limit:
            return C,dict(unconstrained_coefficient_max=unconstrained,regularizer=regularizer,
                          coefficient_max=maximum,coefficient_limit=limit)
    raise ArithmeticError("Physical polar interpolation remains ill-conditioned after regularization")


def position(D,ix,region_name,h,K):
    F=D.F;n=len(F.W);a=operator(D,ix);b=polar_target(D.V[ix],D.U[ix])
    if F.cap!=1. or list(F.meta["window"])!=[0.,1.]:raise ValueError("Full physical correction basis expected")
    grid=np.arange(n)
    weight=np.exp(-.5*((grid[:,None]-grid[None,:])/h)**2)
    weight.flat[::n+1]+=1e-6
    knots=np.r_[np.zeros(5),np.linspace(0.,1.,F.nw+1),np.ones(5)]
    keep=(knots[grid+9]<=.72) if region_name=="left" else (knots[grid+3]>=.72)
    weight*=keep[:,None]*keep[None,:]
    angular=1./(1.+(np.array([k for _,k in F.desc])/K)**6)
    A=a.reshape(-1,n,len(angular))
    green=(weight@A)*angular
    rows=A.reshape(len(A),-1)
    cov=rows@green.reshape(len(A),-1).T
    diag=np.sqrt(np.maximum(np.diag(cov),1e-26));cov=cov/diag[:,None]/diag[None,:]
    spec,V=np.linalg.eigh((cov+cov.T)/2)
    if spec.min() < -1e-8:raise ArithmeticError("Physical interpolation covariance lost positivity")
    rhs=b.ravel()/diag
    resolvable=spec>spec[-1]*2e-10
    # Vanishing endpoint derivatives and nearby angular frames can demand
    # vast cancelling coefficients for the unconstrained exact interpolation.
    # Keep the genuine proposed position inside a small physical trust box.
    C,conditioning=regularized_interpolant(resolvable,spec,V,rhs,diag,green,4e-4)
    if np.any(C[~keep]):raise ArithmeticError("The two real position supports intersect")
    predicted=a.reshape(len(ix),9,-1)@C.ravel()
    dv,du=D.delta(C,np.asarray(ix,dtype=int))
    mismatch=max(np.max(abs(dv-predicted[:,3:6])),np.max(abs(du-predicted[:,6:])))
    if mismatch>1e-11:raise ArithmeticError(("Physical marked tangent adjoint differs from the original observer",mismatch,conditioning))
    scale=max(np.max(abs(b)),1e-30)
    err=np.max(abs(predicted-b))/scale
    val=ring.spectrum(S.legacy.components(D.V[ix]+dv,D.U[ix]+du))
    actual=np.column_stack((predicted[:,:3],dv,du))
    per_point=np.max(np.abs(actual-b),axis=1)
    return C,dict(conditioning=conditioning,rows=len(rows),pointwise_target_errors=per_point.tolist(),pointwise_relative_Gram=val.tolist(),rank=int(np.sum(resolvable)),max_relative_interp_error=float(err),
                  measured_polar_tangent_errors=float(val.max()),largest_position_change=float(np.max(abs(predicted[:,:3]))),
                  estimate=np.max(abs(C)).item(),independent_jacobian_difference=float(mismatch))


def real_directions(D,q,sel,key):
    if len(D.F.W)>200:raise ValueError("This consumer was sized for the actual W192 support")
    ids=landmarks(D,q,sel,20)
    result=[]
    if not ids:return result
    for width,cutoff,count in ((3.,42.,10),(7.,27.,12),(4.,60.,20),(10.,22.,20)):
        xx=ids[:count]
        C,diag=position(D,xx,key,width,cutoff)
        if np.max(abs(C))<1e-14:continue
        S.emit("an-actual-multisite-full-polar-frame-position",region=key,native_radial_kernel=width,angular_cutoff=cutoff,
               sites=[[float(D.t[j]),float(D.u[j])] for j in xx],**diag)
        result.append((("whole-polar-frames",key,width,cutoff,len(xx)),C))
    return result



def fixture(near_right=False):
    br=S.module("3f95_short_bridge");L=1.23;n=192;m=24;basis=R.desc(m)
    D=NS()
    F=NS(W=np.zeros((n-1,len(basis))),cap=1.,nw=n,desc=basis,br=br,meta={"window":[0.,1.]})
    D.F=F
    t=np.array([T0,T0,.35636798336798337,.359375,.005741772151898734,.805,.891,.978])
    if near_right:t[5:]=[.965,.999713,1.-2.**-25]
    u=np.array([PH[0],PH[1],3.7204433082753194,.631123717940594,.4616501,.12,.37,.68])
    def coords(t,u):
        f=np.sin(np.pi*t)**3;df=3*np.pi*np.sin(np.pi*t)**2*np.cos(np.pi*t)/L
        a=.0013*f*np.cos(3*u);b=.0021*f*np.sin(3*u)
        J=np.column_stack((1+.0013*df*np.cos(3*u),.0021*df*np.sin(3*u),
                           -.0039*f*np.sin(3*u),1+.0063*f*np.cos(3*u)))
        return t+a/L,u+b,J
    y,ph,J=coords(t,u)
    e=1.+.00083*np.cos(5*t);g=1.+.00123*np.sin(4*t)
    J[:,:2]/=np.sqrt(e)[:,None];J[:,2:]/=np.sqrt(g)[:,None]
    D.J,D.ph,D.t,D.u=J,ph,t,u
    D.V=np.column_stack((np.zeros(len(t)),J[:,1],J[:,0]))
    D.U=np.column_stack((np.zeros(len(t)),J[:,3],J[:,2]))
    D.lo=np.clip(np.searchsorted(np.linspace(0,1,n+1),y,side="right")-4,0,n-7)
    rows=D.lo[:,None]+np.arange(6)
    rr=br.radial(y,n,0);dr=br.radial(y,n,1)/L
    D.r,D.dr=np.take_along_axis(rr,rows,1),np.take_along_axis(dr,rows,1)
    def delta(C,ix):
        a=np.einsum("om,ocm->oc",dr[ix]@C,br.angular(basis,ph[ix],0))
        b=np.einsum("om,ocm->oc",rr[ix]@C,br.angular(basis,ph[ix],1))
        return (J[ix,0,None]*a+J[ix,1,None]*b,J[ix,2,None]*a+J[ix,3,None]*b)
    D.delta=delta
    worst=0.;source=np.zeros_like(F.W)
    for key,ix in (("left",np.arange(5)),("right",np.arange(5,8))):
        C,data=position(D,ix,key,3.,42.)
        if near_right and key=="right":
            check=data["conditioning"]
            if check["regularizer"]<=0 or check["coefficient_max"]>4e-4 or data["independent_jacobian_difference"]>1e-11:
                raise ArithmeticError(("Near-rim interpolation trust and tangent fixture failed",data))
            S.emit("actual-near-clamp-polar-interpolation-fixture",**check,independent_difference=data["independent_jacobian_difference"],
                   target_residual=data["measured_polar_tangent_errors"])
            return
        if data["measured_polar_tangent_errors"]>2e-8 or data["largest_position_change"]>2e-10:
            raise ArithmeticError(("Full marked polar recovery failed",key,data))
        worst=max(worst,data["measured_polar_tangent_errors"]);source+=C
    def correction(t,u):
        y,theta,_=coords(t,u)
        val=np.einsum("om,ocm->oc",br.radial(y,n,0)@source,br.angular(basis,theta,0))
        c,s=np.cos(theta),np.sin(theta)
        return np.column_stack((c*val[:,0]-s*val[:,1],s*val[:,0]+c*val[:,1],val[:,2]))
    du0,dv0=delta(source,np.arange(len(t)))
    h=1e-6;ft=(correction(t+h/L,u)-correction(t-h/L,u))/(2*h*np.sqrt(e)[:,None])
    fu=(correction(t,u+h)-correction(t,u-h))/(2*h*np.sqrt(g)[:,None])
    co,si=np.cos(ph),np.sin(ph)
    def local(v):return np.column_stack((co*v[:,0]+si*v[:,1],-si*v[:,0]+co*v[:,1],v[:,2]))
    err=max(np.max(np.abs(local(ft)-du0)),np.max(np.abs(local(fu)-dv0)))
    if err>8e-8:raise ArithmeticError(("Cartesian position finite difference does not reproduce the marked tangents",err))
    seam=[np.max(abs(br.radial(np.array([0.,1.]),n,d)@source)) for d in range(3)]
    if max(seam)>1e-13:raise ArithmeticError(("Moved true endpoint jets",seam))
    S.emit("complete-multisite-marked-polar-interpolation-fixture",fixed_sites=len(t),canonical_polar_gram=worst,
           cartesian_position_difference=err,endpoint_coefficients=seam)


def main(o):
    before=inspect.getsource(ring.stage);old="        raw=columns(F,key)"
    if before.count(old)!=1:raise ValueError("Different marked physical branch structure")
    body=before.replace(old,'        raw=columns(F,key)+real_directions(D,q,sel,key)')
    env=dict(ring.__dict__,real_directions=real_directions,SRC=lambda:hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    exec(compile(body,ring.__file__,"exec"),env)
    ring.stage=env["stage"];add_true_sites();ring.main(o)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for v in ("manifest","work","out","github-output"):p.add_argument("--"+v,type=Path)
    p.add_argument("--steps",type=int,default=2);p.add_argument("--exchanges",type=int,default=2)
    p.add_argument("--fixture",action="store_true")
    o=p.parse_args()
    if o.fixture:
        fixture();fixture(near_right=True)
        raise SystemExit(0)
    if not(o.manifest and o.work and o.out):p.error("The current actual marked complete manifest and outputs are required")
    fixture()
    main(o)
