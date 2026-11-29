#!/usr/bin/env python3
"""Full-circle angular arclength relabelling of an actual R327/M15 closed field, at fixed g*."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np

ROOT=Path(__file__).resolve().parent
def module(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/(name+".py"))
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result

def step(x):
    y=np.clip(x,0.,1.)
    return y**3*(10.-15.*y+6.*y*y),30.*y*y*(1.-y)**2

def window(t,L):
    a,da=step(t/.015);b,db=step((.72-t)/.12)
    return a*b,(da*b/.015-a*db/.12)/L

class AngularCDF:
    """Exact piecewise-quartic integral of a positive periodic cubic B-spline density."""
    def __init__(self,speed,speed_s):
        self.n=len(speed)
        self.h=2*np.pi/self.n
        lap=lambda x:np.roll(x,1)-2*x+np.roll(x,-1)
        # Positive fourth-order cubic quasi-interpolation. Expanding the exponential
        # cancels the +h^2 f''/6 smoothing of the cardinal cubic at the nodes.
        logshift=-lap(speed)/(6*speed)
        logshift_s=-(lap(speed_s)+6*logshift*speed_s)/(6*speed)
        coeff=speed*np.exp(logshift)
        coeff_s=coeff*(speed_s/speed+logshift_s)
        mean=np.mean(coeff)
        if not np.isfinite(mean) or min(coeff)<=0:raise ValueError("Invalid positive density coefficients")
        q=coeff/mean
        qs=(coeff_s-q*np.mean(coeff_s))/mean
        self.coef=np.stack((q-1,qs))
        self.pages=np.stack([np.roll(self.coef,-i,axis=1) for i in (-1,0,1,2)],axis=-1)
        cells=self.h*(self.pages @ (np.array([1.,11.,11.,1.])/24.))
        self.prefix=np.column_stack((np.zeros(2),np.cumsum(cells,axis=1)))
        if np.max(abs(self.prefix[:,-1]))>3e-12:
            raise ArithmeticError("Period integral failed")
        self.bounds=float(np.min(q)),float(np.max(q))

    def eval(self,u):
        a=np.remainder(u,2*np.pi)/self.h
        j=np.floor(a).astype(int)%self.n;p=a-np.floor(a);p2=p*p;p3=p2*p;p4=p2*p2
        val=np.stack(((1-p)**3,3*p3-6*p2+4,-3*p3+3*p2+3*p+1,p3),axis=-1)/6
        prim=np.stack(((1-(1-p)**4)/24.,(.75*p4-2*p3+4*p)/6.,
                       (-.75*p4+p3+1.5*p2+p)/6.,p4/24.),axis=-1)
        ds=np.einsum("rix,ix->ri",self.pages[:,j],prim)*self.h+self.prefix[:,j]
        du=np.einsum("ix,ix->i",self.pages[0,j],val)
        return ds[0],ds[1],du

def transform(V,U,bs,bu):
    J=1.+bu
    if np.any(J<=0):raise ArithmeticError("Positive density map failed")
    return V-(bs/J)[:,None]*U,U/J[:,None]

def error(V,U,g):
    e=np.sum(V*V,axis=-1)/g[0]-1;h=np.sum(U*U,axis=-1)/g[1]-1
    f=np.sum(V*U,axis=-1)/np.sqrt(g[0]*g[1])
    return abs(e+h)/2+np.hypot((e-h)/2,f)

def fixture():
    rows=[];b=1.23;eps=.126;ds=.054
    canonical=(np.arange(1451)+.27)*2*np.pi/1451
    for n in (24,48,96,192,384):
        nodes=2*np.pi*np.arange(n)/n
        speed=1+eps*np.cos(3*nodes);speed_s=ds*np.cos(3*nodes)
        model=AngularCDF(speed,speed_s);pre=canonical.copy()
        for _ in range(8):
            val,rs,du=model.eval(pre);pre-=(pre+val-canonical)/(1+du)
        val,rs,du=model.eval(pre)
        inverse=float(np.max(abs(pre+val-canonical)))
        V=np.column_stack((np.ones(len(pre)),b*ds*np.sin(3*pre)/3,np.zeros(len(pre))))
        U=np.column_stack((np.zeros(len(pre)),b*(1+eps*np.cos(3*pre)),np.zeros(len(pre))))
        val=float(np.max(error(*transform(V,U,rs,du),np.array([1.,b*b]))))
        if inverse>4e-14 or rows and val>rows[-1][1]/9:raise ArithmeticError("Positive CDF fixture failed")
        rows.append([n,val,inverse])
    return rows

def run(o):
    local=module("3f95_strong_local_bridge");rp=local.replay
    st=module("3f95_strong_streamed_inlet");chart=module("3f95_strong_material_warp")
    print(json.dumps({"stage":"canonical-positive-arc-map-fixture","levels":fixture()}),flush=True)
    paths=[o.collar,o.port,o.frozen,o.seed,o.core,o.overlay]
    ids=[st.digest(q) for q in paths]
    tag=hashlib.sha256(f"{ids[1]}/{float(1.55).hex()}/{st.digest(ROOT/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    br,mat,ends=st.physical_ports(rp,*paths[:2],1.55)
    frozen,seed=[rp.read_state(q,ids[0],tag) for q in paths[2:4]]
    L=seed[0];half=np.pi/3
    with np.load(o.core,allow_pickle=False) as z:
        if str(z["seedSHA"])!=ids[3] or str(z["frozenSHA"])!=ids[2]:raise ValueError("Wrong inner layer")
        core=z["region"].copy(),int(z["modes"]),z["C"].copy()
    with np.load(o.overlay,allow_pickle=False) as z:
        if str(z["previousSHA"])!=ids[4] or str(z["seedSHA"])!=ids[3] or str(z["frozenSHA"])!=ids[2]:raise ValueError("Wrong outer layer")
        wide=z["window"].copy(),int(z["modes"]),z["overlapC"].copy()
    layers=(core,wide)
    sites=np.unique(np.r_[0.,1.,.095,np.linspace(0,1,seed[1]+1),np.linspace(0,1,frozen[1]+1),
        (np.arange(481)+.413)/481,.0001*np.linspace(0,1,25),1-.0001*np.linspace(0,1,25),
        *[np.linspace(a,b,len(c)+2) for ((a,b),m,c) in layers]])
    hu=np.unique(np.r_[0.,half,(np.arange(193)+.317)*half/193,half-np.linspace(mat.PLATEAU,mat.JOINS[1],47)])
    angles=np.unique(np.concatenate([j*half+(hu if j%2==0 else half-hu) for j in range(6)]))
    ref=rp.Replay(br,ends,(np.arange(181)+.5)*half/181)
    target=np.concatenate([chart.fixed_metric(ref,frozen,sites[i:i+8]) for i in range(0,len(sites),8)])
    amounts=np.unique(np.r_[0.,o.strength]);N=o.density
    if N<24 or np.min(amounts)<0 or np.max(amounts)>1:raise ValueError("Require N>=24 and strength in [0,1]")
    nodal=2*np.pi*np.arange(N)/N
    keys=((1,0),(0,1),(1,1))
    def rectangular(ev,t,u,orders):
        base=ev.jets(seed,t,orders)
        for layer in layers:
            base=[q+w for q,w in zip(base,local.extension(br,*layer,t,u,orders,L))]
        return base
    # Keep provider memory independent of the physical collar spectrum (6144 native nodes).
    speeds=np.ones((len(sites),N));deriv=np.zeros_like(speeds)
    inner=np.flatnonzero((sites>0)&(sites<.72))
    for j in range(0,N,128):
        us=nodal[j:j+128];ev=rp.Replay(br,ends,us)
        for k in range(0,len(inner),12):
            sel=inner[k:k+12];U,B=rectangular(ev,sites[sel],us,keys[1:])
            A=np.sqrt(np.sum(U*U,axis=2)+2.**-80)
            speeds[sel,j:j+len(us)]=A
            deriv[sel,j:j+len(us)]=np.sum(U*B,axis=2)/A
    maps=[AngularCDF(a,b) for a,b in zip(speeds,deriv)]
    win,wins=window(sites,L)
    maxerr=np.zeros(len(amounts));schur=0.;ring=0.
    worst=[None]*len(amounts);wall=1.
    for j in range(0,len(angles),128):
        us=angles[j:j+128];ev=rp.Replay(br,ends,us)
        for i in range(0,len(sites),12):
            tt=sites[i:i+12];v,u=rectangular(ev,tt,us,keys[:2])
            for z,(V,U) in enumerate(zip(v,u)):
                k=i+z;g=target[k]
                E=np.sum(V*V,axis=1);F=np.sum(V*U,axis=1);G=np.sum(U*U,axis=1)
                schur=max(schur,float(np.max(abs((E-F*F/G)/g[0]-1))))
                pos,sd,ud=maps[k].eval(us);dsv=wins[k]*pos+win[k]*sd;duv=win[k]*ud
                for h,a in enumerate(amounts):
                    e=error(*transform(V,U,a*dsv,a*duv),g);q=int(e.argmax())
                    if e[q]>maxerr[h]:maxerr[h]=e[q];worst[h]=[float(tt[z]),float(us[q])]
    for k in inner:
        ring=max(ring,float(abs(np.mean(speeds[k])**2/target[k,1]-1)))
        wall=min(wall,1-win[k]+win[k]*maps[k].bounds[0])
    if o.baseline is not None and abs(maxerr[0]-o.baseline)>3e-11:
        raise ArithmeticError(("Initial complete field disagrees with existing observer",maxerr[0],o.baseline))
    first=int(np.argmin(maxerr));alpha=float(amounts[first]);actual=0.;where=None;inverr=0.
    print(json.dumps(dict(stage="same-physical-angle-cdf-guide",source=ids,grid=[len(sites),len(angles)],N=N,alpha=amounts.tolist(),peaks=maxerr.tolist(),sites=worst,
                          physical_Schur_lower_sample=schur,circular_mean_lower_quadrature=ring,cdf_derivative_positive_sample=wall)),flush=True)
    def paired_extra(t,u,r,m,C):
        a,b=r;sel=(t>=a)&(t<=b);out=[np.zeros((len(t),3)) for _ in range(2)]
        if not np.any(sel):return out
        desc=[(i,3*j) for j in range(m+1) for i in range(3) if i!=1 or j];ss=(t[sel]-a)/(b-a)
        for idx,(d,f) in enumerate(keys[:2]):
            q=(br.radial(ss,len(C)+1,d)@C)/(L*(b-a))**d
            out[idx][sel]=np.einsum("ik,ick->ic",q,br.angular(desc,u[sel],f))
        return out
    if alpha>0:
        for k,t in enumerate(sites):
            for j in range(0,len(angles),96):
                us=angles[j:j+96];arg=us.copy();mp=maps[k]
                for _ in range(9):
                    q,sd,ud=mp.eval(arg);arg-=(arg+alpha*win[k]*q-us)/(1+alpha*win[k]*ud)
                q,sd,ud=mp.eval(arg)
                inverr=max(inverr,float(np.max(abs(arg+alpha*win[k]*q-us))))
                tt=np.full(len(us),t);V,U=chart.pair_jets(br,ends,seed,tt,arg)
                for layer in layers:
                    dv,du=paired_extra(tt,arg,*layer);V+=dv;U+=du
                err=error(*transform(V,U,alpha*(wins[k]*q+win[k]*sd),alpha*win[k]*ud),target[k]);h=int(err.argmax())
                if err[h]>actual:actual=err[h];where=[float(t),float(us[h])]
        if inverr>8e-13:raise ArithmeticError("Canonical inverse not resolved")
    else:actual=maxerr[0];where=worst[0]
    report=dict(stage="same-complete-cdf-chart",field=ids,source=st.digest(Path(__file__)),N=N,
                strength=alpha,old=float(maxerr[0]),canonical_new=float(actual),maximum_site=where,
                selected=bool(actual<maxerr[0]*(1-1e-8)),inverse_residual=inverr,
                sample_Schur_lower=schur,sample_ring_quadrature=ring,radial_nodes=len(sites),material_angles=len(angles),
                physical_convention="original printed R330/M15 rim; its exact Hermite repair still applies",certified_global_gram=False)
    with o.out.open("x") as f:json.dump(report,f,indent=2,allow_nan=False)
    print(json.dumps(report),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("collar","port","frozen","seed","core","overlay","out"):p.add_argument(name,type=Path)
    p.add_argument("--density",type=int,default=1536);p.add_argument("--strength",type=float,nargs="+",default=[.125,.25,.5,.75,1.])
    p.add_argument("--baseline",type=float);run(p.parse_args())
