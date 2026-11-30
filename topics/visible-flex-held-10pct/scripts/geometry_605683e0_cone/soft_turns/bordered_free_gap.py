"""Follow the same physical protection parameter with the support gap free inside each true Newton solve."""
import argparse
from functools import lru_cache,partial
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
from free_gap_protection import read,tangent
from frozen_physical_gap import more_modes
from plateau_profile import PlateauTurns
from regular_joint import Boundary
from solve import digest,model,setup,write
from steep_joint import step
import turn_profile


class JacobianMismatch(Exception):
    pass


def stage(a):
    a.out.mkdir(parents=True,exist_ok=False);proof=a.out/"bordered";proof.mkdir()
    row,x,y,p,sc,s,poly=warm.read(a.restart);l0=row["protection_homotopy"];g0=row["frozen_core_gap"]
    if not l0<a.lam<=1 or not row["fixed"] or not row["solver_success"] or row["cap_metric_sha256"]!=broad.DISK.sha256:
        raise ValueError("A genuine fixed physical meridian and positive protection increment are required")
    dr=json.loads((a.direction/"fixed-direction.json").read_text());m=row["modes"];n=len(y)
    with np.load(a.direction/"fixed-direction.npz",allow_pickle=False) as z:
        if z["source"].item()!=row["raw_sha256"] or not np.array_equal(z["x"],x):raise ValueError("Wrong independent support tangent")
        L,G=z["lambda_tangent"].copy(),z["gap_tangent"].copy()
    weights=np.abs(G[-m:])/(1+abs(p));j=int(np.argmax(weights))
    if weights[j]<.03:raise ValueError("No resolved physical parameter anchor for the support coordinate")
    scale=float(np.clip(1/weights[j],.0003,.05))
    dl=a.lam-l0;rate=dr["unrestricted_rate"];change=L+rate*G;pin=p[j]+dl*change[-m+j]
    dP=dl*change[-m:];dY=(dl*change[:-m]).reshape(y.shape,order="F")
    broad.GROWTH=row["support_gap_lambda_derivative"];broad.TRANSITION=row["broad_outer_transition"]
    if "complement_core_anchor" in row:
        from broad_complement_basis import install
        install(row["complement_core_anchor"])
    class Actual(PlateauTurns):intermediate_angle=row["intermediate_cone_angle"]
    turn_profile.Turns=Actual;_,cls=setup(a.source);port,_=more_modes(m)
    rc=json.loads((a.restart/"response.json").read_text())
    @lru_cache(maxsize=4)
    def owner(gap):
        if not np.isfinite(gap):raise FloatingPointError("Nonfinite physical support gap")
        obj=model(cls,port,row["requested_q"],m,True,row["peak"],row["turn_caps"])
        obj.pscale=sc.copy();obj._core_key=None
        # The native lift installer wraps Flow.geo on the class it receives. Every
        # cached gap needs its own subclass so constructing a neighbor cannot
        # mutate previously built physical reference geometry.
        f=obj.flow(0.)
        original=type(f)
        f.__class__=type("GapLocalPhysicalFlow",(original,),{"__slots__":()})
        broad.install(a.lam,1.,row["turn_caps"],fixed_gap=gap)(obj)
        edge=Boundary(obj,rc["cap_angular_modes"],rc["cap_radial_degree"],disk=broad.DISK)
        edge.cap.initialize(a.restart/"cap-field.npz")
        return obj
    def gap(P):return float(g0+scale*P[-1])
    def fun(X,Y,P):return owner(gap(P)).fun(X,Y,P[:-1])
    def jac(X,Y,P):
        g=gap(P);f=owner(g);A,B=f.fun_jac(X,Y,P[:-1]);h=3e-6
        c=(owner(g+h).fun(X,Y,P[:-1])-owner(g-h).fun(X,Y,P[:-1]))*(scale/(2*h))
        return A,np.concatenate((B,c[:,None,:]),axis=1)
    def bc(ya,yb,P):
        return np.r_[owner(gap(P)).bc(ya,yb,P[:-1]),P[j]-pin]
    def bc_jac(ya,yb,P):
        g=gap(P);A,B,C=owner(g).bc_jac(ya,yb,P[:-1]);h=3e-6
        dg=(owner(g+h).bc(ya,yb,P[:-1])-owner(g-h).bc(ya,yb,P[:-1]))*(scale/(2*h))
        A=np.vstack((A,np.zeros(n)));B=np.vstack((B,np.zeros(n)))
        C=np.r_[np.c_[C,dg],np.zeros((1,m+1))];C[-1,j]=1.
        return A,B,C
    best=None;trials=[]
    for b in (1.,.65,.3,0.):
        P=np.r_[p+b*dP,b*rate*dl/scale];Y=y+b*dY
        try:
            q=owner(gap(P));ini=q.initial(P[:-1]);flo=q.flow(P[0])
            Y=Y+(ini-Y[:,0])[:,None]*warm.taper(flo,s)
            score,info=warm.merit(q,x,Y,P[:-1]);score=max(score,float(abs(P[j]-pin)))
            trials.append(dict(fraction=b,score=score,physical=info))
            if best is None or best[0]>score:best=(score,Y,P)
        except (ValueError,FloatingPointError,np.linalg.LinAlgError) as err:trials.append(dict(fraction=b,domain=str(err)[:220]))
    if best is None:raise FloatingPointError("Every true augmented predictor left its physical domain")
    _,Y,P=best
    write(proof/"predictor.json",dict(seed=row["raw_sha256"],anchor=j,scaled_G_sensitivity=weights[j],Gscale=scale,
                                      fixed_parameter=pin,predicted_gap=g0+dl*rate,trials=trials))
    if a.check:
        g=gap(P);sample=np.linspace(0,len(x)-1,17,dtype=int)
        central=owner(g)
        f0=central.fun(x[sample],Y[:,sample],P[:-1]).copy()
        b0=central.bc(Y[:,0],Y[:,-1],P[:-1]).copy()
        for gi in (g+1.2e-5,g-1.2e-5):
            neighbor=owner(gi);neighbor.fun(x[sample],Y[:,sample],P[:-1])
            neighbor.bc(Y[:,0],Y[:,-1],P[:-1])
            if type(neighbor.flow(0.)) is type(central.flow(0.)):raise JacobianMismatch("The gap owners share the physical lift class")
        f1=central.fun(x[sample],Y[:,sample],P[:-1]);b1=central.bc(Y[:,0],Y[:,-1],P[:-1])
        if not np.array_equal(f0,f1) or not np.array_equal(b0,b1):
            raise JacobianMismatch("A neighboring gap modified the original meridian/true disk")
        col,JJ=prepare_sys(n,len(x),m+1,fun,bc,jac,bc_jac,x,np.diff(x))
        def data(yy,pp,do=False):
            rr,ym,fn,fm=col(yy,pp);b=bc(yy[:,0],yy[:,-1],pp)
            return np.r_[rr.ravel(order="F"),b],JJ(yy,pp,ym,fn,fm,b) if do else None
        F,J=data(Y,P,True);random=np.random.default_rng(6056837)
        dy=random.normal(size=Y.shape);dp=random.normal(size=len(P))
        ds=np.r_[dy.ravel(order="F"),dp];Jd=J@ds;errors=[]
        for h in (2e-7,8e-8):
            d=(data(Y+h*dy,P+h*dp)[0]-data(Y-h*dy,P-h*dp)[0])/(2*h)
            errors.append(float(abs(d-Jd).max()/max(1.,abs(Jd).max())))
        if min(errors)>2e-5:raise JacobianMismatch("Full bordered physical Jacobian mismatch "+str(errors))
        first=splu(J).solve(-F)
        info=dict(dimension=J.shape[0],initial=float(abs(F).max()),jtest=errors,linear_defect=float(abs(J@first+F).max()),
                  neighbor_primary_F_bitwise_identical=True,cross_model_checks=2,predicted_gap=g0+dl*rate,initial_gap=gap(P),full_first_change_in_gap=scale*first[-1],
                  physical_anchor=j,physical_anchor_value=pin)
        write(proof/"first-FJ.json",info);print(json.dumps({"actual_bordered_gauge_FJ":info}),flush=True)
    from f6curve_domain_newton import install as newton
    newton()
    sol=solve_bvp(fun,bc,x,Y,P,fun_jac=jac,bc_jac=bc_jac,tol=a.tol,bc_tol=.01*a.tol,max_nodes=3000,verbose=2)
    vv=float(abs(bc(sol.y[:,0],sol.y[:,-1],sol.p)).max());rms=float(sol.rms_residuals.max())
    actual=gap(sol.p)
    np.savez_compressed(proof/"state.npz",x=sol.x,y=sol.y,p=sol.p,pscale=sc,G_scale=scale,gap0=g0,actual_G=actual)
    info=dict(solver=bool(sol.success),rms=rms,bc=vv,G=actual,anchor=j,anchor_error=float(sol.p[j]-pin),
              nodes=len(sol.x),raw=digest(proof/"state.npz"),lambda_core=a.lam,message=sol.message)
    write(proof/"return.json",info);print(json.dumps({"true_bordered_return":info}),flush=True)
    if not sol.success or vv>.01*a.tol or rms>a.tol:raise RuntimeError("True restored bordered BVP missed its original gate")
    # Independently consume the complete physical solution in the original unaugmented solver.
    import solve
    def start(cls,port,obj,seed):
        if not np.array_equal(obj.pscale,sc):raise ValueError("Canonical physical parameter scale mismatch")
        obj.initial(sol.p[:-1]);return sol.x,sol.y,sol.p[:-1]
    solve.warm=start
    def connect(l,mu,controls):
        f=broad.install(l,mu,controls,fixed_gap=actual)
        def add(obj):
            obj.pscale=sc.copy();obj._core_key=None;f(obj)
        return add
    def goal(q,l):return actual
    final=a.out/"canonical";a.out=final;a.previous=None;a.variant="r052";a.modes=m;a.q=row["requested_q"]
    step(a,disk=broad.DISK,port_provider=partial(more_modes,m),profile=Actual,control=tuple(row["turn_caps"]),
         profile_source=broad.PROFILE,core_builder=connect,gap_target=goal,keep_reference=True)
    canon=read(final)
    if (canon["frozen_core_gap"]!=actual or canon["peak"]!=row["peak"] or canon["protection_homotopy"]!=a.lam or
        abs(canon["axis_support_gap"]-actual)>2e-11):raise ValueError("Canonical native verification changed its geometric inputs")
    canon.update(bordered_state_sha256=info["raw"],previous_complete_field=row["raw_sha256"],parameter_normalization="physical-curvature",
                 support_gauge_anchor=j,full_protection_refinement=False)
    write(final/"summary.json",canon);(final/"controlled-ready").write_text(canon["raw_sha256"]+"\n")


def branch(a):
    a.out.mkdir(parents=True,exist_ok=False);prior=a.initial;stride=.020
    for i in range(1,65):
        r=read(prior);lam=r["protection_homotopy"]
        if lam==1.:return
        source_meta=json.loads((a.direction/"fixed-direction.json").read_text())
        direction=a.direction if source_meta["seed"]==r["raw_sha256"] else a.out/("direction-"+r["raw_sha256"][:14])
        if not (direction/"fixed-direction.npz").is_file():
            import free_gap_protection
            subprocess.run([sys.executable,"-u",free_gap_protection.__file__,"--differentiate","--source",a.source,
                            "--restart",prior,"--out",direction],check=True)
        dest=a.out/f"step-{i:03d}";trial=min(1.,lam+stride)
        cmd=[sys.executable,"-u",__file__,"--source",a.source,"--restart",prior,"--freeze",a.initial,
             "--lam",repr(trial),"--direction",direction,"--out",dest]
        if i==1:cmd.append("--check")
        ret=subprocess.run(cmd).returncode
        if ret in (22,23):raise RuntimeError("Implementation or Jacobian mismatch in the native bordered solve")
        if ret or not (dest/"canonical"/"controlled-ready").is_file():
            stride/=2
            if stride<.00035:raise RuntimeError("Physical bordered solve stopped at "+str(lam))
        else:
            prior=dest/"canonical";stride=min(.075,stride*1.45)
    raise RuntimeError("Finite controlled support stages exhausted")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","out","direction"):p.add_argument("--"+k,type=Path,required=True)
    for k in ("initial","restart","freeze"):p.add_argument("--"+k,type=Path)
    p.add_argument("--lam",type=float);p.add_argument("--tol",type=float,default=4e-6);p.add_argument("--check",action="store_true")
    a=p.parse_args()
    try:(stage if a.restart else branch)(a)
    except JacobianMismatch:
        import traceback
        traceback.print_exc();sys.exit(23)
    except (KeyError,TypeError,ImportError,IndexError,AttributeError):
        import traceback
        traceback.print_exc();sys.exit(22)
