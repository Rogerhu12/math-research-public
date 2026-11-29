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


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("baseline-scripts","from-work","out","manifest","early","data"):
        p.add_argument("--"+arg,type=Path,required=True)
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
    choices=[f.parent for f in o.from_work.rglob("fixed-target.npz") if sha(f)==FIXED]
    if len(choices)!=1:raise ValueError(("Need one preserved actual fixed target",choices))
    previous=choices[0]
    field=previous/"frozen-96/step-003.npz"
    if sha(field)!=FIELD:
        raise ValueError("The replay produced a different accepted field archive")
    with np.load(previous/"fixed-target.npz",allow_pickle=False) as f:
        d=tuple(map(float,f["physical"]))
        rotation=int(f["rotation"])
        frozen=tuple(map(int,f["space"])),f["x"].copy()
        stored_g=f["g"].copy()
        if str(f["target_sha"])!=TARGET or str(f["donor"])!=DONOR:
            raise ValueError("Different archived physical metric")
    with np.load(field,allow_pickle=False) as f:
        x=f["x"].copy()
        if tuple(f["space"])!=(96,30) or str(f["target_sha"])!=TARGET or design.arrsha(x)!=COEF:
            raise ValueError("Different accepted literal bridge")
    port=core.GentlePorts(o.manifest,o.data)
    if port.payload_sha!=DONOR:raise ValueError("Different complete donor")
    screen=json.loads((previous/"gentle07-screen.json").read_text())
    if screen["early_sha"]!=sha(o.early) or screen["donor_sha"]!=DONOR or screen["source_sha"]!=sha(entry):
        raise ValueError("Screen differs from the actual generator, donor or retained cap used here")
    # The cap JSON contains elapsed seconds. A genuine replay changes that one
    # telemetry-dependent SHA in the screen while the physical metric, full
    # fixed packet, selected field and all numerical coefficients stay pinned.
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
    if proj.metric_id(ports,*frozen,"frozen")!=TARGET or design.arrsha(g)!=COMMON or not np.array_equal(stored_g,g):
        raise ArithmeticError("Could not reconstruct every byte of the frozen common-grid metric")
    opt=load(HERE/"3f95_short_arc_frozen_spectral.py")
    nested=load(HERE/"3f95_short_arc_nested_level.py")
    # The new nested implementation resolves the minimax helper via the old
    # module loader. Route this one independent optional solve to current code.
    oldload=proj.module
    proj.module=lambda name:opt if name=="3f95_short_arc_frozen_spectral" else oldload(name)
    o.out.mkdir(parents=True,exist_ok=False)
    proj.emit("recovered_gentle_actual",target=TARGET,field=FIELD,coef=COEF,common=COMMON,physical=d,
        cap=cap,origin=sha(entry),minimax=sha(HERE/"3f95_short_arc_frozen_spectral.py"),
        nested=sha(HERE/"3f95_short_arc_nested_level.py"),signed_jacobian=opt.self_test())
    stage=proj.Stage(ports,cap,(96,30),o.out/"same-g-peak-96",common,frozen)
    y,row=opt.refine(proj,stage,x,o.peak_steps,o.top)
    if row["target_sha"]!=TARGET or row["common_target_sha"]!=COMMON:
        raise ArithmeticError("Different metric after minimax")
    proj.emit("genuine_gentle_peak",target=TARGET,selected=row,seams=proj.seam(ports,(96,30),y,common[1]))
    if o.nested_steps:
        result=nested.continue_level(proj,ports,cap,(96,30),y,common,frozen,
            o.out/"same-g-nested",o.nested_steps,o.nested_peak_steps,o.top)
        if result is not None:
            y,row=result
            if row["target_sha"]!=TARGET or row["common_target_sha"]!=COMMON:
                raise ArithmeticError("Different metric after radial insertion")
            proj.emit("genuine_gentle_nested",target=TARGET,selected=row,seams=proj.seam(ports,(192,42),y,common[1]))


if __name__=="__main__":
    main()
