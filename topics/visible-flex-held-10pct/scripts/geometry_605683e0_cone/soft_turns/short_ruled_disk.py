"""Match a fixed shoulder to the nonlinear regular cap across a short genuine developable collar."""
import argparse
import json
import math
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.integrate import solve_bvp
from scipy.interpolate import PPoly

from audit import jets
from developable import diff, propagate
from polar_shoulder import METRIC_SHA, provider
from regular_joint import METRIC, RegularCapDN
from ruled_bvp import Ruled
from solve import digest, model, setup, write


class Short(Ruled):
    def __init__(self,obj,width,angular,cap_modes,radial):
        super().__init__(obj,0.,angular)
        self.width=width
        self.cap=RegularCapDN(cap_modes,radial,cap_modes)
        self.cap_m=cap_modes
        self.key=None
        self.result=None

    def geometry(self,p):
        f=self.obj.flow(p[0])
        L=f.end-self.width*np.sqrt(1+self.w*self.w)
        if L<=f.actual_turns.pieces[-1,0]:raise ValueError("Start is not inside same exact metric cone")
        if abs(f.profile([L])[0][0]-self.r-self.width)>5e-14:raise ValueError("Inconsistent physical transfer width")
        return f,L

    def port(self,y,p,n):
        f,L=self.geometry(p)
        yp=f.fun(np.array([L]),y[:,None],p)[:,0]
        data,stats=propagate(self.obj,f,L,y,yp,n,self.r,project_modes=self.cap_m)
        if data is None:raise FloatingPointError("Short actual ruling leaves chart "+str(stats))
        return data[0],data[1],stats

    def response(self,h,jacobian):
        key=h.tobytes()
        if self.key==key and (not jacobian or "slope_jacobian" in self.result):return self.result
        try:r=self.cap(h,jacobian=jacobian)
        except (RuntimeError,np.linalg.LinAlgError) as err:raise FloatingPointError("Short-collar actual disk left admissible DN branch") from err
        if min(r["minimum_A"],r["min_horizontal_discriminant"])<=0:raise FloatingPointError("Nonregular disk")
        self.key,self.result=key,r
        return r

    def tail(self,y,p):
        h,hr,_=self.port(y,p,self.angular)
        dn=self.response(h,False)
        return (hr-np.asarray(dn["slope"]))[:self.obj.M]/(np.sqrt(1+self.w**2)*self.obj.bcweights)

    def bc_jac(self,ya,yb,p):
        n,m=self.obj.n,self.obj.M;A=np.zeros((n+m,n));B=np.zeros_like(A);P=np.zeros((n+m,m))
        A[:n]=np.eye(n);self.obj.initial(p);P[:n]=-self.obj._initial_jac
        h,_,_=self.port(yb,p,self.angular)
        J=np.asarray(self.response(h,True)["slope_jacobian"])[:m]
        for j in range(n):
            frequency=1 if j==0 else 2*(1+(j-1)%m)
            delta=3e-6/frequency**4
            for attempt in range(15):
                v,w=yb.copy(),yb.copy();v[j]+=delta;w[j]-=delta
                try:
                    hp,dp,_=self.port(v,p,self.angular);hm,dm,_=self.port(w,p,self.angular)
                    break
                except FloatingPointError:
                    if attempt==14:raise
                    delta*=.5
            B[n:,j]=((dp-dm)[:m]-J@(hp-hm))/(2*delta*np.sqrt(1+self.w**2)*self.obj.bcweights)
        return A,B,P

    def circle(self,f,L,y,yp,n,r,height):
        ret,stats=propagate(self.obj,f,L,y,yp,n,r,mean_height=height,with_ruling_rate=True)
        if ret is None:raise FloatingPointError("The full physical-angle Cauchy circle leaves its chart")
        X,Xr,rate=ret;Xt=diff(X);Xtt=diff(Xt);Xrt=diff(Xr)
        u=rate[:,None];r2=u*u
        Xrr=-2*u*Xrt-r2*Xtt-r/(1+self.w**2)*r2*Xr+2*u/r*Xt
        return dict(theta=2*np.pi*np.arange(n)/n,X=X,Xr=Xr,Xt=Xt,Xrr=Xrr,Xrt=Xrt,Xtt=Xtt),stats


def physical_angle_values(f,L,native):
    from scipy.interpolate import CubicSpline
    n=len(native["X"])
    theta=f.geo(np.array([L]),n)["theta"][0]
    uniform=2*np.pi*np.arange(n)/n
    if theta[0]!=0. or not np.all(np.diff(theta)>0):raise ValueError("Invalid material coordinate at the Cauchy circle")
    return {key:CubicSpline(np.r_[theta,2*np.pi],np.vstack((value,value[0])),axis=0,bc_type="periodic")(uniform)
            for key,value in native.items()}


def lift(prior,obj,cone,raw,source):
    with np.load(prior/"physical.npz",allow_pickle=False) as npz:
        s,c=npz["s"],npz["coeff"]
    with np.load(prior/"state.npz",allow_pickle=False) as npz:
        pp,ps=npz["p"],npz["pscale"]
    if digest(prior/"state.npz")!=raw["raw_sha256"] or digest(prior/"physical.npz")!=raw["quintic_sha256"]:
        raise ValueError("Changed native source field")
    old=raw["modes"];m=obj.M;p=np.zeros(m);p[0]=math.log(raw["actual_primary"]/obj.seed_support_amplitude)
    p[1:old]=pp[1:old]*ps[:old-1]/obj.pscale[:old-1]
    f,L=cone.geometry(p);end=s[-1]
    if "ruled_width" in raw and abs(end-L)>2e-13:raise ValueError("Changed physical start circle")
    if end<L-2e-13:raise ValueError("Shorter source shoulder")
    sf=np.unique(np.r_[s[s<L-2e-13],L])
    fn=PPoly.construct_fast(c,s,extrapolate=False,axis=1);oldy=fn(np.minimum(sf,end))
    y=np.zeros((obj.n,len(sf)));y[:old+1]=oldy[:old+1]
    y[m+1:m+1+old]=oldy[old+1:2*old+1];y[2*m+1:2*m+1+old]=oldy[2*old+1:]
    y+=(obj.initial(p)-y[:,0])[:,None]*np.maximum(1-sf/(.12*L),0.)[None,:]**3
    return sf/L,y,p

def solve(a):
    raw=json.loads((a.restart/"summary.json").read_text())
    if raw["config_sha256"]!=METRIC_SHA or not raw["solver_success"] or not raw["fixed"]:
        raise ValueError("A real accepted frozen regular-cap shoulder is required")
    if raw.get("physical_shoulder_kind") or raw.get("protection_homotopy"):
        raise ValueError("A separately installed nonanalytic shoulder or core needs its own adapter")
    _,cls=setup(a.source);port,_=provider()
    obj=model(cls,port,raw["requested_q"],a.modes,True,raw["peak"],raw["turn_caps"])
    cone=Short(obj,a.width,a.angles,a.cap_modes,a.radial)
    x,y,p=lift(a.restart,obj,cone,raw,a.source)
    from f6curve_domain_newton import install
    install();a.out.mkdir(parents=True,exist_ok=False)
    sol=solve_bvp(cone.fun,cone.bc,x,y,p,fun_jac=cone.fun_jac,bc_jac=cone.bc_jac,
                  tol=a.tol,bc_tol=.01*a.tol,max_nodes=3200,verbose=2)
    if not sol.success or max(sol.rms_residuals)>a.tol or max(abs(cone.bc(sol.y[:,0],sol.y[:,-1],sol.p)))>.01*a.tol:
        raise RuntimeError("Nonlocal nonlinear-collar boundary solve missed original gates: "+sol.message)
    f,L=cone.geometry(sol.p);physical=SimpleNamespace(x=L*sol.x,y=sol.y,p=sol.p)
    physical.sol=f.c2_interpolant(physical)
    rawpath=a.out/"state.npz";phy=a.out/"physical.npz"
    np.savez_compressed(rawpath,x=sol.x,y=sol.y,p=sol.p,pscale=obj.pscale)
    np.savez_compressed(phy,s=physical.x,coeff=physical.sol.c)
    ym,yp=sol.y[:,-1],f.fun(np.array([L]),sol.y[:,-1,None],sol.p)[:,0]
    recovered=f.height_integral(physical,physical.x,max(384,32*obj.M),6)[-1]
    outer,os=cone.circle(f,L,ym,yp,4096,cone.r+a.width,recovered)
    true,ts=cone.circle(f,L,ym,yp,4096,cone.r,recovered)
    pos,xs,xt,xss,xst,xtt=jets(obj,f,physical,np.array([L]),np.array([recovered]),4096,f.basis(4096))
    rv=f.profile([L])[1][0]
    native=dict(X=pos[0],Xr=xs[0]/rv,Xt=xt[0],Xrr=xss[0]/rv**2,Xrt=xst[0]/rv,Xtt=xtt[0])
    source_ring=physical_angle_values(f,L,native)
    outer_gaps={k:float(np.linalg.norm(source_ring[k]-outer[k],axis=1).max()) for k in source_ring}
    np.savez_compressed(a.out/"cut-cartesian.npz",**true)
    np.savez_compressed(a.out/"outer-comparison.npz",**{k:source_ring[k]-outer[k] for k in source_ring})
    h,hr,_=cone.port(ym,sol.p,a.angles);hi,hri,_=cone.port(ym,sol.p,2048)
    result=cone.response(hi,True)
    spectrum=lambda v: -2*np.fft.rfft(v).real[2:97:2]/len(v)
    h48,hr48,hrr48=[spectrum(true[k][:,2]) for k in ["X","Xr","Xrr"]]
    slope=np.asarray(result["slope"])
    maxgap=float(max(abs(hri[:obj.M]-slope[:obj.M])))
    if maxgap>3e-7 or max(abs(h-hi))>2e-8:raise ValueError("Independent 2048 true weak integration missed the represented rim")
    np.savez_compressed(a.out/"cap-field.npz",b=cone.cap.b,H=cone.cap.H,metric=METRIC,scale=1.,cut=digest(a.out/"cut-cartesian.npz"))
    cut=dict(source_cfg_sha256=METRIC_SHA,cap_metric_sha256=METRIC,source_state_sha256=digest(rawpath),source_modes=obj.M,
             cut_r=cone.r,cut_w=cone.w,signed_height_sign=-1,H=h48.tolist(),Hr=hr48.tolist(),Hrr=hrr48.tolist(),
             cartesian_sha256=digest(a.out/"cut-cartesian.npz"),strict_material_angles=4096,orders=list(range(2,97,2)))
    write(a.out/"port.json",cut)
    result.update(outer_seam_jet_gaps=outer_gaps,cut_geometry=ts,outer_geometry=os,transferred_H48=h48.tolist(),
                  independent_weak_2048_slope_gap=maxgap,all_cap_modes_slope_gap=float(max(abs(hri-slope))),
                  reported_H_readback_gap=float(max(abs(h48[:a.cap_modes]-hi))),unforced_above_cap_order=h48[a.cap_modes:].tolist())
    write(a.out/"response.json",result);obj.initial(sol.p)
    meta=dict(solver_success=True,fixed=True,peak=raw["peak"],turn_caps=raw["turn_caps"],requested_q=obj.q,modes=obj.M,
              reference_peak=raw["peak"],actual_primary=float(obj.support_amplitude),nodes=len(sol.x),normalized_bc=float(max(abs(cone.bc(sol.y[:,0],sol.y[:,-1],sol.p)))),
              rms=float(max(sol.rms_residuals)),finite_cap_modes=a.cap_modes,cap_radial_degree=a.radial,ruled_width=a.width,
              config_sha256=METRIC_SHA,cap_metric_sha256=METRIC,raw_sha256=digest(rawpath),quintic_sha256=digest(phy),
              parent_sha256=raw["raw_sha256"],source_end=L,full_end=f.end,outer_seam_jet_gaps=outer_gaps,
              scope="Continuous straight ruling to physical rim with the full finite cap map, entire unjoined outer seam recorded.")
    write(a.out/"summary.json",meta);(a.out/"accepted-ready").write_text(meta["raw_sha256"]+"\n")
    print(json.dumps(dict(event="short_ruled_joint",M=obj.M,cap=a.cap_modes,q=meta["actual_primary"],r0=cone.r+a.width,
         outer_seam=outer_gaps,high_weak=maxgap,full_mode_slope_gap=result["all_cap_modes_slope_gap"],
         frr_axis=[float(true["Xrr"][j,2]) for j in [0,1024]],nodes=len(sol.x),rms=meta["rms"])),flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ["source","out"]:p.add_argument("--"+k,type=Path,required=True)
    for k in ["initial","restart"]:p.add_argument("--"+k,type=Path)
    p.add_argument("--modes",type=int);p.add_argument("--cap-modes",type=int);p.add_argument("--radial",type=int)
    p.add_argument("--angles",type=int,default=512);p.add_argument("--tol",type=float,default=3e-6)
    p.add_argument("--width",type=float,default=.004);a=p.parse_args()
    if a.restart:solve(a);return
    a.out.mkdir(parents=True,exist_ok=False)
    m=json.loads((a.initial/"summary.json").read_text())["modes"]
    prev=a.initial
    for i,(mode,cap,rad,ang,tol) in enumerate(((m,24,12,512,3e-6),(m,32,16,768,2e-7),(m+1,40,20,1024,1e-7)),1):
        out=a.out/f"step-{i:03d}"
        cmd=[sys.executable,"-u",__file__,"--source",a.source,"--out",out,"--restart",prev,"--modes",str(mode),
             "--cap-modes",str(cap),"--radial",str(rad),"--angles",str(ang),"--tol",str(tol),"--width",str(a.width)]
        subprocess.run(cmd,check=True);prev=out

if __name__=="__main__":main()
