"""Reopen four physical placement variables on the actual gentle07 cap assembly.

Warm-start from the verified 24/14 coefficients of the earlier complete-germ
bridge. The enlarged cap box has a separate continuous proof. The metric is
designed anew, frozen once, and then held fixed at higher resolutions.
"""
import argparse
import json
import importlib.util
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
HERE=Path(__file__).resolve().parent


def module(name):
    s=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(s);s.loader.exec_module(obj)
    return obj


gentle=module("3f95_short_arc_gentle_r349")
prev=module("3f95_short_arc_gentle_fixed_continue")
placed,proj,design,arc,reg,metric=gentle.placed,gentle.proj,gentle.design,gentle.arc,gentle.reg,gentle.metric


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("manifest","data","early","cap-box","from-work","out"):
        p.add_argument("--"+arg,type=Path,required=True)
    p.add_argument("--allow-new-warm",action="store_true",help="Reevaluate a different local complete-germ prefreeze when historical bytes differ")
    p.add_argument("--design-steps",type=int,default=60)
    p.add_argument("--fixed-steps",type=int,default=36)
    p.add_argument("--peak-steps",type=int,default=20)
    p.add_argument("--top",type=int,default=3)
    o=p.parse_args()
    if min(o.design_steps,o.fixed_steps,o.top)<1 or o.peak_steps<0:raise ValueError("Positive search counts required")
    sha=arc.hashfile
    capdata=json.loads(o.cap_box.read_text())
    if (capdata["schema"]!="actual-R349-complete-lower-placement-and-later-cut-box-v1"
       or capdata["earlier_source_receipt"]!=sha(o.early) or not capdata["actual_r349_r354_retained"]
       or capdata["certificate_sha"]!=sha(HERE/"3f95_short_r349_lower_placements.cjs")):
        raise ValueError("Different whole physical receiving-cap certificate")
    port=gentle.GentlePorts(o.manifest,o.data)
    if port.analytic["case"]!="gentle07":raise ValueError("Use the actual complete gentle07 physical donor")
    if port.raw.src.common_start/port.raw.src.metric.lam<=capdata["cut_interval"][1]:
        raise ValueError("Receiving depth beyond the native pre-common chart")
    choices=list(o.from_work.rglob("fixed-target.npz"))
    matches=[q for q in choices if sha(q)==prev.FIXED]
    if len(matches)==1:packet=matches[0]
    elif o.allow_new_warm and len(choices)==1:packet=choices[0]
    else:raise ValueError("Provide one applicable literal warm precursor")
    with np.load(packet,allow_pickle=False) as f:
        d=tuple(map(float,f["physical"]));rotation=int(f["rotation"])
        prior=tuple(map(int,f["space"]));x=f["x"].copy()
        warm_target=str(f["target_sha"]);warm_grid=f["t"].copy();warm_g=f["g"].copy()
        if prior!=(24,14) or str(f["donor"])!=port.payload_sha:
            raise ValueError("The saved warm state belongs to another complete donor")
    historical=sha(packet)==prev.FIXED and warm_target==prev.TARGET and rotation==1 and port.payload_sha==prev.DONOR
    if not historical and not o.allow_new_warm:raise ValueError("The warm state is a different historical branch")
    ports=reg.registered(port,rotation)
    recovered=metric.target(design,ports,d,warm_grid,prior,x)
    if not np.array_equal(warm_g,recovered):raise ValueError("The actual prior complete-germ metric was not reproduced")
    cap=dict(retained_norm_upper=capdata["norm_upper"],retained_mixed_upper=capdata["mixed_upper"],
        retained_W_lower=capdata["new_W_lower"],retained_z_lower=capdata["new_z_lower"],
        retained_arm_height_gap=capdata["new_z_lower"]-.463,retained_original_K=capdata["max_intrinsic_curvature"],
        complete_retained_proof=True,cap_norm_gate=True)
    box=dict(lower=[capdata["lambda"][0],capdata["height"][0]],upper=[capdata["lambda"][1],capdata["height"][1]],
        cut_interval=capdata["cut_interval"],length_interval=[.22,.78],cap=cap)
    proj.D=d
    common=proj.common_grid(ports)
    placed.WIDTH=placed.mod("3f95_short_arc_length_column")
    derivative=gentle.cut_column.right_cut_derivative
    o.out.mkdir(parents=True,exist_ok=False)
    proj.emit("four_variable_complete_gentle_inlet",old_metric=warm_target,warm_sha=sha(packet),historical_warm_match=historical,
        warm_coefficients=design.arrsha(x),cap_certificate=sha(o.cap_box),box=box,
        selected=d,real_native_columns=placed.native_checks(ports,d,prior,x,derivative))
    for space in ((24,14),(48,22)):
        if space!=prior:x=design.transfer(x,prior,space)
        x,d,row=placed.runlevel(ports,d,box,space,x,o.out/("new-design-"+str(space[0])),
                               common,rotation,o.design_steps,o.top,derivative)
        prior=space
    proj.D=d
    final=proj.common_grid(ports)
    common=(np.union1d(common[0],final[0]),common[1])
    old=design.target_frozen
    audit=metric.audit(design,ports,d,prior,x,old)
    proj.emit("new_complete_germ_definition",**audit)
    design.target_frozen=lambda *args:metric.target(design,*args)
    prior_id=proj.metric_id
    proj.metric_id=lambda *args:proj.identity(dict(original=prior_id(*args),registration=rotation,
        donor_generator=port.analytic["producer_sha"],gentle_source=sha(HERE/"3f95_short_arc_gentle_r349.py"),
        new_design_source=sha(Path(__file__)),germ_source=sha(HERE/"3f95_short_r349_c2_metric.py"),
        cap_proof_source=capdata["certificate_sha"],definition=metric.DEFINITION,
        physical_width=metric.WIDTH,inner_fraction=metric.INNER))
    frozen=(prior,x.copy())
    target=proj.metric_id(ports,*frozen,"frozen")
    g=design.target_frozen(ports,d,common[0],*frozen)
    packet=design.save_field(o.out,"new-fixed-metric",x=x,space=prior,physical=d,rotation=rotation,
                             donor=ports.payload_sha,target_sha=target,t=common[0],g=g)
    proj.emit("four_parameter_freeze",target=target,file_sha=packet["sha"],actual_d=d,
        preceding_design_field=row["field_sha"],common_metric=design.arrsha(g),common_grid=proj.grid_sha(*common))
    cap=dict(cap,L=d[3])
    for space in ((48,22),(96,30)):
        warm=x.copy() if prior==space else design.transfer(x,prior,space)
        f=proj.Stage(ports,cap,space,o.out/("fixed-"+str(space[0])),common,frozen)
        x,row=f.run(warm,o.fixed_steps,o.top)
        if row["target_sha"]!=target or row["common_target_sha"]!=design.arrsha(g):
            raise ArithmeticError("The new frozen metric changed")
        proj.emit("four_parameter_fixed_level",target=target,selected=row,
                  two_jets=proj.seam(ports,space,x,common[1]))
        prior=space
    if o.peak_steps:
        mm=module("3f95_short_arc_frozen_spectral")
        f=proj.Stage(ports,cap,prior,o.out/"fixed-signed-spectrum-96",common,frozen)
        y,row=mm.refine(proj,f,x,o.peak_steps,o.top)
        if row["target_sha"]!=target or row["common_target_sha"]!=design.arrsha(g):
            raise ArithmeticError("The signed spectrum used another metric")
        proj.emit("four_parameter_fixed_spectrum",target=target,selected=row,
                  two_jets=proj.seam(ports,prior,y,common[1]))


if __name__=="__main__":
    main()
