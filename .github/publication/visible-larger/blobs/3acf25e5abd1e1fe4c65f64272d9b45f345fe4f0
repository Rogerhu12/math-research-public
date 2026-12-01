#!/usr/bin/env python3
"""Full Run159 matrix-free design/refinement, with one separately identified freeze."""
from pathlib import Path
import hashlib
import json
import numpy as np
import run159_free_cap_geometry as G
import run158_spindle_solver as engine

def source_identity():
    here=Path(__file__).resolve()
    topic=here.parents[2]
    paths=[here,here.with_name("run159_free_cap_geometry.py"),here.with_name("run159_free_cap_audit.py")]
    paths.extend(G.SHARED/("run158_spindle_"+k+".py") for k in ("geometry","solver","audit"))
    paths.extend(topic/"computations"/("run159-free-cap-"+s) for s in
                 ("parameters.json","request.json","joint-frozen-metric.md"))
    return {str(p.relative_to(topic)):{"bytes":p.stat().st_size,
        "sha256":hashlib.sha256(p.read_bytes()).hexdigest()} for p in paths}

def guards_inactive(q):
    return bool(np.isfinite(q["max_gram"]) and q["minimum_actual_area_squared"]>1e-24
            and np.isfinite(q["max_operator_curvature"]) and q["min_normalized_area"]>0)

# The inherited numerical engine receives the actual independent problem at all
# its public hooks, including resume, scoring, metric representation and audit.
for name in ("Geometry","Layout","STAGES","DESIGN_SEEDS","manifest","metric_descriptor",
             "seed_state","solve_grid","preconditioner","prolong","tt","DT",
             "sampled_constraint_report","merge_quality","sha_json","canonical_json"):
    setattr(engine,name,getattr(G,name))
engine.source_identity=source_identity
engine.guards_inactive=guards_inactive
from run158_spindle_solver import (validate_state,load_state,atomic_json,environment_identity,
    save_state,STAGES,DESIGN_SEEDS,manifest,Layout,canonical_json,sha_json,
    sampled_constraint_report,metric_descriptor)
def freeze(args):
    root=Path(args.design_root); out=Path(args.out)
    rows=[]
    for seed in range(len(DESIGN_SEEDS)):
        dd=root/f"seed-{seed:02d}"
        record=json.loads((dd/"design_complete.json").read_text())
        if (record["stages_complete"]!=["D1","D2","D3"] or
            record.get("seed")!=seed or record.get("state_path")!="D3/complete.npz" or
            record["manifest_hash"]!=sha_json(manifest())):
            raise RuntimeError("All twelve complete original designs are required")
        for original_stage in STAGES[:3]:
            validate_state(dd/original_stage.name/"complete.npz",original_stage,seed,complete=True)
        xx,mm=validate_state(dd/"D3"/"complete.npz",STAGES[2],seed,complete=True)
        if (mm["completed_steps"]!=STAGES[2].outer_steps or
            mm.get("source_identity")!=source_identity()):
            raise RuntimeError("A design stopped before its whole declared budget")
        q=mm["quality"]
        if record.get("quality")!=q:
            raise RuntimeError("Design completion receipt is not the actual completed D3 report")
        gate=sampled_constraint_report(q)
        if not gate["finite"]:
            raise RuntimeError("Completed D3 physical report contains undefined quantities")
        penalty=max([0.]+list(gate["violations"].values()))
        score=q["max_gram"]+100*penalty
        rows.append((score,seed,xx,mm))
    rows.sort(key=lambda z:(z[0],z[1]))
    score,seed,xx,mm=rows[0]
    m=np.asarray(Layout(STAGES[2]).split(xx)["metric"])
    descriptor=metric_descriptor(m); digest=sha_json(descriptor)
    out.mkdir(parents=True,exist_ok=True)
    design_gates=[{"seed":s,"sampled_inequalities":sampled_constraint_report(mt["quality"]),
                   "holdout_three_gram_below_1e_minus_6":mt["quality"]["max_gram"]<=1e-6,
                   "guards_inactive":guards_inactive(mt["quality"])}
                  for _,s,_,mt in rows]
    for gate in design_gates:
        gate["passes_declared_d3_numerical_gates"]=(gate["sampled_inequalities"]["all_pass"] and
            gate["holdout_three_gram_below_1e_minus_6"] and gate["guards_inactive"])
    chosen_gate=next(g for g in design_gates if g["seed"]==seed)
    record={
        "descriptor":descriptor,"sha256":digest,"chosen_seed":seed,
        "selection_score":score,"manifest_hash":sha_json(manifest()),
        "all_design_sampled_gate_reports":design_gates,
        "number_designs_passing_declared_d3_numerical_gates":sum(g["passes_declared_d3_numerical_gates"] for g in design_gates),
        "chosen_design_passes_declared_d3_numerical_gates":chosen_gate["passes_declared_d3_numerical_gates"],
        "selected_input_status":("SAMPLED_D3_CANDIDATE_NOT_CERTIFIED" if chosen_gate["passes_declared_d3_numerical_gates"]
                                 else "BEST_ATTEMPT_HAS_FAILED_GATES_CONTINUING_FULL_REFINEMENT"),
        "all_design_scores":[{"seed":s,"score":sc,"quality":mt["quality"]}
                             for sc,s,_,mt in rows],
        "freeze_rule":"lowest independent full holdout maximum plus 100 times the maximum declared world-radius/area/curvature/normal-chord/material violation, including the independent .201*2.60 design target; ties by seed",
        "scope":"one numerical candidate metric; no geometric acceptance yet"}
    if (out/"frozen_metric.json").exists():
        existing=json.loads((out/"frozen_metric.json").read_text())
        if existing!=record:
            raise RuntimeError("Existing frozen selection cannot be changed")
        saved,sm=validate_state(out/"frozen_input.npz",STAGES[2],seed,digest,m,complete=True)
        if not np.array_equal(saved,xx):
            raise RuntimeError("Existing frozen input differs from the original selected D3 state")
        return
    # Actual selected state is atomically committed before the once-only JSON.
    if (out/"frozen_input.npz").exists():
        saved,sm=validate_state(out/"frozen_input.npz",STAGES[2],seed,digest,m,complete=True)
        if not np.array_equal(saved,xx):
            raise RuntimeError("Interrupted freeze contains a different selected input")
    else:
        save_state(out/"frozen_input.npz",xx,{**mm,"frozen_metric_hash":digest})
    # The JSON is the LAST atomic commit marker. A restart before it completes
    # the same selected freeze; a restart after it validates and reuses it.
    atomic_json(out/"frozen_metric.json",record)
    print(canonical_json({"event":"metric_frozen","sha256":digest,
                          "seed":seed,"score":score}),flush=True)


engine.freeze=freeze
if __name__=="__main__":
    engine.main()
