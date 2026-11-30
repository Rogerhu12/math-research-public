"""Explicit shared-C2 shoulder retaining the full exact material reference.

The map is Q(s,psi)+A(s)[Gamma(u0(psi))-P(psi)].  P is a fixed finite
Fourier polynomial, Q and A have shared radial two-jets.  No Newton solve
is performed.  Numerical diagnostics here are not interval certificates.
"""
import argparse
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import PPoly
from scipy.special import jv

SCRIPTS=Path(__file__).resolve().parents[2]
SOFT=SCRIPTS/"geometry_605683e0_cone/soft_turns"
sys.path[:0]=[str(SOFT),str(SCRIPTS)]
import turn_profile
import broad_protected
from broad_protected import install as install_core
from plateau_profile import PlateauTurns
from regular_cap_factory import FIXED_R052_W030 as DISK
from steep_joint import disk_port
from solve import setup,model,digest,write
from smallcut_c2_representative import SharedJetQuintic,build_mean
from cartesian_tensor_prefix import CartesianTensor,chart_jets
from material_phase import FinitePhaseCurve


def read_field(source,packet):
    meta=json.loads((packet/"summary.json").read_text())
    if not meta["solver_success"] or meta["config_sha256"]!=DISK.sha256:
        raise ValueError("An accepted complete broad R=.52 W=.30 field is required")
    source_halfwidth=float(meta["material_halfwidth"])
    source_curvature=float(meta["target_curvature"])
    if not (0<source_halfwidth<np.pi/2 and 0<source_curvature<10):
        raise ValueError("Invalid actual material-circle parameters")
    broad_protected.HALFWIDTH=source_halfwidth
    broad_protected.K=source_curvature
    if meta["physical_shoulder_sha256"]!=digest(SOFT/"plateau_profile.py"):
        raise ValueError("The physical meridian source changed")
    for name,key in (("state.npz","raw_sha256"),("physical.npz","quintic_sha256")):
        if digest(packet/name)!=meta[key]:raise ValueError("Different full field "+name)
    with np.load(packet/"state.npz",allow_pickle=False) as z:
        rawx,rawy,p=z["x"],z["y"],z["p"]
        saved_pscale=np.asarray(z["pscale"],float).copy() if "pscale" in z.files else None
    with np.load(packet/"physical.npz",allow_pickle=False) as z:
        s,coeff,H=z["s"],z["coeff"],z["H"]
        if not np.array_equal(z["p"],p):raise ValueError("Different physical parameters")
    class ActualTurns(PlateauTurns):
        intermediate_angle=float(meta["intermediate_cone_angle"])
    turn_profile.Turns=ActualTurns
    _,cls=setup(source)
    port,path=disk_port(DISK)
    if digest(path)!=meta["port_file_sha256"]:raise ValueError("Different actual disk port")
    obj=model(cls,port,meta["requested_q"],meta["modes"],meta["fixed"],
              meta["reference_peak"],meta["turn_caps"])
    if saved_pscale is not None:
        if saved_pscale.shape!=obj.pscale.shape or not np.isfinite(saved_pscale).all():
            raise ValueError("Invalid saved full parameter normalization")
        obj.pscale=saved_pscale.copy();obj._core_key=None
    lam=float(meta["protection_homotopy"]);mu=float(meta["true_inlet_lift"])
    broad_protected.GROWTH=float(meta.get("support_gap_lambda_derivative",.18))
    broad_protected.TRANSITION=float(meta.get("broad_outer_transition",.65))
    if meta.get("lift_window",[.5,.9])!=[.5,.9]:raise ValueError("Different physical reference window")
    if "complement_core_anchor" in meta:
        from broad_complement_basis import install as install_complement
        install_complement(meta["complement_core_anchor"])
    fixed_gap=meta.get("frozen_core_gap")
    if fixed_gap is not None and not meta["fixed"]:
        raise ValueError("The saved fixed physical gap requires the original fixed metric")
    install_core(lam,mu,tuple(meta["turn_caps"]),fixed_gap=fixed_gap)(obj)
    obj.initial(p);flow=obj.flow(p[0])
    for key,attribute in (("intermediate_cone_length","intermediate_duration"),("final_cone_length","final_duration")):
        if abs(float(meta[key])-float(getattr(flow.actual_turns,attribute)))>2e-12:
            raise ValueError("The full steered physical meridian changed: "+key)
    recalled=obj.chart(rawx,p[0])[0]
    if np.max(abs(recalled-s)/np.spacing(np.maximum(1.,abs(s))))>8:
        raise ValueError("The complete original physical chart was not recalled")
    if abs(flow.end-s[-1])>8*np.spacing(max(1.,abs(s[-1]))):
        raise ValueError("Different physical end")
    if not np.array_equal(H,np.asarray(meta["H"])):raise ValueError("Different physical cut height")
    native=PPoly.construct_fast(coeff,s,extrapolate=False,axis=1)
    sol=SimpleNamespace(x=s,y=rawy,p=p,sol=SharedJetQuintic.from_ppoly(native))
    measured=obj.physical_core_statistics()
    measured.update(tent_control=float(obj._core.tent_control),tent_gap_derivative=float(obj._core.tent_derivative),
                    physical_shoulder_kind=flow.actual_turns.family,physical_shoulder_sha256=digest(SOFT/"plateau_profile.py"))
    for key in ("axis_support_gap","target_curvature","material_halfwidth","tent_control"):
        if abs(float(measured[key])-float(meta[key]))>2e-11:
            raise ValueError("The complete accepted core changed: "+key)
    return meta,obj,flow,sol,measured


def finite_initial(tensor,obj):
    M=obj.M;v=obj.q*np.asarray(obj._initial,float)
    out=np.zeros(tensor.n);out[0]=v[0];out[tensor.nodd]=v[0]
    for j in range(M):
        R,T=v[1+j],v[M+1+j];lo=j;hi=j+1
        out[lo]+=(R-T)/2;out[hi]+=(R+T)/2
        out[tensor.nodd+lo]+=(T-R)/2;out[tensor.nodd+hi]+=(R+T)/2
        out[tensor.iz+1+j]=v[2*M+1+j]
    e=float(tensor.E0)
    for j,k in enumerate(tensor.odd):
        plus=jv((int(k)-1)//2,-e/2)
        minus=jv((-int(k)-1)//2,-e/2)
        out[j]+=plus+minus;out[tensor.nodd+j]+=plus-minus
    return out


class ProtectedTensor:
    def __init__(self,obj,flow,sol,mu,max_frequency=255,projection_angles=8192,material_curve=None):
        self.obj=obj;self.flow=flow;self.core=obj._core if material_curve is None else material_curve;self.mu=mu
        self.E0=float(chart_jets(flow,np.array([0.]))[0][0])
        if abs(float(chart_jets(flow,np.array([0.]))[2][0]))>1e-14:
            raise ValueError("This construction requires the fixed central chart")
        pseudo=SimpleNamespace(flow=flow,core=obj._core,width=-1.,M=obj.M,q=obj.q,sol=sol,
                               E0=self.E0,Epp=0.)
        self.base=CartesianTensor(pseudo,SharedJetQuintic,max_frequency)
        t=self.base;s=t.rep.x
        psi=2*np.pi*np.arange(projection_angles)/projection_angles
        u=psi-self.E0*np.sin(2*psi)/2
        gamma=self.core.evaluate(u)["F"]
        ft=np.fft.rfft(gamma,axis=0)/projection_angles
        P=np.zeros(t.n);P[:t.nodd]=2*ft[t.odd,0].real
        P[t.nodd:2*t.nodd]=-2*ft[t.odd,1].imag
        self.P=P
        ideal=finite_initial(t,obj)
        aa=flow.profile(s);lo,hi=.5*flow.prefix_end,.9*flow.prefix_end
        span=hi-lo;x=np.clip((s-lo)/span,0.,1.)
        chi=1-x**3*(10-15*x+6*x*x)
        chip=-30*x*x*(1-x)**2/span
        chipp=-60*x*(1-x)*(1-2*x)/span**2
        alpha=mu*np.stack((aa[0]*chi,aa[1]*chi+aa[0]*chip,
                          aa[2]*chi+2*aa[1]*chip+aa[0]*chipp))
        alpha[:,0]=[mu,0.,0.]
        data=t.rep.jets.copy()
        data+=alpha[:,None,:]*(P-ideal)[None,:,None]
        center_before=data[:,:,0].copy()
        data[0,:,0]=(1-mu)*ideal+mu*P
        data[1,:,0]=0.;data[1,t.iz,0]=1.;data[2,:,0]=0.
        self.center_correction=np.max(abs(data[:,:,0]-center_before),axis=1)
        t.rep=SharedJetQuintic(s,data)
        self.alpha=SharedJetQuintic(s,alpha[:,None,:])
        self.delta_cache={}

    def delta(self,psi):
        t=self.base;psi=np.asarray(psi,float)
        key=(len(psi),psi.tobytes())
        if key not in self.delta_cache:
            u=psi-self.E0*np.sin(2*psi)/2
            up=1-self.E0*np.cos(2*psi);upp=2*self.E0*np.sin(2*psi)
            z=self.core.evaluate(u)
            exact=[z["F"],z["Ft"]*up[:,None],
                   z["Ftt"]*up[:,None]**2+z["Ft"]*upp[:,None]]
            self.delta_cache[key]=[v-t.values(self.P[:,None],t.basis(psi,j))[0]
                                   for j,v in enumerate(exact)]
        return self.delta_cache[key]

    def evaluate(self,s,psi):
        t=self.base;s=np.atleast_1d(s);B=[t.basis(psi,j) for j in range(3)]
        C=[t.rep(s,j) for j in range(3)];A=[self.alpha(s,j)[0] for j in range(3)]
        d=self.delta(psi);pairs=[(0,0),(1,0),(2,0),(0,1),(0,2),(1,1)]
        return [t.values(C[i],B[j])+A[i][:,None,None]*d[j][None,:,:] for i,j in pairs]


def audit(rep,obj,flow,sol,N,radial):
    knots=rep.base.rep.x
    samples=np.unique(np.r_[knots,(knots[:-1]+knots[1:])/2,np.linspace(0,knots[-1],radial)])
    psi=2*np.pi*np.arange(N)/N;B,B1,B2=flow.basis(N)
    delta=[0.]*6;maximum=dict(metric=0.,curvature=0.,radius=0.);minimum=dict(support=1e99,area=1e99)
    for start in range(0,len(samples),12):
        s=samples[start:start+12];val=rep.evaluate(s,psi);X,Xs,Xss,Xp,Xpp,Xsp=val
        g=flow.geo(s,N);Y=[sol.sol(s,j) for j in range(3)]
        old=[g["pos"]+obj.q*flow.values(Y[0],B),g["s1"]+obj.q*flow.values(Y[1],B),
             g["s2"]+obj.q*flow.values(Y[2],B),g["p1"]+obj.q*flow.values(Y[0],B1),
             g["p2"]+obj.q*flow.values(Y[0],B2),g["sp"]+obj.q*flow.values(Y[1],B1)]
        for j in range(3):old[j][:,:,2]+=sol.mean_spline(s,j)[0,:,None]
        for j in range(6):delta[j]=max(delta[j],float(np.linalg.norm(val[j]-old[j],axis=2).max()))
        Fs=Xs-g["v"][:,:,None]*Xp;Ft=Xp/g["rho"][:,:,None]
        a=flow.profile(s)[0][:,None]
        e=np.sum(Fs*Fs,axis=2)-1;f=np.sum(Fs*Ft,axis=2)/a
        h=np.sum(Ft*Ft,axis=2)/a**2-1
        op=(abs(e+h)+np.sqrt((e-h)**2+4*f*f))/2
        maximum["metric"]=max(maximum["metric"],float(op.max()))
        normal=np.cross(Xp,Xs);area=np.linalg.norm(normal,axis=2);normal/=area[:,:,None]
        dot=lambda a,b:np.sum(a*b,axis=2)
        E,F,G=dot(Xs,Xs),dot(Xs,Xp),dot(Xp,Xp)
        L,M,Z=dot(normal,Xss),dot(normal,Xsp),dot(normal,Xpp)
        den=E*G-F*F;tr=(L*G+Z*E-2*M*F)/den;det=(L*Z-M*M)/den
        maximum["curvature"]=max(maximum["curvature"],float(((abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*det)))/2).max()))
        maximum["radius"]=max(maximum["radius"],float(np.linalg.norm(X,axis=2).max()))
        minimum["support"]=min(minimum["support"],float(dot(X,normal).min()))
        minimum["area"]=min(minimum["area"],float(area.min()))
    return dict(samples=len(samples),angles=N,maximum=maximum,minimum=minimum,
                change_from_recalled_native_twojet=delta,
                core_minus_projection_twojet=[float(np.linalg.norm(v,axis=1).max()) for v in rep.delta(psi)])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("source","packet","out"):p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--max-frequency",type=int,default=255)
    p.add_argument("--projection-angles",type=int,default=8192)
    p.add_argument("--angular",type=int,default=1024)
    p.add_argument("--radial",type=int,default=1025)
    p.add_argument("--material-phase-knots",type=int,default=0)
    args=p.parse_args();started=time.monotonic();args.out.mkdir(parents=True,exist_ok=False)
    meta,obj,flow,sol,core=read_field(args.source.resolve(),args.packet)
    extra=np.r_[flow.breaks,flow.spline.x*flow.end,.5*flow.prefix_end,.9*flow.prefix_end,.75*flow.end]
    for value in np.unique(extra[(extra>=0)&(extra<=sol.x[-1])]):
        if np.min(abs(sol.x-value))>1e-10:sol.x=np.sort(np.r_[sol.x,value])
    sol.y=sol.sol(sol.x);sol.mean_spline=build_mean(flow,sol,args.angular,8)
    phase=None
    if args.material_phase_knots:
        phase=FinitePhaseCurve(obj._core,args.material_phase_knots,
                               meta["protection_homotopy"]==1.,meta["target_curvature"],meta["material_halfwidth"])
    rep=ProtectedTensor(obj,flow,sol,float(meta["true_inlet_lift"]),args.max_frequency,args.projection_angles,phase)
    phase_data={} if phase is None else dict(phase_jets=phase.physical_jets,phase_count=phase.count,
        phase_exact_arc=phase.arc,phase_curvature=phase.k,phase_halfwidth=phase.S)
    t=rep.base;path=args.out/"protected-tensor.npz"
    np.savez_compressed(path,knots=t.rep.x,jets=t.rep.jets,alpha_jets=rep.alpha.jets,
        core_projection=rep.P,odd=t.odd,even=t.even,chart_E0=rep.E0,chart_Epp=0.,
        chart_warp=flow.warp_e,physical_end=flow.end,primary_q=obj.q,
        radius_jets=np.asarray(flow.profile(t.rep.x))[:,None,:],
        core_original_coefficients=obj._core.original.coefficients,
        core_original_frequencies=obj._core.original.frequencies,**phase_data)
    write(args.out/"provenance.json",dict(source_metadata=meta,core=core,source_raw_sha256=meta["raw_sha256"],
        source_physical_sha256=meta["quintic_sha256"],source_metadata_sha256=digest(args.packet/"summary.json"),
        tensor_sha256=digest(path),reference_window=[.5,.9],maximum_frequency=args.max_frequency,
        exact_definition="Q+A*(Gamma(u0)-P); shared binary64 endpoint jets interpreted exactly; final Gamma is the fixed exact material curve, not its Fourier truncation.",
        exact_full_inlet=meta["true_inlet_lift"]==1.,exact_circular_window=meta["true_inlet_lift"]==1. and meta["protection_homotopy"]==1.,
        solver_refinement=False,original_fixed_flag=meta["fixed"],material_phase_knots=args.material_phase_knots,
        material_phase_definition="Uniform exact material interval [0,pi/2-S] plus exact circular arc if lambda=1; otherwise [0,pi/2]. Stored phase/curvature/curvature-derivative jets define Hermite pieces before all normalization products. Exact quarter-turn endpoints and reflection complete the closed unit-speed curve." if phase else "Original analytic material core"))
    end=t.rep.x[-1];psi=2*np.pi*np.arange(4096)/4096
    values=[x[0] for x in rep.evaluate(np.array([end]),psi)]
    X,Xs,Xss,Xp,Xpp,Xsp=values
    rate,accel=(float(v[0]) for v in flow.profile([end])[1:])
    np.savez_compressed(args.out/"cut-cartesian.npz",theta=psi,X=X,Xs=Xs,Xss=Xss,
                        Xr=Xs/rate,Xrr=(Xss-accel*Xs/rate)/rate**2,
                        Xt=Xp,Xtt=Xpp,Xrt=Xsp/rate)
    result=audit(rep,obj,flow,sol,args.angular,args.radial)
    result.update(scope=__doc__,tensor_sha256=digest(path),cut_sha256=digest(args.out/"cut-cartesian.npz"),
                  center_coefficient_correction=rep.center_correction.tolist(),knots=len(t.rep.x),
                  lambda_core=meta["protection_homotopy"],reference_strength=meta["true_inlet_lift"],material_phase_knots=args.material_phase_knots,
                  seconds=time.monotonic()-started)
    write(args.out/"representation.json",result);print(json.dumps(result),flush=True)

if __name__=="__main__":main()
