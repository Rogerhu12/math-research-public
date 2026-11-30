"""Measure and optimize the true full-BVP directional derivative of every sampled Frenet margin."""
import argparse
import json
import math
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.integrate._bvp import create_spline
from scipy.optimize import linprog

import broad_protected as broad
from broad_transport import read
from plateau_profile import PlateauTurns
from solve import digest,model,setup,write
from steep_joint import disk_port
import turn_profile


KEYS=("lambda","angle","gap_rate","transition")


def evaluate(a):
    r,x,y,p,sc,ss,poly=read(a.seed)
    with np.load(a.probe/"physical-directions.npz",allow_pickle=False) as f:
        if f["source"].item()!=r["raw_sha256"] or not np.array_equal(x,f["x"]):raise ValueError("Different physical direction field")
        v=f["controls"].copy();lam=f["lam"].item()
        du=np.zeros(y.size+len(p)) if a.key=="base" else f[a.key]*a.h
    if a.key=="lambda":lam+=a.h
    elif a.key!="base":v[KEYS.index(a.key)-1]+=a.h
    p=p+du[y.size:];y=y+du[:y.size].reshape(y.shape,order="F")
    g,eta,width=v.tolist();broad.GROWTH=eta;broad.TRANSITION=width
    if "complement_core_anchor" in r:
        from broad_complement_basis import install
        install(r["complement_core_anchor"])
    class Actual(PlateauTurns):intermediate_angle=g
    turn_profile.Turns=Actual;_,cls=setup(a.source);port,_=disk_port(broad.DISK)
    obj=model(cls,port,r["requested_q"],r["modes"],False,r["reference_peak"],r["turn_caps"])
    obj.pscale=sc.copy();obj._core_key=None;broad.install(lam,1.,r["turn_caps"])(obj)
    obj.initial(p);flow=obj.flow(p[0])
    # SciPy's own accepted cubic in normalized material coordinates, including both extra RMS sites.
    yp=obj.fun(x,y,p);cubic=create_spline(y,yp,x,np.diff(x))
    z=np.sort(np.r_[x,*(x[:-1]+v*np.diff(x) for v in (.5*(1-np.sqrt(3/7)),.5,.5*(1+np.sqrt(3/7))))])
    s=obj.chart(z,p[0])[0];C=obj.q*cubic(z);N=384
    _,B1,B2=flow.basis(N);boxes=[]
    for i in range(0,len(s),8):
        sl=slice(i,i+8);t=s[sl];f=flow.geo(t,N);radius,speed,_=flow.profile(t)
        d=flow.values(C[:,sl],B1)+f["p1"];d2=flow.values(C[:,sl],B2)+f["p2"]
        length=np.linalg.norm(d,axis=-1);T=d/length[:,:,None]
        curvature=np.linalg.norm(d2-(d2*T).sum(axis=-1)[:,:,None]*T,axis=-1)/length**2
        margin=1.-(speed[:,None]/(radius[:,None]*curvature))**2
        boxes.append(margin)
    margin=np.vstack(boxes)
    if not np.isfinite(margin).all():raise ValueError("Nonfinite true field margin")
    np.savez_compressed(a.out,margin=margin,s=s,x=z,theta=2*np.pi*np.arange(N)/N)


def solve(a):
    a.out.mkdir(parents=True,exist_ok=True)
    r,x,y,p,sc,s,poly=read(a.seed);pr=json.loads((a.probe/"physical-directions.json").read_text())
    def field(key,delta):
        file=a.out/("sample-"+key+"-"+str(delta)+".npz")
        subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--seed",a.seed,"--probe",a.probe,
                        "--out",file,"--key",key,"--h="+repr(delta)],check=True)
        with np.load(file,allow_pickle=False) as z:return z["margin"],z["x"],z["s"],z["theta"]
    M,X,S,T=field("base",0.);D=[];checks={}
    for key in KEYS:
        estimates=[]
        for h in (1.e-5,3.e-6):
            plus=field(key,h)[0];minus=field(key,-h)[0];estimates.append((plus-minus)/(2*h))
        gap=float(np.max(abs(estimates[1]-estimates[0]))/max(1.,float(abs(estimates[1]).max())))
        if gap>.002:raise ValueError("Unresolved all-site native sensitivity: "+str((key,gap)))
        D.append(estimates[-1]);checks[key]=gap
    shape=M.shape;m=M.ravel();d=np.stack([x.ravel() for x in D],axis=1);n=r["modes"]
    w=np.r_[.5*(s[1]-s[0]),.5*(s[2:]-s[:-2]),.5*(s[-1]-s[-2])]
    freq=2*np.arange(1,n+1);weight=np.r_[1.,1+freq**2,1+freq**2,1+freq**2]
    def material(d):
        yy=d[:y.size].reshape(y.shape,order="F")
        return np.r_[(r["requested_q"]*yy*weight[:,None]*np.sqrt(w[None,:]/s[-1])).ravel(),d[y.size+1:]*sc*(freq[1:]**2-1.)]
    with np.load(a.probe/"physical-directions.npz",allow_pickle=False) as z:
        G=np.stack([material(z[k]) for k in KEYS],axis=1);physical=z["controls"].copy()
    Q=G.T@G;Q/=Q[0,0]
    remaining=1.-r["protection_homotopy"];slope=np.array(pr["fit"]["all"]["slope"])
    low=(np.array([-math.atan2(1.,r["physical_cut_slope"])+.002,-.02,.36])-physical)/remaining
    high=(np.array([-.005,.24,.725])-physical)/remaining
    def report(v,h):
        vv=np.r_[1.,v];pred=m+h*(d@vv);ix=int(np.argmin(pred));i,j=np.unravel_index(ix,shape)
        return dict(v=v.tolist(),min=float(pred[ix]),relative_field_norm=float(np.sqrt(vv@Q@vv)),
                    index=[int(i),int(j)],x=float(X[i]),s=float(S[i]),psi=float(T[j]),true_margin=float(m[ix]),
                    all_four_derivatives=d[ix].tolist())
    out={}
    for h in (.0125,.04,.10):
        cases={};known=np.unique(np.r_[np.argsort(m)[:20],np.argsort(m+h*(d@np.r_[1.,slope]))[:20]])
        for cap in (.25,.50,1.):
            ids=known.copy();planes=[];cuts=[];result=None
            for loop in range(100):
                A=np.c_[-h*d[ids,1:],np.ones(len(ids))];B=m[ids]+h*d[ids,0]
                if planes:A=np.vstack([A,planes]);B=np.r_[B,cuts]
                lp=linprog([0.,0.,0.,-1.],A_ub=A,b_ub=B,bounds=[*zip(low,high),(None,None)],method="highs")
                if not lp.success:raise ValueError("Physical finite directional fit failed: "+lp.message)
                v=lp.x[:3];t=lp.x[-1];vv=np.r_[1.,v];norm=np.sqrt(vv@Q@vv)
                val=m+h*(d@vv);idx=int(np.argmin(val))
                if norm>cap+2e-6:
                    gradient=Q@vv/norm;planes.append(np.r_[gradient[1:],0.]);cuts.append(cap-gradient[0])
                if val[idx]<t-2e-9:ids=np.unique(np.r_[ids,np.argsort(val)[:15]])
                if norm<=cap+2e-6 and val[idx]>=t-2e-9:
                    result=report(v,h);result.update(cutting_iterations=loop+1,active_sites=len(ids));break
            if result is None:raise ValueError("The complete sampled constraint set was not resolved")
            cases[str(cap)]=result
        out[str(h)]=dict(original=report(slope,h),zero_control=report(np.zeros(3),h),max_min=cases)
    row=dict(raw=r["raw_sha256"],direction_sha=digest(a.probe/"physical-directions.npz"),shape=list(shape),
            actual_lambda=r["protection_homotopy"],base=report(np.zeros(3),0.),derivative_difference=checks,steps=out)
    write(a.out/"all-site-domain.json",row)
    np.savez_compressed(a.out/"all-site-field.npz",x=X,s=S,theta=T,margin=M,derivatives=np.stack(D),control=physical,Q=Q)
    print(json.dumps({"actual_all_site_domain":row}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","seed","probe","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--key",choices=(*KEYS,"base"));p.add_argument("--h",type=float,default=0.);a=p.parse_args()
    if a.key:evaluate(a)
    else:solve(a)
