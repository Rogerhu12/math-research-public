"""Solve the entire frozen physical shoulder at a specified nonlinear tail Dirichlet height."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import PPoly

from physical_port import install, regular_joint
from regular_cap_darboux import R, W, digest, write
import solve


def read_tail(path, *, allow_linear=False):
    receipt = json.loads(path.with_suffix(".json").read_text())
    packet_sha = digest(path)
    if packet_sha != receipt["packet"]:
        raise ValueError("Outer DN packet does not match its receipt")
    with np.load(path, allow_pickle=False) as source:
        d = {key: source[key] for key in source.files}
    h = d["physical_H"]
    m = len(h)
    # The first verified .66 receipt predates the explicit endpoint flag.
    original = packet_sha == "a9809be6ea279a779e8be39c75b33753035b5275084a4420b5ed919df2554732"
    actual = receipt.get("verified_nonlinear_deep", original)
    if not isinstance(actual, bool) or ("nonlinear_deep" in d and bool(d["nonlinear_deep"].item()) != actual):
        raise ValueError("The nonlinear endpoint provenance is inconsistent")
    if not actual and not allow_linear:
        raise ValueError("A verified nonlinear deep endpoint is required")
    endpoint = receipt.get("deep_boundary", receipt.get("endpoint_source"))
    if not (m == receipt["modes"] and np.array_equal(d["angles"], 2*np.arange(1,m+1))
            and d["radius"].item() == R and d["background_slope"].item() == W
            and d["background_second"].item() == 0 and d["field"].item() == receipt["source_field"]
            and d["metric"].item() == receipt["metric"] and d["inner_boundary"].item() == endpoint
            and d["slope"].shape == d["second"].shape == (m+1,) and d["J"].shape == (3*m+2,m)
            and np.array_equal(d["value"][-m:], h) and np.array_equal(d["J"][-m:], np.eye(m))):
        raise ValueError("Inconsistent radius, orientation data, modes or outer DN source")
    d["verified_deep"] = actual
    return d


def read_design(field,geometry,history):
    code=json.loads(geometry.read_text())
    signed=hashlib.sha256(json.dumps(code["geometry"],separators=(",",":")).encode()).hexdigest()
    field_sha=digest(field)
    stage=next(r for r in json.loads(history.read_text()) if r["accepted"] and r["field_sha256"]==field_sha)
    with np.load(field) as z:
        h,y,dy=z["Hphysical"],z["y"],z["dy"]; m=len(h)
        if not (z["geometry"].item()==signed and code["history"][0]["metric"]==signed
                and stage["scale"]==z["scale"].item() and stage["modes"]==m and y.shape[0]==2*m+1
                and y.shape==dy.shape and np.max(abs(R*W*y[:m,-1]-h))<2e-10):
            raise ValueError("Design field and its physical boundary differ from the accepted history")
    # A=r*w'/w=0 at the original conical outer seam.
    return dict(physical_H=h,slope=W*y[m:,-1],second=(W/R)*dy[m:,-1],metric=np.array(signed))


def attach(obj, height):
    native = obj.bc_jac
    def terminal(y, p):
        return (-obj.q*y[obj.iz:]-height)/obj.bcweights
    def bc_jac(ya,yb,p):
        A,B,P = native(ya,yb,p)
        B[obj.n:] = 0
        B[obj.n:,obj.iz:] = np.diag(-obj.q/obj.bcweights)
        P[obj.n:] = 0
        return A,B,P
    if not obj.fixed or len(height) != obj.M:
        raise ValueError("Dirichlet extraction requires the same fixed physical meridian and modes")
    obj.terminal, obj.bc_jac = terminal, bc_jac


def physical_jets(obj, physical):
    f=obj.flow(physical.p[0])
    end=np.array([f.end])
    scale=math.hypot(1., W)
    _,B1,B2=f.basis(max(1024,32*obj.M))
    y,yp,ypp=[physical.sol(end,k) for k in (0,1,2)]
    fr,_,dz2=f.velocity_s(end,y,yp,B1,B2)
    mean_s=fr["V"][0,:,2].mean()
    mean_ss=dz2[0,:,2].mean()
    return (np.r_[scale*mean_s-W, scale*obj.q*yp[obj.iz:,0]],
            np.r_[-scale**2*mean_ss, -scale**2*obj.q*ypp[obj.iz:,0]])


def prediction(path,obj,s):
    data=json.loads((path/"summary.json").read_text())
    if not (data["solver_success"] and data["fixed"] and data["requested_q"]==obj.q
            and data["peak"]==obj.cfg["delta"] and data["turn_caps"]==list(obj.cfg["turn_caps"])
            and digest(path/"physical.npz")==data["quintic_sha256"]
            and digest(path/"state.npz")==data["raw_sha256"] and data["modes"]<=obj.M):
        raise ValueError("Secant seeds must be complete fields on the frozen physical shoulder")
    with np.load(path/"physical.npz") as z:
        start,end=z["s"][[0,-1]]
        if start!=s[0] or abs(end-s[-1])>2e-14:
            raise ValueError("The secant seed has a different meridian")
        at=np.clip(s,start,end)
        y=PPoly.construct_fast(z["coeff"],z["s"],axis=1)(at)
        p=z["p"].copy(); p[1:]*=z["pscale"]/obj.pscale[:len(p)-1]
        h=z["H"]
    return y,p,h


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("source","packet","out"):
        p.add_argument("--"+key,type=Path,required=True)
    mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--tail",type=Path)
    mode.add_argument("--design-field",type=Path)
    p.add_argument("--design-geometry",type=Path)
    p.add_argument("--design-history",type=Path)
    p.add_argument("--paged-storage",type=Path)
    p.add_argument("--warm-stride",type=int,default=1,
                   help="Subsample only the warm mesh and retain all physical meridian and chart transitions.")
    p.add_argument("--warm-only",action="store_true",help="Compute original-equation residuals for the initial field and exit.")
    p.add_argument("--steps",type=int,default=2)
    p.add_argument("--tol",type=float,default=2e-7)
    p.add_argument("--max-nodes",type=int,default=2600)
    p.add_argument("--secant",nargs=2,type=Path,metavar=("LOW_BASE","LOW_MOVED"),
                   help="Predict the full initial iterate with two accepted lower-order physical fields.")
    a=p.parse_args()
    if a.tail:
        tail=read_tail(a.tail)
        specification=a.tail
    else:
        if not a.design_geometry or not a.design_history:
            p.error("--design-field requires --design-geometry and --design-history")
        tail=read_design(a.design_field,a.design_geometry,a.design_history)
        specification=a.design_field
    meta=json.loads((a.packet/"summary.json").read_text())
    if not (meta["fixed"] and meta["solver_success"] and meta["modes"]==len(tail["physical_H"])
            and digest(a.packet/"state.npz")==meta["raw_sha256"]
            and digest(a.packet/"physical.npz")==meta["quintic_sha256"] and a.steps>=1):
        raise ValueError("Require an accepted equal-frequency physical shoulder seed")
    a.out.mkdir(parents=True,exist_ok=False)
    with np.load(a.packet/"physical.npz") as z:
        initial=z["H"]
    target=tail["physical_H"]
    if len(target)>24:
        install(a.out/"regular-port-48.json")
    if a.warm_stride < 1:
        p.error("--warm-stride must be positive")
    if a.warm_stride > 1 or a.secant:
        native_warm = solve.warm
        def warm(cls,port,obj,previous):
            x,y,p=native_warm(cls,port,obj,previous)
            f=obj.flow(p[0])
            s=obj.chart(x,p[0])[0]
            breaks=np.r_[f.breaks,f.spline.x*f.end,.75*f.end,.04]
            pin=[int(np.argmin(abs(s-v))) for v in breaks]
            keep=np.unique(np.r_[np.arange(0,len(x),a.warm_stride),len(x)-1,pin])
            x,y,s=x[keep],y[:,keep],s[keep]
            if a.secant and previous==a.packet:
                y0,p0,h0=prediction(a.secant[0],obj,s)
                y1,p1,h1=prediction(a.secant[1],obj,s)
                m=len(p0)
                dh=h1-h0
                weight=float((height[:m]-initial[:m])@dh/(dh@dh))
                if not np.isfinite(weight) or p0.shape!=p1.shape or abs(weight)>2:
                    raise ValueError("Invalid continuation secant")
                rows=np.r_[0:m+1,obj.M+1:obj.M+1+m,obj.iz:obj.iz+m]
                y[rows]+=weight*(y1-y0)
                p[:m]+=weight*(p1-p0)
                y+=(obj.initial(p)-y[:,0])[:,None]*np.maximum(1-x/.12,0)[None,:]**3
                ramp=np.clip((x-.8)/.2,0,1)
                ramp=ramp**3*(10+ramp*(-15+6*ramp))
                terminal=-height/obj.q-y[obj.iz:,-1]
                y[obj.iz:]+=terminal[:,None]*ramp
                print("DIRICHLET-SECANT",weight,m,float(max(abs(terminal))),flush=True)
            return x,y,p
        solve.warm=warm
    if a.warm_only:
        from scipy.integrate import _bvp
        def probe(fun,bc,x,y,p,**kwargs):
            def bounded(s,v,control):
                return np.column_stack([fun(s[i:i+16],v[:,i:i+16],control) for i in range(0,len(s),16)])
            h=np.diff(x)
            residual,mid,rhs,rhs_mid=_bvp.collocation_fun(bounded,y,p,x,h)
            spline=_bvp.create_spline(y,rhs,x,h)
            rms=_bvp.estimate_rms_residuals(bounded,spline,x,h,p,1.5*residual/h,rhs_mid)
            data=dict(scope="Unevolved initial field on the complete physical equations",nodes=len(x),
                      rms=float(max(rms)),bc=float(max(abs(bc(y[:,0],y[:,-1],p)))),
                      jacobian_rows=int(np.size(y)+len(p)),height=height.tolist())
            write(a.out/"initial.json",data)
            print(json.dumps(data),flush=True)
            raise SystemExit(0)
        solve.solve_bvp=probe
    if a.paged_storage:
        import paged_collocation
        native=solve.solve_bvp
        def paged(fun,bc,x,y,p,**options):
            undo=paged_collocation.install(a.paged_storage,stage.with_suffix(".pending.npz"),
                                            digest(prior/"state.npz"),a.tol,one_factor_at_a_time=True)
            def blocked(s,y,p):
                return np.column_stack([fun(s[j:j+16],y[:,j:j+16],p) for j in range(0,len(s),16)])
            try:
                return native(blocked,bc,x,y,p,**options)
            finally:
                undo()
        solve.solve_bvp=paged
    prior=a.packet
    for index in range(1,a.steps+1):
        stage=a.out/f"dirichlet-{index:03d}"
        height=target if index==a.steps else initial+(target-initial)*(index/a.steps)
        options=SimpleNamespace(source=a.source,out=stage,fixed=True,freeze=a.packet,
                                restart=prior,q=meta["requested_q"],modes=meta["modes"],
                                turn_caps=meta["turn_caps"],linear_peak=meta["peak"],
                                tol=a.tol,max_nodes=a.max_nodes)
        obj,physical,ret=solve.run(options,regular_joint.provider,lambda obj:attach(obj,height))
        slope,second=physical_jets(obj,physical)
        actual=np.asarray(ret["H"])
        readback=float(np.max(abs(actual-height)))
        if readback>max(1e-14,.01*a.tol*max(obj.bcweights)):
            raise ArithmeticError("Original physical Dirichlet boundary was not reproduced")
        ret.update(terminal_kind="prescribed-physical-Dirichlet-height",shoulder_only=True,
                   imposed_height=height.tolist(),physical_height_error=readback,
                   physical_slope=slope.tolist(),physical_second=second.tolist(),
                   specification_sha256=digest(specification),annular_metric=tail["metric"].item(),
                   verified_deep_reference=a.tail is not None,
                   scope="Standalone full nonlinear shoulder at a prescribed physical height on its frozen meridian.")
        write(stage/"summary.json",ret)
        prior=stage
    response=dict(source_shoulder=ret["raw_sha256"],source_physical=ret["quintic_sha256"],
                  source_tail=digest(specification),same_requested_material_height=True,physical_height_error=readback,
                  slope_difference=(slope-tail["slope"]).tolist(),second_difference=(second-tail["second"]).tolist(),
                  nonconstant_first_max=float(max(abs(slope[1:]-tail["slope"][1:]))),
                  nonconstant_second_max=float(max(abs(second[1:]-tail["second"][1:]))),
                  mean_slope_difference=float(slope[0]-tail["slope"][0]),
                  mean_second_difference=float(second[0]-tail["second"][0]),
                  q=ret["actual_primary"],support_gap=ret["axis_support_gap"],rms=ret["rms"],
                  verified_deep_reference=a.tail is not None,
                  scope=("Full frozen shoulder and the actual coupled annulus/deep response at the same requested physical height."
                         if a.tail else "Full frozen shoulder at the physical height of an accepted annular design; deep response needs separate confirmation."))
    write(a.out/("shared-height.json" if a.tail else "design-height.json"),response)
    print(json.dumps(response),flush=True)


if __name__=="__main__":
    main()
