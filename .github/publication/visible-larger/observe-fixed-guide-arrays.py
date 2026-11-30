"""Read original Actions records for Run140 and publication 102. This starts no solver."""
import collections
import json
import os
from pathlib import Path
import subprocess
import tempfile

import publish as p

SCIENCE = 46368412898
SCIENCE_JOB = 141679376951
PUBLICATION = 46394412206
PUBLICATION_JOB = 141764634711
SOURCE = "ca7fb85e97e994845d95867834018b14dd34ca48"
PREVIOUS = "f608d6a23e5caeecd611e6a7fa26b1c3879b7a95"
out = {"schema": "original-Run140-physical-and-whole-Gram-observations-v1", "runs": []}

def select(e, names):
    return {name: e[name] for name in names.split() if name in e}

def append(job, name, row, line, stamp):
    job.setdefault("observed_events", {}).setdefault(name, []).append(
        {"line": line, "utc": stamp, **row}
    )

def science(job, e, name, line, stamp):
    row = None
    if name == "Run140-actual-six-row-physical-response":
        row = select(e, "level free_modes address actual_riesz")
    elif name == "Run140-actual-projected-quadratic":
        row = select(e, "mode eigenvalues max_abs_projected_pair_first")
    elif name == "Run140-no-negative-represented-pair-curvature":
        info = e.get("projected", {})
        row = {"mode": e.get("mode"), "projected": select(info, "six_eigenvalues support_dimension quadratic_eigenvalues_on_support")}
    elif name in ("Run140-actual-minimax-parent", "Run140-actual-result"):
        row = select(e, "level physical target chart peaks sites active_modes physical_sha frozen chart_sha terminal_accepted_count terminal_common_grid_peak terminal_all_original_grid_peaks terminal_whole_geometry rational_vs_nominal_jets exact_nest_parent_sha256 own_source solver_sources fixed_scientific_source_commit")
    elif name == "Run140-true-accepted-position":
        row = select(e, "level position previous target chart frozen_spatial_group external_alpha_hex sites peaks actual_signed_observations geometry exact_nest_parent rational_vs_nominal_spectral_bound coefficient_sha256 normalized_worst")
        direction=e.get("direction")
        if isinstance(direction,dict):
            row["direction_method"]=select(direction,"method kind construction class mode direction side")
        for k in ("accepted_common_grid_peak","common_peak","original_grid_peaks","whole_geometry","new_peaks","prior_peaks"):
            if k in e:
                row[k] = e[k]
    elif name == "actual-correlated-chart-Gram-result":
        original = {k:v for k,v in e.items() if k not in ("stage", "receipt")}
        exact = (json.dumps(original, indent=2, allow_nan=False) + "\n").encode()
        row = {"exact_pretty_report_bytes": len(exact), "reconstructed_sha256": p.sha(exact),
               "emitted_receipt": e.get("receipt"),
               "identity_matches": p.sha(exact) == e.get("receipt"),
               "reported": select(original, "whole_domain threshold remaining passed_upper true_point_lower rigorous_upper strict_whole_descent bridge_upper_at_most_one_part_per_million")}
        for k,v in original.items():
            if isinstance(v,dict):
                measured = select(v,"whole_domain threshold remaining passed_upper true_point_lower rigorous_upper strict_whole_descent bridge_upper_at_most_one_part_per_million lower upper unresolved failed passed")
                if measured:
                    row.setdefault("nested_reported",{})[k] = measured
        # Bind the entire source-ordered result inside this finite semantic summary.
        # Its digest must also be compared to the host-return file identity.
        if len(exact) < 20000:
            row["complete_returned_Gram_fields"] = original
    elif name in ("Run140-actual-science-pid","Run140-actual-host-return","Run140-production-terminal",
                  "Run140-original-optimizer-entered","Run140-no-accepted-physical-update",
                  "Run140-original-budget-exhausted","Run140-actual-public-main-pull",
                  "Run140-exact-parent-recovered-on-this-worker","Run140-reconstructed-original-material-parent",
                  "Run140-exact-physical-refinement","Run140-new-actual-entire-geometry",
                  "Run140-selected-actual-whole-geometry-field","Run140-actual-immutable-family"):
        row = {k:v for k,v in e.items() if k not in ("stage","event")}
    if row is not None:
        append(job, name, row, line, stamp)

def read(job, is_science):
    proc = subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job["id"])+"/logs"],
                          env=dict(os.environ,GH_TOKEN=p.api_token),capture_output=True)
    if proc.returncode:
        job["original_log_error"] = {"exit":proc.returncode, "error":proc.stderr.decode("utf8","replace")[:300]}
        return
    raw = proc.stdout
    job["original_log"] = {"bytes":len(raw),"sha256":p.sha(raw),"git_blob_sha":p.gitsha(raw)}
    counts = collections.Counter()
    for n,b in enumerate(raw.splitlines(),1):
        i=b.find(b"{")
        if i<0:
            continue
        try:
            e=json.loads(b[i:])
        except (ValueError,UnicodeError):
            continue
        if not isinstance(e,dict):
            continue
        name=e.get("stage") or e.get("event") or e.get("kind")
        if not isinstance(name,str):
            continue
        counts[name]+=1
        stamp=b.split(b" ",1)[0].decode("ascii","replace")
        if is_science:
            science(job,e,name,n,stamp)
        elif any(k in name.lower() for k in ("pull","publish","push","commit")):
            row={k:v for k,v in e.items() if k not in ("stage","event") and (isinstance(v,(int,bool)) or isinstance(v,str) and len(v)<400)}
            append(job,name,row,n,stamp)
    job["event_counts"]=dict(counts)

for run,selected,science_run in ((SCIENCE,SCIENCE_JOB,True),(PUBLICATION,PUBLICATION_JOB,False)):
    m=p.api(f"actions/runs/{run}")
    if science_run and m["head_sha"]!=SOURCE:
        raise ValueError("Unexpected original source")
    row=select(m,"id head_sha run_attempt status conclusion run_started_at updated_at")
    row["jobs"]=[]
    for item in p.api(f"actions/runs/{run}/attempts/1/jobs?per_page=100")["jobs"]:
        job=select(item,"id name status conclusion started_at completed_at")
        job["steps"]=[select(s,"name status conclusion started_at completed_at") for s in item.get("steps",[]) if s.get("started_at")]
        row["jobs"].append(job)
        if job["id"]==selected:
            read(job,science_run)
    out["runs"].append(row)

with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
    repo=Path(tmp)/"main"
    p.call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=8","--no-checkout","https://github.com/"+p.REPO+".git",str(repo))
    paths=["README.md",p.TOPIC+"README.md"]
    p.call(repo,"sparse-checkout","init","--no-cone")
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("".join("/"+q+"\n" for q in paths)).encode())
    p.call(repo,"checkout","main")
    p.call(repo,"pull","--rebase","origin","main")
    head=p.line(repo,"rev-parse","HEAD")
    p.call(repo,"fetch","--filter=blob:none","--depth=1","origin",PREVIOUS)
    diff=p.call(repo,"diff",PREVIOUS,head,"--",*paths).stdout.decode("utf8")
    from datetime import datetime, timezone
    out["actual_pull"]={"head":head,"utc":datetime.now(timezone.utc).isoformat(),"previous":PREVIOUS,
                        "readmes":{q:p.line(repo,"rev-parse",head+":"+q) for q in paths},"actual_diff":diff}
raw=(json.dumps(out,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n").encode()
if not 0<len(raw)<100000:
    raise ValueError(f"Complete semantic summary has unexpected size {len(raw)}")
r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
if r["sha"]!=p.gitsha(raw):
    raise ValueError("Summary Git identity differs")
identity={"bytes":len(raw),"sha256":p.sha(raw),"git_blob_sha":r["sha"]}
print(json.dumps(identity),flush=True)
with open(os.environ["GITHUB_OUTPUT"],"a") as stream:
    for k,v in identity.items():
        print(f"{k}={v}",file=stream)
