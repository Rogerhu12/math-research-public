"""Solve the frozen native shoulder with the actual regular-disk DN at each Newton boundary call."""
import argparse
import json
import math
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from polar_shoulder import METRIC_SHA as SHOULDER_METRIC, provider
from solve import HERE, digest, run, write

CAP = HERE.parents[1]/"resume_605683e0/q20"
sys.path.insert(0,str(CAP))
from regular_cap_map import RegularCapDN
from regular_cap_darboux import METRIC, R, W


class Boundary:
    def __init__(self,obj,cap_modes,radial,allow_design=False,disk=None):
        radius,slope=(R,W) if disk is None else (disk.radius,disk.slope)
        if (not obj.fixed and not allow_design) or obj.bridge.sigma!=-1 or obj.port["cut"]["radius"]!=radius or obj.port["cut"]["backgroundSlope"]!=slope:
            raise ValueError("The nonlinear disk needs the frozen outward-oriented shoulder and identical rim metric")
        self.cap=(RegularCapDN if disk is None else disk.solver)(cap_modes,radial,obj.M)
        self.obj=obj
        self.scale=math.sqrt(1+slope*slope)
        self.key=None
        self.response=None
        self.calls=0
        native_jac=obj.bc_jac
        obj.terminal=self.terminal

        def bc_jac(ya,yb,p):
            h=-obj.q*yb[obj.iz:]
            actual=self.evaluate(h,True)
            obj.Dmatrix=np.asarray(actual["slope_jacobian"],dtype=float)[:obj.M]
            A,B,P=native_jac(ya,yb,p)
            if not obj.fixed:
                h0=2e-7
                v=p.copy();v[0]+=h0
                w=p.copy();w[0]-=h0
                P[obj.n:,0]=(self.terminal(yb,v)-self.terminal(yb,w))/(2*h0)
                obj.flow(p[0])
            return A,B,P
        obj.bc_jac=bc_jac

    def evaluate(self,h,jac):
        h=np.asarray(h,dtype=float)
        key=h.tobytes()
        if key==self.key and (not jac or "slope_jacobian" in self.response):
            return self.response
        try:
            out=self.cap(h,jacobian=jac)
        except (RuntimeError,np.linalg.LinAlgError) as err:
            raise FloatingPointError("Nonlinear cap boundary trial outside Newton domain: "+str(err)) from err
        if not (out["minimum_A"]>0 and out["min_horizontal_discriminant"]>0 and out["projected_residual"]<3.1e-13):
            raise FloatingPointError("Nonlinear cap did not return an admissible solved state")
        self.key,self.response=key,out
        self.calls+=1
        return out

    def terminal(self,y,p):
        obj=self.obj
        h=-obj.q*y[obj.iz:]
        out=self.evaluate(h,False)
        f=obj.flow(p[0])
        dy=f.fun(np.array([f.end]),y.astype(np.longdouble)[:,None],p)[:,0]
        return np.asarray((obj.q*dy[obj.iz:]-np.asarray(out["slope"][:obj.M])/self.scale)/obj.bcweights,float)


def solve_step(a,core_adapter=None,design=False,disk=None,port_provider=None):
    if (disk is None)!=(port_provider is None):
        raise ValueError("A new physical disk requires its associated full shoulder port")
    feed=provider if port_provider is None else port_provider
    metric=METRIC if disk is None else disk.sha256
    shoulder=SHOULDER_METRIC if disk is None else feed()[0]["parameters"]["full_config_sha256"]
    config=CAP/"regular_cap_config.json" if disk is None else disk.config_path
    if digest(config)!=metric:
        raise ValueError("Canonical regular disk metric has changed")
    a.fixed=not design
    if a.fixed:
        recorded=json.loads((a.freeze/"summary.json").read_text())
        if recorded["config_sha256"]!=shoulder or not recorded["solver_success"]:
            raise ValueError("The frozen complete shoulder was designed for another disk")
        a.turn_caps=recorded["turn_caps"]
        a.linear_peak=recorded["peak"]
        a.q=recorded["requested_q"]
    owners=[]
    def install(obj):
        if core_adapter is not None:
            core_adapter(obj)
        owners.append(Boundary(obj,a.cap_modes,a.radial,allow_design=design,disk=disk))
    obj,physical,meta=run(a,feed,install)
    root=owners[0]
    with np.load(a.out/"physical.npz",allow_pickle=False) as z:
        h=z["H"]
    response=root.evaluate(h,True)
    slope=np.asarray(response["slope"])
    second=np.asarray(response["second"])
    e=physical.x[-1]
    prefix_slope=obj.q*root.scale*physical.sol(e,1)[obj.iz:]
    prefix_second=-obj.q*root.scale**2*physical.sol(e,2)[obj.iz:]
    first_gap=float(np.max(abs(prefix_slope-slope[:obj.M])))
    second_gap=float(np.max(abs(prefix_second-second[:obj.M])))
    if first_gap>max(5e-12,2*root.scale*.01*a.tol*float(max(obj.bcweights))):
        raise ValueError("Independent quintic projected first-jet return missed the original boundary gate")
    np.savez_compressed(a.out/"cap-field.npz",b=root.cap.b,H=root.cap.H,
                        metric=metric,scale=1.,cut=digest(a.out/"physical.npz"))
    response.update(shoulder_first_modes=prefix_slope.tolist(),shoulder_second_modes=prefix_second.tolist(),
                    all_represented_first_gap=first_gap,all_represented_second_gap=second_gap,
                    native_response_calls=root.calls,shoulder_metric_sha256=shoulder,
                    projected_shoulder_modes=obj.M,cap_angular_modes=a.cap_modes,cap_radial_degree=a.radial,
                    cap_slope_unmatched_high_modes=slope[obj.M:].tolist(),cap_second_unmatched_high_modes=second[obj.M:].tolist(),
                    cap_field_sha256=digest(a.out/"cap-field.npz"),shoulder_field_sha256=meta["raw_sha256"])
    write(a.out/"response.json",response)
    meta.update(terminal_kind="actual-nonlinear-regular-polar-disk",cap_response_sha256=digest(a.out/"response.json"),
                cap_metric_sha256=metric,cap_solver_sha256=digest(CAP/"regular_cap_map.py"),
                cap_darboux_sha256=digest(CAP/"regular_cap_darboux.py"),boundary_source_sha256=digest(__file__),
                shoulder_metric_frozen_in_stage=not design,
                scope="Physical meridian and regular cap recorded. All represented nonzero first-height modes are solved in the actual nonlinear map. Full Cartesian and mean two-jet matching, refinement and global geometric gates require independent tests.")
    if response["metric_sha256"]!=metric or response["background_slope"]!=obj.port["cut"]["backgroundSlope"]:
        raise ValueError("The actual nonlinear response belongs to a different disk")
    if disk is not None:
        meta.update(disk_factory_sha256=digest(CAP/"regular_cap_factory.py"),disk_config_sha256=digest(disk.config_path),
                    physical_cut_radius=disk.radius,physical_cut_slope=disk.slope,linear_slopes=feed()[0]["linearSlope"])
    write(a.out/"summary.json",meta)
    (a.out/"accepted-ready").write_text(meta["raw_sha256"]+"\n")
    print(json.dumps(dict(event="nonlinear_disk_joint",q=meta["actual_primary"],modes=obj.M,cap_modes=a.cap_modes,
          cap_radial_degree=a.radial,first_gap=first_gap,second_gap=second_gap,peak=meta["peak"],gap=meta["axis_support_gap"],
          cap_defect=response["full_darboux_grid_max"],cap_A=response["minimum_A"],mean_slope=response["mean_total_outward_slope"],
          prefix_metric=meta["audit"]["metric_l1"],field=meta["raw_sha256"])),flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ["source","out","initial"]:
        p.add_argument("--"+key,type=Path,required=True)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    meta=json.loads((a.initial/"summary.json").read_text())
    prior=a.initial
    m=meta["modes"]
    steps=[(m,24,12,4e-6),(m,32,16,2e-7),(m+1,32,16,2e-7),(m+2,40,20,2e-7),(m+4,48,24,1e-7)]
    for i,(m,cap_m,rad,tol) in enumerate(steps,1):
        dest=a.out/f"step-{i:03d}"
        solve_step(SimpleNamespace(source=a.source,out=dest,freeze=a.initial,restart=prior,modes=m,
                                   cap_modes=cap_m,radial=rad,tol=tol,max_nodes=3200))
        prior=dest


if __name__=="__main__":
    main()
