#!/usr/bin/env python3
"""Refine the genuine plain-gauge native-DN design with its returned metric frozen."""
import argparse
import inspect
import json
import math
import os
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
ANALYTIC = HERE.parent / "resume_20261128/analytic"
sys.path.insert(0, str(ANALYTIC))
import chord_fixed_support_actual_model as model
import chord_fixed_support_actual_step as step
import chord_fixed_support_actual_acceptance as readback
from continue_plain_actual_dn import physical_gauge, SCALE, TARGET

PINS = {
    "chord_fixed_support_actual_model.py": "5f5fde082660b02f164a0b8932bed09ca6fa9ecb212d4928768fc8210d8d82a0",
    "chord_fixed_support_actual_step.py": "a4b21f9fb08c1756b274ceeaa2c89b877ecebfa3bcd64627ebd7940cb5025359",
    "chord_fixed_support_actual_acceptance.py": "23501290001a0a01f5aefc0a32772a0a357f87cb86e27f8b1143fd2592e7c93f",
    "chord_fixed_support_actual_resources.py": "c19093a00ddff270337dff47cfcd2c5c1ed426eed79d65eb083dfbc66651db15",
}
SELF = Path(__file__).resolve()
KIND = "plain_odd_support_frozen_metric_actual_dn_v1"
PARAMETER = "log(q_argument/q_scale); physical G=G_design*exp(p0)"


def anchor(path, *, repo, coupling_summary, origin_repo=None, seen=None):
    path, repo = Path(path).resolve(), Path(repo).resolve()
    if origin_repo is not None and Path(origin_repo).resolve() != repo:
        raise ValueError("Use the actual plain-gauge source tree")
    summary = model.load(coupling_summary)
    result = summary["result"]
    if (summary.get("status") != "original_finite_true_dn_gates_passed" or result.get("accepted") is not True
            or result["original_actual_gate_passed"] is not True or result["process_returncode"] != 0
            or result["source_family"] != "plain_planar_support_in_odd_sum_gauge"
            or Path(result["run"]).resolve() != path or model.sha(path) != result["run_sha256"]):
        raise ValueError("The supplied predecessor is not the actual plain-gauge design DN return")
    frozen = model.load(model.checked(result["frozen_design"]))
    run = model.load(path)
    check = physical_gauge(run)
    if (frozen["true_dn_run"] != model.ref(path) or frozen["frozen_profile"] != run["frozen_profile"]
            or check != frozen["odd_support_coordinates"] or frozen["true_dn_delta"] != run["frozen_profile"]["delta"]
            or Path(model.option(run, "--core-module")).resolve() != HERE/"material_support_factory.py"):
        raise ValueError("Original physical core or frozen true-DN metric changed")
    finite = model.module("_gauge_fixed_finite", HERE.parent/"resume_20261126/material_design_continue.py")
    actual = model.module("_gauge_fixed_dn_gate", HERE.parent/"resume_m3/continue_material_true_tail.py")
    if not finite.original_finite_checks(run)["solver_and_boundary_pass"] or not actual.actual_gate(run):
        raise ValueError("Actual design finite or full-DN gates failed")
    for refs in (run["source_hashes"], run["inputs"], summary["source_hashes"]):
        for filename, sha in refs.items():
            if model.sha(filename) != sha:
                raise ValueError("Changed original source or physical input: " + filename)
    raw = model.checked(result["raw"])
    physical = model.checked(result["physical"])
    packet = model.checked(result["full_height_packet"])
    binding = model.load(model.checked(result["full_height_binding"]))
    if (raw != path.parent/run["raw_return"]["file"] or physical != path.parent/"physical.npz"
            or run["raw_return"]["sha256"] != model.sha(raw) or run["physical_sha256"] != model.sha(physical)
            or binding["packet"] != model.ref(packet) or binding["original_run"] != model.ref(path)
            or binding["raw"] != model.ref(raw) or binding["physical"] != model.ref(physical)
            or binding["height_reference_kind"] != "original_seam_audit_physical_endpoint"):
        raise ValueError("The complete physical endpoint binding changed")
    cfg = model.load(model.checked(summary["tail_configuration"]["runtime"]))
    native = model.checked(summary["native"]["manifest"]).parent
    readback.packet_gate(packet,binding["candidate_H"],cfg,run,run["modes"],native)
    return dict(role="accepted_plain_odd_support_chord_design_actual_return", path=str(path), record=run,
                raw=result["raw"], physical=result["physical"], final_packet=result["full_height_packet"],
                final_height_binding=result["full_height_binding"], tail_settings=summary["tail_configuration"]["runtime"],
                base_tail_settings=summary["tail_configuration"]["baseline"], port=summary["input"]["port"],
                mean_nodes=binding["source_mean_nodes"], original_repository=str(repo),
                coupling_summary=model.ref(coupling_summary), anchor_gate=model.ref(HERE/"continue_plain_actual_dn.py"),
                complete_anchor_gate_provenance=result["frozen_design"], gates=run["gates"])


def actual_response(core):
    fields = core.summary()
    values = [float(x) for x in fields["coefficients"]]
    qarg = float(fields["gauge_argument"])
    numerical = TARGET*(qarg/SCALE)
    signed = sum((Fraction.from_float(v) for v in values[::2]), Fraction(0))
    half_column = min(Fraction(143,500), Fraction.from_float(.286))
    witness = min(2*signed, half_column)
    if (fields["core_kind"] != "plain_planar_support_in_odd_sum_gauge"
            or not values or not (1.e-7 < qarg < .124 and 1.e-7 < values[0] < .124)
            or fields["q_scale"] != SCALE or fields["gauge_design"] != TARGET
            or fields["gauge_current"] != numerical
            or abs(float(signed)-numerical) > 8*math.ulp(max(1.,math.fsum(map(abs,values))))):
        raise ValueError("The fixed branch lost the physical odd support coordinate")
    return dict(q_argument=qarg, physical_a1=values[0], physical_odd_sum_exact=str(signed),
                gauge_current=numerical, full_physical_coefficients=values,
                column_half_length_lower=str(half_column), support_witness_lower=str(witness),
                conditional_diameter_ceiling="71/25", conditional_held_gate=witness>=Fraction(71,250),
                complete_geometry_verified=False)


def specialize(function, edits, more):
    text = inspect.getsource(function)
    for old,new in edits:
        if text.count(old) != 1:
            raise ValueError("Reviewed function changed near "+old)
        text = text.replace(old,new)
    namespace = dict(function.__globals__, **more)
    exec(compile(text, str(SELF)+" ["+function.__name__+"]","exec"),namespace)
    return namespace[function.__name__]


def scientific_main():
    model.KIND = KIND
    model.PARAMETER_ZERO = PARAMETER
    model.accepted_input = anchor
    old_role = "accepted_original_support_chord_design_actual_return"
    new_role = "accepted_plain_odd_support_chord_design_actual_return"
    model.bootstrap = specialize(model.bootstrap, [
        (old_role, new_role),
        ("anchor['core_settings']['homotopy'] != 1 or anchor['core_settings']['curvature_blend'] != 1",
         "anchor['core_settings']['homotopy'] != 0 or anchor['core_settings']['gauge_design'] != TARGET"),
    ], {"TARGET":TARGET})
    model.prepare = specialize(model.prepare, [(old_role, new_role)], {})
    checker = specialize(readback.accepted_actual_input, [
        (old_role, new_role),
        ("actual_original_support_fixed_dn_refinement_return", "plain_odd_support_fixed_dn_refinement_return"),
        ("audited_finite_original_support_actual_dn_candidate", "audited_finite_plain_odd_support_actual_dn_candidate"),
        ("problem['core_settings']['homotopy'] != 1 or problem['core_settings']['curvature_blend'] != 1",
         "problem['core_settings']['homotopy'] != 0 or problem['core_settings']['gauge_design'] != TARGET"),
        ("local_scripts/'chord_fixed_support_actual_step.py'", "GAUGE_SOLVER"),
        ("not 1e-7 < expected_q < .2", "not (1e-7 < expected_q < .124 and 1e-7 < expected_coefficients[0] < .124)"),
        ("expected_coefficients = np.r_[expected_q,data['p'][1:]*data['pscale']]",
         "higher = data['p'][1:]*data['pscale']\n"
         "        g = TARGET*(expected_q/SCALE)\n"
         "        expected_coefficients = np.r_[g-math.fsum(higher[1::2]),higher]\n"
         "        odd = sum((Ratio.from_float(float(a)) for a in expected_coefficients[::2]), Ratio(0))\n"
         "        if str(odd) != record['odd_support_coordinates']['physical_odd_sum_exact']:\n"
         "            raise ValueError('Returned physical odd support sum changed')"),
    ], {"GAUGE_SOLVER":SELF, "TARGET":TARGET, "SCALE":SCALE, "Ratio":Fraction})
    operation = specialize(step.main, [
        (old_role, new_role),
        ("actual_original_support_fixed_dn_refinement_return", "plain_odd_support_fixed_dn_refinement_return"),
        ("audited_finite_original_support_actual_dn_candidate", "audited_finite_plain_odd_support_actual_dn_candidate"),
        ("schema='original-r53-fixed-support-actual-dn-run-v1'", "schema='plain-odd-support-fixed-metric-actual-dn-v1'"),
        ("        core_cache = module('_fixed_actual_complete_core_cache',HERE.parent/'design/material_core_evaluate_cache.py')\n"
         "        core_cache.install(sys.modules['material_flattened_support_core'].MaterialFlattenedSupportCore)\n",""),
        ("paths = [Path(__file__),", "paths = [GAUGE_SOLVER, GAUGE_SOLVER.with_name('continue_plain_actual_dn.py'), Path(__file__),"),
        ("        if obj._core.homotopy != 1 or obj._core.curvature_blend != 1:\n"
         "            raise ValueError('The original actual lambda-one support core changed')",
         "        gauge_response(obj._core)"),
        ("            record['returned_actual_q'] = float(obj.support_amplitude)",
         "            record['returned_actual_q'] = float(obj.support_amplitude)\n"
         "            record['odd_support_coordinates'] = gauge_response(obj._core)"),
        ("            gate = module('_fixed_actual_final_readback_gate',HERE/'chord_fixed_support_actual_acceptance.py')\n"
         "            gate.accepted_actual_input(out/'run.json',repo=repo)",
         "            checked_fixed_output(out/'run.json', repo=repo)"),
    ], {"GAUGE_SOLVER":SELF, "gauge_response":actual_response, "checked_fixed_output":checker,
        "__doc__":__doc__})
    return operation()


def resolve():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("repo","work","coupling-summary","outdir"):
        p.add_argument("--"+name, type=Path, required=True)
    p.add_argument("--tol",type=float)
    p.add_argument("--radial-refine",type=int,default=2)
    p.add_argument("--max-nodes",type=int)
    a=p.parse_args()
    repo,work,out=a.repo.resolve(),a.work.resolve(),a.outdir.resolve()
    summary_path=a.coupling_summary.resolve()
    if repo != HERE.parents[3] or work.is_relative_to(repo) or not out.is_relative_to(work) or not summary_path.is_relative_to(work):
        raise ValueError("Use the actual checkout and a separate work directory")
    summary=model.load(summary_path)
    run=Path(summary["result"]["run"]).resolve()
    ctx=anchor(run,repo=repo,coupling_summary=summary_path)
    record=ctx["record"]
    packet=model.checked(ctx["final_packet"])
    native=model.checked(summary["native"]["manifest"]).parent
    if not native.is_relative_to(work):
        raise ValueError("A native manifest left the work directory")
    out.mkdir(parents=True,exist_ok=False)
    runtime=model.load(model.checked(ctx["tail_settings"]))
    runtime.update(initialCheckpoint=str(packet),traceFile=str(out/"fixed-native-trace.jsonl"),chordMaxCorrections=3)
    runtime_path=out/"fixed-native-settings.json"
    runtime_path.write_text(json.dumps(runtime,indent=2,allow_nan=False)+"\n")
    gates=ctx["gates"]
    tol=min(1.e-7,gates["tol"]*.5) if a.tol is None else a.tol
    args=[sys.executable,"-u",str(SELF),"--repo",repo,"--origin-repo",repo,"--work",work,
          "--source-run",run,"--coupling-summary",summary_path,"--native-source",native,
          "--base-tail-config",model.checked(ctx["base_tail_settings"]),"--tail-config",runtime_path,
          "--port",model.checked(ctx["port"]),"--outdir",out/"fixed-actual","--modes",record["modes"],
          "--angular",max(record["angular"],32*record["modes"]),"--tol",tol,"--bc-tol",gates["bc_tol"],
          "--physical-bc-tol",gates["physical_bc_tol"],"--radial-refine",a.radial_refine,
          "--max-nodes",a.max_nodes or max(6500,(a.radial_refine+1)*record["raw_return"]["nodes"])]
    os.execv(sys.executable,list(map(str,args)))


if __name__=="__main__":
    for name,wanted in PINS.items():
        if model.sha(ANALYTIC/name) != wanted:
            raise ValueError("Reviewed fixed numerical source changed: "+name)
    if "--native-source" in sys.argv:
        sys.exit(scientific_main())
    resolve()
