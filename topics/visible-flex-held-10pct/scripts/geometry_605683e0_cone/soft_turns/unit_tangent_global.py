"""Recover the two-angle whole meridian and true full-height regular disk on a common fixed metric."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp
from scipy.integrate._bvp import prepare_sys
from scipy.sparse.linalg import splu

import broad_protected as broad
from broad_transport import read,direct_parameters
from material_metric_flow import problem
from material_metric_global import quintic
from unit_tangent_flow import system,UnitTangentFlow
from unit_tangent_rings import primitive,correction
from solve import digest,write


def physical(ops,s,Y,p):
    v=ops.apply(s,Y,p)[0];D=v[:-1]
    def second(h):
        a=np.minimum(s+h,s[-1]);b=np.maximum(s-h,0.)
        return (ops.apply(a,Y+(a-s)*D,p)[0]-ops.apply(b,Y+(b-s)*D,p)[0])/(a-b)
    h=min(s[-1]*1.5e-6,np.min(np.diff(s))*.1);C=second(h/2);diff=abs(C-second(h)).max()
    field=quintic(s,Y,D,C[:-1])
    def mean(order):
        x,w=np.polynomial.legendre.leggauss(order);pts=((s[:-1]+s[1:])[:,None]+np.diff(s)[:,None]*x)/2
        vv=ops.apply(pts.ravel(),field(pts.ravel()),p)[0][-1].reshape(-1,order)
        return np.r_[0.,np.cumsum(vv@w*np.diff(s)/2)]
    a,b=mean(3),mean(5)
    return field,quintic(s,b[None,:],v[-1:],C[-1:]),dict(mean_height_end=float(b[-1]),
        mean_convergence=float(abs(a-b).max()),second_rate_crosscheck=float(diff))


def audit(obj,field,mean,p,N,modes=None):
    ops=UnitTangentFlow(obj,N,modes);q=ops.ring;core,_=ops.core(p);ss=field.x
    ss=np.unique(np.r_[ss,(ss[1:]+ss[:-1])/2,np.linspace(0,ss[-1],163)])
    rad,ap,_=ops.f.profile(ss);chi,chip=correction(ss,ops.f);Y=field(ss);D=field(ss,1);Z=mean(ss,1)[0]
    peak=np.zeros(3);lo=np.zeros(3);at=np.zeros(3);m=ops.m
    for i in range(len(ss)):
        g=chi[i]*core+Y[:m,i]@q.sine;ha=Y[m:,i]@q.sine
        T,Tg,Th,B=q.geometry(g,ha)
        W=ap[i]*B+rad[i]*primitive((chip[i]*core+D[:m,i]@q.sine)[:,None]*Tg+(D[m:,i]@q.sine)[:,None]*Th)
        W[:,2]+=Z[i]
        err=np.c_[(W*W).sum(axis=1)-1,(W*T).sum(axis=1),(T*T).sum(axis=1)-1]
        v=abs(np.fft.fft(err,axis=0)/N).sum(axis=0)
        mask=v>peak;at[mask]=ss[i];peak=np.maximum(peak,v);lo=np.maximum(lo,abs(err).max(axis=0))
    return dict(metric_l1=float(peak.max()),physical_l1_EFG=peak.tolist(),physical_point_sup_EFG=lo.tolist(),
                worst_s=at.tolist(),angular=N,radial=len(ss))


def main(a):
    a.out.mkdir(parents=True,exist_ok=False);base,x,y0,p0,sc,s0,_=read(a.seed);row=dict(base);m=a.modes
    N=max(192,12*m);obj,_=problem(a.source,row,m,N);ops,cap,disk,fun,jac,bc,bj=system(obj,N)
    p=direct_parameters(obj,base,p0,sc)
    with np.load(a.rings/"unit-tangent-fields.npz",allow_pickle=False) as f:
        if f["source"].item()!=row["raw_sha256"]:raise ValueError("Original unit tangent rings belong to a different packet")
        ss=f["s"];iy=np.searchsorted(ss,s0)
        if np.max(abs(ss[iy]-s0))>3e-12:raise ValueError("The actual native shoulder nodes are missing")
        y=f["states"+str(m)][iy,:2*m].T.copy()
    if np.max(abs(y[:,0]))>5e-13:raise ValueError("The complete planar material inlet changed")
    h=np.diff(x);n=2*m;col,JJ=prepare_sys(n,len(x),m,fun,bc,jac,bj,x,h)
    def data(y,p,j):
        cr,ym,fn,fm=col(y,p);b=bc(y[:,0],y[:,-1],p);F=np.r_[cr.ravel(order="F"),b]
        return F,(JJ(y,p,ym,fn,fm,b) if j else None),b
    F,J,bc0=data(y,p,True)
    rng=np.random.default_rng(605683);dm=rng.normal(size=y.shape);dp=rng.normal(size=m)
    ds=np.r_[dm.ravel(order="F"),dp];exact=J@ds;all_j=[]
    for delta in (2e-7,8e-8):
        fp,_,_=data(y+delta*dm,p+delta*dp,False);fm,_,_=data(y-delta*dm,p-delta*dp,False)
        err=(fp-fm)/(2*delta)-exact
        all_j.append(dict(delta=delta,full=float(abs(err).max()/max(1.,abs(exact).max())),
                          boundary=float(abs(err[-3*m:]).max()/max(1.,abs(exact[-3*m:]).max()))))
    if min(z["full"] for z in all_j)>4e-5 or min(z["boundary"] for z in all_j)>4e-5:
        raise ArithmeticError("Independent complete implicit tangent-angle Jacobian check failed: "+str(all_j))
    newton=splu(J).solve(-F);CHECK=dict(dim=J.shape[0],initial_F=float(abs(F).max()),initial_BC=float(abs(bc0).max()),
        step=float(abs(newton).max()),newton_defect=float(abs(J@newton+F).max()),direction_checks=all_j,
        physical_seed=row["raw_sha256"],modes=m,angular=N)
    write(a.out/"first-FJ.json",CHECK);print(json.dumps({"full_unit_tangent_FJ":CHECK}),flush=True)
    from f6curve_domain_newton import install
    install()
    sol=solve_bvp(fun,bc,x,y,p,fun_jac=jac,bc_jac=bj,tol=a.tol,bc_tol=.01*a.tol,max_nodes=a.max_nodes,verbose=2)
    path=a.out/"state.npz";np.savez_compressed(path,x=sol.x,y=sol.y,p=sol.p,pscale=obj.pscale)
    b=float(abs(bc(sol.y[:,0],sol.y[:,-1],sol.p)).max());rms=float(sol.rms_residuals.max())
    if not sol.success or rms>a.tol or b>.01*a.tol:
        write(a.out/"failed.json",dict(rms=rms,bc=b,nodes=len(sol.x),reason=sol.message));raise RuntimeError("Physical unit-tangent BVP failed "+str((rms,b,sol.message)))
    p=sol.p;s=obj.chart(sol.x,p[0])[0];field,mean,diagnostic=physical(ops,s,sol.y,p)
    nh=max(32,2*m);H,S,_,_=ops.boundary(sol.y[:,-1],p,nh);response=disk(H,True)
    pp=a.out/"physical.npz";hp=a.out/"mean-height.npz";cc=a.out/"cap-field.npz"
    np.savez_compressed(pp,s=s,coeff=field.c,H=H,p=p,pscale=obj.pscale)
    np.savez_compressed(hp,s=s,coeff=mean.c,physical=digest(pp),raw=digest(path))
    np.savez_compressed(cc,b=cap.b,H=cap.H,metric=broad.DISK.sha256,scale=1.,cut=digest(pp))
    first=float(abs(S[:m]-response["slope"][:m]).max())
    if first>max(5e-12,2*np.sqrt(1+broad.DISK.slope**2)*.01*a.tol*max(obj.bcweights)):raise ValueError("True physical rim first mode gate failed")
    response.update(cap_field_sha256=digest(cc),all_represented_first_gap=first,cap_angular_modes=nh,cap_radial_degree=max(16,m),
                    all_shoulder_H=H.tolist(),all_shoulder_slope=S.tolist(),projected_shoulder_modes=m)
    write(a.out/"response.json",response)
    true=audit(obj,field,mean,p,max(768,32*m));obj.initial(p);stat=obj.physical_core_statistics()
    if abs(stat["axis_support_gap"]-row["frozen_core_gap"])>2e-11:raise ValueError("Actual prescribed material support changed")
    for k in ("audit","H","quintic_sha256","raw_sha256","cap_response_sha256","scope","rms","normalized_bc","message","parent"):
        row.pop(k,None)
    row.update(stat);row.update(field_convention="unit-tangent-physical-u-v1",angular=N,coefficient_angle="physical uniform material u",
         warp_e=0.,warp_reference=0.,modes=m,nodes=len(s),actual_primary=float(obj.support_amplitude),H=H.tolist(),rms=rms,normalized_bc=b,
         tolerance=a.tol,raw_sha256=digest(path),quintic_sha256=digest(pp),mean_height_sha256=digest(hp),cap_response_sha256=digest(a.out/"response.json"),
         first_jet_gap=first,cap_angular_modes=nh,cap_radial_degree=max(16,m),cap_metric_sha256=broad.DISK.sha256,solver_success=True,
         mean_end_height=float(mean(s[-1])[0]),source_seed=base["raw_sha256"],parameter_normalization="physical-curvature",
         audit=true,reconstruction=diagnostic,unit_tangent_owner=digest(__file__),
         scope="Finite whole two-angle shoulder with exact physical ring speed and nonlinear full-height disk. Global C2 seam, fixed holders, full-protection field and metric refinement require independent payment.")
    write(a.out/"summary.json",row);(a.out/"accepted-ready").write_text(row["raw_sha256"]+"\n")
    print(json.dumps({"true_total_unit_tangent":dict(raw=row["raw_sha256"],lambda_core=row["protection_homotopy"],E_F_G=true,
                     nodes=len(s),rms=rms,bc=b,first=first)}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","seed","rings","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--modes",type=int,required=True);p.add_argument("--tol",type=float,default=4e-6)
    p.add_argument("--max-nodes",type=int,default=2300);main(p.parse_args())
