#!/usr/bin/env python3
"""Measure the actual intrinsic Gaussian curvature of the registered arithmetic h12 metric."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[k]="1"
import numpy as np
S=Path(__file__).resolve().parent
def module(name):
    sp=importlib.util.spec_from_file_location(name,S/(name+".py"));q=importlib.util.module_from_spec(sp);sp.loader.exec_module(q);return q
def transition(x):
    h=np.zeros_like(x);d=np.zeros_like(x);dd=np.zeros_like(x);h[x>=1]=1.
    ok=(x>0)&(x<1);y=x[ok];a=np.exp(-1/y);b=np.exp(-1/(1-y));p=a/(a+b)
    der=1/y**2+1/(1-y)**2
    h[ok]=p;d[ok]=a*b/(a+b)**2*der
    dd[ok]=a*b/(a+b)**2*((1-2*p)*der**2-2/y**3+2/(1-y)**3)
    return h,d,dd
def main(o):
    loc=module("3f95_strong_local_bridge");rp=loc.replay;st=module("3f95_strong_streamed_inlet");chart=module("3f95_strong_material_warp")
    br,_,ends=st.physical_ports(rp,o.collar,o.port,1.55)
    tag=hashlib.sha256(f"{st.digest(o.port)}/{float(1.55).hex()}/{st.digest(S/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    ref=rp.read_state(o.frozen,st.digest(o.collar),tag);L=ref[0];width=.0001;w=2*width/3
    oracle=rp.Replay(br,ends,(np.arange(181)+.5)*np.pi/(3*181))
    t=np.unique(np.r_[np.linspace(0,1,o.points+1),np.linspace(0,1,ref[1]+1),.095,
                       np.linspace(0,width,451),1-np.linspace(0,width,451)])
    extreme=[None,None];disagreement=0.;values=[]
    dot=lambda a,b:np.einsum("tuc,tuc->tu",a,b).mean(axis=1)
    for j in range(0,len(t),8):
        s=t[j:j+8];V,A,U,B,D=oracle.jets(ref,s,[(1,0),(2,0),(0,1),(1,1),(2,1)])
        E=dot(V,V)+2**-60;Es=2*dot(V,A);G=dot(U,U)+2**-60;Gs=2*dot(U,B);Gss=2*(dot(B,B)+dot(U,D))
        x=.16+L*s;f=1+10*x**4;fs=40*x**3;fss=120*x**2;r=.675+L*(1-s);p=.000055*(r/.5)**-17
        trL=transition((s-width/3)/w);trR=transition((1-s-width/3)/w)
        l,ls,lss=1-trL[0],-trL[1]/(L*w),-trL[2]/(L*w)**2
        h,hs,hss=1-trR[0],trR[1]/(L*w),-trR[2]/(L*w)**2
        le,les,lg,lgs,lgss=np.ones_like(s),np.zeros_like(s),f*f,2*f*fs,2*(fs*fs+f*fss)
        he,hes,hg,hgs,hgss=1+p*p,34*p*p/r,r*r,-2*r,np.full_like(s,2.)
        es=Es+l*(les-Es)+h*(hes-Es)+ls*(le-E)+hs*(he-E)
        gs=Gs+l*(lgs-Gs)+h*(hgs-Gs)+ls*(lg-G)+hs*(hg-G)
        gss=Gss+l*(lgss-Gss)+h*(hgss-Gss)+2*ls*(lgs-Gs)+2*hs*(hgs-Gs)+lss*(lg-G)+hss*(hg-G)
        e=E+l*(le-E)+h*(he-E);g=G+l*(lg-G)+h*(hg-G)
        fixed=chart.fixed_metric(oracle,ref,s)
        disagreement=max(disagreement,float(np.max(abs(fixed-np.stack([e,g],axis=1)))))
        val=-gss/(2*e*g)+gs**2/(4*e*g**2)+es*gs/(4*e**2*g)
        if not np.isfinite(val).all():raise ValueError("Nonfinite intrinsic-curvature evaluation")
        values.extend(val.tolist())
        for side,idx in enumerate((int(np.argmin(val)),int(np.argmax(val)))):
            if extreme[side] is None or (val[idx]-extreme[side]["K"])*(2*side-1)>0:
                extreme[side]=dict(K=float(val[idx]),t=float(s[idx]),E=float(e[idx]),Es=float(es[idx]),G=float(g[idx]),Gs=float(gs[idx]),Gss=float(gss[idx]))
    if disagreement>2e-13:raise ArithmeticError(("Metric equality failed",disagreement))
    result=dict(stage="intrinsic-curvature-point-samples",inputs=[st.digest(q) for q in (o.collar,o.port,o.frozen)],
                nodes=len(t),minimum=extreme[0],maximum=extreme[1],fixed_value_disagreement=disagreement,
                reach_113_pointwise_classical_threshold=1/.113**2,
                exceeds_sampled_threshold=max(abs(v) for v in values)>1/.113**2,interval_proof=False)
    if o.out:
        with o.out.open("x") as f:json.dump(result,f,indent=2)
    print(json.dumps(result),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("collar","port","frozen"):p.add_argument(k,type=Path)
    p.add_argument("--points",type=int,default=1800);p.add_argument("--out",type=Path);main(p.parse_args())
