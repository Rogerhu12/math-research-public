"""Solve the full fixed physical metric/cap BVP with the independent material-angle ring velocity."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_bvp
from scipy.interpolate import PPoly

import broad_protected as broad
from broad_transport import read
from material_metric_flow import initial_transfer,problem
from regular_joint import Boundary
from solve import digest,write


def quintic(grid,Y,D,Q):
    """The nodal values, first and second physical meridian derivatives fix each common C2 piece."""
    Y,D,Q=[np.asarray(f,np.longdouble).T for f in (Y,D,Q)]
    h=np.diff(grid).astype(np.longdouble)[:,None]
    e0=Y[1:]-Y[:-1]-h*D[:-1]-h*h*Q[:-1]/2
    e1=D[1:]-D[:-1]-h*Q[:-1];e2=Q[1:]-Q[:-1]
    u=10*e0-4*h*e1+h*h*e2/2;v=-15*e0+7*h*e1-h*h*e2;w=6*e0-3*h*e1+h*h*e2/2
    return PPoly.construct_fast(np.asarray(np.stack((w/h**5,v/h**4,u/h**3,Q[:-1]/2,D[:-1],Y[:-1])),float),
                                np.asarray(grid,float),axis=1,extrapolate=False)


def reconstruct(ops,s,Y,p):
    q=ops.obj.q
    z=ops.apply(s,Y,p)[0];D=z[:-1]/q
    def rate(h):
        plus=np.minimum(s+h,s[-1]);minus=np.maximum(s-h,0.)
        v=ops.apply(plus,Y+(plus-s)*D,p)[0]
        w=ops.apply(minus,Y+(minus-s)*D,p)[0]
        return (v-w)/(plus-minus)[None,:]
    h=min(1.4e-6*s[-1],np.min(np.diff(s))*.1)
    coarse=rate(h);fine=rate(h/2)
    phi=quintic(s,Y,D,fine[:-1]/q)
    def integrate(n):
        gx,gw=np.polynomial.legendre.leggauss(n)
        pt=((s[1:,None]+s[:-1,None])+np.diff(s)[:,None]*gx)/2
        velocity=ops.apply(pt.ravel(),phi(pt.ravel()),p)[0][-1].reshape(-1,n)
        return np.r_[0.,np.cumsum(velocity@gw*np.diff(s)/2)]
    c=integrate(3);d=integrate(5)
    mean=quintic(s,d[None,:],z[-1:],fine[-1:])
    return phi,mean,dict(relative_total_second_difference=float(abs(fine-coarse).max()/max(1.,float(abs(fine).max()))),
                         height_integral_gauss3_to5=float(abs(c-d).max()),height_end=float(d[-1]),sampled_mean_speed=[float(z[-1].min()),float(z[-1].max())])


def audit(obj,physical,height,p,N):
    flow=obj.flow(p[0]);obj.initial(p);s0=physical.x
    ss=np.unique(np.r_[s0,(s0[:-1]+s0[1:])/2,np.linspace(0,flow.end,153)])
    B,Bu,_=flow.basis(N);mx=np.zeros(3);point=np.zeros(3);where=np.zeros(3)
    for k in range(0,len(ss),12):
        s=ss[k:k+12];g=flow.geo(s,N);r=flow.profile(s)[0]
        Fs=g["s1"]+obj.q*flow.values(physical(s,1),B);Fs[:,:,2]+=height(s,1)[0,:,None]
        Fu=g["p1"]+obj.q*flow.values(physical(s),Bu)
        err=np.stack(((Fs*Fs).sum(axis=2)-1.,(Fs*Fu).sum(axis=2)/r[:,None],(Fu*Fu).sum(axis=2)/r[:,None]**2-1),axis=2)
        v=abs(np.fft.fft(np.asarray(err.real,float),axis=1)/N).sum(axis=1)
        for i in range(3):
            j=int(v[:,i].argmax())
            if v[j,i]>mx[i]:mx[i]=v[j,i];where[i]=s[j]
        point=np.maximum(point,abs(err).max(axis=(0,1)))
    return dict(metric_l1=float(mx.max()),physical_l1_EFG=mx.tolist(),physical_point_sup_EFG=point.tolist(),
                physical_worst_s=where.tolist(),angular=N,radial=len(ss))


def system(obj,ops):
    m=obj.M
    cap=Boundary(obj,max(32,2*m),max(16,m),disk=broad.DISK)
    f=obj.flow(0.);e=f.end;q=obj.q;n=obj.n;M=obj.M
    def fun(x,Y,pp):
        s,ds=obj.chart(x,pp[0]);return ds[None,:]*ops.apply(s,Y,pp)[0][:-1]/q
    def jac(x,Y,pp):
        s,ds=obj.chart(x,pp[0]);_,J,K=ops.apply(s,Y,pp,True)
        return ds[None,None,:]*J[:-1]/q,ds[None,None,:]*K[:-1]/q
    def bc(ya,yb,pp):
        init=obj.initial(pp);H=-q*yb[obj.iz:];df=cap.evaluate(H,False)
        V=ops.apply([e],yb[:,None],pp)[0]
        return np.r_[ya-init,(V[obj.iz:n,0]-np.asarray(df["slope"][:M])/cap.scale)/obj.bcweights]
    def bc_jac(ya,yb,pp):
        obj.initial(pp);df=cap.evaluate(-q*yb[obj.iz:],True)
        _,J,K=ops.apply([e],yb[:,None],pp,True)
        A=np.zeros((n+M,n));B=np.zeros_like(A);P=np.zeros((n+M,M));A[:n]=np.eye(n);P[:n]=-obj._initial_jac
        Kb=J[obj.iz:n,:,0].copy();Kb[:,obj.iz:]+=q*np.asarray(df["slope_jacobian"])[:M,:M]/cap.scale
        B[n:]=Kb/obj.bcweights[:,None];P[n:]=K[obj.iz:n,:,0]/obj.bcweights[:,None]
        return A,B,P
    return cap,fun,jac,bc,bc_jac


def main(a):
    a.out.mkdir(parents=True,exist_ok=False);base,_,_,_,_,_,_=read(a.seed)
    if "frozen_core_gap" not in base or not base["fixed"]:raise ValueError("Original fixed geometry packet required")
    row=dict(base)
    if a.lam is not None:row["protection_homotopy"]=a.lam
    m=a.modes;N=max(216,12*m)
    obj,ops=problem(a.source,row,m,N)
    if a.warm is None:
        x,y,p,transfer=initial_transfer(a.source,a.seed,row,obj)
    else:
        meta=json.loads((a.warm/"material-u-first-J.json").read_text())
        if meta["source"]!=base["raw_sha256"] or meta["modes"]!=m:raise ValueError("Different verified physical-u seed")
        with np.load(a.warm/"material-u-warm.npz",allow_pickle=False) as z:
            if z["source"].item()!=base["raw_sha256"] or not np.array_equal(z["pscale"],obj.pscale):raise ValueError("Different physical parameter scales")
            x,y,p=z["x"],z["y"],z["p"]
        transfer=meta["transfer"]
    write(a.out/"warm-readback.json",transfer)
    cap,fun,jac,bc,bc_jac=system(obj,ops)
    f=obj.flow(p[0]);e=f.end;q=obj.q;n=obj.n;M=obj.M
    if a.collocation_warm is not None:
        with np.load(a.collocation_warm,allow_pickle=False) as zz:
            if (zz["source"].item()!=base["raw_sha256"] or float(zz["sigma"])!=1.0 or
                not np.array_equal(x,zz["x"]) or not np.array_equal(obj.pscale,zz["pscale"])):
                raise ValueError("The full unforced material-stage warm is not for this input")
            y,p=zz["y"].copy(),zz["p"].copy()
    from f6curve_domain_newton import install
    install()
    print(json.dumps(dict(actual_global_material_solver=True,modes=m,nodes=len(x),lambda_core=row["protection_homotopy"],
                          initial_physical_bc=float(abs(bc(y[:,0],y[:,-1],p)).max()))),flush=True)
    sol=solve_bvp(fun,bc,x,y,p,fun_jac=jac,bc_jac=bc_jac,tol=a.tol,bc_tol=.01*a.tol,max_nodes=a.max_nodes,verbose=2)
    state=a.out/"state.npz";np.savez_compressed(state,x=sol.x,y=sol.y,p=sol.p,pscale=obj.pscale)
    br=float(abs(bc(sol.y[:,0],sol.y[:,-1],sol.p)).max());rms=float(sol.rms_residuals.max())
    if not (sol.success and br<=.01*a.tol and rms<=a.tol):
        write(a.out/"failed-solve.json",dict(nodes=len(sol.x),rms=rms,bc=br,message=sol.message,field=digest(state)))
        raise RuntimeError("Full physical angle BVP missed its original RMS/boundary acceptance: "+str((rms,br,sol.message)))
    p=sol.p;s=obj.chart(sol.x,p[0])[0];physical,height,reconstruction=reconstruct(ops,s,sol.y,p)
    H=-q*physical(e)[obj.iz:]
    if not np.allclose(H,-q*sol.y[obj.iz:,-1],rtol=0,atol=2e-13):raise ValueError("Physical quintic cut field changed")
    pp=a.out/"physical.npz";np.savez_compressed(pp,s=s,coeff=physical.c,H=H,p=p,pscale=obj.pscale)
    hp=a.out/"mean-height.npz";np.savez_compressed(hp,s=s,coeff=height.c,physical=digest(pp),raw=digest(state))
    df=cap.evaluate(H,True);slope=cap.scale*q*physical(e,1)[obj.iz:]
    second=-cap.scale**2*q*physical(e,2)[obj.iz:];first_gap=float(abs(slope-np.asarray(df["slope"][:M])).max())
    if first_gap>max(8e-12,2*cap.scale*.01*a.tol*float(obj.bcweights.max())):raise ValueError("Material quintic first derivative missed its projected true disk gate")
    fcap=a.out/"cap-field.npz";np.savez_compressed(fcap,b=cap.cap.b,H=cap.cap.H,metric=broad.DISK.sha256,scale=1.,cut=digest(pp))
    df.update(shoulder_first_modes=slope.tolist(),shoulder_second_modes=second.tolist(),all_represented_first_gap=first_gap,
        all_represented_second_gap=float(abs(second-np.asarray(df["second"][:M])).max()),cap_field_sha256=digest(fcap),
        shoulder_field_sha256=digest(state),cap_angular_modes=cap.cap.disc.M if hasattr(cap.cap,"disc") and hasattr(cap.cap.disc,"M") else max(32,2*m),
        cap_radial_degree=max(16,m),projected_shoulder_modes=m,cap_slope_unmatched_high_modes=df["slope"][M:],
        shoulder_metric_sha256=broad.DISK.sha256);write(a.out/"response.json",df)
    geometry=audit(obj,physical,height,p,max(768,32*m));obj.initial(p);stat=obj.physical_core_statistics()
    if abs(stat["axis_support_gap"]-row["frozen_core_gap"])>2e-11:raise ValueError("The exact physical support constant changed")
    for oldkey in ("audit","H","raw_sha256","quintic_sha256","cap_response_sha256","scope","rms","normalized_bc","message","parent"):row.pop(oldkey,None)
    row.update(stat);row.update(field_convention="physical-u-material-weak-metric-v1",coefficient_angle="physical uniform material u",
        warp_reference=0.,warp_e=0.,mean_height_sha256=digest(hp),reconstruction=reconstruction,
        source_seed=base["raw_sha256"],raw_sha256=digest(state),quintic_sha256=digest(pp),cap_response_sha256=digest(a.out/"response.json"),
        physical_flow_source=digest(Path(__file__).with_name("material_metric_flow.py")),solver_sha256=digest(__file__),
        requested_q=obj.q,actual_primary=float(obj.support_amplitude),nodes=len(s),angular=N,modes=m,H=H.tolist(),audit=geometry,
        metric_ring_collocation_modes=m,mode_indices=list(range(2,2*m+1,2)),rms=rms,normalized_bc=br,tolerance=a.tol,
        solver_success=True,mean_end_height=float(height(e)[0]),parameter_normalization="physical-curvature",
        scope="Full finite uniform physical angle shoulder with independent mean and true nonlinear regular disk. All-time surface gates remain separate.")
    write(a.out/"summary.json",row)
    (a.out/"accepted-ready").write_text(row["raw_sha256"]+"\n")
    print(json.dumps(dict(actual_uniform_material_return=True,modes=m,lambda_core=row["protection_homotopy"],metric=geometry,
                          gap=row["axis_support_gap"],rms=rms,bc=br,first=first_gap,
                          second=df["all_represented_second_gap"],mean=reconstruction["height_end"],raw=row["raw_sha256"])),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("source","seed","out"):p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--collocation-warm",type=Path)
    p.add_argument("--warm",type=Path);p.add_argument("--modes",type=int,required=True);p.add_argument("--lam",type=float)
    p.add_argument("--tol",type=float,default=4e-6);p.add_argument("--max-nodes",type=int,default=3200)
    main(p.parse_args())
