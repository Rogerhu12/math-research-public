"""Solve a two-turn finite Cartesian prefix against the recovered low-curvature 24-mode linear port."""
import argparse
import hashlib
import importlib.util
import json
import math
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.integrate import solve_bvp

from turn_profile import KIND, install


HERE = Path(__file__).resolve().parent
CHART = dict(knots=[0.0, 0.5, 1.0], values=[1.0, 1.0, 1.0], final_derivative=0.0)
SOURCE_CONFIG = "6d838a020a439d130010569986af80a980550bc4781219ede80044fecc94fa9b"


def digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, allow_nan=False) + "\n")


def setup(source):
    source = source.resolve()
    comp = source.parent/"visible-flex-larger-amplitude/computations"
    spec = importlib.util.spec_from_file_location("two_turn_m2_native", comp/"numerical-m2-prefix.py")
    driver = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = driver
    spec.loader.exec_module(driver)
    adaptive = driver.load(source)
    driver.source_module("two_turn_jacobian", source/"scripts/78718-prefix-fourier-jacobian.py").install(adaptive)
    install()
    _, cls = adaptive.build_classes(CHART)
    return adaptive, cls


def read_port():
    if digest(HERE.parent/"reach_tenth_tail.json") != SOURCE_CONFIG:
        raise ValueError("Full radial configuration hash mismatch")
    summary = json.loads((HERE/"port.json").read_text())
    if (summary["full_config_sha256"] != SOURCE_CONFIG or summary["modes"] != list(range(2,49,2))
            or len(summary["D"]) != 24 or summary["linear_steps"] != 2048 or summary["linear_far"] != 48):
        raise ValueError("Different recovered radial metric, angular frequencies or far graph")
    r, w = summary["r"], summary["w"]
    cut = dict(radius=r, backgroundSlope=w, backgroundSecond=0.0, E=1+w*w, Ep=0.0,
               _prefix_bridge={"kind": KIND})
    return dict(cut=cut, parameters=summary, modes=summary["modes"], linearSlope=summary["D"])


def model(cls, port, q, modes, fixed, peak, caps=(1.5,1.9)):
    cfg = dict(direction="outward", vu=0.4, vd=0.4, delta=peak, ramp=0.49, cycles=1,
               prefix_bridge={"kind": KIND}, turn_caps=list(caps))
    obj = cls(cfg, port, q, modes, max(96,16*modes), fixed, min(0.21,q))
    obj.bcweights = np.full(modes, 0.02)
    return obj


def warm(cls, port, obj, prior):
    meta=json.loads((prior/"summary.json").read_text())
    if not meta["solver_success"] or meta["config_sha256"] != port["parameters"]["full_config_sha256"]:
        raise ValueError("A complete accepted precursor of this radial port is required")
    raw=prior/"state.npz"
    if digest(raw)!=meta["raw_sha256"]:
        raise ValueError("Different accepted raw field")
    with np.load(raw, allow_pickle=False) as z:
        x, yy, par0, oldscale=z["x"],z["y"],z["p"],z["pscale"]
    q0, m0=meta["requested_q"],meta["modes"]
    old=model(cls, port, q0, m0, meta["fixed"],meta["reference_peak"],meta.get("turn_caps",(1.5,1.9)))
    oldf=old.flow(par0[0])
    par=np.zeros(obj.M)
    if obj.fixed:
        par[0]=math.log(meta["actual_primary"]/obj.seed_support_amplitude)
    else:
        par[0]=meta["peak"]-obj.cfg["delta"]
    common=min(m0,obj.M)
    magnify=1.0 if obj.fixed else obj.q/meta["actual_primary"]
    par[1:common]=par0[1:common]*oldscale[:common-1]*magnify**np.arange(2,common+1)/obj.pscale[:common-1]
    nf=obj.flow(par[0])
    old_s,_=old.chart(x,par0[0])
    new_s,_=obj.chart(x,par[0])
    n=max(384,32*max(m0,obj.M))
    basis,_,_=nf.basis(n)
    modes=2*np.arange(1,m0+1)
    y=np.empty((obj.n,len(x)))
    for j,(s0,s1) in enumerate(zip(old_s,new_s)):
        theta=nf.geo([s1],n)["theta"][0]
        e=float(oldf.geo([s0],16)["e"][0])
        psi=theta.copy()
        for _ in range(12):
            psi-=(psi-e*np.sin(2*psi)/2-theta)/(1-e*np.cos(2*psi))
        if np.max(abs(psi-e*np.sin(2*psi)/2-theta))>2e-13:
            raise ValueError("Source material angle was not recovered")
        phase=modes[:,None]*psi
        v=yy[:,j]
        rad=v[0]+v[1:m0+1]@np.cos(phase)
        tang=v[m0+1:2*m0+1]@np.sin(phase)
        z=v[2*m0+1:]@np.cos(phase)
        xy=(rad+1j*tang)*np.exp(1j*psi)
        point=np.stack((xy.real,xy.imag,z),axis=-1)
        y[:,j]=old.q*magnify/obj.q*nf.project(point[None,:,:],basis)[:,0]
    y+=(obj.initial(par)-y[:,0])[:,None]*np.maximum(1-x/0.12,0)[None,:]**3
    return x,y,par


def run(a, port_provider=None, boundary_factory=None):
    out=a.out.resolve()
    out.mkdir(parents=True,exist_ok=False)
    adaptive,cls=setup(a.source)
    if port_provider is None:
        port=read_port()
        bound_port_file=HERE/"port.json"
    else:
        port,bound_port_file=port_provider()
    bound_config=port["parameters"]["full_config_sha256"]
    peak=a.linear_peak
    if a.fixed:
        if a.freeze is None:
            raise ValueError("Fixed metric refinement needs the design field that froze its profile")
        frozen=json.loads((a.freeze/"summary.json").read_text())
        if not frozen["solver_success"] or frozen["config_sha256"] != bound_config:
            raise ValueError("Different accepted design prefix")
        if list(a.turn_caps)!=list(frozen.get("turn_caps",(1.5,1.9))):
            raise ValueError("Fixed refinement changed a meridian curvature bound")
        peak=frozen["peak"]
    obj=model(cls,port,a.q,a.modes,a.fixed,peak,a.turn_caps)
    if boundary_factory is not None:
        boundary_factory(obj)
    if a.restart:
        x,y,p=warm(cls,port,obj,a.restart)
    else:
        x,y,p=obj.seed(76)
    from f6curve_domain_newton import install as install_newton
    install_newton()
    sol=solve_bvp(obj.fun,obj.bc,x,y,p,fun_jac=obj.fun_jac,bc_jac=obj.bc_jac,tol=a.tol,
                  bc_tol=.01*a.tol,max_nodes=a.max_nodes,verbose=2)
    raw=out/"state.npz"
    np.savez_compressed(raw,x=sol.x,y=sol.y,p=sol.p,pscale=obj.pscale)
    flow=obj.flow(sol.p[0])
    obj.initial(sol.p)
    physical=SimpleNamespace(x=obj.chart(sol.x,sol.p[0])[0],y=sol.y,p=sol.p)
    physical.sol=flow.c2_interpolant(physical)
    coeff=physical.sol.c
    if coeff.shape!=(6,len(physical.x)-1,obj.n) or not np.all(np.isfinite(coeff)):
        raise ValueError("Incomplete physical Cartesian quintic")
    if not np.all(np.diff(physical.x)>0) or abs(physical.x[-1]-flow.end)>1e-12:
        raise ValueError("Incomplete physical mesh")
    H=-obj.q*physical.sol(flow.end)[obj.iz:]
    if not np.allclose(H,-obj.q*sol.y[obj.iz:,-1],rtol=0,atol=1e-13):
        raise ValueError("Different read-back physical cut height")
    quintic=out/"physical.npz"
    np.savez_compressed(quintic,s=physical.x,coeff=coeff,H=H,p=sol.p,pscale=obj.pscale)
    audit=adaptive.audit(obj,physical,max(384,32*a.modes))
    stat={k:v for k,v in audit.items() if isinstance(v,(str,int,float,bool))}
    amp=float(obj.support_amplitude)
    center=np.r_[amp,sol.p[1:]*obj.pscale]
    freq=2*np.arange(1,a.modes+1)
    phi=2*np.pi*np.arange(16384)/16384
    rho=1+((1-freq**2)*center)@np.cos(freq[:,None]*phi)
    returned_peak=float(flow.cfg["delta"])
    if a.fixed and returned_peak!=peak:
        raise ValueError("Meridian metric changed on fixed refinement")
    residual=float(max(sol.rms_residuals))
    bc=float(np.max(abs(obj.bc(sol.y[:,0],sol.y[:,-1],sol.p))))
    good=bool(sol.success and residual<=a.tol and bc<=.01*a.tol)
    summary=dict(solver_success=good,message=sol.message,config_sha256=bound_config,port_file_sha256=digest(bound_port_file),
                 turn_caps=list(a.turn_caps),reference_peak=peak,peak=returned_peak,fixed=a.fixed,requested_q=a.q,actual_primary=amp,modes=obj.M,
                 tolerance=a.tol,nodes=len(sol.x),angular=obj.nt,rms=residual,normalized_bc=bc,
                 meridian_length=flow.end,mode_indices=port["modes"][:obj.M],H=H.tolist(),central_support=center.tolist(),
                 axis_support_gap=float(2*center[::2].sum()),rho_sample=[float(rho.min()),float(rho.max())],
                 raw_sha256=digest(raw),quintic_sha256=digest(quintic),parent=None if not a.restart else digest(a.restart/"state.npz"),
                 profile_sha256=digest(HERE/"turn_profile.py"),solver_sha256=digest(__file__),audit=stat,
                 scope="Finite nonlinear prefix on its specified linear port. Nonlinear closure, final all-phase geometry and fixed-metric closure remain open.")
    if hasattr(obj,"physical_core_statistics"):
        summary.pop("central_support")
        summary.update(obj.physical_core_statistics())
    write(out/"summary.json",summary)
    print(json.dumps({k:summary[k] for k in ("solver_success","peak","requested_q","actual_primary","modes","nodes","rms","axis_support_gap","rho_sample")}),flush=True)
    if not good:
        raise RuntimeError("Original finite BVP return missed its requested tolerances")
    return obj,physical,summary


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--restart",type=Path)
    p.add_argument("--freeze",type=Path)
    p.add_argument("--q",type=float,required=True)
    p.add_argument("--turn-caps",nargs=2,type=float,default=[1.5,1.9])
    p.add_argument("--linear-peak",type=float,default=.5457011374237413)
    p.add_argument("--modes",type=int,required=True)
    p.add_argument("--tol",type=float,required=True)
    p.add_argument("--max-nodes",type=int,default=3200)
    p.add_argument("--fixed",action="store_true")
    run(p.parse_args())
