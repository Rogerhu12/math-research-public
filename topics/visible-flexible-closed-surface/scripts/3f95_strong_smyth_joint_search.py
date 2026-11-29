"""Solve the fixed native early-Smyth metric with movable cap and seam jets."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path

for var in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[var]="1"

import numpy as np
from scipy.linalg import cho_factor,cho_solve

ROOT=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("joint",ROOT/"3f95_strong_smyth_joint_family.py")
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
S=F.S;D=F.D
TARGET="38b7991578b8027019ae545e57441936c6a437fa9a7b5a6f9190256df6b0ebac"
SEED="90b0881c68edaef37f174e71dbfb178bd86bc6595e3318534729863781c1763e"
PORT="20c6abdcf8fdd2f01c68d24394bdfe4af2e03e75438372a0c096fabda6590f87"
CUT="2f1ee3737c666bc1e1987d005b98043a9142bbb27aee2da3df46abf3cb0a948a"


def inputs(folder,reuse,new_candidate=False):
    if not reuse:
        S.run(folder,new_candidate=new_candidate)
    b,ends,physical=D.fields(folder,True,new_candidate=new_candidate)
    if not new_candidate and (ends.state_sha!=CUT or ends.port_sha!=PORT):
        raise ValueError("Changed physical inlet or CMC reference rim")
    dest=folder/"smyth-target.npz";seed=folder/"smyth-fixed-17.npz"
    actual_target=physical.digest(dest);ends.parent_sha=physical.digest(seed)
    if not new_candidate and (actual_target!=TARGET or ends.parent_sha!=SEED):
        raise ValueError("The physical design or its frozen metric differs from the parent")
    tg=S.Target.__new__(S.Target)
    tg.ends=ends;tg.physical=physical;tg.sha=actual_target
    with np.load(dest) as z:
        if str(z["inlet"])!=ends.state_sha or str(z["outlet"])!=ends.port_sha:
            raise ValueError("The frozen metric belongs to another physical pair")
        tg.t=z["t"].copy();tg.pva=z["pva"].copy()
    with np.load(seed) as z:
        if (str(z["metric"]),str(z["cutStateSHA"]),str(z["outletSHA"]))!=(actual_target,ends.state_sha,ends.port_sha):
            raise ValueError("The seed belongs to another frozen problem")
        old=z["x"].copy()
    b.radial=S.radial
    return b,ends,physical,tg,old


def tables(b,ends,disk,old,g,n,m,desc,kind):
    if kind=="train":
        t=np.unique(np.r_[0.,1.,.095,(np.arange(4*n+13)+.495)/(4*n+13)])
        u=(np.arange(5*m+18)+.5)*np.pi/(3*(5*m+18))
        r=np.unique(np.r_[0.,1.,(np.arange(27)+.5)/27,
                          1-(np.arange(15)+.4)**2/15**2])
        uc=(np.arange(4*m+17)+.49)*np.pi/(3*(4*m+17))
    else:
        t=np.unique(np.r_[0.,1.,.095,S.SEAM/3,S.SEAM,1-S.SEAM,1-S.SEAM/3,
                          (np.arange(6*n+11)+.387)/(6*n+11)])
        u=np.r_[0.,(np.arange(6*m+29)+.337)*np.pi/(3*(6*m+29)),np.pi/3]
        r=np.unique(np.r_[np.linspace(0,1,37),1-(np.arange(22)+.291)**2/22**2])
        uc=np.r_[0.,(np.arange(5*m+21)+.271)*np.pi/(3*(5*m+21)),np.pi/3]
    return [(F.Joint(b,ends,disk,t,u,n,m,desc,old,"bridge"),g),
            (F.Joint(b,ends,disk,r,uc,n,m,desc,old,"cap"),F.Unit())]


def prolong(oldx,oldshape,oldkeys,n,m,desc):
    a,b=oldshape
    x=np.zeros(n*(3*m+2)+len(desc))
    if not a:return x
    x[:n*(3*m+2)].reshape(n,3*m+2)[:a,:3*b+2]=oldx[:a*(3*b+2)].reshape(a,3*b+2)
    keys={q:i for i,q in enumerate(desc)}
    for i,tag in enumerate(oldkeys):x[n*(3*m+2)+keys[tag]]=oldx[a*(3*b+2)+i]
    return x


def spherical_columns(nb,desc):
    ids={q:nb+j for j,q in enumerate(desc)}
    out=[]
    scale=D.RADIUS/abs(D.ETA)
    for k in range(3,121,3):
        tags=[("xy",k+1,k+1),("xy",1-k,k+1),("z",k,k),("z",k,k+2)]
        if not all(t in ids for t in tags):continue
        w=np.array([D.RADIUS*(1-k)/2,-D.RADIUS*(1+k)/2,
                    -scale*(1+k),-scale*(1-k)*D.ETA**2/4])
        w/=np.linalg.norm(w)
        out.append((ids[tags[0]],[ids[t] for t in tags],w))
    return out


def mapped(A,cols):
    B=A.copy()
    for i,j,w in cols:B[...,i]=A[...,j]@w
    return B


def original(d,cols):
    x=d.copy()
    for i,j,w in cols:
        x[i]-=d[i]
        x[j]+=w*d[i]
    return x


def observations(parts,x):
    return [S.geometry(z,x,g) for z,g in parts]


def fit(parts,check,x,cols,steps):
    allp=parts+check
    measured=observations(allp,x)
    hist=[]
    for loop in range(steps):
        peak=max(v.row["gram"] for v in measured)
        n=len(x);H=np.zeros((n,n));rhs=np.zeros(n)
        A=[];E=[];C=[];K=[]
        for pos,((z,g),v) in enumerate(zip(allp,measured)):
            h,q,(a,e),(c,k)=S.systems(z,v,peak,with_normal=pos<2)
            if pos<2:
                # Give both physical sheets comparable integral weight.
                w=1/max(1,np.prod(z.shape))
                H+=w*h;rhs+=w*q
            if len(a):A.append(a);E.append(e)
            if len(c):C.append(c);K.append(k)
        rows=np.vstack(A);v0=np.concatenate(E)
        top=np.argsort(-v0)[:650];rows=rows[top];v0=v0[top]
        if C:
            con=np.vstack(C);ka=np.concatenate(K);ix=np.argsort(-ka)[:130]
            rows=np.vstack((rows,.017*con[ix]));v0=np.r_[v0,peak+.017*(ka[ix]-8.60)]
        rr=mapped(rows,cols)
        grad=mapped(rhs,cols)
        hh=mapped(mapped(H,cols).T,cols).T
        sc=1/np.sqrt(np.maximum(np.diag(hh),1e-14))
        scaled=.5*(hh+hh.T)*sc[:,None]*sc[None,:]
        fac=cho_factor(scaled+1e-6*np.eye(n))
        cov=cho_solve(fac,(rr*sc).T).T*sc
        d0=rr[0]@cov[0]
        candidates=[original(-sc*cho_solve(fac,sc*grad),cols)]
        for mag in (.3,1.5,.08,5.):
            mu=mag*peak/max(d0,1e-20)
            gg=rr[0].copy();cc=cov[0].copy();energy=v0[0]
            for _ in range(450):
                pred=v0-mu*(rr@cc);j=int(pred.argmax())
                gap=pred[j]-energy+mu*(gg@cc)
                if gap<peak*1e-7:break
                dv=rr[j]-gg;dw=cov[j]-cc
                w=np.clip(gap/max(1e-27,mu*(dv@dw)),0.,1.)
                gg+=w*dv;cc+=w*dw;energy+=w*(v0[j]-energy)
            candidates.append(original(-mu*cc,cols))
        best=None
        for j,d in enumerate(candidates):
            for a in (1.,.5,.25,.1,.04):
                trial=x+a*d
                obs=observations(allp,trial)
                p=max(o.row["gram"] for o in obs)
                if (p<.999999*peak and all(S.admissible(o.row) for o in obs) and
                        (best is None or p<best[0])):
                    best=p,trial,obs,j,a
            if best and best[0]<.94*peak:break
        if best is None:break
        p,x,measured,j,a=best
        hist.append([p,max(measured[0].row["gram"],measured[2].row["gram"]),
                     max(measured[1].row["gram"],measured[3].row["gram"]),j,a])
        if len(hist)%12==0:print(json.dumps(dict(stage="joint-progress",step=loop+1,metrics=hist[-1])),flush=True)
    return x,hist


def seam(b,ends,disk,old,n,m,desc,x):
    u=np.linspace(0,2*np.pi,67)
    l=F.Joint(b,ends,disk,[1.],u,n,m,desc,old,"bridge")
    r=F.Joint(b,ends,disk,[1.],u,n,m,desc,old,"cap")
    v,p=disk.scalar(np.array([1.]))
    f=D.RADIUS*np.exp(v[0]);fp=1+p[0]
    def difference(y):
        P,V,U,A,B,G=l.jets(y,F.KEY)
        left=[P,V,U/f,A,B/f+fp*U/f**2,G/f**2-fp*V/f]
        R=r.jets(y,F.KEY)
        return [a-c for a,c in zip(left,R)]
    base=difference(np.zeros_like(x));now=difference(x)
    var=max(float(np.max(abs(a-c))) for a,c in zip(now,base))
    if var>3e-9:raise ArithmeticError("Variation seam two-jet fails the physical coordinate transformation")
    before=r.jets(np.zeros_like(x),[(0,0)])[0]
    after=r.jets(x,[(0,0)])[0]
    return dict(sharedVariationMismatch=var,baseNumericalMismatch=max(float(np.max(abs(q))) for q in base),
                movedRim=float(np.max(np.linalg.norm(after-before,axis=1))))


def common(b,ends,disk,prior,tg,n,m,desc,x):
    u=np.unique(np.r_[np.arange(7)*np.pi/3,(np.arange(211)+.271)*2*np.pi/211,
                      (np.arange(137)+.317)*np.pi/(3*137)])
    st=np.unique(np.r_[np.linspace(0,1,161),(np.arange(197)+.241)/197,.095,
                       S.SEAM/3,S.SEAM,1-S.SEAM,1-S.SEAM/3])
    ct=np.unique(np.r_[np.linspace(0,1,137),1-(np.arange(103)+.327)**2/103**2])
    out={}
    for kind,ts,g in [("bridge",st,tg),("cap",ct,F.Unit())]:
        rows=[]
        for part in np.array_split(ts,15):
            z=F.Joint(b,ends,disk,part,u,n,m,desc,prior,kind)
            rows.append(S.geometry(z,x,g).row)
        out[kind]={name:how(v[name] for v in rows) for name,how in
                   [("gram",max),("minW",min),("maxK",max),("maxMixed",max),("maxNorm",max),("minArea",min)]}
    out["jointGram"]=max(out["bridge"]["gram"],out["cap"]["gram"])
    out["angles"]=len(u);out["bridgeRadial"]=len(st);out["capRadial"]=len(ct)
    return out


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("work",type=Path)
    ap.add_argument("--reuse",action="store_true",help="Use reconstituted physical source and frozen seed in WORK")
    ap.add_argument("--new-physical-input",action="store_true")
    args=ap.parse_args()
    args.work.mkdir(parents=True,exist_ok=True)
    b,ends,ph,tg,prior=inputs(args.work,args.reuse,args.new_physical_input)
    S.operator=lambda z,i,j,k,v:z.jac(i,j,k,v)
    disk=F.Disk()
    oldx=np.zeros(0);oldshape=(0,0);oldkeys=[]
    print(json.dumps(dict(stage="joint-input",target=tg.sha,prior=ends.parent_sha,port=ends.port_sha,cut=ends.state_sha,
                          frozenSmythMetric="R2 exp(2 lambda) times Euclidean disk")),flush=True)
    for n,m,cd,cm,count in [(7,7,2,6,30),(10,9,3,9,38),(13,12,4,12,44),(16,15,5,15,50)]:
        desc=F.channels(cd,cm)
        x=prolong(oldx,oldshape,oldkeys,n,m,desc)
        before=x.copy()
        parts=tables(b,ends,disk,prior,tg,n,m,desc,"train")
        check=tables(b,ends,disk,prior,tg,n,m,desc,"check")
        x,hist=fit(parts,check,x,spherical_columns(n*(3*m+2),desc),count)
        state=args.work/f"joint-{n}-{m}-{cd}-{cm}.npz"
        np.savez(state,x=x,bridgeBands=n,bridgeModes=m,diskBands=cd,diskModes=cm,
                 target=tg.sha,prior=ends.parent_sha,port=ends.port_sha,cut=ends.state_sha)
        result=common(b,ends,disk,prior,tg,n,m,desc,x)
        result.update(seam(b,ends,disk,prior,n,m,desc,x))
        print(json.dumps(dict(stage="joint-common",shape=[n,m,cd,cm],accepted=hist,state=ph.digest(state),
                              capCoefficientMax=float(max(abs(x[n*(3*m+2):]))),
                              moved=float(max(abs(x-before))),**result)),flush=True)
        oldx=x;oldshape=(n,m);oldkeys=desc


if __name__=="__main__":main()
