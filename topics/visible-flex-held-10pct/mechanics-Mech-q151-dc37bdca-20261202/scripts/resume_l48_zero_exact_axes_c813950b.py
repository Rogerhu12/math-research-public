"""Rerun only the failed L24-to-L48 zero-field pilot with verified original cap axes.

The original physics driver and parameters must be byte-identical. Large axis
witnesses stay in the worker directory. This receipt records their identity.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys


ROOT=Path(__file__).resolve().parents[1]
FAILED="results/amplitude_c813950b/runs/46961473814/L48-zero-H150-h060-P-F24-a30/transfer_failed.json"
FAILED_DIGEST="e399f9062d4843efc01ab4cd207791dce54061a4874df82b98fd0041ccf2aa6a"
PHYSICS="scripts/amplitude_l48_zero_pilot_c813950b.py"
PARAM="parameters/amplitude_l48_zero_pilot_c813950b.json"
DERIVED="scripts/amplitude_derived_cap_g6_c813950b.py"
FROZEN={PHYSICS:"8502ba968c2c8fa5d883298fcfa12f3adf90e52a064e71941aab6bf95ce3e4f3",
        PARAM:"13662ba4718ff26c291f495f2e778edac9d7616db9d84fa8252501a15f464c33",
        DERIVED:"d74b0a68bb924d5139be4eb797739c81c6eaacf9efd9b226cc3956b0429a2a4d"}


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def write(path,obj):
    tmp=path.with_suffix(".writing")
    tmp.write_text(json.dumps(obj,indent=2,allow_nan=False)+"\n")
    os.replace(tmp,path)


def run(opts):
    request=json.loads(opts.request.read_text())
    if (request["case"]!="H150-h060-a30-C0-L48-exact-axes" or request["artifact_id"]!=15647780086 or
            request["previous_run"]!=46961473814 or not re.fullmatch("[0-9a-f]{40}",request["source_commit"])):
        raise ValueError("the request does not identify the single failed zero-harmonic pilot")
    if os.getenv("GITHUB_ACTIONS")=="true" and os.environ["GITHUB_SHA"]!=request["source_commit"]:
        raise ValueError("the numerical source differs from the launch")
    for name,sha in FROZEN.items():
        if digest(ROOT/name)!=sha:
            raise ValueError("physics or derived-rule source differs: "+name)
    if digest(ROOT/FAILED)!=FAILED_DIGEST:
        raise ValueError("original stopped transfer measurement differs")
    old=json.loads((ROOT/FAILED).read_text())
    p=json.loads((ROOT/PARAM).read_text())
    sr=p["source"]
    if (digest(ROOT/sr["receipt"])!=sr["receipt_sha256"] or
            old["audit"]["native_quadrature_identity"]==sr["integration_sha256"] or
            max(old["source_replay_absolute_error_J"].values())>1e-10):
        raise ValueError("former failure is not the original-grid identity discrepancy")
    rows=json.loads((ROOT/sr["receipt"]).read_text())["records"]
    rb=next(r["native_readback"] for r in rows if r["fraction"]==0.)
    target=rb["native_quadrature"]
    if target["integration_sha256"]!=sr["integration_sha256"]:
        raise ValueError("archived G4 target differs")
    donor=Path(request["donor_path"])
    if donor.is_absolute() or ".." in donor.parts or not donor.parts or donor.parts[0]!="results":
        raise ValueError("expected an engineering result containing the original small cap-rule parameters")
    bridge=ROOT/"scripts"/"amplitude_exact_axes_bridge_c813950b.py"
    if digest(ROOT/donor)!=request["donor_sha256"] or digest(bridge)!=request["bridge_sha256"]:
        raise ValueError("cap-rule evidence or exact-axis bridge digest differs")
    for folder in (opts.out,opts.states,opts.work):
        folder.mkdir(parents=True,exist_ok=True)
    receipt=dict(stage="verified_single_case_inputs",previous_run=46961473814,previous_failure_sha256=FAILED_DIGEST,
                 original_math_source="b12c86175c1abcac29da3103269ece02bc61310f",
                 restored_source=request["source_commit"],unchanged_original_driver_sha256=FROZEN[PHYSICS],
                 unchanged_original_parameters_sha256=FROZEN[PARAM],source_field_sha256=sr["state_sha256"],
                 previous_worker_grid=old["audit"]["native_quadrature_identity"],
                 target_integration_sha256=target["integration_sha256"],target_peak_sha256=target["peak_rule_sha256"],
                 donor_path=str(donor),donor_sha256=request["donor_sha256"],bridge_sha256=request["bridge_sha256"],
                 derived_G6_helper_sha256=FROZEN[DERIVED],retry_driver_sha256=digest(Path(__file__)))
    out=opts.out/"exact_axis_continuation.json"
    write(out,receipt)
    # The bridge installs the same validated plan before any reads, natural
    # Hessians, or final tangents in the frozen single-point physics entrypoint.
    cmd=[sys.executable,str(bridge),"--frozen",str(ROOT),"--cache",str(opts.cache),
         "--parameters",str(ROOT/"parameters"/"amplitude_batch_c813950b.json"),
         "--expected-receipt",str(ROOT/sr["receipt"]),"--witness-dir",str(opts.work/"axis-witnesses"),
         "--donor",str(ROOT/donor),"--donor-sha256",request["donor_sha256"],"--allow-peak-refinement",
         "--derived-g6-helper",str(ROOT/DERIVED),"--derived-g6-sha256",FROZEN[DERIVED],
         "--",str(ROOT/PHYSICS),"--artifact",str(opts.artifact),"--cache",str(opts.cache),
         "--out",str(opts.out),"--states",str(opts.states),"--work",str(opts.work),"--parameters",str(ROOT/PARAM)]
    code=subprocess.run(cmd,check=False).returncode
    main=opts.out/"pilot.json"
    result=json.loads(main.read_text()) if main.exists() else {}
    receipt.update(physical_exit_code=code,original_physical_stage=result.get("stage"),stage="attempt_finished")
    if code==0:
        tr=json.loads((opts.out/"transfer.json").read_text())
        g=result["G4"];state=g["state"]
        rec=g["positive_grid"]
        if (tr["native_quadrature_identity"]!=target["integration_sha256"] or rec["native_quadrature_identity"]!=target["integration_sha256"]
                or rec["native_peak_grid_identity"]!=target["peak_rule_sha256"] or not g["inertia"].get("full_inertia_checked")
                or g["inertia"]["negative"] or g["inertia"]["near_zero"] or g["native_dual"]["dual"]>p["tolerance"]
                or rec["projected_gradient_dual_norm"]>p["tolerance"] or not g["frame"]["frame_proper"]
                or Path(state["file"]).name!=state["file"] or digest(opts.states/state["file"])!=state["sha256"]):
            raise ValueError("completed physics does not satisfy the archived rule, state, tangent and dual checks")
        receipt.update(stage="matched_original_rule_single_equilibrium",state=state,
                 classification="One independently relaxed L48 zero-amplitude point. Spatial observations require comparison.")
    write(out,receipt)
    return code


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for field in ("request","artifact","cache","out","states","work"):
        p.add_argument("--"+field,type=Path,required=True)
    sys.exit(run(p.parse_args()))
