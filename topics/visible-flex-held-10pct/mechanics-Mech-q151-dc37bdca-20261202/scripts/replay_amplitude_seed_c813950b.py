"""Replay the frozen compact fixed-C entry point without invoking its final native pass."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def compare_states(prior,current,states,basename,full_local):
    a=json.loads((prior/basename).read_text())
    b=json.loads((current/basename).read_text())
    if (a["mesh"]!=b["mesh"] or a["parameters"]!=b["parameters"] or
            a["script_sha256"]!=b["script_sha256"] or a["input_sha256"]!=b["input_sha256"]):
        raise ValueError("Frozen geometry, shell sources, or parameters changed")
    if a["source_commit"]!=full_local["source_commit"] or a["run_id"]!=full_local["run_id"]:
        raise ValueError("Local manifest identifies a different source")
    left={r["fraction"]:r for r in full_local["records"]}
    for row in a["records"]:
        # The original public from_B heartbeat stopped at six of thirteen
        # points; the full local receipt was preserved before the restart.
        known=left[row["fraction"]]
        if any(known[k]!=row[k] for k in known):
            raise ValueError("Public local heartbeat differs from the saved full local manifest")
    if len(a["records"])==len(left) and sha(prior/basename)!=full_local["receipt_sha256"]:
        raise ValueError("Full public baseline differs from the local receipt bytes")
    right={r["fraction"]:r for r in b["records"]}
    fractions=set(b["parameters"]["fractions"])
    if set(left)!=fractions or set(right)!=fractions:
        raise ValueError("The full fixed-C branch did not replay")
    checks=[]
    for frac in sorted(fractions):
        old,new=left[frac],right[frac]
        current_file=states/new["state"]["file"]
        actual=sha(current_file)
        if actual!=new["state"]["sha256"]:
            raise ValueError("Replay coefficient file does not match its measured receipt")
        checks.append(dict(direction=b["continuation_direction"],fraction=frac,
            file=current_file.name,local_sha256=old["state"]["sha256"],cloud_sha256=actual,
            identical=actual==old["state"]["sha256"],compact_U_difference_J=new["U_J"]-old["U_J"],
            compact_C_difference_mm=new["C_mm"]-old["C_mm"],
            compact_membrane_peak_difference_percentage_points=new["mid_peak_pct"]-old["mid_peak_pct"],
            compact_face_peak_difference_percentage_points=new["face_peak_pct"]-old["face_peak_pct"],
            cloud_compact_dual=new["projected_gradient_dual_norm"],
            cloud_compact_stable=new["stable_fixed_C"],cloud_compact_converged=new["converged"]))
    return checks


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("request","seed","prior","cache","out","states"):
        p.add_argument("--"+name,type=Path,required=True)
    a=p.parse_args()
    request=json.loads(a.request.read_text())
    par=a.seed/"parameters"/request["parameters"]
    if sha(par)!=request["parameter_sha256"]:
        raise ValueError("Original parameter bytes differ")
    sys.path.insert(0,str((a.seed/"scripts").resolve()))
    import run_amplitude

    def stop_after_compact(model,shapes,controls,paths,case,level,cfg,out,states,cache,stage):
        if stage!="fixed" or any(c["kind"]!="fixed" for c in controls) or len(paths)!=2:
            raise ValueError("Expected the two fixed-amplitude continuations")
        if len(shapes)!=2*len(cfg["fractions"]):
            raise ValueError("Missing compact states")

    original_sha=os.environ["GITHUB_SHA"]
    os.environ["GITHUB_SHA"]=request["seed_ref"]
    run_amplitude.finalize=stop_after_compact
    sys.argv=["run_amplitude.py","--cache",str(a.cache),"--parameters",str(par),"--case",request["case"],
              "--level",request["level"],"--mode","fixed","--alpha",str(request["alpha"]),
              "--out",str(a.out),"--states",str(a.states)]
    run_amplitude.main()
    os.environ["GITHUB_SHA"]=original_sha
    checks=[]
    paths=[]
    for direction in ("from_A","from_B"):
        name=f"{request['case']}_{request['level']}_a{request['alpha']:g}_{direction}.json"
        local=request["original_local_receipts"][name]
        checks.extend(compare_states(a.prior,a.out,a.states,name,local))
        paths.append(dict(file=name,local_receipt_sha256=local["receipt_sha256"],
                          prior_public_heartbeat_sha256=sha(a.prior/name),cloud_receipt_sha256=sha(a.out/name)))
    run_amplitude.write(a.out/"seed_replay_identity.json",dict(schema=1,mode=request["mode"],
        run_id=os.environ["GITHUB_RUN_ID"],workflow_source_commit=original_sha,
        compact_source_commit=request["seed_ref"],native_source_commit=request["native_ref"],
        replay_driver_sha256=sha(Path(__file__)),parameters_sha256=sha(par),request_sha256=sha(a.request),
        receipts=paths,matched_bytes=sum(r["identical"] for r in checks),total=len(checks),states=checks))


if __name__=="__main__":
    main()

