"""Raise the angular frequency on an unchanged exact protected metric by continuation of only the new harmonic."""
import argparse
from functools import partial
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.integrate import solve_bvp
from scipy.integrate._bvp import prepare_sys
from scipy.sparse.linalg import splu

import broad_protected as broad
import broad_transport as warm
from frozen_physical_gap import more_modes
from plateau_profile import PlateauTurns
from regular_joint import Boundary
from solve import digest,model,setup,write
from steep_joint import step
import turn_profile


def main(a):
    a.out.mkdir(parents=True,exist_ok=False);r,x,ys,ps,sc,s,_=warm.read(a.seed)
    lam=r["protection_homotopy"]
    if (lam!=1. and not a.design_interior) or not r["solver_success"] or not r["fixed"] or r["true_inlet_lift"]!=1.:
        raise ValueError("Only an actual exact-protection, true fixed native field can be angularly refined")
    gap=r["frozen_core_gap"];k=r["modes"];m=k+1
    if r.get("field_convention"):raise ValueError("Require the native finite Frenet field")
    if lam==1. and not r["core_arc_curvature_residual"]<=1e-11:raise ValueError("The exact physical protected inlet is absent")
    broad.GROWTH=r["support_gap_lambda_derivative"];broad.TRANSITION=r["broad_outer_transition"]
    broad.HALFWIDTH=r["material_halfwidth"];broad.K=r["target_curvature"]
    if "complement_core_anchor" in r:
        from broad_complement_basis import install
        install(r["complement_core_anchor"])
    class Actual(PlateauTurns):intermediate_angle=r["intermediate_cone_angle"]
    turn_profile.Turns=Actual;_,cls=setup(a.source);pr=json.loads((a.seed/"response.json").read_text())
    def owner(q,lower):
        port,_=more_modes(q);obj=model(cls,port,r["requested_q"],q,True,r["peak"],r["turn_caps"])
        j=np.arange(2,q+1);norm=obj.q/(4*j*j-1.)
        norm[:len(sc)]=sc;obj.pscale=norm;obj._core_key=None
        f=obj.flow(0.);f.__class__=type("SingleRefinementRank",(type(f),),{"__slots__":()})
        broad.install(lam,1.,r["turn_caps"],fixed_gap=gap)(obj)
        edge=Boundary(obj,pr["cap_angular_modes"] if lower else max(24,2*q),pr["cap_radial_degree"] if lower else max(12,q),disk=broad.DISK)
        if lower:edge.cap.initialize(a.seed/"cap-field.npz")
        return obj
    lo=owner(k,True);hi=owner(m,False)
    yi=np.r_[np.arange(k+1),m+1+np.arange(k),2*m+1+np.arange(k)]
    new=np.setdiff1d(np.arange(hi.n),yi);bi=np.r_[yi,hi.n+np.arange(k)]
    if len(new)!=3 or hi.n-lo.n!=3:raise ValueError("Unrecognized canonical angular block order")
    y=np.zeros((hi.n,len(x)));y[yi]=ys;p=np.r_[ps,0.]
    def physical_fun(t,x,Y,P):
        if t==1.:return hi.fun(x,Y,P)
        z=t*hi.fun(x,Y,P) if t else np.zeros_like(Y)
        z[yi]+=(1-t)*lo.fun(x,Y[yi],P[:k]);return z
    def physical_jac(t,x,Y,P):
        if t==1.:return hi.fun_jac(x,Y,P)
        if t:A,B=hi.fun_jac(x,Y,P);A=t*A;B=t*B
        else:A=np.zeros((hi.n,hi.n,len(x)));B=np.zeros((hi.n,m,len(x)))
        a0,b0=lo.fun_jac(x,Y[yi],P[:k]);ii=np.arange(len(x))
        A[np.ix_(yi,yi,ii)]+=(1-t)*a0;B[np.ix_(yi,np.arange(k),ii)]+=(1-t)*b0
        return A,B
    def boundary(t,ya,yb,P,c):
        if t==1.:return hi.bc(ya,yb,P)
        v=t*hi.bc(ya,yb,P) if t else np.zeros(hi.n+m)
        v[bi]+=(1-t)*lo.bc(ya[yi],yb[yi],P[:k])
        v[new]+=(1-t)*ya[new];v[-1]+=(1-t)*c*P[-1]
        return v
    def boundjac(t,ya,yb,P,c):
        if t==1.:return hi.bc_jac(ya,yb,P)
        if t:A,B,C=[t*z for z in hi.bc_jac(ya,yb,P)]
        else:A=np.zeros((hi.n+m,hi.n));B=np.zeros_like(A);C=np.zeros((hi.n+m,m))
        a0,b0,c0=lo.bc_jac(ya[yi],yb[yi],P[:k])
        A[np.ix_(bi,yi)]+=(1-t)*a0;B[np.ix_(bi,yi)]+=(1-t)*b0
        C[np.ix_(bi,np.arange(k))]+=(1-t)*c0;A[new,new]+=1-t;C[-1,-1]+=(1-t)*c
        return A,B,C
    def ops(t,c):
        return (partial(physical_fun,t),partial(boundary,t,c=c),partial(physical_jac,t),partial(boundjac,t,c=c))
    def data(t,c,need=False):
        fu,bc,jf,jb=ops(t,c);col,mat=prepare_sys(hi.n,len(x),m,fu,bc,jf,jb,x,np.diff(x))
        F,ym,fn,fm=col(y,p);B=bc(y[:,0],y[:,-1],p)
        return np.r_[F.ravel(order="F"),B],mat(y,p,ym,fn,fm,B) if need else None
    F,J=data(1.,1.,True);rhs=np.zeros(len(F));rhs[-1]=1.;col=splu(J).solve(rhs)
    if abs(col[-1])<1e-13 or not np.isfinite(col[-1]):raise ArithmeticError("New harmonic physical Schur response is unresolved")
    value=float(1/col[-1]);c=float(np.copysign(max(abs(value),.01),value))
    F0,J0=data(0.,c,True);Fhalf,Jhalf=data(.5,c,True);N=y.size
    rng=np.random.default_rng(60568317);dy=rng.normal(size=y.shape);dp=rng.normal(size=m)
    ref=Jhalf@np.r_[dy.ravel(order="F"),dp];fd=[]
    for h in (2e-7,8e-8):
        y+=h*dy;p+=h*dp;plus=data(.5,c)[0];y-=2*h*dy;p-=2*h*dp;minus=data(.5,c)[0];y+=h*dy;p+=h*dp
        fd.append(float(abs((plus-minus)/(2*h)-ref).max()/max(1.,abs(ref).max())))
    if min(fd)>3e-5:raise ArithmeticError("True nested angular collocation map failed its independent derivative check: "+str(fd))
    write(a.out/"initial-physical-FJ.json",dict(source=r["raw_sha256"],source_M=k,target_M=m,gap=gap,peak=r["peak"],
          lower_F=float(abs(F0).max()),full_F=float(abs(F).max()),half_F=float(abs(Fhalf).max()),half_J_crosscheck=fd,
          actual_new_harmonic_schur=value,new_harmonic_chart=c,radial_source_nodes=len(x)))
    from f6curve_domain_newton import install
    install();at=0.;delta=.20
    for i in range(1,75):
        tau=min(1.,at+delta);fu,bc,jf,jb=ops(tau,c)
        tol=a.tol if tau==1. else max(a.tol,4e-6)
        try:res=solve_bvp(fu,bc,x,y,p,fun_jac=jf,bc_jac=jb,tol=tol,bc_tol=.01*tol,max_nodes=2600,verbose=2)
        except (FloatingPointError,OverflowError,np.linalg.LinAlgError) as err:
            print(json.dumps({"native_nested_domain":dict(tau=tau,at=at,detail=str(err)[:250])}),flush=True)
            delta/=2
            if delta<.001:raise RuntimeError("Physical frequency insertion left its native domain at "+str(at)) from err
            continue
        br=float(abs(bc(res.y[:,0],res.y[:,-1],res.p)).max());rm=float(res.rms_residuals.max())
        print(json.dumps({"nested_angular_trial":dict(tau=tau,true=bool(res.success),bc=br,rms=rm,nodes=len(res.x))}),flush=True)
        if not (res.success and br<=.01*tol and rm<=tol):
            delta/=2
            if delta<.001:raise RuntimeError("Physical frequency insertion stopped at "+str(at))
            continue
        dest=a.out/f"accepted-{i:03d}";dest.mkdir()
        np.savez_compressed(dest/"state.npz",x=res.x,y=res.y,p=res.p,pscale=hi.pscale,physical_source=r["raw_sha256"],tau=tau)
        info=dict(source=r["raw_sha256"],from_modes=k,to_modes=m,gap=gap,peak=r["peak"],tau=tau,
                 original_equations=(tau==1.),raw=digest(dest/"state.npz"),rms=rm,bc=br,nodes=len(res.x))
        write(dest/"stage.json",info);(dest/"initializer-ready").write_text(info["raw"]+"\n")
        x,y,p=res.x,res.y,res.p;at=tau;delta=min(.35,1.55*delta)
        if tau==1.:break
    if at!=1.:raise RuntimeError("The unchanged native angular equations did not return")
    import solve
    def start(cls,port,obj,prior):
        if not np.array_equal(hi.pscale,obj.pscale):raise ValueError("Canonical angular scale changed")
        obj.initial(p);return x,y,p
    solve.warm=start
    def connect(l,mu,controls):
        builder=broad.install(lam,1.,controls,fixed_gap=gap)
        def add(obj):obj.pscale=hi.pscale.copy();obj._core_key=None;builder(obj)
        return add
    def goal(q,l):return gap
    a.freeze=a.seed;a.restart=a.seed;a.lam=lam;a.q=r["requested_q"];a.modes=m;a.variant="r052";a.previous=None
    a.out=a.out/"original-return"
    step(a,disk=broad.DISK,port_provider=partial(more_modes,m),profile=Actual,control=tuple(r["turn_caps"]),
         profile_source=broad.PROFILE,core_builder=connect,gap_target=goal,keep_reference=True)
    new=json.loads((a.out/"summary.json").read_text())
    if not (new["frozen_core_gap"]==gap and new["peak"]==r["peak"] and new["protection_homotopy"]==lam
            and new["solver_success"] and (lam<1. or new["core_arc_curvature_residual"]<=1e-11)):
        raise ValueError("Independent original-physics readback changed the physical family")
    new.update(frequency_insertion_source=digest(__file__),prior_exact_protection_field=r["raw_sha256"],
               full_protection_refinement=(lam==1.),parameter_normalization="physical-curvature")
    write(a.out/"summary.json",new)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","seed","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--design-interior",action="store_true");p.add_argument("--tol",type=float,default=2e-7);main(p.parse_args())
