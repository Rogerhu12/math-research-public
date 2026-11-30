"""Freeze the same physical support gap, meridian, complete window and disk on angular refinement."""
import argparse
from functools import partial
import json
from pathlib import Path
import sys

import numpy as np
import broad_protected as broad
import broad_transport as warm
from plateau_profile import PlateauTurns
from solve import digest,write
from steep_joint import step,disk_port


def read(path):return json.loads((path/"summary.json").read_text())


def more_modes(number):
    port,path=disk_port(broad.DISK)
    if number<=len(port["modes"]):return port,path
    D=broad.DISK.linear_slopes(number);modes=list(range(2,2*number+1,2))
    if np.max(abs(np.asarray(D[:24])-np.asarray(port["linearSlope"])))>2e-9:
        raise ValueError("The restored full disk linear map changed its represented low modes")
    return dict(port,linearSlope=D,modes=modes,parameters=dict(port["parameters"],D=D,modes=modes)),path


def run(a):
    design=read(a.freeze);r=read(a.restart)
    if (not design["solver_success"] or design["true_inlet_lift"]!=1. or design["cap_metric_sha256"]!=broad.DISK.sha256
        or not r["solver_success"] or r["protection_homotopy"]<design["protection_homotopy"]):
        raise ValueError("A full-lift accepted shoulder and disk at the same protection parameter are required")
    lam=getattr(a,"target_lambda",None)
    lam=r["protection_homotopy"] if lam is None else float(lam)
    if not r["protection_homotopy"]<=lam<=1.:raise ValueError("Target protection must progress on the original metric")
    if lam!=1 and not a.interior_test:raise ValueError("Only exact full protection may enter a completion refinement")
    g=design["intermediate_cone_angle"];eta=design["support_gap_lambda_derivative"];width=design.get("broad_outer_transition",.65)
    gap=design.get("physical_gap_control",design["axis_support_gap"])
    for row in (r,design):
        if (row["turn_caps"]!=design["turn_caps"] or row["intermediate_cone_angle"]!=g or
            row["support_gap_lambda_derivative"]!=eta or row.get("broad_outer_transition",.65)!=width):
            raise ValueError("A frozen physical input changed")
    if r.get("frozen_core_gap",gap)!=gap or r["peak"]!=design["peak"]:
        raise ValueError("The restart no longer has the frozen support gap or meridian")
    if r["material_halfwidth"]!=design["material_halfwidth"] or r["target_curvature"]!=design["target_curvature"]:
        raise ValueError("The accurate physical circular window changed during fixed-parameter refinement")
    broad.HALFWIDTH=design["material_halfwidth"];broad.K=design["target_curvature"]
    broad.GROWTH,broad.TRANSITION=eta,width
    if "complement_core_anchor" in design:
        from broad_complement_basis import install as use_local
        if r.get("complement_core_anchor")!=design["complement_core_anchor"]:raise ValueError("Different material anchor")
        use_local(design["complement_core_anchor"])
    class ActualTurns(PlateauTurns):intermediate_angle=g
    a.q=design["requested_q"];a.lam=lam;a.previous=None;a.variant="r052"
    if getattr(a,"direction",None) is not None:
        from frozen_protection import install_predictor
        install_predictor(a)
    else:warm.install(a)
    if getattr(a,"polish",False):
        from physical_newton_warm import install as use_polish
        use_polish(a)
    def target(q,lam):return gap
    def core_at(v,mu,controls):
        attach=broad.install(v,mu,controls,fixed_gap=gap)
        def install(obj):
            if getattr(a,"balanced",False):
                j=np.arange(2,obj.M+1);obj.pscale=obj.q/(4*j*j-1.)
                obj._core_key=None
            attach(obj)
        return install
    step(a,disk=broad.DISK,port_provider=partial(more_modes,max(a.modes,r["modes"])),profile=ActualTurns,
         control=tuple(design["turn_caps"]),profile_source=broad.PROFILE,
         core_builder=core_at,gap_target=target,keep_reference=True)
    row=read(a.out)
    if (row["fixed"] is not True or row["support_gap_q_derivative"]!=0. or row["frozen_core_gap"]!=gap
        or row["peak"]!=design["peak"] or abs(row["axis_support_gap"]-gap)>2e-11):
        raise ValueError("The complete prescribed physical gap refinement failed its readback")
    row.update(frozen_gap_design_field_sha256=design["raw_sha256"],frozen_gap_entry_sha256=digest(__file__),
               full_protection_refinement=(lam==1.),parameter_normalization=("physical-curvature" if getattr(a,"balanced",False) else "native"))
    write(a.out/"summary.json",row)
    print(json.dumps(dict(fixed_gap_return=True,lambda_core=lam,physical_constant_target=gap,
                          actual_gap=row["axis_support_gap"],solved_inner_parameter=row["actual_primary"],
                          physical_profile=row["peak"],metric=row["audit"]["metric_l1"],raw=row["raw_sha256"])),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","freeze","restart","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--modes",type=int,required=True);p.add_argument("--tol",type=float,required=True)
    p.add_argument("--interior-test",action="store_true");run(p.parse_args())
