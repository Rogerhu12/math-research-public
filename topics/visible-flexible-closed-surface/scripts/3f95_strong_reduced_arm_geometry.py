"""Certify and optionally advance the strong R327 bridge on the new complete .86/.76-arm metric."""
import argparse
import functools
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
from types import SimpleNamespace as NS

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"

HERE=Path(__file__).resolve().parent
G="2a0921d0855d0b640f73a933ff6eaa504f84e0e6d9b8ba450341174074a641cc"
ARM="ef25962a20ad1049ba30d6e08602152df3f3689cb4565f22e3653be0965beb56"
FIELD97="bb43b561430d8af4aa1809a8b3794d1edc55a1db6fa38abad47c9056546555be"
SOURCES={"3f95_strong_99958_sobolev_continuation":"c0a95ad6ea047c631994ae3978a13f0068307e3fd3646a0976e43f5ba5474cfc",
         "3f95_strong_99958_current_geometry":"11bf99757c4fa8a7d6411d6e4d51e2605d65418576cce4d998c45cad9e2178da",
         "3f95_strong_99958_full_group":"9126b160b7447fd5faf2d3ef86f1daa8bcaf2c2dbbe2595c35aaec5a5930b9bb",
         "3f95_strong_99958_outer_position":"036872aee0f71736fb31b30c85757114b48c62a38dd3e04675101566937cb000",
         "3f95_strong_99958_marked_coupled_strain":"5ac5db467015d45d7265f7bf76b26b383528d72e698bb8636170e5f6d455a0b6"}
GATES={"absolute_reach":.105,"absolute_principal_curvature":9.52,"support":.115,
       "maximum_nonarm_norm":1.737,"maximum_mixed_using_horizontal_radius_2_197":3.590,
       "minimum_outer_height":.348,"compact_complete_diameter":3.490802}


def digest(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()


def module(name):
    path=HERE/(name+".py")
    if name in SOURCES and digest(path)!=SOURCES[name]:raise ValueError(("Changed physical support source",name))
    sp=importlib.util.spec_from_file_location(name,path);obj=importlib.util.module_from_spec(sp);sp.loader.exec_module(obj)
    return obj


@functools.lru_cache(maxsize=1)
def arm():
    arg=["node",str(HERE/"3f95_strong_reduced_rigid_arms.cjs")]
    val=json.loads(subprocess.run(arg,capture_output=True,text=True,check=True).stdout)
    if (val["complete_metric_SHA256"]!=G or val["arm_model_sha256"]!=ARM or val["complete_family_SHA256"]!=FIELD97
        or val["whole_initial_diameter_upper"]>=GATES["compact_complete_diameter"]
        or val["full_phase_arm_separation_lower"]<=.23 or val["relative_quotient_lower"]<=.05
        or val["relative_held_lower"]<=.2 or val["relative_reach_conditional_lower"]<=.03):
        raise ArithmeticError("Different exact complete arm motion or incompatible reach budget")
    return val


def changed_source(cg,ordinary,padding):
    code=ordinary(cg,padding)
    code=cg.once(code,"reach_budget=.113,","reach_budget=.105,")
    code=cg.once(code,"diameter_budget=3.759)","diameter_budget=3.490802)")
    code=cg.once(code,'stage="actual-new-whole-bridge-geometry"','stage="short-arm-nonarm-geometry-layer"')
    compile(code,str(HERE/"3f95_strong_99958_current_geometry.py"),"exec")
    return code


def family_id(S,inp,physical):
    spec=arm();metric=spec["complete_metric"]
    if ([digest(inp.collar),digest(inp.port),digest(inp.frozen)]!=[metric["collar"],metric["corrected_disk_port"],metric["frozen_reference"]]
        or digest(inp.chart)!=spec["complete_family"]["chart"]):
        raise ValueError("Different R327 nonarm metric, native port or positive material chart")
    desc={"schema":spec["complete_family"]["schema"],"complete_metric":G,"seed":digest(inp.seed),"core":digest(inp.core),
          "physical":digest(physical),"chart":digest(inp.chart),"background":digest(inp.background),
          "exact_nest_parent":digest(inp.nest_parent) if inp.nest_parent else None}
    return hashlib.sha256(json.dumps(desc,separators=(",",":")).encode()).hexdigest()


def certify(S,inp,physical,path):
    """Use all actual arm-independent four-group Cartesian jets and both curvature signs."""
    fid=family_id(S,inp,physical)
    if digest(S.prod.cg.__file__)!=SOURCES["3f95_strong_99958_current_geometry"] or digest(S.full.__file__)!=SOURCES["3f95_strong_99958_full_group"]:
        raise ValueError("Unregistered geometry assembly")
    # The original production's verified source fixes these four strict
    # per-cell gates independently of the passed curvature coefficient.
    outer=HERE/"3f95_strong_outer_bridge_geometry.py"
    text=outer.read_text()
    if text.count("(support[0]>.115)&(pn[1]<1.915)&(mix[1]<3.830)&(P[2][0]>.348)")!=1 or text.count("I.pt(float(o.kappa))")!=1:
        raise ValueError("Changed curvature or strict support/size matrix conditions")
    fr=inp.work/"frenet.json"
    if not fr.exists():subprocess.run(["node",str(HERE/"3f95_strong_material_frenet.cjs"),str(fr)],check=True)
    args=NS(collar=inp.collar,port=inp.port,seed=inp.seed,frenet=fr,local=inp.core,overlap=physical,out=path,
            height=1.55,kappa=GATES["absolute_principal_curvature"],inlet_only=False,angles=320,radial=2000,batch=160,depth=5,collar_modes=320)
    b=S.nest.validate(physical,inp.nest_parent,1.23)
    prior=S.full.geometry_source
    S.full.geometry_source=lambda cg,padding=None:changed_source(cg,prior,padding)
    try:report=S.full.geometry(S.prod.cg,args,inp.background,S.nest,inp.nest_parent,b)
    finally:S.full.geometry_source=prior
    expected=[digest(v) for v in (inp.collar,inp.port,inp.seed)]
    if (report["checkedAxis"]!=[0,1] or report["actual_inputs"][:3]!=expected or report["overlapSHA"]!=digest(physical)
        or report["localSHA"]!=digest(inp.core) or report["frozenSpatialCorrectionSHA"]!=digest(inp.background)
        or report["reach_budget"]!=.105 or report["diameter_budget"]!=3.490802):
        raise ArithmeticError("The changed curvature proof did not use the specified physical member")
    report.update(reduced_arm_proof_source=digest(__file__),complete_fixed_metric=G,complete_family=fid,
                  reduced_arm_model=ARM,registered_chart=digest(inp.chart),short_arm_exact_gates=GATES)
    path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    S.emit("complete-short-arms-shape-certificate",complete_metric=G,complete_family=fid,nonarm_field=digest(physical),
           gate=GATES,all_axial_cells=report["total"],remaining=report["remaining"],receipt=digest(path))
    return report["remaining"]==0


def selected(S,previous,inp,field,proof,dest):
    m=dict(previous)
    m["files"]=dict(previous["files"],physical=str(field.resolve()))
    m["sha256"]=dict(previous["sha256"],physical=digest(field))
    m.update(physical_sha=digest(field),position=str(field.resolve()),terminal_geometry_path=str(proof.resolve()),
             terminal_whole_geometry=digest(proof),complete_fixed_metric=G,complete_family=family_id(S,inp,field),
             complete_arm_model=ARM)
    module("3f95_strong_99958_whole_manifest").checked(m)
    dest.write_text(json.dumps(m,indent=2,allow_nan=False)+"\n")
    return dest


def main(o):
    S=module("3f95_strong_99958_sobolev_continuation")
    for name,sha in SOURCES.items():
        if digest(HERE/(name+".py"))!=sha:raise ValueError(("Unregistered physical source",name))
    if o.fixture:
        q=changed_source(S.prod.cg,S.full.geometry_source,None)
        tree=arm()
        print(json.dumps(dict(stage="short-arms-geometry-and-curvature-assembly-fixture",complete_metric=G,registered_arm=ARM,
                              curvature=GATES["absolute_principal_curvature"],full_position_assembly=hashlib.sha256(q.encode()).hexdigest(),
                              direction_boxes=[tree["arm_section_boxes"],tree["azimuths"],tree["elevations"]],nominal_physical_trial=False)),flush=True)
        return
    if not o.manifest or not o.work:raise ValueError("A full actual four-group parent and output directory are required")
    entry=module("3f95_strong_99958_whole_manifest")
    m=json.loads(o.manifest.read_text())
    files=entry.checked(m)
    if not files.get("background"):raise ValueError("Need the full active position group with its actual frozen background")
    inp=NS(**{k:Path(v) for k,v in files.items()},work=o.work,nest_parent=Path(m["exact_nest_parent"]) if m.get("exact_nest_parent") else None)
    inp.work.mkdir(parents=True,exist_ok=False)
    proof=inp.work/"parent-whole-geometry.json"
    if not certify(S,inp,inp.physical,proof):raise ArithmeticError("The actual parent has unresolved cells on the new fixed complete family")
    current=selected(S,m,inp,inp.physical,proof,inp.work/"parent-with-short-arms.json")
    if o.strategy=="proof":return
    S.certify=functools.partial(certify,S)
    tasks=["outer","coupled"] if o.strategy=="outer-coupled" else [o.strategy]
    for kind in tasks:
        stage=inp.work/kind
        name="3f95_strong_99958_outer_position" if kind=="outer" else "3f95_strong_99958_marked_coupled_strain"
        runner=module(name);key="load" if kind=="outer" else "module";initial_load=getattr(runner,key)
        setattr(runner,key,lambda name:(S if name=="3f95_strong_99958_sobolev_continuation" else initial_load(name)))
        if kind=="outer":
            runner.run(NS(fixture=False,manifest=current,work=stage,steps=o.steps,active=90))
            result=stage/"outer-selected.json"
        else:
            runner.main(NS(fixture=False,manifest=current,work=stage,radial=44,modes=27,samples=147,angles=105,
                           power=2.,ridge=.004,iterations=420))
            result=stage/"coupled-selected.json"
        if result.exists():
            child=json.loads(result.read_text());entry.checked(child)
            field=Path(child["files"]["physical"]);out=Path(child["terminal_geometry_path"])
            current=selected(S,child,inp,field,out,stage/"actual-short-arm-winner.json")
    terminal=json.loads(current.read_text())
    S.emit("new-complete-short-arms-actual-search-result",frozen_complete_metric=G,selected_complete_family=terminal["complete_family"],
           canonical_nonarm_reference=terminal["frozen"],field=terminal["physical_sha"],chart=terminal["chart_sha"],
           common_peak=terminal["terminal_common_grid_peak"],manifest=str(current.resolve()),proof=terminal["terminal_whole_geometry"])


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fixture",action="store_true")
    p.add_argument("--manifest",type=Path);p.add_argument("--work",type=Path)
    p.add_argument("--strategy",choices=("proof","outer","coupled","outer-coupled"),default="proof")
    p.add_argument("--steps",type=int,default=3)
    main(p.parse_args())
