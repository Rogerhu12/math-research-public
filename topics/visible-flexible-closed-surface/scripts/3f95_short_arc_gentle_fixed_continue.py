"""Continue the literal gentle07 complete-germ bridge without changing its target.

Run after the baseline job has saved fixed-target.npz and the original 96/30
candidate in the same local job. Read the historical producer from its frozen
source directory, then apply only the new fixed-target optimizers to its field.
"""
import argparse
import json
import os
import importlib.util
from pathlib import Path
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[k]="1"
import numpy as np

HERE=Path(__file__).resolve().parent
TARGET="fa53fad3814d069db2ab1962fa54edce2286074515e2aed889140bbdf4afa849"
FIXED="f21a11432436c7017060748ee0580f226982e2c75ec87681d84e68a1b95c5a84"
FIELD="0a7b2abb95ef98e45ab0e13bc1d2ee358b81ae3638e3e1d06626b6e79ebb7e99"
COEF="b25592a0a0696b91b366f5fe96f115203cae9043a674ad617b28c2d513663328"
COMMON="9cefbcfbaa1f35a8b952ed44d45c45e00ffebb0d585f2f6e141405725ea8db76"
DONOR="054da88080ab7476dd41c66f79a1daef557549729fbed2e828a295a6dc4e5d93"


def load(path):
    s=importlib.util.spec_from_file_location(path.stem,path)
    obj=importlib.util.module_from_spec(s)
    s.loader.exec_module(obj)
    return obj


def selected_field(directory,space,target):
    states=[json.loads(line) for line in (directory/"steps.jsonl").read_text().splitlines()]
    if not states or any(r["target_sha"]!=target or tuple(r["space"])!=space for r in states):
        raise ValueError("A saved level does not use the actual frozen target")
    feasible=[r for r in states if r["feasible"]]
    if not feasible:raise ValueError("No accepted feasible frozen state")
    record=min(feasible,key=lambda r:r["common"]["gram"])
    return directory/("step-%03d.npz"%record["step"]),record


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("baseline-scripts","from-work","out","early","data"):
        p.add_argument("--"+arg,type=Path,required=True)
    p.add_argument("--manifest",type=Path,action="append",required=True)
    p.add_argument("--refined-manifest",type=Path,
        help="Use a genuinely finer whole position donor while the old anchor field still defines every g value")
    p.add_argument("--allow-new-target",action="store_true",
        help="If exact historical reproduction differs, bind an independent replay target and both its actual ancestors")
    p.add_argument("--peak-steps",type=int,default=24)
    p.add_argument("--nested-steps",type=int,default=18)
    p.add_argument("--nested-peak-steps",type=int,default=12)
    p.add_argument("--top",type=int,default=3)
    o=p.parse_args()
    if min(o.top,o.peak_steps)<1 or min(o.nested_peak_steps,o.nested_steps)<0:raise ValueError("Positive solve parameters")
    old=o.baseline_scripts
    entry=old/"3f95_short_arc_gentle_r349.py"
    core=load(entry)
    proj,arc,design,reg,placed,metric=core.proj,core.arc,core.design,core.reg,core.placed,core.metric
    sha=arc.hashfile
    choices=list(o.from_work.rglob("fixed-target.npz"))
    exact=[q for q in choices if sha(q)==FIXED]
    if len(exact)==1:packet=exact[0]
    elif o.allow_new_target and len(choices)==1:packet=choices[0]
    else:raise ValueError(("Need one preserved applicable fixed metric",choices))
    previous=packet.parent
    with np.load(packet,allow_pickle=False) as f:
        d=tuple(map(float,f["physical"]))
        rotation=int(f["rotation"])
        frozen=tuple(map(int,f["space"])),f["x"].copy()
        stored_g=f["g"].copy()
        archived_t=f["t"].copy()
        target,donor=str(f["target_sha"]),str(f["donor"])
    candidates=[q for q in o.manifest if json.loads(q.read_text())["payload_sha256"]==donor]
    if len(candidates)!=1:raise ValueError("Need the complete donor selected by the actual replay")
    port=core.GentlePorts(candidates[0],o.data)
    if port.payload_sha!=donor:raise ValueError("Different complete replay donor")
    screenfile=previous/(port.analytic["case"]+"-screen.json")
    screen=json.loads(screenfile.read_text())
    if screen["early_sha"]!=sha(o.early) or screen["donor_sha"]!=donor or screen["source_sha"]!=sha(entry):
        raise ValueError("Screen differs from the actual physical generator, donor or retained cap used here")
    # Elapsed seconds in the cap report may change on a byte-identical physical replay.
    _,box=placed.choose(screen,reg.cut_data(port,o.early),None,None,True)
    ports=reg.registered(port,rotation)
    cap=dict(box["cap"],L=d[3])
    proj.D=d
    common=proj.common_grid(ports)
    design.target_frozen=lambda *args:metric.target(design,*args)
    basic=proj.metric_id
    proj.metric_id=lambda *args:proj.identity(dict(original=basic(*args),phase=rotation,
        generator=port.analytic["producer_sha"],adapter=sha(entry),complete_germs=metric.DEFINITION,
        physical_width=metric.WIDTH,inner_fraction=metric.INNER,germ_source=sha(old/"3f95_short_r349_c2_metric.py"),
        registration=sha(old/"3f95_short_arc_registrations.py")))
    g=design.target_frozen(ports,d,common[0],*frozen)
    actual_common=design.arrsha(g)
    if (proj.metric_id(ports,*frozen,"frozen")!=target or not np.array_equal(archived_t,common[0])
            or not np.array_equal(stored_g,g)):
        raise ArithmeticError("Could not reconstruct every byte of the actual frozen common-grid metric")
    o.out.mkdir(parents=True,exist_ok=False)
    actual=[]
    for space in ((48,22),(96,30)):
        field,rec=selected_field(previous/("frozen-"+str(space[0])),space,target)
        field_sha=sha(field)
        if field_sha!=rec["field_sha"] or rec["common_target_sha"]!=actual_common:
            raise ValueError("A selected archive or its metric differs from its actual history")
        with np.load(field,allow_pickle=False) as f:
            x=f["x"].copy()
            if (tuple(f["space"])!=space or str(f["target_sha"])!=target or str(f["donor_sha"])!=donor
                    or not np.array_equal(f["physical"],d) or design.arrsha(x)!=rec["coefficient_sha"]):
                raise ValueError("The selected physical coefficient vector differs from its saved provenance")
        check=proj.Stage(ports,cap,space,o.out/("reobserve-"+str(space[0])),common,frozen)
        if check.train_grid!=rec["training_grid"] or check.common_grid!=rec["common_grid"] or design.arrsha(check.fixed[0])!=rec["training_target_sha"]:
            raise ArithmeticError("The independent recovered observer changed")
        obs=[proj.compact(design.observe(m,x,q,cap)) for m,q in zip((check.train,check.common),check.fixed)]
        for ref,live in zip((rec["training"],rec["common"]),obs):
            if any(abs(float(ref[k])-float(live[k]))>3e-12*(1+abs(float(ref[k]))) for k in live):
                raise ArithmeticError("The actual physical archived observations could not be reproduced")
        actual.append(dict(space=space,field_sha=field_sha,coefficient_sha=rec["coefficient_sha"],step=rec["step"],observations=obs))
    history=(target==TARGET and donor==DONOR and sha(packet)==FIXED and actual_common==COMMON
       and actual[0]["field_sha"]=="bb74ad5c87213bbe3c4cd5d3242dae4076c2c53010e9df5f450315e312b9524b"
       and actual[1]["field_sha"]==FIELD and actual[1]["coefficient_sha"]==COEF)
    if not history and not o.allow_new_target:
        raise ArithmeticError("The recovered physical history differs from the original fa53 packet")
    branch="original-byte-identified-history" if history else "independent-current-replay"
    opt=load(HERE/"3f95_short_arc_frozen_spectral.py")
    nested=load(HERE/"3f95_short_arc_nested_level.py")
    oldload=proj.module
    proj.module=lambda name:opt if name=="3f95_short_arc_frozen_spectral" else oldload(name)
    proj.emit("recovered_gentle_actual",branch=branch,historical_match=history,
        target=target,target_packet=sha(packet),donor=donor,actual_48_and_96=actual,common=actual_common,
        physical=d,cap=cap,origin=sha(entry),minimax=sha(HERE/"3f95_short_arc_frozen_spectral.py"),
        nested=sha(HERE/"3f95_short_arc_nested_level.py"),signed_jacobian=opt.self_test())
    if o.refined_manifest:
        refined=core.GentlePorts(o.refined_manifest,o.data)
        left,right=port.analytic,refined.analytic
        same=("case","physical_end","exact_ramp_fpp","input_blob","physical_start","ramp","amplitude","axis","mask")
        if any(left[k]!=right[k] for k in same) or any(right[k]<=left[k] for k in ("N","M","per")):
            raise ValueError("The second complete donor must refine all grids of the same physical material profile")
        if refined.payload_sha==donor:raise ValueError("The spatial donor was not refined")
        coarse_ports=ports
        ports=reg.registered(refined,rotation)
        # The physical Field below uses every new native coefficient. The
        # entire rotational metric uses the OLD frozen field at every query.
        old_id=proj.metric_id
        proj.metric_id=lambda _spatial,*args:old_id(coarse_ports,*args)
        design.target_frozen=lambda _spatial,*args:metric.target(design,coarse_ports,*args)
        replacement=proj.Stage(ports,cap,(96,30),o.out/"native-refinement-inlet",common,frozen)
        if (replacement.common_grid!=proj.grid_sha(*common)
                or design.arrsha(replacement.fixed[1])!=actual_common or proj.metric_id(ports,*frozen,"frozen")!=target):
            raise ArithmeticError("Whole physical refinement changed the fixed anchor metric")
        observations=[design.observe(m,x,q,cap) for m,q in zip((replacement.train,replacement.common),replacement.fixed)]
        u=common[1];coarse_j=coarse_ports.left(u);fine_j=ports.left(u)
        delta={str(k):float(np.linalg.norm(fine_j[k]-coarse_j[k],axis=1).max()) for k in arc.api.KEYS}
        proj.emit("whole_physical_donor_refinement",branch=branch,target=target,common_g=actual_common,
            metric_source_donor=donor,spatial_donor=refined.payload_sha,prior_resolution=[left[k] for k in ("N","M","per")],
            new_resolution=[right[k] for k in ("N","M","per")],actual_changed_inlet_six=delta,
            old_96=actual[1]["observations"],new_96_warm=[proj.compact(a) for a in observations],
            new_physical_seams=proj.seam(ports,(96,30),x,common[1]))
        if not all(proj.geo.sample_feasible(a) for a in observations):
            x,recovered=replacement.run(x,8,o.top)
            if recovered["target_sha"]!=target:raise ArithmeticError("Feasibility restoration changed the exact anchor")
    stage=proj.Stage(ports,cap,(96,30),o.out/"same-g-peak-96",common,frozen)
    y,row=opt.refine(proj,stage,x,o.peak_steps,o.top)
    if row["target_sha"]!=target or row["common_target_sha"]!=actual_common:
        raise ArithmeticError("Different metric after minimax")
    proj.emit("genuine_gentle_peak",branch=branch,target=target,metric_source_donor=donor,spatial_donor=ports.payload_sha,selected=row,seams=proj.seam(ports,(96,30),y,common[1]))
    if o.nested_steps:
        result=nested.continue_level(proj,ports,cap,(96,30),y,common,frozen,
            o.out/"same-g-nested",o.nested_steps,o.nested_peak_steps,o.top)
        if result is not None:
            y,row=result
            if row["target_sha"]!=target or row["common_target_sha"]!=actual_common:
                raise ArithmeticError("Different metric after radial insertion")
            proj.emit("genuine_gentle_nested",branch=branch,target=target,selected=row,seams=proj.seam(ports,(192,42),y,common[1]))


if __name__=="__main__":
    main()
