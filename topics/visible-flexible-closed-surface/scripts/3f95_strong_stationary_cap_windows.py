"""Compare a truly stationary material cap and outer bridge with the same rotating initial-metric parent."""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("time_harmonics",HERE/"3f95_strong_initial_metric_time_harmonics.py")
T=importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)
KEYS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def complete(data,t,u):
    F=data.F
    if not F.mark_identical:
        oracle=data.A.MARK.Physical(data.A.S,F.clock)
        def full(t,theta):
            z=list(oracle.base(F.br,F.real_ends,F.seed,t,theta))
            for rec in F.records:
                q=data.A.S.full.paired(F.br,rec,t,theta,KEYS,F.L)
                z=[a+b for a,b in zip(z,q)]
            return z
        oracle.original=full
    else:
        engine=F.rp.Replay(F.br,F.real_ends,u)
    rows=[[] for _ in KEYS]
    for left in range(0,len(t),4):
        tt=t[left:left+4]
        if F.mark_identical:
            jets=engine.jets(F.seed,tt,KEYS)
            for win,m,coef in F.records:
                sel=(tt>=win[0])&(tt<=win[1])
                if not sel.any():
                    continue
                loc=(tt[sel]-win[0])/(win[1]-win[0])
                for z,(a,b) in zip(jets,KEYS):
                    radial=F.br.radial(loc,len(coef)+1,a)@coef/(F.L*(win[1]-win[0]))**a
                    z[sel]+=np.einsum("ij,ucj->iuc",radial,F.br.angular(data.A.R.desc(m),u,b),optimize=True)
        else:
            vv=np.tile(u,len(tt))
            jets,theta=oracle.canonical(np.repeat(tt,len(u)),vv)
            jets=[T.rotate(z,theta-vv).reshape(len(tt),len(u),3) for z in jets]
        for row,z in zip(rows,jets):
            row.append(z)
    return [np.concatenate(row) for row in rows]


def blend(old,shift,t,L,lo,hi):
    z=np.clip((t-lo)/(hi-lo),0,1)
    r=z**3*(10+z*(-15+6*z))
    d=30*z**2*(1-z)**2/(L*(hi-lo))
    dd=60*z*(1-z)*(1-2*z)/(L*(hi-lo))**2
    r,d,dd=[x[:,None,None] for x in (r,d,dd)]
    delta=[b-a for a,b in zip(old,shift)]
    q=[a+r*c for a,c in zip(old,delta)]
    q[1]+=d*delta[0]
    q[3]+=2*d*delta[1]+dd*delta[0]
    q[4]+=d*delta[2]
    return q


def observe(old,ref,trial,t,u,h):
    p,v,w,a,b,c=trial
    z=np.cross(v,w);area=np.linalg.norm(z,axis=-1)
    if np.min(area)<=1.e-8:
        raise ArithmeticError("Stationary-cap candidate loses immersion on sampled grid")
    normal=-z/area[...,None]
    l,m,n=[T.dot(normal,k) for k in (a,b,c)]
    E,F,G=T.dot(v,v),T.dot(v,w),T.dot(w,w)
    ave=(G*l-2*F*m+E*n)/(2*area**2)
    K=abs(ave)+np.sqrt(np.maximum(0,ave**2-(l*n-m*m)/area**2))
    peak,_,lin,quad,err,ij=T.metrics(old[1],old[2],ref[1],ref[2],v-old[1],w-old[2],1.)
    return dict(peak=peak,where=[float(t[ij[0]]),float(u[ij[1]]),float(h+T.ETA0)],
                curvature=float(K.max()),support=float(T.dot(normal,p).min()),norm=float(np.linalg.norm(p,axis=-1).max()),
                mixed=float(np.hypot(np.hypot(p[...,0],p[...,1])+2.197,abs(p[...,2])+.233).max()),
                height=float(p[...,2].min()),linear=lin,quadratic=quad,identity=err)


def main(o):
    data=T.Actual(o.manifest,o.prefix)
    windows=[(.2,.8),(.36,.92),(.55,.95),(.67,.98),(.72,.97),(.78,.98),(.83,.98),(.9,.999),(.94,.9998)]
    if o.angles<72 or o.radial<64:
        raise ValueError("Undersampled window experiment")
    allrows=[]
    for tag,nt,nu,off in (("base",o.radial,o.angles,0.),("shifted",o.radial+27,o.angles+30,.37)):
        t=np.unique(np.r_[0.,1.,T.HOT,(np.arange(nt)+off)/(nt-1+2*off),
                          np.linspace(.90,1,33),np.array(windows).ravel()])
        u=2*np.pi*(np.arange(nu)+off)/nu
        old=complete(data,t,u)
        step=2*np.pi/nu
        shifts=sorted(set(np.rint(np.linspace(0,int(T.ETA0/step),8)).astype(int)))
        phases=[(-j*step,j) for j in shifts]+[(-T.ETA0,None)]
        out={i:[] for i in range(len(windows)+1)}
        for h,j in phases:
            ref=complete(data,t,u+h) if j is None else [np.roll(v,j,axis=1) for v in old]
            out[0].append(observe(old,ref,old,t,u,h))
            for i,(lo,hi) in enumerate(windows,1):
                trial=blend(old,ref,t,data.L,lo,hi)
                # The cap and bridge outside the transition use the identical initial material map.
                if max(float(abs(v[t>=hi]-w[t>=hi]).max()) for v,w in zip(trial,ref))>2e-13:
                    raise ArithmeticError("The complete six jets failed to recover the stationary outer material region")
                out[i].append(observe(old,ref,trial,t,u,h))
        grid=[]
        for i,records in out.items():
            worst=max(records,key=lambda r:r["peak"])
            summary={"window":None if i==0 else windows[i-1],"peak":worst["peak"],"where":worst["where"]}
            for k in ("curvature","norm","mixed","linear","quadratic","identity"):
                summary[k]=max(v[k] for v in records)
            for k in ("height","support"):
                summary[k]=min(v[k] for v in records)
            grid.append(summary)
        T.emit("actual-stationary-cap-smooth-transition",inputs=data.identity["bridge_initial_metric_sha256"],
               grid=tag,shape=[len(t),nu,len(phases)],rows=grid)
        allrows.append(grid)
    o.output.write_text(json.dumps(dict(source=T.sha(__file__),source_initial=T.sha(T.__file__),
        inputs=data.identity,grids=allrows,scope="sampled entire true bridge; rigorous arm and global geometry transfer require separate verification"),
        indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    group=ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--manifest",type=Path)
    group.add_argument("--prefix",type=Path)
    ap.add_argument("--angles",type=int,default=168)
    ap.add_argument("--radial",type=int,default=112)
    ap.add_argument("--output",type=Path,required=True)
    main(ap.parse_args())
