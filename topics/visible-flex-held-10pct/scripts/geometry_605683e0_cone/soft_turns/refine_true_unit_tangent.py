"""Refine a genuinely solved whole unit-tangent shoulder and its physical regular disk on their exact same metric."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp
from scipy.integrate._bvp import prepare_sys
from scipy.interpolate import PPoly
from scipy.sparse.linalg import splu

import broad_protected as broad
from material_metric_flow import problem
from unit_tangent_flow import system
from unit_tangent_global import physical,audit
from unit_tangent_rings import primitive,correction
from solve import digest,write


def spectrum(obj,field,mean,p,m,n):
    from unit_tangent_flow import UnitTangentFlow
    ops=UnitTangentFlow(obj,n,m);q=ops.ring;core,_=ops.core(p)
    rr=field.x;s=np.unique(np.r_[rr,(rr[:-1]+rr[1:])/2,np.linspace(0,rr[-1],205)])
    radius,ap,_=ops.f.profile(s);ch,cp=correction(s,ops.f)
    Y=field(s);DY=field(s,1);Z=mean(s,1)[0];mx=np.zeros((2,n//2+1));lo=np.zeros(2);at=np.zeros(2)
    for j,v in enumerate(s):
        g=ch[j]*core+Y[:m,j]@q.sine;al=Y[m:,j]@q.sine
        T,Tg,Ta,B=q.geometry(g,al)
        W=ap[j]*B+radius[j]*primitive((cp[j]*core+DY[:m,j]@q.sine)[:,None]*Tg+(DY[m:,j]@q.sine)[:,None]*Ta)
        W[:,2]+=Z[j];E=np.c_[(W*W).sum(axis=1)-1,(W*T).sum(axis=1)]
        coeff=abs(np.fft.rfft(E.T)/n);coeff[:,1:-1]*=2
        mx=np.maximum(mx,coeff);local=abs(E).max(axis=0)
        mask=local>lo;at[mask]=v;lo=np.maximum(lo,local)
    return dict(point_max=lo.tolist(),worst_s=at.tolist(),max_each_frequency=mx.tolist(),
                projected_max=mx[:,:2*m+1].max(axis=1).tolist(),leading_unresolved=[int(np.argmax(a[2*m+1:])+2*m+1) for a in mx])


def run(a):
    a.out.mkdir(parents=True,exist_ok=False)
    row=json.loads((a.seed/"summary.json").read_text());prev=row["modes"];m=a.modes;L=row["material_core_modes"]
    if (not row["solver_success"] or row["field_convention"]!="unit-tangent-physical-u-v1" or not prev<m<=L
            or row["cap_metric_sha256"]!=broad.DISK.sha256 or not row.get("hybrid_material_core_low")):
        raise ValueError("Require a true joint hybrid unit-tangent solution on this metric")
    for key,fn in (("raw_sha256","state.npz"),("quintic_sha256","physical.npz"),("mean_height_sha256","mean-height.npz"),("cap_response_sha256","response.json")):
        if digest(a.seed/fn)!=row[key]:raise ValueError("Restored physical field changed: "+fn)
    resp=json.loads((a.seed/"response.json").read_text())
    if digest(a.seed/"cap-field.npz")!=resp["cap_field_sha256"]:raise ValueError("The true parent regular-disk field changed")
    with np.load(a.seed/"state.npz",allow_pickle=False) as z:
        x=z["x"];y0=z["y"];p0=z["p"];sc=z["pscale"];original_anchor=z["core_anchor"]
    if len(p0)!=L or y0.shape!=(2*prev,len(x)) or original_anchor.shape!=(L-prev,L):
        raise ValueError("Incomplete true angular state")
    z=np.zeros((m-prev,len(x)));Y=np.vstack((y0[:prev],z,y0[prev:],z));p=p0.copy()
    n=2*m;ex=L-m;N=max(216,12*m,8*L+8);obj,_=problem(a.source,row,L,N);obj.pscale=sc.copy();obj._core_key=None
    with np.load(a.seed/"physical.npz",allow_pickle=False) as v:field=PPoly.construct_fast(v["coeff"],v["s"],axis=1)
    with np.load(a.seed/"mean-height.npz",allow_pickle=False) as v:mean=PPoly.construct_fast(v["coeff"],v["s"],axis=1)
    spec=spectrum(obj,field,mean,p0,prev,768);write(a.out/"parent-spectrum.json",spec)
    print(json.dumps({"parent_true_angular_metric":{k:v for k,v in spec.items() if k!="max_each_frequency"}}),flush=True)
    A0=original_anchor[:ex].copy();ops,cap,disk,fun,jac,bc,bj=system(obj,N,m,(A0,p0))
    def assemble(B,BJ):
        col,JJ=prepare_sys(n,len(x),L,fun,B,jac,BJ,x,np.diff(x))
        def data(yy,pp,need=False):
            cr,ym,fn,fm=col(yy,pp);ee=B(yy[:,0],yy[:,-1],pp)
            return np.r_[cr.ravel(order="F"),ee],(JJ(yy,pp,ym,fn,fm,ee) if need else None)
        return data
    data=assemble(bc,bj);F,J=data(Y,p,True);lu=splu(J);base=lu.solve(-F)
    if abs(J@base+F).max()>2e-7:raise ArithmeticError("Initial refined true sparse solve failed")
    if ex:
        forced=np.zeros((len(F),ex));forced[-ex:]=np.eye(ex);null=lu.solve(forced)
        if abs(J@null-forced).max()>2e-7:raise ArithmeticError("Restored physical gauge kernel not resolved")
        # Form the chart that minimizes actual physical material phase/curvature variation,
        # while all natural high-order boundary equations stay present.
        u=2*np.pi*np.arange(2048)/2048;obj.initial(p);cur=obj._core.evaluate(u);T=cur["Ft"].real;V=cur["Ftt"].real
        from exact_protected_inlet import parameter_jets
        _,DT,DV=parameter_jets(obj._core,u);scale=np.r_[obj.support_amplitude,sc]
        phase=(T[:,0]*DT[:,:,1]-T[:,1]*DT[:,:,0]).real.T*scale
        kap=(DT[:,:,0]*V[:,1]+T[:,0]*DV[:,:,1]-DT[:,:,1]*V[:,0]-T[:,1]*DV[:,:,0]).real.T*scale
        K=np.vstack((phase/np.sqrt(len(u)),kap/np.sqrt(len(u)),1e-7*np.diag(1/(1+abs(p0)))))
        U,sing,_=np.linalg.svd(K@null[-L:],full_matrices=False)
        if sing[-1]<1e-14*sing[0]:raise ArithmeticError("Unresolved true material null coordinates")
        Q,_=np.linalg.qr((U.T@K).T);A=Q.T
    else:A=A0
    def B(ya,yb,pp):
        v=bc(ya,yb,pp)
        if ex:v[-ex:]=A@(pp-p0)
        return v
    def BJ(ya,yb,pp):
        aa,bb,cc=bj(ya,yb,pp)
        if ex:cc[-ex:]=A
        return aa,bb,cc
    real=assemble(B,BJ);F,J=real(Y,p,True);rng=np.random.default_rng(60568400+m)
    dy=rng.normal(size=Y.shape);dp=rng.normal(size=p.shape)*.02
    direction=np.r_[dy.ravel(order="F"),dp];dJ=J@direction;drift=[]
    for h in (2e-7,7e-8):
        d=(real(Y+h*dy,p+h*dp)[0]-real(Y-h*dy,p-h*dp)[0])/(2*h)
        drift.append(float(abs(d-dJ).max()/max(1.,abs(dJ).max())))
    if min(drift)>3e-5:raise ArithmeticError("New full physical F/J failed its independent difference test")
    def score(ff):
        d=ff[:-n-L].reshape((n,-1),order="F")/np.diff(x)
        return float(np.sqrt(np.mean(d*d)+sum(ff[-n-L:]**2)))
    receipt=dict(parent=row["raw_sha256"],modes=m,core_modes=L,retained_low_support_modes=row["hybrid_material_core_low"],
                 seed_gauge_rank=ex,native_F=abs(F).max(),complete_dimension=len(F),jacobian_FD=drift,initial_merit=score(F))
    write(a.out/"first-FJ.json",receipt);print(json.dumps({"true_higher_mode_FJ":receipt}),flush=True)
    for i in range(26):
        if i:F,J=real(Y,p,True)
        old=score(F)
        if old<2e-7:break
        solve=splu(J).solve(-F);dy=solve[:-L].reshape(Y.shape,order="F");dp=solve[-L:]
        best=None
        for power in range(16):
            alpha=.5**power;yy=Y+alpha*dy;pp=p+alpha*dp
            try:
                ff=real(yy,pp)[0];v=score(ff)
                if v<old*(1-.001*alpha) and (best is None or v<best[0]):best=v,yy,pp,alpha
                if v<.55*old:break
            except (ArithmeticError,np.linalg.LinAlgError,ValueError):continue
        if best is None:break
        val,Y,p,alpha=best;dest=a.out/f"initializer-{i+1:03d}";dest.mkdir()
        np.savez_compressed(dest/"state.npz",x=x,y=Y,p=p,pscale=sc,anchor=A,anchor_origin=p0)
        detail=dict(parent=row["raw_sha256"],m=m,actual_merit=val,previous=old,fraction=alpha,raw=digest(dest/"state.npz"))
        write(dest/"merit.json",detail);(dest/"initializer-ready").write_text(detail["raw"]+"\n")
        print(json.dumps({"higher_mode_native_decrease":detail}),flush=True)
    from f6curve_domain_newton import install
    install();sol=solve_bvp(fun,B,x,Y,p,fun_jac=jac,bc_jac=BJ,tol=a.tol,bc_tol=.01*a.tol,max_nodes=2400,verbose=2)
    rms=float(sol.rms_residuals.max());bcmax=float(abs(B(sol.y[:,0],sol.y[:,-1],sol.p)).max())
    raw=a.out/"state.npz";np.savez_compressed(raw,x=sol.x,y=sol.y,p=sol.p,pscale=sc,core_anchor=A,anchor_origin=p0)
    if not sol.success or rms>a.tol or bcmax>.01*a.tol:
        write(a.out/"failed.json",dict(rms=rms,bc=bcmax,nodes=len(sol.x),raw=digest(raw),message=sol.message))
        raise RuntimeError("True higher angular field missed the native gate")
    pp=sol.p;s=obj.chart(sol.x,pp[0])[0];field,mean,diag=physical(ops,s,sol.y,pp)
    nh=max(32,2*m);H,S,_,_=ops.boundary(sol.y[:,-1],pp,nh);response=disk(H,True)
    ph=a.out/"physical.npz";hp=a.out/"mean-height.npz";cc=a.out/"cap-field.npz"
    np.savez_compressed(ph,s=s,coeff=field.c,H=H,p=pp,pscale=sc);np.savez_compressed(hp,s=s,coeff=mean.c,physical=digest(ph),raw=digest(raw))
    np.savez_compressed(cc,b=cap.b,H=cap.H,metric=broad.DISK.sha256,scale=1.,cut=digest(ph))
    err=float(abs(S[:m]-response["slope"][:m]).max())
    if err>max(5e-12,2*np.sqrt(1+broad.DISK.slope**2)*.01*a.tol*max(obj.bcweights)):
        raise ValueError("Actual complete represented new terminal modes missed the physical rim threshold")
    response.update(cap_field_sha256=digest(cc),all_represented_first_gap=err,cap_angular_modes=nh,cap_radial_degree=max(16,m),
                    all_shoulder_H=H.tolist(),all_shoulder_slope=S.tolist(),projected_shoulder_modes=m)
    write(a.out/"response.json",response);errall=audit(obj,field,mean,pp,max(768,40*m),modes=m)
    obj.initial(pp);stats=obj.physical_core_statistics()
    if abs(stats["axis_support_gap"]-row["frozen_core_gap"])>2e-11:raise ValueError("Fixed physical core gap changed")
    out=dict(row);out.update(stats);out.update(modes=m,angular=N,material_core_modes=L,nodes=len(s),H=H.tolist(),actual_primary=float(obj.support_amplitude),
          raw_sha256=digest(raw),quintic_sha256=digest(ph),mean_height_sha256=digest(hp),cap_response_sha256=digest(a.out/"response.json"),
          cap_angular_modes=nh,cap_radial_degree=max(16,m),rms=rms,normalized_bc=bcmax,tolerance=a.tol,solver_success=True,
          first_jet_gap=err,source_seed=row["raw_sha256"],mean_end_height=float(mean(s[-1])[0]),reconstruction=diag,audit=errall,
          fixed_physical_unit_refinement=True,angular_refinement_source=digest(__file__),scope="Actual field on the same physical metric; all chart, geometry and whole-family return conditions require separate verification.")
    write(a.out/"summary.json",out);(a.out/"accepted-ready").write_text(out["raw_sha256"]+"\n")
    print(json.dumps({"true_refined_tangent_field":dict(m=m,rms=rms,bc=bcmax,raw=out["raw_sha256"],audit=errall)}),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for n in ("source","seed","out"):parser.add_argument("--"+n,type=Path,required=True)
    parser.add_argument("--modes",type=int,required=True);parser.add_argument("--tol",type=float,default=4e-6);run(parser.parse_args())
