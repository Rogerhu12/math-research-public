#!/usr/bin/env python3
"""Local clamped Cartesian position refinement on a frozen actual R327 raised bridge."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from scipy.sparse.linalg import spsolve

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("actual_raised_replay",ROOT/"3f95_strong_replay_raised.py")
replay=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=replay
spec.loader.exec_module(replay)
orders=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]


def extension(br,region,mode,c,ts,us,keys,L):
    a,b=region
    inside=(ts>=a)&(ts<=b)
    desc=[(i,3*j) for j in range(mode+1) for i in range(3) if i!=1 or j]
    n=len(c)+1
    for p,q in keys:
        res=np.zeros((len(ts),len(us),3))
        T=br.radial((ts[inside]-a)/(b-a),n,p)@(c/(L*(b-a))**p)
        res[inside]=np.einsum("ti,uci->tuc",T,br.angular(desc,us,q),optimize=True)
        yield res


def main(args):
    br,mat,ends=replay.physical_ports(args.collar,args.port,args.height)
    tag=hashlib.sha256(f"{replay.digest(args.port)}/{args.height.hex()}/{replay.digest(ROOT/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    collar_id=replay.digest(args.collar)
    frozen,seed=(replay.read_state(path,collar_id,tag) for path in (args.frozen,args.seed))
    L=seed[0]
    a,b=args.region
    if frozen[0]!=L or not 0<=a<b<=1:
        raise ValueError("Invalid physical interval")
    modes=[(i,3*j) for j in range(args.modes+1) for i in range(3) if i!=1 or j]
    half=np.pi/3
    reference=replay.Replay(br,ends,(np.arange(181)+.5)*half/181)
    def target(ts,n):
        v,u=reference.jets(frozen,ts,[(1,0),(0,1)])
        return tuple(np.repeat(np.sum(z*z,axis=-1).mean(axis=1),n) for z in (v,u))

    def model(test):
        nparts=args.spans*(6 if test else 4)
        t=np.unique(np.r_[a,b,a+(b-a)*(np.arange(nparts)+(.261 if test else .731))/nparts,
                          np.linspace(a,b,args.spans+1),np.linspace(0,1,seed[1]+1),.095])
        t=t[(t>=a)&(t<=b)]
        count=(7 if test else 4)*args.modes+19
        native=half-np.linspace(mat.PLATEAU,mat.JOINS[1],17 if test else 11)
        u=np.unique(np.r_[0.,half,(np.arange(count)+(.327 if test else .619))*half/count,native])
        field=br.Field.__new__(br.Field)
        field.operator=False
        field.t=t;field.u=u;field.shape=(len(t),len(u));field.nn=(args.spans-1)*len(modes)
        core=replay.Replay(br,ends,u).jets(seed,t,orders)
        field.base={key:values.reshape(-1,3) for key,values in zip(orders,core)}
        factors={key:(br.radial((t-a)/(b-a),args.spans,key[0])/(L*(b-a))**key[0],
                      br.angular(modes,u,key[1])) for key in orders}
        field.factors=factors
        return field,target(t,len(u))

    def weighted_system(field,metric,x,peak,exponent):
        # Only two first-jet sparse operators are needed when both geometric
        # inequalities have slack. Build and release operators on four radial
        # ordinates at a time to keep storage independent of full grid size.
        H=None
        gradient=np.zeros(field.nn)
        for start in range(0,len(field.t),4):
            stop=min(start+4,len(field.t))
            nr=stop-start;nu=len(field.u)
            slab=br.Field.__new__(br.Field)
            slab.t,slab.u=field.t[start:stop],field.u
            slab.shape=(nr,nu);slab.nn=field.nn;slab.operator=False
            ix=slice(start*nu,stop*nu)
            slab.base={k:v[ix] for k,v in field.base.items()}
            slab.factors={k:(rad[start:stop],ang) for k,(rad,ang) in field.factors.items()}
            rhs=tuple(y[ix] for y in metric)
            obs=slab.observe(x,rhs)
            penalty=args.penalty if obs["kappa"]>=8.25 else 0.
            support=.014 if obs["minSupport"]<=.15 else 0.
            keys=[(1,0),(0,1)]
            if penalty:keys.extend(((2,0),(1,1),(0,2)))
            if support:keys.append((0,0))
            slab.mat={k:br.turn_matrix(*slab.factors[k]) for k in keys}
            r,J=slab.fit(x,rhs,True,penalty,8.25,support,.15)
            count=nr*nu
            weights=np.ones(len(r))
            reg=np.hypot(np.linalg.norm(r[:3*count].reshape(3,count),axis=0)/peak,.08)
            weights[:3*count]=np.tile(reg**exponent,3)
            jw=J.multiply(weights[:,None]).tocsr()
            delta=jw.T@jw
            H=delta if H is None else H+delta
            gradient+=jw.T@(weights*r)
        return H.tocsc(),gradient

    tr,gt=model(False);va,gv=model(True)
    x=np.zeros(tr.nn)
    history=[]
    checkpoint=args.out.with_suffix(".accepted.npz")
    if args.resume:
        with np.load(checkpoint,allow_pickle=False) as z:
            if (str(z["seedSHA"])!=replay.digest(args.seed) or str(z["sourceSHA"]) not in (replay.digest(Path(__file__)),"47c0eac96d45a65dd3aca646ebeac49896d5570affada8f186f2912e57ac37d0") or
                list(z["region"])!=list(args.region) or int(z["modes"])!=args.modes):raise ValueError("Wrong continuation")
            x=z["C"].copy().reshape(tr.nn)
            history=json.loads(str(z["history"]))
    for step in range(args.steps):
        report=tr.observe(x,gt);guard=va.observe(x,gv)
        before=max(report["relativeGram"],guard["relativeGram"])
        best=None
        for exponent in (1.,2.,.5):
            H,gradient=weighted_system(tr,gt,x,before,exponent)
            diag=H.diagonal()
            for damping in (1e-7,1e-4,.009):
                A=H.copy();A.setdiag(diag+damping*np.maximum(diag,1e-7))
                direction=spsolve(A,-gradient)
                for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
                    z=x+alpha*direction
                    g=tr.observe(z,gt);v=va.observe(z,gv)
                    peak=max(g["relativeGram"],v["relativeGram"])
                    if (peak<before*(1-1e-7) and max(g["kappa"],v["kappa"])<8.64 and
                        min(g["minSupport"],v["minSupport"])>.118 and (best is None or peak<best[0])):
                        best=(peak,z,exponent,damping,alpha,g,v)
                if best is not None:break
            if best is not None:break
        if best is None:break
        pk,x,pow_,damp,alpha,g,v=best
        history.append(dict(step=len(history)+1,peak=pk,power=pow_,damping=damp,alpha=alpha,training=g,guard=v))
        temp=checkpoint.with_suffix(".tmp")
        with temp.open("wb") as f:
            np.savez_compressed(f,C=x.reshape(args.spans-1,len(modes)),region=args.region,modes=args.modes,
                                sourceSHA=replay.digest(Path(__file__)),seedSHA=replay.digest(args.seed),history=json.dumps(history))
        os.replace(temp,checkpoint)
        print("LOCAL_ACCEPT",len(history),pk,v["kappa"],flush=True)
        del H
    del tr,va,reference
    import gc
    gc.collect()
    reference=replay.Replay(br,ends,(np.arange(181)+.5)*half/181)
    C=x.reshape(args.spans-1,len(modes))
    state=args.out.with_suffix(".npz")
    with state.open("xb") as f:
        np.savez_compressed(f,C=C,region=args.region,modes=args.modes,seedSHA=replay.digest(args.seed),
                            frozenSHA=replay.digest(args.frozen),effectiveMouthSHA=tag,sourceSHA=replay.digest(Path(__file__)))
    # Evaluate both states on the same independent grid, including unmodified
    # material outside the local correction and every original radial knot.
    u=np.unique(np.r_[0.,half,(np.arange(641)+.317)*half/641,half-np.linspace(mat.PLATEAU,mat.JOINS[1],83)])
    t=np.unique(np.r_[np.linspace(0,1,seed[1]+1),(np.arange(321)+.413)/321,
                         np.linspace(a,b,args.spans+1),.095,0.,1.])
    observer=replay.Replay(br,ends,u)
    peaks=np.zeros(2);worst=[None,None];inner=np.zeros(2);outside=np.zeros(2)
    curv=support=norm=mixed=0.
    support=np.inf
    for j in range(0,len(t),12):
        v=t[j:j+12];jets=observer.jets(seed,v,orders)
        rhs=list(extension(br,args.region,args.modes,C,v,u,orders,L))
        scale=target(v,len(u))
        E0,G0=[z.reshape(len(v),len(u)) for z in scale]
        for stage in (0,1):
            P,V,U,A,B,D=[base+stage*delta for base,delta in zip(jets,rhs)]
            E=(V*V).sum(axis=-1);F=(V*U).sum(axis=-1);G=(U*U).sum(axis=-1)
            e=E/E0-1; gg=G/G0-1
            err=abs(e+gg)/2+np.hypot((e-gg)/2,F/np.sqrt(E0*G0))
            pair=np.unravel_index(err.argmax(),err.shape)
            if err[pair]>peaks[stage]:
                peaks[stage]=err[pair];worst[stage]=[float(v[pair[0]]),float(u[pair[1]])]
            iq=(v>=a)&(v<=b)
            if np.any(iq):inner[stage]=max(inner[stage],err[iq].max())
            if np.any(~iq):outside[stage]=max(outside[stage],err[~iq].max())
            if stage:
                N=np.cross(V,U);det=(N*N).sum(axis=-1);N/=np.sqrt(det)[...,None]
                l,m,n=[(z*N).sum(axis=-1) for z in (A,B,D)]
                trc=(l*G+n*E-2*m*F)/det
                curv=max(curv,float((abs(trc)/2+np.sqrt(np.maximum(0,trc**2/4-(l*n-m*m)/det))).max()))
                support=min(support,float(-(P*N).sum(axis=-1).max()))
                norm=max(norm,float(np.linalg.norm(P,axis=-1).max()))
                mixed=max(mixed,float(np.hypot(np.linalg.norm(P[:,:,:2],axis=-1)+2.197,abs(P[:,:,2])+.233).max()))
    report=dict(stateSHA=replay.digest(state),seedSHA=replay.digest(args.seed),frozenSHA=replay.digest(args.frozen),
                sourceSHA=replay.digest(Path(__file__)),collarSHA=collar_id,portSHA=replay.digest(args.port),
                effectiveMouthSHA=tag,height=args.height,length=L,region=args.region,
                angularOrder=args.modes,localSpans=args.spans,independentRadial=len(t),independentAngles=len(u),
                independentPeaks=peaks.tolist(),independentWorst=worst,inRegion=inner.tolist(),outsideRegion=outside.tolist(),
                curvature=curv,minimumSupport=support,maximumNorm=norm,maximumMixed=mixed,history=history)
    with args.out.open("x") as f:json.dump(report,f,indent=2);f.write("\n")
    print("FULL",peaks.tolist(),curv,support,flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("collar","port","frozen","seed","out"):p.add_argument(k,type=Path)
    p.add_argument("--height",type=float,required=True)
    p.add_argument("--region",type=float,nargs=2,required=True)
    p.add_argument("--modes",type=int,default=15);p.add_argument("--spans",type=int,default=10)
    p.add_argument("--resume",action="store_true")
    p.add_argument("--steps",type=int,default=5);p.add_argument("--penalty",type=float,default=.014)
    main(p.parse_args())
