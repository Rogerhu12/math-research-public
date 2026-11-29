#!/usr/bin/env python3
"""Bind the original M64 pre-J14 state and measure its full unmodified residual."""
import hashlib
import json
from pathlib import Path

import numpy as np

G = 0.03896961394493633
TARGET = 0.142959706
FIELD = "7b0a0dbe2e1a0e42b971b6ebf86fe21a5492d44ec309ca215297c414424e901a"
INDEX = "2026-11-29-f9f458c8-plain-gauge-native-terminal-index.json"
SOURCE_COMMIT = "3c2e914094204d438cc383e35ca646a9aabf8b40"


def digest(p):
    with p.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read(p):
    return json.loads(p.read_text())


def archived(folder, repo):
    topic = repo / "topics/visible-flex-held-10pct"
    index_path = topic / "notes" / INDEX
    body = index_path.read_bytes()
    assert hashlib.sha1(b"blob "+str(len(body)).encode()+b"\0"+body).hexdigest() == "13751234553f7f310896ee878a218c39369aafd2"
    index = read(index_path)
    expected = index["complete_retained_filenames_sha256"]
    assert len(expected) == 29 and index["origin_run_id"] == 46273797779
    assert index["original_zip_sha256"] == "225fbe74070156ba35929b34bea691c1afceafa38c42bbb640185c988a911049"
    actual = {str(p.relative_to(folder)): digest(p) for p in folder.rglob("*") if p.is_file()}
    assert actual == expected
    receipt = read(folder / "receipt.json")
    assert receipt["source_commit"] == SOURCE_COMMIT and receipt["accepted"] == []
    old = folder / "last-full-Newton-input"
    pointer = read(old / "latest-unaccepted-nodal-checkpoint.json")
    assert (pointer["accepted_bvp"] is False and pointer["before_full_J_assembly"] is True
            and (pointer["checkpoint_ordinal"], pointer["nodes"], pointer["state_components"],
                 pointer["parameters"]) == (14,3727,193,64))
    assert pointer["file"] == "unaccepted-nodal-before-jac-0014.npz"
    field = old / pointer["file"]
    assert digest(field) == pointer["sha256"] == FIELD
    return folder / "cold-seed", field


def bind(folder, repo, options, initial):
    cold, field = archived(folder, repo)
    assert digest(initial) == digest(field)
    original = folder / "last-full-Newton-input"
    pointer = read(original / "latest-unaccepted-nodal-checkpoint.json")
    record = read(original / "run.json")
    frozen = read(original / "command.json")
    oldopts, opts = (dict(zip(seq[::2],seq[1::2])) for seq in (frozen["command"],options))
    assert set(oldopts) == set(opts)
    paths = {"--source-topic","--short-bridge","--profile","--chart","--port","--core-module","--core-config"}
    for key in opts.keys() - paths:
        assert opts[key] == oldopts[key], key
    # The original solver staged core-config.json from the exact core.json;
    # its raw-restart was the previous M64 cold seed, whose bytes were retained.
    mapped = {o:Path(opts[k]) for k,o in oldopts.items() if k in paths}
    archived_command = original / "command.json"
    original_command = str(Path(oldopts["--core-config"]).parent / "command.json")
    mapped[original_command] = archived_command
    legacy_args = record["command"]
    for k,path in (("--raw-restart",cold/"initial.npz"),("--core-config",Path(opts["--core-config"]))):
        mapped[legacy_args[legacy_args.index(k)+1]]=path
    source_prefix = oldopts["--source-topic"].rstrip("/") + "/"
    repo_marker = "/topics/visible-flex-held-10pct/scripts/"
    bindings = {}
    all_rows = [row for table in (record["source_hashes"],record["inputs"],pointer["original_source_hashes"])
                for row in table.items()]
    for old_name,sha in all_rows:
        if old_name in bindings and bindings[old_name] != sha:
            raise ValueError("Original source receipts disagree: "+old_name)
        if old_name in mapped:
            path = mapped[old_name]
        elif old_name.startswith(source_prefix):
            path = Path(opts["--source-topic"]) / old_name[len(source_prefix):]
        elif repo_marker in old_name:
            path = repo / repo_marker.strip("/") / old_name.split(repo_marker,1)[1]
        else:
            raise ValueError("Unrecognized original source binding: "+old_name)
        assert digest(path) == sha, (old_name, path.name)
        bindings[old_name] = sha
    assert record["modes"]==64 and record["angular"]==2048
    assert record["core_settings"] == {"homotopy":0., "gauge_design":G, "q_scale":.012}
    assert read(Path(opts["--core-config"])) == record["core_settings"]
    assert read(Path(opts["--profile"])) == record["physical_profile"]
    assert read(Path(opts["--chart"])) == record["angular_chart"]
    port = read(Path(opts["--port"]))
    assert port["parameters"] == record["physical_tail_parameters"] and len(port["modes"]) == 64
    cut = {**port["cut"], "_prefix_bridge":record["physical_profile"]["prefix_bridge"]}
    assert cut == record["physical_tail_cut"] and len(port["linearSlope"]) == 64
    assert not record["actual_tail_requested"] and not record["solver_success"]
    assert frozen["raw_sha256"] == digest(cold/"initial.npz")
    with np.load(initial,allow_pickle=False) as z:
        assert set(z.files)=={"x","y","p","pscale"}
        assert (z["x"].shape,z["y"].shape,z["p"].shape,z["pscale"].shape)==((3727,),(193,3727),(64,),(63,))
        assert all(np.isfinite(z[k]).all() for k in z.files) and np.all(np.diff(z["x"])>0)
        assert z["x"][0]==0 and z["x"][-1]==1 and np.all(z["pscale"]>0)
        assert np.array_equal(z["pscale"],record["parameter_scales"])
    return {"origin_run_id":46273797779,"origin_job_id":141380363059,"origin_checkpoint_ordinal":14,
            "source_sha256":bindings,"stage_command_sha256":digest(archived_command),"field_sha256":FIELD,"gauge":G,"target_gauge":TARGET,
            "nodes":3727,"state_rows":193,"control_rows":64,"boundary_rows":257,
            "full_linear_dimension":193*3727+64,"old_factors_retained":False}


def diagnose(options, initial, identity, output):
    from resume_f9f458c8_newton import make_model
    from resume_f9f458c8_slow36_cartesian import residual_cells, boundary, summary
    with np.load(initial,allow_pickle=False) as z:
        x,y,p,scale=[z[k] for k in ("x","y","p","pscale")]
    model = make_model(options)
    assert np.array_equal(model.pscale,scale)
    model.initial(p)
    core = model._core.summary()
    physical = np.asarray(core["coefficients"])
    if (physical.shape!=(64,) or core["gauge_current"]!=G or
            not np.array_equal(physical[1:],p[1:]*scale)):
        raise ValueError("The native core differs from the stored 63 higher physical controls")
    flow = model.flow(p[0])
    domain = {}
    before = flow.frame
    def frame(s,*args,**kwargs):
        result = before(s,*args,**kwargs)
        m = np.asarray(result["margin"]).real
        i,j=np.unravel_index(np.argmin(m),m.shape)
        if float(m[i,j])<domain.get("minimum",float("inf")):
            domain.update(minimum=float(m[i,j]),s=float(s[i]),angular_node=int(j),angle_count=m.shape[1])
        return result
    flow.frame = frame
    bc = boundary(model,y,p)
    rows = residual_cells(model,x,y,p,len(x)-1)
    full = summary(rows)
    exceptions = [{"cell":row["cell"],"reason":row["error"]} for row in rows if "error" in row]
    ok = ("error" not in bc and full["all_evaluated"] and len(rows)==3726
          and domain.get("minimum",-1)>0)
    report = dict(identity=identity,passed_domain_and_finite_rows=ok,newton_updates=0,bvp_accepted=False,
        complete_cell_count=len(rows),failed_cell_count=len(exceptions),first_twenty_failures=exceptions[:20],
        full_rms_max=full["full_rms_max"],worst_evaluated=full["worst_evaluated"],native_domain=domain,
        maximum_collocation_residual=max((r["collocation_max"] for r in rows if "collocation_max" in r),default=None),
        boundary=bc,actual_delta=float(model.cfg["delta"]+p[0]),actual_core=model._core.summary())
    output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k not in ("identity","boundary","actual_core")},allow_nan=False))
    print(json.dumps({"boundary":{k:v for k,v in bc.items() if not k.endswith("rows")},
          "rows":identity["boundary_rows"],"diagnostic_sha256":digest(output),
          "original_field_sha256":FIELD},allow_nan=False))
    if not ok:
        raise ValueError("The saved full state failed the original finite row/domain check")
