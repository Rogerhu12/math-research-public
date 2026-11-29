"""Run the strong physical continuation on the exact historical family or certify the actual new family."""
import argparse
import hashlib
import importlib.util
import inspect
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from scipy.interpolate import BSpline

ROOT=Path(__file__).resolve().parent
STARTED=time.monotonic()


def load(name,sha=None):
    p=ROOT/(name+".py")
    if sha and hashlib.sha256(p.read_bytes()).hexdigest()!=sha:
        raise ValueError(("Changed scientific dependency",name))
    sp=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


step=load("3f95_strong_99958_signed_trial_step","b8aba4cefcc63040aadbb41c8162db38aa30c16e09a51011469bb06c091ee8d5")
cg=load("3f95_strong_99958_current_geometry","11bf99757c4fa8a7d6411d6e4d51e2605d65418576cce4d998c45cad9e2178da")
canon=step.canon
legacy=step.legacy
say=legacy.emit
digest=canon.digest
HISTORICAL=("acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd",
            "648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65",
            "fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7",
            "34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859",
            "aee81199e32c4442791e49fbbb3d5e8c45e53207b92d700b00973a5d8bf61e7b",
            "4fc52b2f4a92dedddfa19cf98fc9f67673baa91afab3e67875cf4967aebb31e7")


def once(s,a,b):
    if s.count(a)!=1:
        raise ValueError(("Changed scientific expression",a))
    return s.replace(a,b)


def nested(field,work):
    with np.load(field,allow_pickle=False) as z:
        values={k:z[k].copy() for k in z.files}
    W=values["overlapC"]
    n=len(W)+1
    if n==96:
        return field
    if n<2 or 96%n:
        raise ValueError(("Cannot nest current radial knots",n))
    old=np.linspace(0,1,n+1)
    new=np.linspace(0,1,97)
    if not np.array_equal(new[::96//n],old):
        raise ValueError("Non-nested literal knots")
    b=BSpline(np.r_[np.zeros(5),old,np.ones(5)],np.pad(W,((3,3),(0,0))),5)
    for i,k in enumerate(new):
        if i%(96//n):
            b=b.insert_knot(k)
    values.update(overlapC=b.c[3:-3].copy(),previousOverlaySHA=digest(field),sourceSHA=digest(Path(__file__)))
    out=work/"actual-nested-W96.npz"
    with out.open("xb") as f:
        np.savez_compressed(f,**values)
    return out


def independent_observer(F):
    src=inspect.getsource(legacy.Observer)
    src=once(src,'if abs(pk[0]-.000329537530697197)>4e-12:raise ValueError(("Actual canonical predecessor mismatch",pk,sites))',
             'if not np.isfinite(pk).all():raise ArithmeticError("Nonfinite actual canonical observer")')
    env=dict(legacy.__dict__)
    exec(compile(src,str(Path(__file__)),"exec"),env)
    return env["Observer"](F)


def verify_disk(port):
    certfile=port.parent/"r332-r330-candidate-proof.json"
    data=json.loads(certfile.read_text())
    mouth=json.loads(port.read_text())
    gram=mouth["certificate"]
    radii=[max(r) for r in data["true_minus_printed_mouth_upper"]]
    if (data["R330_input_file_sha256"][port.name]!=digest(port) or
        data["field_array_sha256"]!=gram["hashes"] or not data["Gram_certified_less_than_2e_9"] or
        data["full_disk_reach_strict_lower"]!=.1329 or data["horizontal_lipschitz_display"]>=1e-6 or
        data["normalized_Hessian_display"]>=3.76 or
        not all(x<1e-14 for x in radii) or
        sum(gram["derivative"][:2])+sum(gram["angular_over_radius"][:2])>=1e-9 or
        gram["derivative"][2]+gram["angular_over_radius"][2]>=1e-7):
        raise ArithmeticError("Actual M15 disk lacks its R332/R330, graph or raised-port budget")
    say("current-physical-disk-and-mouth",certificate=digest(certfile),arrays=data["field_array_sha256"],
        port=digest(port),horizontal_lipschitz=data["horizontal_lipschitz_display"],endpoint_error=radii,
        Gram=data["Gram_upper_display"],isolated_reach=data["full_disk_reach_strict_lower"])


def parent_geometry(o,position):
    f=o.work/"frenet.json"
    if not f.exists():
        subprocess.run(["node",str(ROOT/"3f95_strong_material_frenet.cjs"),str(f)],check=True)
    args=SimpleNamespace(collar=o.collar,port=o.port,seed=o.seed,frenet=f,local=o.core,overlap=position,
                         out=o.work/"whole-actual-parent-geometry.json",height=1.55,kappa=8.84,
                         inlet_only=False,angles=320,radial=2000,batch=160,depth=5,collar_modes=320)
    proof=cg.whole_bridge(args)
    if proof["remaining"]:
        raise ArithmeticError("The new parent needs a finer full physical geometry cover")
    return proof


def initialize(o):
    o.work.mkdir(parents=True,exist_ok=True)
    inputs=(o.collar,o.port,o.frozen,o.seed,o.core,o.overlay)
    identities=tuple(map(digest,inputs))
    same=identities==HISTORICAL
    verify_disk(o.port)
    say("physical-backend-branch",same_all_six=same,identities=identities)
    recovered=False
    if same:
        try:
            seed,chart=canon.mod("3f95_strong_99958_resume_joint").recover(inputs,o.work/"accepted-d1a2")
            F=legacy.Field(o,seed,chart)
            D=legacy.Observer(F)
            F,D,W,position=canon.replay(F,D,seed,o.work)
            recovered=True
        except ArithmeticError as exc:
            message=str(exc)
            if not any(k in message for k in ("Actual selected joint identities differ","Historical stored position differs",
                                               "Historical common-grid peak differs")):
                raise
            say("exact-six-but-later-literal-differs",reason=message)
    if recovered:
        offset=4
        say("true-historical-canonical-four-recovered",actual=digest(position),fixed_chart=digest(chart),
            frozen=identities[2],own_parent_geometry="R362 certified 97d parent")
    else:
        position=nested(o.overlay,o.work)
        chart=o.work/"actual-identity-chart.npz"
        with chart.open("xb") as out:
            np.savez_compressed(out,C=np.zeros((11,13)),cap=.72,L=1.23,spans=12,modes=6,
                                physicalSHA=digest(position),frozenSHA=identities[2],sourceSHA=digest(Path(__file__)))
        F=legacy.Field(o,position,chart)
        D=independent_observer(F)
        W=F.W.copy()
        offset=0
        cg.collar(SimpleNamespace(collar=o.collar,work=o.work/"actual-quartic"))
        parent_geometry(o,position)
        say("actual-current-canonical-parent",position=digest(position),frozen=identities[2],
            same_original_metric=identities[2]==HISTORICAL[2],fixed_chart=digest(chart),
            raw_observer=D.scores(legacy.components(D.V,D.U))[0],claim="own literal inputs and entire populated geometry")
    # Every branch obtains a real marked-energy and distance observation even if an LP stalls.
    marked=step.marks.diagnostic(F,W,o.radial_degree,o.marker_angles,o.momenta,2,gradient=False)
    energies=step.shape.load_reference().compute(F,W,o.radial_degree,o.energy_angles,tuple(o.energy_modes))[0]
    say("whole-parent-marked-observations",field=digest(position),frozen=F.ids[2],marked=marked,energies=energies)
    (o.work/"actual-entry.json").write_text(json.dumps(dict(parent=str(position),chart=str(chart),frozen=F.ids[2],
        parentSHA=digest(position),chartSHA=digest(chart),historical=recovered,same_six_inputs=same,offset=offset),indent=2)+"\n")
    return F,D,W,position,offset



def final_observations(o):
    position_data=json.loads((o.work/"continued-joint-result.json").read_text())
    entry=json.loads((o.work/"actual-entry.json").read_text())
    path=Path(position_data["physical"])
    if digest(path)!=position_data["physical_sha"] or digest(Path(entry["chart"]))!=position_data["chart_sha"]:
        raise ArithmeticError("Selected actual position or chart was replaced")
    u=SimpleNamespace(collar=o.collar,port=o.port,frozen=o.frozen,seed=o.seed,core=o.core,physical=path)
    F,ids=step.shape.load_reference().input_field(u)
    db=step.shape.load_reference().compute(F,F.W,o.radial_degree,o.energy_angles,tuple(o.energy_modes))[0]
    mb=step.marks.diagnostic(F,F.W,o.radial_degree,o.marker_angles,o.momenta,2,gradient=False)
    say("whole-final-marked-observations",identities=ids,parent=entry["parentSHA"],selected=digest(path),energy=db,distances=mb,
        accepted=len(position_data["history"]),same_initial_target=F.frozen[0]==1.23 and ids[2]==entry["frozen"])
    if o.directed_meridian:
        ref=o.work/"reference-181.json"
        if not ref.exists():
            subprocess.run(["node",str(ROOT/"3f95_r327_position_enclosure.cjs"),"--grid","half","--nodes","181",
                            "--panels","8192","--out",str(ref)],check=True)
        module=load("3f95_strong_99958_directed_meridian")
        if tuple(ids[:4])==HISTORICAL[:4]:
            result=module.run(SimpleNamespace(**u.__dict__,reference_table=ref,density=2200))
        else:
            # The proof uses the actual field and actual 181-angle g. Bind the four reference
            # guard hashes, and the literal low-mode lift, to this same input before use.
            source=inspect.getsource(module.run)
            for old,new in zip(HISTORICAL[:4],ids[:4]):
                source=once(source,old,new)
            sg=inspect.getsource(module.angles_and_inlet)
            _,dc=F.ends.incoming_modes(80)
            expected=hashlib.sha256(np.ascontiguousarray(dc).view(np.uint8)).hexdigest()
            sg=once(sg,"d8930728430b9e3bef602662c28fb5cec1fef3e61edae5fccffde1f453971e19",expected)
            env=dict(module.__dict__)
            exec(compile(sg+"\n"+source,str(Path(__file__)),"exec"),env)
            result=env["run"](SimpleNamespace(**u.__dict__,reference_table=ref,density=2200))
        result.update(actual_gate_source=digest(Path(__file__)))
        out=o.work/"directed-complete-marked-meridian.json"
        out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
        say("actual-directed-meridians",receipt=digest(out),result=result)


def solve(o):
    # Retain the fixed-chart observer, nonlinear line searches, true weak witness rows
    # and whole-domain geometry at every accepted actual position.
    s=inspect.getsource(step.solve_inputs)
    s=once(s,"history.inputs(o)","initialize(o)")
    marker='    env=dict(legacy.__dict__)'
    intro='''    core=once_core(core,'str(S/"3f95_strong_rebudgeted_bridge_geometry.py"),*map',
                         'str(S/"3f95_strong_99958_current_geometry.py"),"bridge",*map')
    core=once_core(core,'cert["checkedAxis"]!=[0,.72]','cert["checkedAxis"]!=[0,1]')
    core=once_core(core,'    for level in range(o.continuation_steps):','    for level in range(o.continuation_steps):\\n        if stop_at_budget():break')
'''
    s=once(s,marker,intro+marker)
    def stop_at_budget():
        elapsed=(time.monotonic()-STARTED)/60
        if elapsed<=o.step_budget_minutes:
            return False
        say("reserved-time-for-final-receipts",elapsed_minutes=elapsed,configured_minutes=o.step_budget_minutes)
        return True
    # The frozen solve's globals are copied from legacy inside the wrapped solver.
    core_marker='env.update(prior='
    s=once(s,core_marker,'env.update(stop_at_budget=stop_at_budget,prior=')
    env=dict(step.__dict__,__file__=str(Path(__file__)),initialize=initialize,once_core=once,stop_at_budget=stop_at_budget)
    exec(compile(s,str(Path(__file__)),"exec"),env)
    env["solve_inputs"](o)
    final_observations(o)


def production(o):
    opts=SimpleNamespace(work=o.work,legacy_source=o.legacy_source,frame_source=o.frame_source,
                         continuation_steps=o.continuation_steps)
    try:
        model=subprocess.run(["lscpu"],capture_output=True,text=True,check=True).stdout.splitlines()
        model=[x for x in model if x.lower().startswith(("model name","vendor id","architecture","flags"))]
    except OSError:
        model=[platform.machine()]
    probe=load("3f95_strong_r343_trace_probe").run()
    say("actual-runtime-and-native-trace",machine=model,probe=probe,policy="run once on this host; all literal inputs decide the branch")
    original=canon.main
    def downstream(args):
        for key in ("radial_degree","energy_angles","energy_modes","marker_angles","momenta","mark_limit",
                    "minimum_violation","directed_meridian","step_budget_minutes"):
            setattr(args,key,getattr(o,key))
        return solve(args)
    canon.main=downstream
    try:
        return canon.production(opts)
    finally:
        canon.main=original


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="mode",required=True)
    a=sub.add_parser("production")
    a.add_argument("work",type=Path)
    a.add_argument("--legacy-source",type=Path,required=True)
    a.add_argument("--frame-source",type=Path,required=True)
    b=sub.add_parser("inputs")
    for key in ("collar","port","frozen","seed","core","overlay","work"):
        b.add_argument(key,type=Path)
    for q in (a,b):
        q.add_argument("--continuation-steps",type=int,default=20)
        q.add_argument("--step-budget-minutes",type=float,default=275.)
        q.add_argument("--radial-degree",type=int,default=4)
        q.add_argument("--energy-angles",type=int,default=379)
        q.add_argument("--energy-modes",type=int,nargs="+",default=list(step.shape.DEFAULT_MODES))
        q.add_argument("--marker-angles",type=int,default=91)
        q.add_argument("--momenta",type=float,nargs="+",default=[0.,.22,-.22])
        q.add_argument("--mark-limit",type=int,default=4)
        q.add_argument("--minimum-violation",type=float,default=7.5e-7)
        q.add_argument("--directed-meridian",action="store_true")
    args=p.parse_args()
    (production if args.mode=="production" else solve)(args)
