"""Cartesian-preserving angular transfer and measured secant initial guesses for the broad physical field."""
import math
import json
from pathlib import Path

import numpy as np
from scipy.integrate._bvp import collocation_fun,create_spline
from scipy.interpolate import PPoly

import broad_protected as broad
from solve import model,digest,write


def read(packet):
    meta=json.loads((packet/"summary.json").read_text())
    if not meta["solver_success"] or meta["config_sha256"]!=broad.DISK.sha256:
        raise ValueError("Expected an accepted physical field on the chosen R=.52 disk")
    width=float(meta["material_halfwidth"]);curvature=float(meta["target_curvature"])
    if not (0<width<np.pi/2 and curvature>0 and np.isfinite(curvature)):
        raise ValueError("The recorded source material window is invalid")
    for n,k in (("physical.npz","quintic_sha256"),("state.npz","raw_sha256")):
        if digest(packet/n)!=meta[k]:raise ValueError("Changed bound field")
    with np.load(packet/"state.npz",allow_pickle=False) as z:x,y,p,sc=z["x"],z["y"],z["p"],z["pscale"]
    with np.load(packet/"physical.npz",allow_pickle=False) as z:s=z["s"];poly=PPoly.construct_fast(z["coeff"],s,axis=1,extrapolate=False)
    return meta,x,y,p,sc,s,poly

def pad(y,m,n):
    if n<m:raise ValueError("A preserving transfer requires increasing angular resolution")
    out=np.zeros((3*n+1,)+y.shape[1:],dtype=y.dtype)
    out[:m+1]=y[:m+1]
    out[n+1:n+1+m]=y[m+1:2*m+1]
    out[2*n+1:2*n+1+m]=y[2*m+1:]
    return out

def taper(f,s):
    z=np.clip((s/f.prefix_end-.5)/.4,0.,1.)
    return f.profile(s)[0]*(1-z**3*(10-15*z+6*z*z))

def direct_parameters(obj,row,par,sc):
    p=np.zeros(obj.M)
    p[0]=(math.log(row["actual_primary"]/obj.seed_support_amplitude) if obj.fixed else row["peak"]-obj.cfg["delta"])
    p[1:len(par)]=par[1:]*sc[:len(par)-1]/obj.pscale[:len(par)-1]
    return p

def physical_transfer(cls,port,obj,seed,lam):
    meta,x,y,pold,sc,ss,poly=seed;m=meta["modes"];n=obj.M
    if lam!=meta["protection_homotopy"] or obj.q!=meta["requested_q"]:raise ValueError("Angular transfer changed actual controls")
    p=direct_parameters(obj,meta,pold,sc);new0=obj.initial(p);newf=obj.flow(p[0])
    source_coordinate=x.copy();x=obj.inverse_chart(ss,p[0]);x[0]=0.;x[-1]=1.;s=obj.chart(x,p[0])[0]
    if not np.all(np.diff(x)>0) or abs(s-ss).max()>3e-12:
        raise ValueError("The physical source meridian failed inversion in the new numerical chart")
    oldobj=model(cls,port,meta["requested_q"],m,meta["fixed"],meta["reference_peak"],meta["turn_caps"])
    oldobj.pscale=sc.copy();oldobj._core_key=None
    broad.install(lam,0.,meta["turn_caps"],fixed_gap=meta.get("frozen_core_gap"))(oldobj)
    old0=oldobj.initial(pold);oldf=oldobj.flow(pold[0]);ratio=oldobj.q/obj.q
    # The installed common true lift has the target strength. Restore the original independent core/cache.
    oldf.exact_lift_core=oldobj._core;oldf.exact_lift_initial=old0.copy();oldf.exact_lift_cache={}
    delta=new0-ratio*pad(old0,m,n)
    yy=ratio*pad(y,m,n)+delta[:,None]*taper(newf,s)
    grid=384;ups=0.;trunc=0.;full=0.
    bo=oldf.basis(grid)[0];bn=newf.basis(grid)[0];mu=meta["true_inlet_lift"]
    for i in range(0,len(s),12):
        sub=s[i:i+12];A=taper(newf,sub)
        original=oldf.geo(sub,grid)["pos"]+oldobj.q*oldf.values(y[:,i:i+12],bo)
        current=newf.geo(sub,grid)["pos"]+obj.q*newf.values(yy[:,i:i+12],bn)
        residual=current-original
        loss=(1-mu)*obj.q*newf.values(delta[:,None],bn)*A[:,None,None]
        ups=max(ups,float(abs(residual-loss).max()));trunc=max(trunc,float(abs(loss).max()));full=max(full,float(abs(residual).max()))
    if ups>3e-10:raise ValueError("The true angular-field transfer identity did not hold")
    # The zero Fourier coefficient of the vertical position is reconstructed independently from the Frenet velocity.
    gx,gw=np.polynomial.legendre.leggauss(3)
    sample=((ss[1:,None]+ss[:-1,None])+(ss[1:,None]-ss[:-1,None])*gx)/2
    delta_z=[]
    _,o1,o2=oldf.basis(grid);_,n1,n2=newf.basis(grid)
    for k in range(0,len(sample),4):
        v=sample[k:k+4].ravel();old_y=poly(v)
        new_y=ratio*pad(old_y,m,n)+delta[:,None]*taper(newf,v)
        ov=oldf.frame(v,oldobj.q*old_y,o1,o2)["V"][:,:,2]
        nv=newf.frame(v,obj.q*new_y,n1,n2)["V"][:,:,2]
        delta_z.extend(np.mean(nv-ov,axis=1))
    increments=np.asarray(delta_z).reshape(-1,3)@gw*np.diff(ss)/2
    mean_z=float(abs(np.cumsum(increments)).max())
    if mu==1 and mean_z>3e-10:raise ValueError("The independent height primitive changed in full-lift transfer")
    return x,yy,p,dict(kind="actual_cartesian_angular_transfer",old_modes=m,new_modes=n,lambda_core=lam,mu=mu,
                        angular_field_identity_error=ups,required_finite_projection_change=trunc,actual_angular_field_change=full,
                        reconstructed_mean_height_change=mean_z,common_height_angles=grid,gauss_meridian=3,
                        physical_mesh_difference=float(abs(s-ss).max()),normalized_coordinate_change=float(abs(x-source_coordinate).max()),source=meta["raw_sha256"])

def merit(obj,x,y,p):
    h=np.diff(x)
    cr,ym,f,fm=collocation_fun(obj.fun,y,p,x,h)
    bc=float(abs(obj.bc(y[:,0],y[:,-1],p)).max())
    sc=float(np.max(np.sqrt(np.mean((cr/(h[None,:]*(1+abs(fm))))**2,axis=0))))
    interp=create_spline(y,f,x,h)
    for f0 in (.5*(1-np.sqrt(3/7)),.5*(1+np.sqrt(3/7))):
        t=x[:-1]+f0*h;obj.fun(t,interp(t),p)
    return max(sc,bc),dict(collocation=sc,boundary=bc)

def secant(cls,port,obj,newseed,older,lam):
    b,x,y,p2,sc2,ss2,z2=newseed
    a,x1,y1,p1,sc1,ss1,z1=older;n=obj.M;m=b["modes"]
    if n!=m or n!=a["modes"] or obj.fixed or a["fixed"] or b["fixed"]:
        raise ValueError("Secant control requires the same design coordinates")
    dl=b["protection_homotopy"]-a["protection_homotopy"]
    if dl<=0 or lam<=b["protection_homotopy"]:raise ValueError("Two distinct consecutive homotopy controls required")
    old=model(cls,port,a["requested_q"],n,a["fixed"],a["reference_peak"],a["turn_caps"])
    base=direct_parameters(obj,b,p2,sc2);u1=direct_parameters(obj,a,p1,sc1)
    last_flow=obj.flow(base[0]);prior_flow=old.flow(p1[0]);x=obj.inverse_chart(ss2,base[0]);x[0]=0.;x[-1]=1.
    if not np.all(np.diff(x)>0) or abs(obj.chart(x,base[0])[0]-ss2).max()>3e-12:
        raise ValueError("The source physical nodes changed in the target chart")
    old_s=np.interp(ss2,last_flow.actual_turns.breaks,prior_flow.actual_turns.breaks)
    prev=z1(np.clip(old_s,ss1[0],ss1[-1]));alpha=(lam-b["protection_homotopy"])/dl
    best=None;attempts=[]
    for fraction in (1.,.65,.35,0.):
        t=min(1.7,alpha)*fraction
        par=base+t*(base-u1);yp=y+t*(y-prev)
        try:
            initial=obj.initial(par);flow=obj.flow(par[0]);s=obj.chart(x,par[0])[0]
            yp=yp+(initial-yp[:,0])[:,None]*taper(flow,s)
            value,detail=merit(obj,x,yp,par)
            attempts.append(dict(fraction=fraction,weight=t,**detail))
            if best is None or value<best[0]:best=(value,yp,par,t)
        except (FloatingPointError,ValueError,np.linalg.LinAlgError) as error:
            attempts.append(dict(fraction=fraction,weight=t,error=str(error)[:240]))
    if best is None:raise FloatingPointError("No admissible physical secant initial state "+repr(attempts))
    _,yy,p,chosen=best;obj.initial(p)
    return x,yy,p,dict(kind="two_actual_material_solutions",accepted_parents=[a["raw_sha256"],b["raw_sha256"]],
                        source_lambdas=[a["protection_homotopy"],b["protection_homotopy"]],target=lam,
                        true_secant=alpha,selected=chosen,actual_original_function_merits=attempts)

def install(objargs):
    import solve as old_solver
    original=old_solver.warm
    def adapted(cls,port,obj,prior):
        source=read(prior);meta=source[0]
        if objargs.lam==meta["protection_homotopy"] and obj.M>=meta["modes"]:
            x,y,p,diag=physical_transfer(cls,port,obj,source,objargs.lam)
        elif objargs.previous and obj.M==meta["modes"] and not obj.fixed:
            x,y,p,diag=secant(cls,port,obj,source,read(objargs.previous),objargs.lam)
        else:
            x,y,p=original(cls,port,obj,prior);diag=dict(kind="native_cartesian_continuation")
        write(objargs.out/"warm-readback.json",diag);print(json.dumps({"broad_physical_warm":diag}),flush=True)
        return x,y,p
    old_solver.warm=adapted
