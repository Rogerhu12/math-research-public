"""Feasible trust regions for the 134 measured current cap and shoulder columns."""
import hashlib
import json
from pathlib import Path
import sys

import clarabel
import numpy as np
from scipy import sparse
from scipy.optimize import linprog

root=Path(sys.argv[1]).resolve()
old=Path(__file__).with_name("199e704e_construction_bf5e_joint_fit.py")
raw=old.read_bytes()
if hashlib.sha256(raw).hexdigest()!="d7eeb8e882f9bb13c72720fd1c2acd61b5526fb19e9d55f6e837b0893ebb43a3":
    raise ValueError("Unknown observations")
# Reuse the instrumented all-six-jet data reader and physical column scalings.
prefix,sep,_=raw.decode().partition("g=gap/np.linalg.norm(gap);Z=")
if not sep:raise ValueError("Missing original rows")
exec(compile(prefix,str(old),"exec"))
cone=read(root/"cone-rows.json")
need(cone["raw"]==curve and cone["mode_order"]==names,"external curve")
n=134
K=np.asarray(cone["cols"]).transpose(1,2,0).reshape(-1,128)
K=pad(K)
# A scalar margin bounds both positive discriminants at every angle.
T=np.vstack((np.eye(n),-np.eye(n),K,-K))
d=np.r_[np.full(2*n,1.5),np.full(2*len(K),.32)]
hg=gap/np.linalg.norm(gap)
scale=np.maximum(np.linalg.norm(h,axis=1),1e-14)
B=h/scale[:,None];v=b/scale
# Rebalance every observed collection by its present RMS. The physical floors
# preserve sensitivity to an already small seam and the zero-RHS ridge.
MA=[];yv=[]
for M0,y0 in zip(mats,values):
    z=max(1.,np.linalg.norm(y0));MA.append(M0/z);yv.append(y0/z)
reg=np.r_[np.full(6,.35),[(.3+.18*(int(nm[1:])/12)**1.2) for nm in names]]
MA.append(np.diag(reg));yv.append(np.zeros(n))
WA=np.vstack(MA);yy=np.concatenate(yv)
P=WA.T@WA;q=WA.T@yy
objscale=max(1,np.max(abs(P)),np.max(abs(q)));P=P/objscale+1e-10*np.eye(n);q=q/objscale
bounds=np.r_[np.full(49,max(abs(hb))),np.maximum(abs(res["outerdn"][:7]),1e-4)]
Bpeak=h/bounds[:,None];vpeak=b/bounds
def solve_current(label):
    if label=="strict":
        Heq=np.vstack((hg,B));dprog=np.r_[0.,-v]
        Tex=T;de=d;tv=np.zeros(len(T))
    else:
        Heq=hg[None,:];dprog=np.zeros(1)
        Tex=np.vstack((T,Bpeak,-Bpeak));de=np.r_[d,1-vpeak,1+vpeak]
        tv=np.r_[np.zeros(len(T)),np.ones(2*len(Bpeak))]
    # Maximize the common descent fraction under the two geometric conditions.
    l=linprog(np.r_[np.zeros(n),-1.],A_eq=np.c_[Heq,-dprog],b_eq=np.zeros(len(Heq)),
              A_ub=np.c_[Tex,tv],b_ub=de,bounds=[(None,None)]*n+[(0,1)],method="highs")
    if not l.success:raise ValueError(l.message)
    alpha=.70*l.x[-1];wanted=0.;max_gain=0.;fallback=.70*l.x[:-1]
    if label=="gain":
        alpha=min(.10,alpha)
        rights=de-alpha*tv
        m=linprog(-gap,A_ub=Tex,b_ub=rights,bounds=[(None,None)]*n,method="highs")
        if not m.success:raise ValueError(m.message)
        max_gain=float(gap@m.x);wanted=.50*max_gain
        f0=linprog(np.zeros(n),A_eq=hg[None,:],b_eq=[wanted/np.linalg.norm(gap)],A_ub=Tex,b_ub=rights,
                   bounds=[(None,None)]*n,method="highs")
        if not f0.success:raise ValueError(f0.message)
        fallback=f0.x
    # Use an interior objective solution, keeping the actual first-order hard constraints.
    E=Heq
    if label=="strict":
        U,s,V=np.linalg.svd(Heq,full_matrices=False)
        need(s[-1]>s[0]*1e-10,"hard equations are dependent")
        E=V;target=(U.T@(alpha*dprog))/s
    else:target=np.array([wanted/np.linalg.norm(gap)])
    Tnow=Tex;dn=de-alpha*tv
    M=sparse.csc_matrix(np.vstack((E,Tnow)));rhs=np.r_[target,dn]
    cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.max_iter=280
    cfg.tol_feas=2e-9;cfg.tol_gap_abs=1e-10;cfg.tol_gap_rel=1e-9
    solver=clarabel.DefaultSolver(sparse.triu(sparse.csc_matrix(P)).tocsc(),q,M,rhs,
           [clarabel.ZeroConeT(len(E)),clarabel.NonnegativeConeT(len(Tnow))],cfg)
    sol=solver.solve();x=np.array(sol.x)
    slack=np.max(Tnow@x-dn);er=np.max(abs(E@x-target))
    if not np.isfinite(x).all() or slack>1e-6 or er>1e-6:
        # The same verified constraints hold for the strictly diminished LP point.
        x=fallback;slack=np.max(Tnow@x-dn);er=np.max(abs(E@x-target))
    need(slack<2e-6 and er<2e-6 and abs(gap@x-wanted)<1e-8,"unresolved feasibility")
    p=root/"repair-plan"/label;p.mkdir(parents=True,exist_ok=True)
    pu=np.array([2e-5,5e-5,5e-5,5e-5,5e-5,1e-8])
    dump(p/"model.json",dict(raw=curve,mode_order=names,units=units[6:].tolist(),
         candidates=[dict(coordinates=np.r_[x[:6]*units[:6]/pu,x[6:]].tolist())]))
    rr=b+h@x
    report=dict(label=label,raw=curve,G=native["gap"],dG=float(gap@x),maximum_G_gain=max_gain,optimizer=str(sol.status),minimum_Q=cone["Qmin"],
        minimum_J=cone["Jmin"],maximum_original_fraction=float(l.x[-1]),fraction=float(alpha),cone_change=float(max(abs(K@x))),
        coordinate_max=float(max(abs(x))),endpoint=float(max(abs(rr[:49]))),outer=rr[49:].tolist(),projected_equal=er,
        projected_ineq=slack,original_energy=float(np.linalg.norm(yy)),predicted_energy=float(np.linalg.norm(WA@x+yy)))
    dump(p/"receipt.json",report);print(json.dumps(report),flush=True)
for label in ("strict","balanced","gain"):solve_current(label)
