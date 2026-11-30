"""Solve the original scalar Frenet prefix with an exact ruled collar in the terminal boundary condition."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.integrate import solve_bvp
from scipy.interpolate import CubicSpline

from developable import cosine, propagate
from solve import SOURCE_CONFIG, digest, model, read_port, setup, write


class Ruled:
    def __init__(self,obj,offset,angular):
        self.obj=obj
        self.offset=offset
        self.angular=angular
        self.r=float(obj.port["cut"]["radius"])
        self.w=float(obj.port["cut"]["backgroundSlope"])
        self.D=np.asarray(obj.port["linearSlope"][:obj.M])

    def geometry(self,p):
        f=self.obj.flow(p[0])
        start=float(f.actual_turns.pieces[-1,0])
        s=start+self.offset*np.sqrt(1+self.w*self.w)
        if s>=f.end:raise ValueError("Origin of the ruled continuation lies beyond the target")
        return f,s

    def fun(self,t,y,p):
        f,L=self.geometry(p)
        return L*f.fun(L*t,y,p)

    def fun_jac(self,t,y,p):
        f,L=self.geometry(p)
        J,_=f.fun_jac(L*t,y,p)
        P=np.zeros((self.obj.n,self.obj.M,len(t)))
        if not self.obj.fixed:
            d=2e-6
            pp,pm=p.copy(),p.copy()
            pp[0]+=d;pm[0]-=d
            P[:,0]=(self.fun(t,y,pp)-self.fun(t,y,pm))/(2*d)
            self.geometry(p)
        return L*J,P

    def endpoint(self,y,p,N):
        f,L=self.geometry(p)
        yp=f.fun(np.array([L]),y[:,None],p)[:,0]
        data,stats=propagate(self.obj,f,L,y,yp,N,self.r,project_modes=self.obj.M)
        if data is None:
            raise FloatingPointError("Actual ruling chart failed "+json.dumps(stats))
        H,Hr=data
        return H,Hr,stats

    def tail(self,y,p):
        H,Hr,_=self.endpoint(y,p,self.angular)
        return (Hr-self.D*H)/(np.sqrt(1+self.w*self.w)*self.obj.bcweights)

    def bc(self,ya,yb,p):
        return np.r_[ya-self.obj.initial(p),self.tail(yb,p)]

    def bc_jac(self,ya,yb,p):
        n,m=self.obj.n,self.obj.M
        A=np.zeros((n+m,n));B=np.zeros_like(A);P=np.zeros((n+m,m))
        A[:n]=np.eye(n);self.obj.initial(p);P[:n]=-self.obj._initial_jac
        for j in range(n):
            frequency=1 if j==0 else 2*(1+(j-1)%m)
            h=4e-6/frequency**4
            for trial in range(12):
                v,w=yb.copy(),yb.copy();v[j]+=h;w[j]-=h
                try:
                    B[n:,j]=(self.tail(v,p)-self.tail(w,p))/(2*h)
                    break
                except FloatingPointError:
                    if trial==11:raise
                    h*=0.5
        if not self.obj.fixed:
            h=2e-6;v,w=p.copy(),p.copy();v[0]+=h;w[0]-=h
            P[n:,0]=(self.tail(yb,v)-self.tail(yb,w))/(2*h)
            self.geometry(p)
        return A,B,P


def load_seed(cls,port,obj,ruled,prior,original):
    m=json.loads((prior/"summary.json").read_text())
    if not m["solver_success"] or m["config_sha256"]!=SOURCE_CONFIG or digest(prior/"state.npz")!=m["raw_sha256"]:
        raise ValueError("The full accepted seed is not bound to this metric")
    kp=m.get("turn_caps",[1.5,1.9])
    if list(kp)!=list(obj.cfg["turn_caps"]):raise ValueError("Changed turn curvature in a restart")
    old=model(cls,port,m["requested_q"],m["modes"],m["fixed"],m["reference_peak"],kp)
    with np.load(prior/"state.npz",allow_pickle=False) as z:
        xx,yy,op,oldscale=z["x"],z["y"],z["p"],z["pscale"]
    of=old.flow(op[0])
    if original:
        ss,_=old.chart(xx,op[0])
        old_end=Ruled(old,ruled.offset,ruled.angular).geometry(op)[1]
        x=np.unique(np.r_[ss[ss<old_end]/old_end,1.])
        Y=CubicSpline(ss,yy,axis=1)(x*old_end)
    else:
        if m["offset"]!=ruled.offset:raise ValueError("Moved the ruled Cauchy circle")
        old_end=Ruled(old,ruled.offset,ruled.angular).geometry(op)[1]
        x,Y=xx,yy
    p=np.zeros(obj.M)
    p[0]=np.log(m["actual_primary"]/obj.seed_support_amplitude) if obj.fixed else m["peak"]-obj.cfg["delta"]
    common=min(old.M,obj.M);ratio=1.0 if obj.fixed else obj.q/old.q
    p[1:common]=op[1:common]*oldscale[:common-1]*ratio**np.arange(2,common+1)/obj.pscale[:common-1]
    f,L=ruled.geometry(p)
    N=max(384,32*max(old.M,obj.M));B,_,_=f.basis(N);modes=2*np.arange(1,1+old.M)
    out=np.empty((obj.n,len(x)))
    for j,u in enumerate(x):
        theta=f.geo([u*L],N)["theta"][0]
        e=float(of.geo([u*old_end],16)["e"][0]);psi=theta.copy()
        for _ in range(12):psi-=(psi-e*np.sin(2*psi)/2-theta)/(1-e*np.cos(2*psi))
        if max(abs(psi-e*np.sin(2*psi)/2-theta))>2e-13:raise ValueError("Seed angular inverse failed")
        y=Y[:,j];phase=modes[:,None]*psi
        radius=y[0]+y[1:old.M+1]@np.cos(phase);tang=y[old.M+1:2*old.M+1]@np.sin(phase)
        xy=(radius+1j*tang)*np.exp(1j*psi);z=y[2*old.M+1:]@np.cos(phase)
        out[:,j]=old.q*ratio/obj.q*f.project(np.stack((xy.real,xy.imag,z),axis=-1)[None],B)[:,0]
    out+=(obj.initial(p)-out[:,0])[:,None]*np.maximum(1-x/.12,0)[None,:]**3
    return x,out,p


def main(a):
    out=a.out;out.mkdir(parents=True,exist_ok=False)
    _,cls=setup(a.source);port=read_port()
    prior=json.loads((a.restart/"summary.json").read_text())
    caps=prior.get("turn_caps",[1.5,1.9]);ref=prior["reference_peak"]
    if a.freeze is not None:
        freeze=json.loads((a.freeze/"summary.json").read_text())
        if not freeze["solver_success"] or list(freeze["turn_caps"])!=list(caps) or freeze["config_sha256"]!=SOURCE_CONFIG:
            raise ValueError("Incompatible frozen metric")
        ref=freeze["peak"]
    obj=model(cls,port,a.q,a.modes,a.freeze is not None,ref,caps);obj.bcweights[:]=.02
    ruled=Ruled(obj,a.offset,max(256,a.angular))
    x,y,p=load_seed(cls,port,obj,ruled,a.restart,a.original)
    from f6curve_domain_newton import install
    install()
    sol=solve_bvp(ruled.fun,ruled.bc,x,y,p,fun_jac=ruled.fun_jac,bc_jac=ruled.bc_jac,
                  tol=a.tol,bc_tol=.02*a.tol,max_nodes=4000,verbose=2)
    raw=out/"state.npz";np.savez_compressed(raw,x=sol.x,y=sol.y,p=sol.p,pscale=obj.pscale)
    f,L=ruled.geometry(sol.p)
    physical=SimpleNamespace(x=L*sol.x,y=sol.y,p=sol.p)
    physical.sol=f.c2_interpolant(physical)
    cp=out/"physical.npz";np.savez_compressed(cp,s=physical.x,coeff=physical.sol.c)
    norm=float(max(abs(ruled.bc(sol.y[:,0],sol.y[:,-1],sol.p))))
    checks=[]
    for n in (ruled.angular,2*ruled.angular,2048):
        H,Hr,stats=ruled.endpoint(sol.y[:,-1],sol.p,n)
        checks.append(dict(N=n,H=H.tolist(),Hr=Hr.tolist(),physical_bc_max=float(max(abs(Hr-ruled.D*H))),geometry=stats))
    yy=sol.y[:,-1]
    yp=f.fun(np.array([L]),yy[:,None],sol.p)[:,0]
    wide,geometry=propagate(obj,f,L,yy,yp,2048,ruled.r)
    if wide is None:raise FloatingPointError("The returned Cauchy circle does not reach the physical cut")
    H48,Hr48=cosine(wide[0][:,2],48),cosine(wide[1][:,2],48)
    write(out/"port.json",dict(config_sha256=SOURCE_CONFIG,source_modes=obj.M,cauchy_nodes=2048,source_state_sha256=digest(raw),
          cut_r=ruled.r,cut_w=ruled.w,orders=list(range(2,97,2)),H=H48.tolist(),Hr=Hr48.tolist(),
          beyond_solved_modes_are_independent_readback=True,geometry=geometry))
    res=float(max(sol.rms_residuals))
    ok=bool(sol.success and res<=a.tol and norm<=.02*a.tol and checks[-1]["physical_bc_max"]<2e-7)
    obj.initial(sol.p)
    actual=float(obj.support_amplitude)
    center=np.r_[actual,sol.p[1:]*obj.pscale];through=L
    if obj.fixed and f.cfg["delta"]!=ref:raise ValueError("Fixed meridian changed")
    meta=dict(solver_success=ok,config_sha256=SOURCE_CONFIG,requested_q=obj.q,modes=obj.M,fixed=obj.fixed,reference_peak=ref,
              peak=float(f.cfg["delta"]),turn_caps=caps,offset=ruled.offset,source_nodes=len(sol.x),rms=res,normalized_bc=norm,
              physical_origin_end=through,source_full_length=f.end,cut=checks,actual_primary=actual,central_support=center.tolist(),
              axis_support_gap=float(2*center[::2].sum()),raw_sha256=digest(raw),quintic_sha256=digest(cp),parent_sha256=prior["raw_sha256"],
              scope="Original Frenet ODE up to the actual constant-angle collar, then straight-line continuation and the true finite linear DN. Cut-ruling Jacobian, mesh and mode refinements plus the full nonlinear tail remain to be paid.")
    write(out/"summary.json",meta)
    print(json.dumps({k:meta[k] for k in ("solver_success","requested_q","modes","source_nodes","rms","normalized_bc","axis_support_gap")}),flush=True)
    if not ok:raise RuntimeError("Ruled boundary solve missed its numerical gates")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,required=True);p.add_argument("--restart",type=Path,required=True)
    p.add_argument("--freeze",type=Path)
    p.add_argument("--original",action="store_true");p.add_argument("--out",type=Path,required=True)
    p.add_argument("--q",type=float,required=True);p.add_argument("--modes",type=int,required=True)
    p.add_argument("--offset",type=float,default=.008);p.add_argument("--angular",type=int,default=384)
    p.add_argument("--tol",type=float,default=4e-6)
    main(p.parse_args())
