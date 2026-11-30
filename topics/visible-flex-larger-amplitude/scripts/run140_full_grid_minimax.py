"""Run140: minimize the actual normalized worst signed spectrum of the strong bridge.

Uses the same immutable strong physical background, frozen initial metric,
marked chart, six upstream archives and parent restoration as original Run137.
Each physical candidate is a single clamped Cartesian position increment.
The exchange and all-real line modules do the optimization. Original full
geometry, exact nesting and continuous metric consumers evaluate final files.
"""
import argparse
import gc
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from types import SimpleNamespace

for _key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_key]="1"

import numpy as np
import run138_spectral_exchange as spectral_exchange
import run138_continuous_ray as spectral_ray
import run140_pair_and_spectral_exchange as response

START=time.monotonic()
SB=None
CFG=None
RESULTS=[]
SESSION={}
SOURCE_COMMIT="9325f0563c7193430c038175ebf45067763282dd"
EXPECTED_PARENT="97d2d135fcd4318f8d0cdaa267ccd8e274b5d06d258370eaee653b74947eb6ad"
EXPECTED_TARGET="fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7"
EXPECTED_START="7901ae16a7b63d52c26d195f2170e2e0ce113fb12e4c5fbaf6a4f5f5945941ff"
EXPECTED_CHART="f8343af37d7f06d93abc1cd79de263a1a2ba47d225f155ae220bb6f9d6974c23"


def digest(path):
    with Path(path).open("rb") as handle:
        return hashlib.file_digest(handle,"sha256").hexdigest()


EXPECTED_COLLAR="acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd"
EXPECTED_ORIGINAL_INPUTS={"collar":"acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd","port":"648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65","frozen":"fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7","seed":"34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859","core":"aee81199e32c4442791e49fbbb3d5e8c45e53207b92d700b00973a5d8bf61e7b","overlay":"4fc52b2f4a92dedddfa19cf98fc9f67673baa91afab3e67875cf4967aebb31e7"}

def record_state(leaf, record):
    root = Path(os.environ["RUN140_HANDOVER"])
    temp = root / (leaf + ".tmp")
    temp.write_text(json.dumps(record, allow_nan=False, indent=2) + "\n", encoding="utf8")
    os.replace(temp, root / leaf)


def record_incompatible(phase, actual, expected):
    record = {"phase": phase, "actual": actual, "expected": expected, "pid": os.getpid()}
    emit("Run140-physical-production-family-mismatch", **record)
    record_state("incompatible.json", record)
    raise SystemExit(78)



def original_runtime():
    import contextlib
    import ctypes
    import io
    import platform
    from importlib.metadata import version
    capture = io.StringIO()
    with contextlib.redirect_stdout(capture):
        np.show_runtime()
    loaded = {}
    for row in Path("/proc/self/maps").read_text().splitlines():
        fields = row.split(maxsplit=5)
        if len(fields) != 6:
            continue
        path = fields[-1]
        if "/lib" not in path or "openblas" not in Path(path).name.lower() or path in loaded:
            continue
        library = ctypes.CDLL(path)
        info = {"file_sha256": digest(path), "symbols": {}}
        for prefix in ("scipy_openblas_", "openblas_"):
            for suffix in ("get_corename", "get_corename64_", "get_config", "get_config64_"):
                name = prefix + suffix
                function = getattr(library, name, None)
                if function is not None:
                    function.restype = ctypes.c_char_p
                    function.argtypes = []
                    value = function()
                    info["symbols"][name] = value.decode() if value else None
        loaded[path] = info
    machine = json.loads(subprocess.check_output(["lscpu", "-J"], text=True))
    emit("Run140-original-production-native-runtime",
         machine=machine, numpy_runtime=capture.getvalue(), native_openblas=loaded,
         platform=platform.platform(), package_versions={k:version(k) for k in ("numpy","scipy","mpmath")},
         core_type=os.getenv("OPENBLAS_CORETYPE"), disabled_cpu_features=os.getenv("NPY_DISABLE_CPU_FEATURES"))


def first_physical_collar():
    # These are exactly replay.main's first physical file and argv. Its
    # original producer reuses this finished archive in the same work directory.
    path = CFG.work / "k617-level6144.npz"
    command = [sys.executable, "-u", str(CFG.source_dir / "3f95_strong_material_collar.py"),
               "--angular-primitive", "--levels", "6144", "--out", str(path.with_suffix(".json"))]
    emit("Run140-original-first-collar-start", argv=command, pid=os.getpid())
    subprocess.run(command, check=True)
    actual = digest(path)
    rows = json.loads(path.with_suffix(".json").read_text(encoding="utf8"))
    emit("Run140-original-first-collar-return", sha256=actual, bytes=path.stat().st_size,
         science_report=rows, expected=EXPECTED_COLLAR, elapsed_seconds=time.monotonic()-START)
    if actual != EXPECTED_COLLAR:
        record_incompatible("first actual production collar", actual, EXPECTED_COLLAR)


def hand_over_matched_parent(ids, o):
    upstream = {k: digest(getattr(o, k)) for k in ("collar", "port", "frozen", "seed", "core", "overlay")}
    if upstream != EXPECTED_ORIGINAL_INPUTS:
        record_incompatible("upstream physical files", upstream, EXPECTED_ORIGINAL_INPUTS)
    record = {"four": ids, "six_upstream": upstream, "pid": os.getpid(),
              "elapsed_since_original_start_seconds": time.monotonic()-START}
    emit("Run140-exact-parent-recovered-on-this-worker", **record)
    record_state("ready.json", record)
    release = Path(os.environ["RUN140_HANDOVER"]) / "release.json"
    while not release.exists():
        time.sleep(.5)
    emit("Run140-original-optimizer-entered", pid=os.getpid(), physical=ids["physical"],
         frozen=ids["target"], chart=ids["chart"], elapsed_seconds=time.monotonic()-START)


def scientific_modules():
    return {Path(name).name:digest(name) for name in (__file__,spectral_exchange.__file__,spectral_ray.__file__,response.__file__,
          response.pair.__file__,response.signed.__file__,response.curve.__file__)}


def array_digest(value):
    return hashlib.sha256(np.ascontiguousarray(value,dtype="<f8").tobytes()).hexdigest()


def emit(stage,**row):
    SB.emit(stage.replace("Run138-", "Run140-"),**row)


def load_module(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    sys.modules[name]=module
    spec.loader.exec_module(module)
    return module


def save_result(o,F,D,selected,started,accepted,geometry,initial):
    files={key:str(getattr(o,key).resolve()) for key in
           ("collar","port","frozen","seed","core","chart")}
    files["physical"]=str(selected.resolve())
    files["background"]=str(o.background.resolve())
    # When fine, initial is the same exact coarse position before Boehm insertion.
    comparison=dict(physical=str(initial.resolve()),chart=str(o.chart.resolve()),
                    background=str(o.background.resolve()),nest_parent=None)
    record=dict(parent=started,physical_sha=digest(selected),frozen=F.ids[2],
        chart_sha=F.ids[-1],files=files,sha256={k:digest(v) for k,v in files.items()},
        history=accepted,terminal_accepted_count=len(accepted),
        terminal_common_grid_peak=float(D.scores(SB.legacy.components(D.V,D.U))[0][0]),
        terminal_all_original_grid_peaks=D.scores(SB.legacy.components(D.V,D.U))[0],
        terminal_whole_geometry=digest(geometry),terminal_geometry_path=str(geometry.resolve()),
        comparison_parent=comparison,
        comparison_parent_sha256={k:digest(v) if v else None for k,v in comparison.items()},
        exact_nest_parent=str(o.nest_parent.resolve()) if o.nest_parent else None,
        exact_nest_parent_sha256=digest(o.nest_parent) if o.nest_parent else None,
        rational_vs_nominal_jets=o.rational_bounds,
        own_source=digest(__file__),solver_sources=scientific_modules(),fixed_scientific_source_commit=SOURCE_COMMIT,
        science_elapsed_minutes=(time.monotonic()-START)/60,
        requested_maximum_steps=o.steps,radial_spans=F.nw,
        qualification="Finite actual position chain with its own complete geometry; a finite-grid metric peak is not a continuous metric certificate or a proof of convergence.")
    (o.work/"run140-actual-result.json").write_text(json.dumps(record,indent=2,allow_nan=False)+"\n")
    emit("Run140-actual-result",**record)
    RESULTS.append(record)
    return record


def solve(o):
    o.work.mkdir(parents=True,exist_ok=True)
    if getattr(o,"background",None) is None:
        o.background=o.physical
        o.physical=o.work/"same-position-zero-full-group.npz"
        SB.full.create(o.background,o.chart,o.physical)
        emit("Run140-identical-origin-full-length-group",background=digest(o.background),
             physical=digest(o.physical),frozen=digest(o.frozen),chart=digest(o.chart))
    SB.full.group(o.physical,o.background)
    SB.prod.verify_disk(o.port)
    SB.current_collar(o)
    initial=o.physical
    if not o.nest192:
        ids={"physical":digest(o.physical),"background":digest(o.background),
             "target":digest(o.frozen),"chart":digest(o.chart)}
        expected={"physical":EXPECTED_START,"background":EXPECTED_PARENT,
                  "target":EXPECTED_TARGET,"chart":EXPECTED_CHART}
        emit("Run140-reconstructed-original-material-parent",actual=ids,expected=expected,
             original_run=46348673087,original_source="08da3184f0dbbeab30044e039dd610e0d2f056dc")
        if ids!=expected:
            record_incompatible("four reconstructed marked parent identities", ids, expected)
        hand_over_matched_parent(ids, o)
    if o.nest192:
        if o.nest_parent is not None:
            raise ValueError("The exact fine ancestor was already assigned")
        o.nest_parent=o.physical
        nested=o.work/"exact-same-position-W192.npz"
        o.rational_bounds=SB.nest.create(o.physical,o.chart,1.23,nested)
        o.physical=nested
        emit("Run140-exact-physical-refinement",coarse=digest(o.nest_parent),
             fine=digest(nested),target=digest(o.frozen),chart=digest(o.chart),
             rational_minus_nominal_jets=o.rational_bounds)
    else:
        o.rational_bounds=SB.nest.validate(o.physical,o.nest_parent,1.23)
    SB.full.install_quadrature(SB.prod.step)
    F=SB.actual_field(o)
    D=SB.prod.independent_observer(F)
    selected=o.physical
    started=digest(selected)
    for key,value in (("frozen",F.ids[2]),("chart",F.ids[-1]),("background",digest(o.background))):
        if key in SESSION and SESSION[key]!=value:
            raise ArithmeticError("The physical refinement changed its fixed "+key)
        SESSION[key]=value
    emit("Run140-actual-immutable-family",frozen=F.ids[2],chart=F.ids[-1],
         background=digest(o.background),historical_frozen_equal=F.ids[2]==EXPECTED_TARGET,
         historical_chart_equal=F.ids[-1]==EXPECTED_CHART,
         radial_spans=F.nw,active_shape=list(F.W.shape),
         all_grid_counts=np.diff(D.bounds).tolist(),source=digest(__file__))
    W=F.W.copy()
    geometry=o.work/"entire-initial-position.json"
    if not SB.certify(o,selected,geometry):
        raise ArithmeticError("The actual initial entire geometry has unresolved regions")
    meter=SB.prod.step.PhysicalTrials(F,o)
    accepted=[]
    fine=F.nw==192
    for level in range(o.steps):
        if (time.monotonic()-START)/60>=o.budget_minutes:
            emit("Run140-original-budget-exhausted",completed_steps=len(accepted),
                 scheduled_steps=o.steps,spans=F.nw,elapsed_minutes=(time.monotonic()-START)/60)
            break
        modes=80 if fine else (40 if level>=2 or getattr(CFG,"coarse_failed_low",False) else 20)
        q=SB.legacy.components(D.V,D.U)
        old,sites=D.scores(q)
        base=max(old)
        padding=SB.nest.spectral_roundoff(D,o.rational_bounds,base)
        prior,_=meter.prepare(W)
        emit("Run140-actual-minimax-parent",level=level+1,physical=digest(selected),
             target=F.ids[2],chart=F.ids[-1],peaks=old,sites=sites,
             active_modes=modes,signed_observations=prior.tolist(),
             rational_vs_nominal_spectral_bound=padding)
        proposals,lines=response.proposals(D,W,q,old,modes,level+1,CFG,SB,emit)
        accepted_now=False
        attempts=0
        failed={}
        for objective,index,alpha,peaks,line_sites in lines:
            if attempts>=o.geometry_attempts:
                break
            side=(index,1 if alpha>0 else -1)
            if side in failed and abs(alpha)>.8*failed[side]:
                continue
            parameters,P,acceleration=proposals[index]
            C=W+alpha*P
            if acceleration is not None:
                C=C+(alpha*alpha)*acceleration
            signed=meter.trial_values(C)
            if not meter.allowed(signed,prior):
                emit("Run140-signed-necessary-condition-rejected",level=level+1,
                     direction=index,alpha=alpha,prior=prior.tolist(),actual=signed.tolist())
                continue
            attempts+=1
            path=o.work/f"spectral-{level+1}-{attempts}.npz"
            proof=o.work/f"spectral-{level+1}-{attempts}-whole-geometry.json"
            SB.full.save_child(F,path,C,digest(selected),digest(__file__),o.nest_parent,SB.nest)
            complete=SB.certify(o,path,proof)
            emit("Run140-new-actual-entire-geometry",level=level+1,direction=index,
                 alpha=alpha,position=digest(path),receipt=digest(proof),whole=complete)
            if not complete:
                failed[side]=abs(alpha)
                continue
            with np.load(path,allow_pickle=False) as archive:
                actual=archive["overlapC"].copy()
            dv,du=D.delta(actual-F.W)
            V,U=D.V0+dv,D.U0+du
            actual_peaks,actual_sites=D.scores(SB.legacy.components(V,U))
            if np.max(abs(np.asarray(actual_peaks)-peaks))>3e-12:
                raise ArithmeticError("The saved true position differs from the full nonlinear Gram line")
            if actual_peaks[0]+2*padding>=old[0]*(1-1e-8) or max(actual_peaks)+2*padding>=base*(1-1e-8):
                continue
            record=dict(level=level+1,position=digest(path),previous=digest(selected),
                target=F.ids[2],chart=F.ids[-1],frozen_spatial_group=digest(o.background),
                geometry=digest(proof),direction=parameters,external_alpha_hex=alpha.hex(),
                peaks=actual_peaks,sites=actual_sites,actual_signed_observations=signed.tolist(),
                exact_nest_parent=digest(o.nest_parent) if o.nest_parent else None,
                rational_vs_nominal_spectral_bound=padding,
                coefficient_sha256=array_digest(actual),normalized_worst=objective,
                solver_sources=scientific_modules(),
                reproduction="rerun this fixed-source, fixed-runtime production and the recorded complete separation and signed all-real straight and parabolic optimization; raw arrays and reproducible certificates remain in this runner")
            emit("Run140-true-accepted-position",**record)
            accepted.append(record)
            W=actual
            D.V,D.U=V,U
            selected=path
            geometry=proof
            accepted_now=True
            break
        del proposals,lines
        gc.collect()
        if not accepted_now:
            emit("Run140-no-accepted-physical-update",level=level+1,spans=F.nw,
                 whole_geometry_attempts=attempts,qualification="No accepted new position at this level; no metric convergence is inferred.")
            # A subsequent step changes the free frequency space at level 3;
            # it is a genuinely different solve, not a rerun of this failure.
            if fine or modes==40:
                break
            emit("Run140-advance-free-frequency-after-no-update",from_modes=20,to_modes=40)
            # The remaining scheduled coarse attempts now use the larger space.
            CFG.coarse_failed_low=True
    result=save_result(o,F,D,selected,started,accepted,geometry,initial)
    if o.fine_steps and not fine:
        opts=SimpleNamespace(**o.__dict__)
        opts.work=o.work/"same-fixed-g-W192-M80"
        opts.steps=o.fine_steps
        opts.fine_steps=0
        opts.nest192=True
        opts.nest_parent=None
        opts.physical=selected
        if o.collar_proof is None and F.ids[0]!=SB.prod.HISTORICAL[0]:
            opts.collar_proof=o.work/"current-quartic/whole-collar-summary.json"
        del F,D,W,meter
        gc.collect()
        return solve(opts)
    return result


def main():
    global SB,CFG
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir",type=Path)
    parser.add_argument("work",type=Path)
    parser.add_argument("--legacy-source",type=Path,required=True)
    parser.add_argument("--frame-source",type=Path,required=True)
    parser.add_argument("--receipt",type=Path,required=True)
    parser.add_argument("--coarse-steps",type=int,default=4)
    parser.add_argument("--fine-steps",type=int,default=4)
    parser.add_argument("--exchange-rounds",type=int,default=8)
    parser.add_argument("--ray-rounds",type=int,default=24)
    parser.add_argument("--initial-strips",type=int,default=20)
    parser.add_argument("--exchange-strips",type=int,default=8)
    parser.add_argument("--exchange-added",type=int,default=38)
    parser.add_argument("--prox-strength",type=float,nargs="+",default=[.6,3.,15.,60.])
    parser.add_argument("--smoothing",type=float,default=.02)
    parser.add_argument("--budget-minutes",type=float,default=260.)
    parser.add_argument("--geometry-attempts",type=int,default=5)
    parser.add_argument("--active",type=int,default=240)
    parser.add_argument("--gram-angles",type=int,default=256)
    parser.add_argument("--gram-radial",type=int,default=500)
    parser.add_argument("--gram-depth",type=int,default=2)
    CFG=parser.parse_args()
    if min(CFG.exchange_rounds,CFG.ray_rounds,CFG.initial_strips,CFG.exchange_strips,
           CFG.exchange_added,CFG.active)<=0 or not CFG.prox_strength or min(CFG.prox_strength)<=0:
        parser.error("Exchange counts and physical proximal strengths must be positive")
    CFG.exhausted=lambda: (time.monotonic()-START)/60>=CFG.budget_minutes
    CFG.source_dir=CFG.source_dir.resolve()
    SB=load_module(CFG.source_dir/"3f95_strong_99958_sobolev_continuation.py","run140_fixed_strong_source")
    controls=load_module(CFG.source_dir/"3f95_strong_99958_d1_controls.py","run140_fixed_d1_controls")
    SB.solve=solve
    opts=SimpleNamespace(mode="production",work=CFG.work,legacy_source=CFG.legacy_source,
        frame_source=CFG.frame_source,receipt=CFG.receipt,expect=EXPECTED_PARENT,
        new_physical=True,continuation_steps=0,open_full=True,background=None,
        nest192=False,nest_parent=None,fine_steps=CFG.fine_steps,gram_whole=False,
        compare_initial=True,gram_pilot=None,gram_angles=CFG.gram_angles,
        gram_radial=CFG.gram_radial,gram_depth=CFG.gram_depth,steps=CFG.coarse_steps,
        budget_minutes=CFG.budget_minutes,active=CFG.active,probes=18000,
        geometry_attempts=CFG.geometry_attempts,collar_proof=None,radial_degree=4,
        energy_angles=379,energy_modes=list(SB.prod.step.shape.DEFAULT_MODES),
        marker_angles=91,momenta=[0.,.22,-.22],mark_limit=4,minimum_violation=7.5e-7)
    emit("Run140-full-original-production-budget",source_commit=SOURCE_COMMIT,
         source=digest(__file__),coarse_steps=CFG.coarse_steps,fine_steps=CFG.fine_steps,
         maximum_complete_grid_exchange_rounds=CFG.exchange_rounds,all_real_line_rounds=CFG.ray_rounds,
         support_limit=CFG.active,initial_radial_strips=CFG.initial_strips,separation_radial_strips=CFG.exchange_strips,
         added_supports=CFG.exchange_added,proximal_strengths=CFG.prox_strength,solver_sources=scientific_modules(),
         budget_minutes=CFG.budget_minutes,
         exact_radial_refinement=[96,192],free_frequency_indices=[20,40,80],
         target_policy="One actual initial frozen target and one initial material chart, invariant at every true position and exact nested stage.")
    original_runtime()
    first_physical_collar()
    with controls.attach(SB,None):
        SB.main(opts)
    if not RESULTS:
        raise ArithmeticError("No actual physical stage completed")
    final=RESULTS[-1]
    selected=CFG.work/"run140-selected-actual-manifest.json"
    selected.write_text(json.dumps(final,indent=2,allow_nan=False)+"\n")
    consumer=load_module(CFG.source_dir/"3f95_strong_99958_whole_manifest.py","run138_whole_manifest")
    consumer.checked(final)
    emit("Run140-selected-actual-whole-geometry-field",manifest=digest(selected),
         physical=final["physical_sha"],frozen=final["frozen"],chart=final["chart_sha"],
         accepted=sum(r["terminal_accepted_count"] for r in RESULTS),
         peak=final["terminal_common_grid_peak"],fine=bool(final["exact_nest_parent"]))
    consumer.proof(SimpleNamespace(manifest=selected,work=CFG.work/"continuous-whole-Gram",
        angles=CFG.gram_angles,radial=CFG.gram_radial,depth=CFG.gram_depth))
    emit("Run140-production-terminal",selected_manifest=digest(selected),
         selected_physical=final["physical_sha"],actual_science_exit=0,
         elapsed_minutes=(time.monotonic()-START)/60,
         completion_claim=False)


if __name__=="__main__":
    main()
