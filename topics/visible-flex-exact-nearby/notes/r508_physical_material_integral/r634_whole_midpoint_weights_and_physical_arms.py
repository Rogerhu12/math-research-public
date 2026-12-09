"""A verified whole Q32 midpoint norm and true single arms on both material halves."""
import argparse
import ctypes
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

from r607_negative_wave_trials import SOUTH,NORTH
from r607_south_physical_dtn import CollarBank,digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_actual_body_transfer import compression
from r634_physical_midpoint_seeds import MID,FULL,certified_geometry,select,packet_rows

UP=1.0000002
TINY=1.e-80
N=65536
K=32
L=640
DEGREES=(8,16,32,64,96)
CENTERS=("dc9b1fb6103b8c4ada21f0089c0a2219aec05098b02d91a8098381abe5be221f",
         "63f30b4bb06159bfa140bebdf2b3b9317e64225405f580570e1e193085bafb00")


def true_weights(bank,geometry,fft,out):
    nodes,delta,geom=certified_geometry(geometry,out/"uniform-midpoint.gz")
    i=next(i for i,(h,_,_) in enumerate(bank.rows) if Fraction(h[0])<=MID<=Fraction(h[1]))
    header=bank.rows[i][0]
    a,b=map(Fraction,header[:2])
    x=float((2*MID-a-b)/(b-a))
    c=bank.coeff(i)[:3,:,:709].copy()
    c[:,:,1:]*=2.
    ampl=np.sum(np.abs(c),axis=(1,2))*UP+TINY
    coef=((c[:,3]*x+c[:,2])*x+c[:,1])*x+c[:,0]
    center=fft.grid(coef,[0,1,0])
    hw=math.pi/N*UP
    deriv=np.sum(abs(coef)*np.arange(709),axis=1)*UP+1e-10*708*ampl+TINY
    transfer=UP*(np.max(delta[select(nodes,MID,MID)],axis=0)[:3]+compression(header)[0][:3])+TINY
    error=UP*(transfer+hw*deriv+2e-11*ampl)+TINY
    w=-center[0];s=center[1];g=center[2]
    wl=(w-error[0])/UP-TINY;wh=(w+error[0])*UP+TINY
    if np.min(wl)<=0:raise ValueError("unresolved physical time direction")
    sm=np.maximum(abs(s)-error[1],0.);sp=abs(s)+error[1]
    fee=1e-11*(abs(g)+error[2]+sp*sp/wl)+TINY
    tl=g-error[2]+sm*sm/wh-fee;th=g+error[2]+sp*sp/wl+fee
    if np.min(tl)<=0:raise ValueError(("unresolved physical radial stiffness",float(np.min(tl))))
    data=((np.sqrt(w),np.sqrt(wl)/UP,np.sqrt(wh)*UP),
          (1/np.sqrt(g+s*s/w),1/np.sqrt(th)/UP,1/np.sqrt(tl)*UP))
    return data,dict(native=i,left=str(a),right=str(b),originalErrors=transfer.tolist(),
                     floors=[float(np.min(wl)),float(np.min(tl))])


def approximate(spec,fft,k):
    f,lo,hi=spec
    coeff=np.ascontiguousarray(np.fft.rfft(f).real[:k+1]/N)
    doubled=coeff.copy();doubled[1:]*=2.
    values=fft.grid(doubled,0)
    wiener=float(np.sum(abs(doubled))*UP+TINY)
    derivative=float(np.sum(abs(doubled)*np.arange(k+1))*UP+TINY)
    gridfee=math.pi/N*derivative+2e-11*wiener+TINY
    err=float(UP*(np.max(np.maximum(values-lo,hi-values))+gridfee)+TINY)
    sup=float(UP*(np.max(abs(values))+gridfee)+TINY)
    return dict(coef=coeff,err=err,sup=sup,trueSup=float(np.max(hi)*UP),
                absSum=wiener,degree=k)


def directed_rows(v,w):
    dv,du=v["degree"],w["degree"]
    # Even real Laurent approximants. The i-th row includes every j for
    # which a convolution is possible, in particular columns beyond ±L.
    vv=v["coef"][abs(np.arange(-dv,dv+1))]
    ww=w["coef"][abs(np.arange(-du,du+1))]
    # Half-range uses reflection i -> -i, n -> -n.
    starts=np.arange(-dv,dv+1)
    top=0.
    for i in range(L+1):
        n=i+starts
        t=np.zeros_like(vv);keep=abs(n)>K
        t[keep]=vv[keep]/(3*n[keep])
        signed=np.convolve(t,ww)
        top=max(top,float(np.sum(abs(signed))))
    product=v["absSum"]*w["absSum"]
    numerical=2e-11*product/(3*(K+1))+TINY
    high=product/(3*max(K+1,L+1-dv))
    return UP*max(top+numerical,high)+TINY


def sharp_q(archive,geometry,lib,out):
    bank=CollarBank(archive,SOUTH[1],NORTH[0])
    if bank.files!={f"material-eight-shard-{i}-47927124421":h for i,h in enumerate(BANK_SHA)} or len(bank.rows)!=3930:
        raise ValueError("different material bank")
    fft=Synthesis(ctypes.CDLL(str(lib.resolve())),N)
    source,meta=true_weights(bank,geometry,fft,out)
    pp=[approximate(source[0],fft,k) for k in DEGREES]
    vv=[approximate(source[1],fft,k) for k in DEGREES]
    prices=[]
    for v in vv:
        for p in pp:
            row=directed_rows(v,p);col=directed_rows(p,v)
            error=UP*(v["err"]*p["trueSup"]+v["sup"]*p["err"])/(3*(K+1))+TINY
            value=.3951**2*(math.sqrt(row*col)+error)*UP+TINY
            prices.append(dict(v=v["degree"],p=p["degree"],row=row,col=col,
                 vError=v["err"],pError=p["err"],error=error,price=value))
    best=min(prices,key=lambda x:x["price"])
    meta.update(K=K,L=L,samples=N,prices=prices,best=best)
    return meta


def singular_floor(a,err):
    u,s,v=np.linalg.svd(a,full_matrices=False)
    n=len(s);I=np.eye(n);F=lambda x:UP*float(np.linalg.norm(x))+TINY
    du=F(u.T@u-I)+2e-11*(1+F(u)**2)
    dv=F(v@v.T-I)+2e-11*(1+F(v)**2)
    recon=F(a-(u*s)@v)+2e-11*(F(a)+F(u)*max(s)*F(v))+TINY
    if max(du,dv)>=1:raise ValueError("singular-vector enclosure failed")
    return s[-1]*math.sqrt((1-du)*(1-dv))/UP-recon-err-TINY


def ranges(a,err):
    S=(a+a.T)/2.
    lam,V=np.linalg.eigh(S)
    F=lambda x:UP*float(np.linalg.norm(x))+TINY
    ort=F(V.T@V-np.eye(len(V)))+2e-11*(1+F(V)**2)
    if ort>=.5:raise ValueError("lost orthogonal eigenbasis")
    # Replace the computed basis by its exact polar orthogonal factor.
    dv=ort/(1+math.sqrt(1-ort))*UP
    rec=F(S-(V*lam)@V.T)+2e-11*(F(a)+F(V)**2*max(abs(lam)))+TINY
    ee=UP*(rec+max(abs(lam))*dv*(1+math.sqrt(1+ort))+err)+TINY
    return dict(lower=float(lam[0]-ee),upper=float(lam[-1]+ee),
                definitePositive=int(np.sum(lam>ee)),definiteNegative=int(np.sum(lam<-ee)),
                singularLower=float(singular_floor(a,err)),trueOperatorErr=float(err))


def read_arms(folder,out,oldr):
    # The one-arm actions use only exact midpoint seed coordinates at one
    # end. No Q32 term occurs in these physical solution/measurement maps.
    docs={}
    for f in folder.rglob("packet.json"):
        d=json.loads(f.read_text());key=(d["side"],d["packet"])
        if key in docs or d["geometry"]!=FULL:raise ValueError("invalid seed identity")
        docs[key]=(f.parent,d)
    if len(docs)!=16:raise ValueError("incomplete true low-middle matrix")
    for item in oldr["packets"]:
        n=int(item["packet"])
        for e,side in enumerate(("south","north")):
            path,d=docs[side,n]
            if digest(path/"packet.json")!=item["packetDigests"][e]:
                raise ValueError("different archived seed coordinates")
    fields={};charges={};one=[];diagnostics=[]
    for e,side in enumerate(("south","north")):
        for par in (0,1):
            group=[];err=[]
            for n in range(4*par,4*par+4):
                path,d=docs[side,n];ns=len(d["slots"])
                center=np.zeros((257,ns));major=np.zeros(ns);radius=np.zeros(ns)
                increments=[];tailmax=0.;tailloc=None
                lam=np.sqrt(1+(3*np.arange(257))**2)[:,None]
                for a,b,B,sigma,res in packet_rows(path,d,False):
                    dt=float(b-a)
                    if dt<=0:raise ValueError("one-arm sweep reversed")
                    h=B[:,:,:,0]
                    # Literal physical center only, to locate temporal and
                    # Fourier pressure on the approximation before any retry.
                    endpoint0=B[0];sq=(lam*endpoint0[:,:,0])**2+endpoint0[:,:,1]**2
                    ratios=np.sqrt(sq[-16:].sum(axis=0)/np.maximum(sq.sum(axis=0),1e-90))
                    index=int(np.argmax(ratios))
                    if ratios[index]>tailmax:tailmax=float(ratios[index]);tailloc=(float(a),index)
                    increments.append((float(a),float(b),res.copy()))
                    center+=dt*sigma*h.mean(axis=0)
                    major+=dt*sigma*np.linalg.norm(np.max(abs(h),axis=0),axis=0)*UP
                    if sigma:
                        radius+=dt*(6.092 if e==0 else 1.926)*res*UP
                if e==0:increments.reverse()
                v=np.vstack((np.zeros((1,ns)),np.stack([z[2] for z in increments])))
                costs=(6.092 if e==0 else 1.926)*math.sqrt(1.23)*np.linalg.norm(np.diff(v,axis=0),axis=1)
                j=int(np.argmax(costs))
                diagnostics.append(dict(half=e,packet=n,largestCellPrice=float(costs[j]),
                    largestCell= increments[j][:2],largestOuter16Relative=tailmax,tailAt=tailloc))
                radius=UP*(radius+1e-9*major)+TINY
                group.append(center);err.append(radius)
            value=np.concatenate(group,axis=1);price=np.concatenate(err)
            fields[e,par]=value;charges[e,par]=price
            p=out/("single-%s-%d.npz"%(side,par))
            np.savez_compressed(p,physicalHeightMoments=value,wholeAngularColumnRadii=price)
            one.append((p.name,digest(p)))
    reports=[]
    for e in (0,1):
        for r in (0,1,2,4,8,12,16,24,32):
            for slot in (0,1):
                active=(r+1,r);m=2*r+1
                A=np.zeros((m,m));er=[]
                first=0
                for par,q in enumerate(active):
                    A[first:first+q,first:first+q]=fields[e,par][par:par+q,slot:2*q:2]
                    er.extend(charges[e,par][slot:2*q:2])
                    first+=q
                price=UP*float(np.linalg.norm(er))+TINY
                reports.append(dict(half=e,r=r,slot=slot,scope="full physical single arm",
                         **ranges(A,price)))
    return reports,one,diagnostics


def run(archive,geometry,lib,pieces,old,out):
    out.mkdir(parents=True,exist_ok=True)
    q=sharp_q(archive,geometry,lib,out)
    oldr=json.loads(next(old.rglob("signed-material-input-and-transpose.json")).read_text())
    info,files,diagnostics=read_arms(pieces,out,oldr)
    ts=np.array([float(MID-Fraction(SOUTH[1])),float(Fraction(NORTH[0])-MID)])*UP
    B=np.array([6.092,1.926]);tail=np.zeros((2,2))
    for i,j in ((0,0),(1,0),(1,1)):
        tail[i,j]=q["best"]["price"]*B[i]*B[j]*ts[i]*ts[j]/(2 if i==j else 1)*UP+TINY
    avail=UP*(tail+np.array(oldr["fullProjectedRadiusIncludingMixedParity"]))+TINY
    two=[]
    for par,n in enumerate(("even","odd")):
        fn=next(old.rglob("actual-projected-%s.npz"%n))
        if digest(fn)!=CENTERS[par]:raise ValueError("changed physical projected centers")
        with np.load(fn) as inp:a=inp["matrix"]
        for e,k in ((0,0),(1,0),(1,1)):
            block=a[e,:,k,:];two.append(dict(parity=n,output=e,source=k,
                 center00=float(block[0,0]),diagMin=float(np.min(np.diag(block))),
                 diagMax=float(np.max(np.diag(block))),
                 **ranges(block,float(avail[e,k]))))
    result=dict(originalMiddle=oldr["matrices"],verifiedQ32=q,
        fullOmittedAngularRadius=tail.tolist(),fullTrueKernelRadii=avail.tolist(),
        trueSingleArmRows=info,fourierAndTimeDiagnostics=diagnostics,joinedTwoArmReadings=two,singleFiles=dict(files))
    (out/"whole-physical-single-arms-and-middle-remainder.json").write_text(json.dumps(result,sort_keys=True)+"\n")
    print("R634_SHARP_PHYSICAL_MIDDLE",json.dumps(result,sort_keys=True),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("archive","geometry","lib","pieces","old","out"):p.add_argument(n,type=Path)
    z=p.parse_args();run(z.archive,z.geometry,z.lib,z.pieces,z.old,z.out)
