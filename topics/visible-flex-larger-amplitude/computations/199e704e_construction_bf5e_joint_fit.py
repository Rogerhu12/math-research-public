"""Constrain the fresh shoulder endpoint, cap outer DN and waist on the same enlarged raw."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import null_space
from scipy.optimize import linprog, minimize

root=Path(sys.argv[1]).resolve()
read=lambda p:json.loads(p.read_bytes())
dump=lambda p,v:p.write_text(json.dumps(v,indent=2,allow_nan=False)+"\n")
pack=[read(root/"cap-columns"/f"column-{i}.json") for i in range(134)]
sh=read(root/"spatial/response.json")
receipt=read(root/"spatial/cartesian-response.json")
F="e3b2951e48005dd22f682248101c15c9fa22447ff720a7af0c16b9dc8a083c8f"
curve="6749ecb8fdc11d6ca96612ab825f48f7d6cb53218ae0f4f1e653a00589d9def4"
need=lambda test,msg: None if test else (_ for _ in ()).throw(ValueError(msg))
need(sh["field_sha256"]==receipt["identity"]["field_sha256"]==F,"wrong current shoulder")
need(hashlib.sha256((root/"spatial/cartesian-response.npz").read_bytes()).hexdigest()==receipt["response_sha256"],"wrong shoulder derivatives")
for i,q in enumerate(pack):
    need(q["i"]==i and q["raw"]==curve and q["relative"]<1e-6,"wrong current cap")
    need(q["baseline"]==pack[0]["baseline"],"different cap observations")
names=[q["col"][0]+str(q["col"][1]) for q in pack[6:]]
units=np.array([q["unit"] for q in pack])
native=sh["endpoint"];seq=[native["columns"].index(n) for n in names]
factor=units[6:]/np.asarray(sh["units"])[seq]
nvar=len(pack)
def pad(A):
    return np.pad(A,((0,0),(6,0)))
with np.load(root/"spatial/cartesian-response.npz") as npz:
    sp0=npz["base"]
    spJ=npz["jacobian"][...,seq]*factor
J={k:np.array([q["D"][k] for q in pack]).T for k in pack[0]["D"]}
res={k:np.asarray(v) for k,v in pack[0]["baseline"].items()}
hard0=pad(np.asarray(native["J"])[48:,seq]*units[6:])
hb=np.asarray(native["base"])[48:]
gap=np.r_[np.zeros(6),np.asarray(native["gapJac"])[seq]*units[6:]]
need(np.linalg.norm(gap)>0 and hard0.shape==(49,134),"bad true ports")
h=np.vstack((hard0,J["outerdn"][:7]));b=np.r_[hb,res["outerdn"][:7]]
mats=[];values=[]
def add(A,v,w):
    mats.append(A*w);values.append(v*w)
for k,A in J.items():
    if k.endswith("dn"):
        w=np.full(A.shape[0],2**-.5);w[0]=1;w/=3e-4
        mats.append(A*w[:,None]);values.append(res[k]*w)
    else:
        j=int(k[-1]);scale=[4e-5,.0008,.00015,.008,.004,.0003][j]
        add(A,res[k],1/(scale*np.sqrt(A.shape[0]/3)))
for j,(y,M) in enumerate(zip(sp0,spJ)):
    # Sample the complete circle, retaining both parity sectors in all six jets.
    scale=[3e-5,.0005,.00015,.005,.002,.0005][j]
    add(pad(M[::4].reshape(-1,128)),y[::4].ravel(),1/(scale*np.sqrt(len(y[::4]))))
cone=sh["cone"]
for key,first in [("M",48),("N",49)]:
    C=np.asarray(cone[key])[seq,first:].T*units[6:]
    add(pad(C),np.asarray(cone["base"][key])[first:],1/.0004)
A=np.vstack(mats+[.2*np.eye(nvar)]);y=np.r_[np.concatenate(values),np.zeros(nvar)]
g=gap/np.linalg.norm(gap);Z=null_space(g[None,:]);H=h@Z
norm=np.maximum(np.linalg.norm(H,axis=1),1e-18)
U,s,V=np.linalg.svd(H/norm[:,None],full_matrices=False)
G=A.T@A;f=A.T@y
def make(tol):
    r=int(np.sum(s>s[0]*tol));B=np.vstack((g,V[:r]@Z.T))
    d=np.r_[0.,-((U[:,:r].T@(b/norm))/s[:r])]
    # Minimum standardized box radius for the complete retained right-hand side.
    lp=linprog(np.r_[np.zeros(nvar),1.],A_ub=np.vstack([np.c_[np.eye(nvar),-np.ones(nvar)],np.c_[-np.eye(nvar),-np.ones(nvar)]]),
               b_ub=np.zeros(2*nvar),A_eq=np.c_[B,np.zeros(len(B))],b_eq=d,bounds=[(None,None)]*nvar+[(0,None)],method="highs")
    if not lp.success:return None
    alpha=min(1,.96*1.5/max(lp.x[-1],1e-12));x0=alpha*lp.x[:-1]
    vscale=max(1,np.linalg.norm(f),np.linalg.norm(G,2))
    obj=lambda x:float((.5*x@G@x+f@x)/vscale)
    fit=minimize(obj,x0,jac=lambda x:(G@x+f)/vscale,constraints={"type":"eq","fun":lambda x:B@x-alpha*d,"jac":lambda x:B},
                 bounds=[(-1.5,1.5)]*nvar,method="SLSQP",options={"maxiter":240,"ftol":1e-14})
    x=fit.x if fit.success and np.linalg.norm(B@fit.x-alpha*d,np.inf)<2e-7 else x0
    rr=b+h@x
    scale=np.r_[np.full(49,.001),np.array([.002,.004,.001,.0003,.00008,.00004,.000025])]
    merit=float(np.linalg.norm(rr/scale)+.035*np.linalg.norm(y+A@x)/np.sqrt(len(y)))
    return dict(rank=r,tol=tol,alpha=float(alpha),minimum_box=float(lp.x[-1]),endpoint=float(np.max(abs(rr[:49]))),
                outer_low=rr[49:].tolist(),dG=float(gap@x),rms=float(np.linalg.norm(y+A@x)/np.sqrt(len(y))),score=merit,
                optimizer=fit.message,linear_constraints=float(np.linalg.norm(B@x-alpha*d,np.inf)),x=x)
trials=[]
for tol in (1e-11,1e-8,1e-6,1e-4,1e-3):
    c=make(tol)
    if c is not None:trials.append(c)
need(trials,"no constrained solution")
choice=min(trials,key=lambda d:d["score"]);x=choice["x"]
need(abs(gap@x)<1e-8 and np.isfinite(x).all(),"inadmissible waist")
pu=np.array([2e-5,5e-5,5e-5,5e-5,5e-5,1e-8])
out=root/"plan";out.mkdir(exist_ok=True)
view=lambda c:{k:v for k,v in c.items() if k!="x"}
report=dict(raw=curve,G=native["gap"],rank_singular=s.tolist(),physical_units=units.tolist(),unscaled_outer_dn=res["outerdn"][:7].tolist(),
            current_endpoint=float(max(abs(hb))),trials=list(map(view,trials)),chosen=view(choice),selected_units=x.tolist())
dump(out/"constraints.json",report)
model=dict(raw=curve,mode_order=names,units=units[6:].tolist(),candidates=[dict(coordinates=np.r_[x[:6]*units[:6]/pu,x[6:]].tolist())])
dump(out/"model.json",model)
print(json.dumps(report),flush=True)
