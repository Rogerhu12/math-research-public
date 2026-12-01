#!/usr/bin/env python3
"""Original full-domain Run158 post-certificate and immutable proof ledger.

This entry consumes actual completed parents. It neither runs nor changes
the original design/refinement solver. No quick or preflight command exists.
"""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime,timezone
import hashlib
import importlib
import importlib.metadata
import ctypes
import json
import math
import os
from pathlib import Path
import platform
import signal
import sqlite3
import subprocess
import sys
import time
import traceback
import zlib
import numpy as np
from run158_certificate_arithmetic import RangeFailure
from run158_certificate_geometry import (
    World,ORIGINAL_SOURCE_COMMIT,ORIGINAL_PYTHON_FILES,ELLIPTIC_TERMS,
)

CONFIG={
 "schema":"run158-original-post-certificate-budget-v1",
 "original_source_commit":ORIGINAL_SOURCE_COMMIT,
 "original_final_stage":"F3",
 "initial_cover":{"charts":4,"u_cells":8,"angular_z_cells":16,"time_cells":4},
 "levels":[
  {"name":"C1","local_total_degree":3,"split_budget":40000},
  {"name":"C2","local_total_degree":5,"split_budget":160000},
  {"name":"C3","local_total_degree":7,"split_budget":640000}],
 "worker_complete_box_evaluations":256,
 "maximum_depth_per_axis":36,
 "elliptic_series_terms":256,
 "rational_scalar_exp_terms":48,
 "rational_scalar_sine_cosine_terms":41,
 "rational_scalar_atan_terms":96,
 "taylor_atan_terms":48,
 "radius":[13,50],"world_radius":[13,10],"relative_spectral_tolerance":[1,1000000],
 "arithmetic":"outward binary64 intervals; explicit contraction graph error; exact-rational elementary constants",
 "continuation":"all unresolved leaves and their actual immutable source/state identity",
 "scientific_stop":"a complete classified cover, or the full declared unresolved-domain budgets; never a sample or a shorter preliminary run",
}

_STOP=False

def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)

def digest(obj):
    return hashlib.sha256(canonical(obj).encode()).hexdigest()

def utc():
    return datetime.now(timezone.utc).isoformat().replace("+00:00","Z")

def file_identity(path):
    path=Path(path);h=hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda:stream.read(1024*1024),b""):h.update(block)
    return {"bytes":path.stat().st_size,"sha256":h.hexdigest()}

def atomic_json(path,obj):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+".tmp")
    tmp.write_text(json.dumps(obj,sort_keys=True,indent=2,allow_nan=False)+"\n")
    os.replace(tmp,path)

def code_identity():
    here=Path(__file__).resolve().parent
    names=("run158_certificate_arithmetic.py","run158_certificate_geometry.py",
           "run158_certificate_driver.py")
    return {name:file_identity(here/name) for name in names}

def environment():
    return {"python":sys.version,"numpy":np.__version__,"platform":platform.platform(),
            "machine":platform.machine(),"float_mantissa_bits":sys.float_info.mant_dig,
            "pid":os.getpid(),"github_run_id":os.environ.get("GITHUB_RUN_ID"),
            "github_attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),
            "certificate_source_commit":os.environ.get("RUN158_CERTIFICATE_SOURCE_COMMIT"),
            "original_root_run":os.environ.get("RUN158_ROOT_RUN")}

def _signal(signum,frame):
    global _STOP
    _STOP=True

def check_hex(s):
    return isinstance(s,str) and len(s)==64 and all(c in "0123456789abcdef" for c in s)

def under(root,relative):
    if not isinstance(relative,str) or not relative:raise RuntimeError("missing actual parent path")
    p=(root/relative).resolve()
    if not p.is_relative_to(root.resolve()):raise RuntimeError("parent file lies outside its restored input root")
    return p

def validate_input(args):
    source=Path(args.original_source).resolve()
    actual_head=subprocess.check_output(["git","-C",str(source),"rev-parse","HEAD"],text=True).strip()
    if actual_head!=ORIGINAL_SOURCE_COMMIT:
        raise RuntimeError("Original scientific checkout is not the immutable Run158 source")
    science=source/"topics/visible-flex-larger-amplitude/scripts/run158_spindle_cores"
    actual_original={name:file_identity(science/name) for name in ORIGINAL_PYTHON_FILES}
    if actual_original!=ORIGINAL_PYTHON_FILES:
        raise RuntimeError("Original analytic formulas differ from the reviewed complete source")
    params=json.loads(Path(args.parameters).read_text())
    if params.get("algorithm")!=CONFIG:
        raise RuntimeError("Original full certificate budget differs")
    binding=json.loads(Path(args.input_binding).read_text())
    if binding.get("schema")!="run158-actual-final-certificate-parent-v1":
        raise RuntimeError("An actual finalized parent binding is required")
    if binding.get("original_source_commit")!=ORIGINAL_SOURCE_COMMIT:
        raise RuntimeError("Parent uses a different original source")
    if type(binding.get("original_root_run")) is not int or binding["original_root_run"]<=0:
        raise RuntimeError("Missing actual original root run")
    if binding["original_root_run"]!=params["expected_original_root_run"]:
        raise RuntimeError("Parent belongs to a different actual original Run158 execution")
    certificate_head=subprocess.check_output(
        ["git","-C",str(Path(__file__).resolve().parent),"rev-parse","HEAD"],text=True).strip()
    if binding.get("certificate_source_commit")!=certificate_head:
        raise RuntimeError("The actual independent certificate checkout differs from its parent binding")
    arts=binding.get("actual_parent_artifacts",[])
    if not arts:
        raise RuntimeError("No verified complete original artifact parent")
    for a in arts:
        if (type(a.get("run_id")) is not int or a["run_id"]<=0 or
            type(a.get("artifact_id")) is not int or a["artifact_id"]<=0 or
            type(a.get("archive_bytes")) is not int or a["archive_bytes"]<=0 or
            not check_hex(a.get("download_sha256")) or
            not isinstance(a.get("artifact_name"),str) or not a["artifact_name"]):
            raise RuntimeError("Incomplete actual artifact identity")
    files=binding.get("files",{})
    roles=("frozen_record","frozen_input","F1_complete","F2_complete","F3_complete","refinement_record")
    if set(files)!=set(roles):raise RuntimeError("All original frozen and complete refinement parents are required")
    root=Path(args.input_root).resolve();paths={}
    actual_files={}
    for role in roles:
        row=files[role];path=under(root,row.get("path"))
        actual=file_identity(path)
        if actual!={"bytes":row.get("bytes"),"sha256":row.get("sha256")}:
            raise RuntimeError("Restored original parent bytes differ: "+role)
        paths[role]=path;actual_files[role]={"path":row["path"],**actual}
    expected_code=binding.get("certificate_files")
    if expected_code!=code_identity():
        raise RuntimeError("Certificate code is not the actually bound reviewed source")
    if binding.get("parameter_identity")!=file_identity(args.parameters):
        raise RuntimeError("Certificate parameters are not the actual bound original parameters")
    if sys.float_info.radix!=2 or sys.float_info.mant_dig!=53 or np.dtype(np.float64).itemsize!=8:
        raise RuntimeError("The declared binary64 arithmetic environment is unavailable")
    env=params["environment"]
    if ".".join(map(str,sys.version_info[:3]))!=env["python"]:
        raise RuntimeError("The pinned actual Python version differs")
    for package,version in env["package_versions"].items():
        if importlib.metadata.version(package)!=version:
            raise RuntimeError("The pinned actual package version differs: "+package)
    if np.__version__!=env["package_versions"]["numpy"]:
        raise RuntimeError("The loaded actual NumPy version differs")
    libc=ctypes.CDLL(None)
    fegetround=libc.fegetround;fegetround.restype=ctypes.c_int
    if fegetround()!=0 or sys.float_info.rounds!=1:
        raise RuntimeError("The declared round-to-nearest IEEE environment is unavailable")
    if ELLIPTIC_TERMS!=CONFIG["elliptic_series_terms"]:
        raise RuntimeError("Integral representation budget changed")
    sys.path.insert(0,str(science))
    original_solver=importlib.import_module("run158_spindle_solver")
    original_geometry=importlib.import_module("run158_spindle_geometry")
    if original_solver.source_identity()!=ORIGINAL_PYTHON_FILES:
        raise RuntimeError("Original state validator loaded different scientific modules")
    frozen=json.loads(paths["frozen_record"].read_text())
    if file_identity(paths["frozen_record"])!=params["expected_frozen_record"]:
        raise RuntimeError("The original once-only frozen record differs from the actual published selection")
    original_manifest=original_geometry.sha_json(original_geometry.manifest())
    if frozen.get("manifest_hash")!=original_manifest:
        raise RuntimeError("Frozen original manifest differs")
    descriptor=frozen["descriptor"]
    metric=np.array([float.fromhex(v) for v in descriptor["coeff_hex"]],dtype=np.float64)
    metric_hash=original_geometry.sha_json(original_geometry.metric_descriptor(metric))
    if (metric_hash!=frozen["sha256"] or original_geometry.sha_json(descriptor)!=metric_hash
            or metric_hash!=params["expected_frozen_metric_sha256"]):
        raise RuntimeError("Frozen actual metric bytes or full definition differ")
    chosen=int(frozen["chosen_seed"])
    _,d3meta=original_solver.validate_state(paths["frozen_input"],original_geometry.STAGES[2],
                                            chosen,metric_hash,metric,complete=True)
    allmeta={};states={}
    for stage in original_geometry.STAGES[3:]:
        x,meta=original_solver.validate_state(paths[stage.name+"_complete"],stage,
                chosen,metric_hash,metric,complete=True)
        states[stage.name]=x;allmeta[stage.name]=meta
    refinement=json.loads(paths["refinement_record"].read_text())
    if (refinement.get("frozen_metric_hash")!=metric_hash or
        refinement.get("manifest_hash")!=original_manifest or
        refinement.get("stages_complete")!=["F1","F2","F3"]):
        raise RuntimeError("All original refinement budgets must actually have completed")
    stage=original_geometry.STAGES[-1];layout=original_geometry.Layout(stage)
    fields=layout.split(states["F3"])
    if not np.array_equal(fields["metric"],metric):
        raise RuntimeError("Final world carries a different frozen metric")
    actual={
      "schema":"run158-immutable-continuous-certificate-input-v1",
      "actual_parent_binding":binding,"binding_file":file_identity(args.input_binding),
      "original_source_commit":actual_head,"original_source_files":actual_original,
      "actual_certificate_source_commit":certificate_head,
      "actual_input_files":actual_files,"actual_frozen_metric_sha256":metric_hash,
      "actual_frozen_input_x_sha256":d3meta["x_sha256"],
      "actual_final_x_sha256":allmeta["F3"]["x_sha256"],
      "actual_metric_vector_sha256":hashlib.sha256(np.asarray(metric,dtype="<f8").tobytes()).hexdigest(),
      "original_scientific_manifest_sha256":original_manifest,
      "actual_completed_stage_counts":{s.name:allmeta[s.name]["completed_steps"] for s in original_geometry.STAGES[3:]},
      "actual_certificate_source":code_identity(),"parameter_file":file_identity(args.parameters),
      "original_certificate_algorithm":CONFIG}
    return actual,stage,fields,refinement

def connect(path):
    db=sqlite3.connect(path)
    db.row_factory=sqlite3.Row
    db.execute("PRAGMA journal_mode=DELETE")
    db.execute("PRAGMA synchronous=FULL")
    db.execute("PRAGMA foreign_keys=ON")
    return db

def setmeta(db,key,value):
    db.execute("INSERT OR REPLACE INTO meta(key,value) VALUES(?,?)",(key,canonical(value)))

def getmeta(db,key):
    row=db.execute("SELECT value FROM meta WHERE key=?",(key,)).fetchone()
    return None if row is None else json.loads(row["value"])

def create_ledger(db,actual):
    db.executescript("""
    CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY,value TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS stages(
      idx INTEGER PRIMARY KEY,name TEXT NOT NULL,degree INTEGER NOT NULL,
      split_budget INTEGER NOT NULL,used_splits INTEGER NOT NULL DEFAULT 0,
      evaluations INTEGER NOT NULL DEFAULT 0,complete INTEGER NOT NULL DEFAULT 0);
    CREATE TABLE IF NOT EXISTS nodes(
      id INTEGER PRIMARY KEY AUTOINCREMENT,root_label TEXT NOT NULL,parent INTEGER,
      chart INTEGER NOT NULL,u0 REAL NOT NULL,u1 REAL NOT NULL,z0 REAL NOT NULL,z1 REAL NOT NULL,
      t0 REAL NOT NULL,t1 REAL NOT NULL,du INTEGER NOT NULL,dz INTEGER NOT NULL,dt INTEGER NOT NULL,
      kind TEXT NOT NULL,status TEXT NOT NULL,level INTEGER NOT NULL,
      priority REAL NOT NULL DEFAULT 0,result_sha TEXT,result_serial INTEGER,left_id INTEGER,right_id INTEGER);
    CREATE INDEX IF NOT EXISTS leaf_status ON nodes(kind,status,level,priority);
    CREATE TABLE IF NOT EXISTS workers(sha TEXT PRIMARY KEY,actual_worker_json TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS evaluations(
      serial INTEGER PRIMARY KEY AUTOINCREMENT,node INTEGER NOT NULL,level INTEGER NOT NULL,
      binding_sha TEXT NOT NULL,result_sha TEXT NOT NULL,result_zlib BLOB NOT NULL,
      actual_worker_sha TEXT NOT NULL,completed_utc TEXT NOT NULL);
    CREATE INDEX IF NOT EXISTS evaluation_level ON evaluations(level);
    """)
    saved=getmeta(db,"actual_input")
    if saved is not None:
        if saved!=actual:raise RuntimeError("Ledger belongs to a different whole input, source, parent or budget")
        return
    if db.execute("SELECT COUNT(*) n FROM nodes").fetchone()["n"]:
        raise RuntimeError("Existing nodes have no original immutable input")
    with db:
        setmeta(db,"actual_input",actual);setmeta(db,"binding_sha256",digest(actual))
        setmeta(db,"created_utc",utc());setmeta(db,"terminal",None)
        for i,level in enumerate(CONFIG["levels"]):
            db.execute("INSERT INTO stages(idx,name,degree,split_budget) VALUES(?,?,?,?)",
                       (i,level["name"],level["local_total_degree"],level["split_budget"]))
        init=CONFIG["initial_cover"];nu=init["u_cells"];nz=init["angular_z_cells"];nt=init["time_cells"]
        for chart in range(4):
            for k in range(nt):
                for j in range(nz):
                    for i in range(nu):
                        root=f"chart-{chart}:u-{i}:z-{j}:T-{k}"
                        db.execute("""INSERT INTO nodes(
                         root_label,parent,chart,u0,u1,z0,z1,t0,t1,du,dz,dt,kind,status,level)
                         VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                         (root,None,chart,i/nu,(i+1)/nu,-.5+j/nz,-.5+(j+1)/nz,
                          k/nt,(k+1)/nt,0,0,0,"leaf","pending",-1))

def node_box(node):
    return (node["u0"],node["u1"],node["z0"],node["z1"],node["t0"],node["t1"],node["chart"])

def select_split_axis(node,stage):
    mid=(node["u0"]+node["u1"])/2
    radial_scale=stage.nr/math.sqrt(max(mid*(1-mid),1/(stage.nr*stage.nr)))
    weights=[(node["u1"]-node["u0"])*radial_scale,
             (node["z1"]-node["z0"])*(4*stage.nm),
             (node["t1"]-node["t0"])*stage.nt]
    depths=[node["du"],node["dz"],node["dt"]]
    allowed=[j for j in range(3) if depths[j]<CONFIG["maximum_depth_per_axis"]]
    return max(allowed,key=lambda j:(weights[j],-j)) if allowed else None

def split_node(db,node,level,axis):
    box=list(node_box(node));start=2*axis
    middle=(box[start]+box[start+1])/2
    if not box[start]<middle<box[start+1]:
        raise RuntimeError("Declared exact dyadic split lost distinct endpoints")
    left=box.copy();right=box.copy();left[start+1]=middle;right[start]=middle
    depth=[node["du"],node["dz"],node["dt"]];depth[axis]+=1
    children=[]
    with db:
        for b in (left,right):
            cur=db.execute("""INSERT INTO nodes(
               root_label,parent,chart,u0,u1,z0,z1,t0,t1,du,dz,dt,kind,status,level)
               VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
               (node["root_label"],node["id"],b[6],*b[:6],*depth,"leaf","pending",-1))
            children.append(cur.lastrowid)
        db.execute("UPDATE nodes SET kind='internal',status='split',left_id=?,right_id=? WHERE id=?",
                   (children[0],children[1],node["id"]))
        db.execute("UPDATE stages SET used_splits=used_splits+1 WHERE idx=?",(level,))

def result_priority(result):
    if result.get("range_failure"):return 1e100
    score=0.
    for data in result["predicate_enclosures"].values():
        if data["proved_positive"] or data["proved_negative"]:continue
        lo,hi=data["interval"]
        score=max(score,(hi-lo)/(1+min(abs(lo),abs(hi))))
    return min(1e99,max(score,1e-300))

def record_evaluation(db,node,level,result,actual):
    result={**result,"node_id":node["id"],"level_index":level,
            "actual_input_binding_sha256":digest(actual)}
    status=("positive" if result.get("all_predicates_proved") else
            "negative" if result.get("negative_predicates") else "unresolved")
    raw=canonical(result);sha=hashlib.sha256(raw.encode()).hexdigest()
    worker=environment();worker_sha=digest(worker)
    compressed=zlib.compress(raw.encode(),level=6)
    with db:
        db.execute("INSERT OR IGNORE INTO workers(sha,actual_worker_json) VALUES(?,?)",
                   (worker_sha,canonical(worker)))
        cursor=db.execute("""INSERT INTO evaluations(node,level,binding_sha,result_sha,result_zlib,
                      actual_worker_sha,completed_utc) VALUES(?,?,?,?,?,?,?)""",
                   (node["id"],level,digest(actual),sha,sqlite3.Binary(compressed),worker_sha,utc()))
        db.execute("""UPDATE nodes SET status=?,level=?,priority=?,result_sha=?,result_serial=?
                      WHERE id=?""",(status,level,result_priority(result),sha,cursor.lastrowid,node["id"]))
        db.execute("UPDATE stages SET evaluations=evaluations+1 WHERE idx=?",(level,))

def validate_cover(db,actual):
    """Streaming proof of the full closed tree; memory is independent of its size."""
    ini=CONFIG["initial_cover"]
    expected=4*ini["u_cells"]*ini["angular_z_cells"]*ini["time_cells"]
    roots=[dict(r) for r in db.execute("SELECT * FROM nodes WHERE parent IS NULL")]
    if len(roots)!=expected:raise RuntimeError("Incomplete original four-chart root cover")
    rootmap={r["root_label"]:r for r in roots}
    if len(rootmap)!=expected:raise RuntimeError("An original root label is duplicated")
    for chart in range(4):
        for k in range(ini["time_cells"]):
            for j in range(ini["angular_z_cells"]):
                for i in range(ini["u_cells"]):
                    label=f"chart-{chart}:u-{i}:z-{j}:T-{k}"
                    expect=(i/ini["u_cells"],(i+1)/ini["u_cells"],
                            -.5+j/ini["angular_z_cells"],-.5+(j+1)/ini["angular_z_cells"],
                            k/ini["time_cells"],(k+1)/ini["time_cells"],chart)
                    if label not in rootmap or node_box(rootmap[label])!=expect:
                        raise RuntimeError("Original root rectangle differs")
                    if any(rootmap[label][n]!=0 for n in ("du","dz","dt")):
                        raise RuntimeError("Original root depth differs")
    stages=[dict(r) for r in db.execute("SELECT * FROM stages ORDER BY idx")]
    if len(stages)!=len(CONFIG["levels"]):raise RuntimeError("A declared certificate level is absent")
    for index,(row,declared) in enumerate(zip(stages,CONFIG["levels"])):
        if (row["idx"]!=index or row["name"]!=declared["name"] or
            row["degree"]!=declared["local_total_degree"] or
            row["split_budget"]!=declared["split_budget"] or
            not (0<=row["used_splits"]<=declared["split_budget"])):
            raise RuntimeError("The original complete certificate budget changed")
        splits=db.execute("SELECT COUNT(*) n FROM nodes WHERE kind='internal' AND level=?",(index,)).fetchone()["n"]
        evaluations=db.execute("SELECT COUNT(*) n FROM evaluations WHERE level=?",(index,)).fetchone()["n"]
        if splits!=row["used_splits"] or evaluations!=row["evaluations"]:
            raise RuntimeError("Actual split or evaluation counts disagree with the full ledger")
    for row in db.execute("SELECT * FROM workers"):
        if hashlib.sha256(row["actual_worker_json"].encode()).hexdigest()!=row["sha"]:
            raise RuntimeError("Actual complete worker identity changed")
    counts=Counter();by_goal={};gram_upper=0.;witnesses=[];visited=0;internal=0
    cursor=db.execute("SELECT * FROM nodes ORDER BY id")
    while True:
        batch=cursor.fetchmany(128)
        if not batch:break
        for row in batch:
            visited+=1
            if row["parent"] is not None:
                parent=db.execute("SELECT * FROM nodes WHERE id=?",(row["parent"],)).fetchone()
                if (parent is None or parent["id"]>=row["id"] or parent["kind"]!="internal"
                    or row["id"] not in (parent["left_id"],parent["right_id"])
                    or row["chart"]!=parent["chart"] or row["root_label"]!=parent["root_label"]):
                    raise RuntimeError("Orphan, cyclic, duplicate or relabelled child node")
            if row["kind"]=="internal":
                internal+=1
                a=db.execute("SELECT * FROM nodes WHERE id=?",(row["left_id"],)).fetchone()
                b=db.execute("SELECT * FROM nodes WHERE id=?",(row["right_id"],)).fetchone()
                if a is None or b is None or a["id"]==b["id"]:
                    raise RuntimeError("A split is missing two distinct complete children")
                if any(z["parent"]!=row["id"] or z["id"]<=row["id"] or
                       z["chart"]!=row["chart"] or z["root_label"]!=row["root_label"] for z in (a,b)):
                    raise RuntimeError("Changed child coverage identity")
                parent_box=list(node_box(row));left=list(node_box(a));right=list(node_box(b))
                changed=[axis for axis in range(3) if left[2*axis:2*axis+2]!=parent_box[2*axis:2*axis+2]]
                if len(changed)!=1:raise RuntimeError("A split must divide exactly one original coordinate")
                axis=changed[0];mid=(parent_box[2*axis]+parent_box[2*axis+1])/2
                el=parent_box.copy();er=parent_box.copy();el[2*axis+1]=mid;er[2*axis]=mid
                if left!=el or right!=er:raise RuntimeError("A gap or overlap changed the exact dyadic partition")
                for j,name in enumerate(("du","dz","dt")):
                    wanted=row[name]+(j==axis)
                    if a[name]!=wanted or b[name]!=wanted or wanted>CONFIG["maximum_depth_per_axis"]:
                        raise RuntimeError("Child depth differs from its complete original split")
                continue
            if row["kind"]!="leaf" or row["status"]=="pending":
                raise RuntimeError("The full cover contains an unevaluated leaf")
            ev=db.execute("SELECT * FROM evaluations WHERE serial=?",(row["result_serial"],)).fetchone()
            if (ev is None or ev["node"]!=row["id"] or ev["level"]!=row["level"] or
                ev["binding_sha"]!=digest(actual) or ev["result_sha"]!=row["result_sha"]):
                raise RuntimeError("A current leaf lost its actual complete evaluation")
            raw=zlib.decompress(ev["result_zlib"]).decode()
            if hashlib.sha256(raw.encode()).hexdigest()!=row["result_sha"]:
                raise RuntimeError("An actual complete leaf record changed")
            data=json.loads(raw)
            if (data.get("box")!=list(node_box(row)) or data.get("node_id")!=row["id"]
                    or data.get("actual_input_binding_sha256")!=digest(actual)
                    or data.get("level_index")!=row["level"]):
                raise RuntimeError("Leaf does not bind its actual input and whole box")
            if type(row["level"]) is not int or not (0<=row["level"]<len(CONFIG["levels"])):
                raise RuntimeError("Leaf has an undeclared certificate level")
            if data.get("local_model_degree")!=CONFIG["levels"][row["level"]]["local_total_degree"]:
                raise RuntimeError("Leaf has a different original local polynomial degree")
            expected_status=("positive" if data.get("all_predicates_proved") else
                             "negative" if data.get("negative_predicates") else "unresolved")
            if row["status"]!=expected_status and not (row["status"]=="depth_limit" and expected_status=="unresolved"):
                raise RuntimeError("Stored leaf classification differs from its actual complete evaluation")
            if row["status"]=="depth_limit" and any(row[name]!=CONFIG["maximum_depth_per_axis"] for name in ("du","dz","dt")):
                raise RuntimeError("A depth-limited leaf did not reach the original full depth")
            counts[row["status"]]+=1
            if data.get("range_failure"):
                by_goal["range_failure"]=False
            else:
                for name,g in data["predicate_enclosures"].items():
                    by_goal[name]=by_goal.get(name,True) and bool(g["proved_positive"])
                gram_upper=max(gram_upper,float(data["relative_spectral_error_upper"]))
                if data["negative_predicates"] and len(witnesses)<32:
                    witnesses.append({"node_id":row["id"],"box":data["box"],
                                      "negative_predicates":data["negative_predicates"],
                                      "result_sha256":row["result_sha"]})
    if visited!=expected+2*internal:
        raise RuntimeError("The complete forest has missing or extra nodes")
    return {"original_root_boxes":expected,"complete_nodes":visited,"leaf_counts":dict(counts),
            "closed_dyadic_partition_verified":True,"all_goal_positive":by_goal,
            "relative_spectral_error_upper_from_all_resolved_leaf_ranges":
                 gram_upper if "range_failure" not in by_goal else None,
            "first_negative_whole_box_witnesses":witnesses,
            "all_leaf_records_bind_the_same_original_input":True,
            "storage":"lossless zlib complete evaluation records; every prior evaluation retained",
            "coverage_check":"streaming full exact tree and every current leaf, no memory-dependent omission"}

def final_report(db,actual,refinement,reason):
    coverage=validate_cover(db,actual)
    goals=coverage["all_goal_positive"]
    def all_goals(names):
        return "range_failure" not in goals and all(goals.get(n,False) for n in names)
    center=all_goals(("center_lower","center_upper"))
    metric=all_goals(tuple("metric_"+s+"_"+j for s in ("plus","minus") for j in ("00","11","det")))
    immersion=all_goals(("actual_area_squared",))
    support=all_goals(("support_orientation","support_radius_squared"))
    focal=all_goals(("focal_first_minor","focal_determinant"))
    norm=all_goals(("world_radius_squared",))
    embedded=center and immersion and all_goals(("support_orientation",))
    tube=embedded and support and focal
    complete=center and metric and tube and norm
    stages=[dict(r) for r in db.execute("SELECT * FROM stages ORDER BY idx")]
    return {"schema":"run158-actual-continuous-certificate-result-v1",
       "status":"CONTINUOUS_GEOMETRIC_CERTIFICATE_PROVED" if complete else
                "SUFFICIENT_CERTIFICATE_DISPROVED_OR_UNRESOLVED",
       "original_complete_algorithm_termination":reason,
       "actual_input_binding_sha256":digest(actual),
       "actual_original_source_commit":actual["original_source_commit"],
       "actual_final_x_sha256":actual["actual_final_x_sha256"],
       "actual_frozen_metric_sha256":actual["actual_frozen_metric_sha256"],
       "original_algorithm":CONFIG,"actual_stage_accounting":stages,"complete_cover":coverage,
       "all_original_finite_world_coefficients_retained":True,
       "complete_actual_two_core_support_bound_if_center_passes":.61872,
       "center_range_proved_for_all_T":center,
       "continuous_full_relative_spectral_metric_certificate":metric,
       "relative_spectral_metric_bound":1e-6 if metric else None,
       "whole_time_closed_C2_embedding_proved":embedded,
       "global_reach_lower_bound":.26 if tube else None,
       "whole_family_diameter_upper_bound":2.60 if center and norm else None,
       "material_lower_bound_rational":"525/1000-(29/10)/4096",
       "material_ratio_at_least_one_fifth_proved":embedded and center and norm,
       "whole_family_delta_E_positive_by_R1251":embedded,
       "original_numerical_refinement_record":refinement,
       "machine_floor_proved_by_this_certificate":False,
       "limiting_exact_branch_proved_by_this_certificate":False,
       "original_mesh_requirements_changed":False,"topic_complete":False,
       "proof_reference":"R1253 complete input, poles, actual seams, four-chart cover and signed offsets.",
       "failure_scope":"Support or enclosing-radius failure alone is only a failure of this sufficient certificate. A focal witness concerns r=.26; compare the actual D before declaring a normalized task obstruction.",
       "completed_utc":utc(),"actual_environment":environment()}

def resume_parent_check(path,parent_json):
    if not path.exists():
        if parent_json:raise RuntimeError("Resume parent supplied for a nonexistent scientific ledger")
        return None
    if not parent_json:raise RuntimeError("Existing ledger requires its actual downloaded parent identity")
    parent=json.loads(Path(parent_json).read_text())
    if (parent.get("schema")!="run158-certificate-actual-worker-parent-v1" or
        type(parent.get("run_id")) is not int or parent["run_id"]<=0 or
        type(parent.get("artifact_id")) is not int or parent["artifact_id"]<=0 or
        not check_hex(parent.get("download_sha256"))):
        raise RuntimeError("Missing actual continuation artifact parent")
    if parent.get("ledger_identity")!=file_identity(path):
        raise RuntimeError("Downloaded scientific ledger bytes differ from actual parent")
    return parent

def work(args):
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    actual,stage,fields,refinement=validate_input(args)
    ledger=out/"continuous-proof.sqlite3"
    parent=resume_parent_check(ledger,args.resume_parent)
    db=connect(ledger)
    try:
        create_ledger(db,actual)
        if getmeta(db,"terminal") is not None:
            report=final_report(db,actual,refinement,getmeta(db,"terminal"))
            atomic_json(out/"continuous_certificate.json",report)
            return "COMPLETE"
        evaluated=0;world=None;world_level=None
        while evaluated<CONFIG["worker_complete_box_evaluations"] and not _STOP:
            current=db.execute("SELECT * FROM stages WHERE complete=0 ORDER BY idx LIMIT 1").fetchone()
            if current is None:
                reason="ALL_ORIGINAL_LEVEL_BUDGETS_EXHAUSTED"
                with db:setmeta(db,"terminal",reason)
                atomic_json(out/"continuous_certificate.json",final_report(db,actual,refinement,reason))
                return "COMPLETE"
            level=current["idx"]
            if world_level!=level:
                world=World(stage,fields,current["degree"]);world_level=level
            node=db.execute("""SELECT * FROM nodes WHERE kind='leaf' AND
                     (status='pending' OR (status IN ('unresolved','depth_limit') AND level<?))
                     ORDER BY id LIMIT 1""",(level,)).fetchone()
            if node is not None:
                started=time.monotonic()
                try:result=world.predicates(node_box(node))
                except RangeFailure as exc:
                    result={"box":list(node_box(node)),"local_model_degree":current["degree"],
                            "all_predicates_proved":False,"negative_predicates":[],
                            "range_failure":{"type":type(exc).__name__,"reason":str(exc)}}
                result["actual_elapsed_seconds"]=time.monotonic()-started
                record_evaluation(db,node,level,result,actual)
                evaluated+=1
                print(canonical({"event":"complete_original_continuous_box","level":current["name"],
                      "node_id":node["id"],"actual_box":list(node_box(node)),
                      "positive":result.get("all_predicates_proved",False),
                      "negative":result.get("negative_predicates",[]),
                      "range_failure":result.get("range_failure"),
                      "worker_complete_evaluations":evaluated,"utc":utc()}),flush=True)
                continue
            active=db.execute("""SELECT * FROM nodes WHERE kind='leaf' AND status='unresolved'
                                 ORDER BY priority DESC,id LIMIT 1""").fetchone()
            if active is None:
                blocked=db.execute("SELECT COUNT(*) n FROM nodes WHERE kind='leaf' AND status='depth_limit'").fetchone()["n"]
                if blocked:
                    with db:db.execute("UPDATE stages SET complete=1 WHERE idx=?",(level,))
                    continue
                reason="COMPLETE_CLASSIFIED_FOUR_CHART_COVER"
                with db:setmeta(db,"terminal",reason)
                atomic_json(out/"continuous_certificate.json",final_report(db,actual,refinement,reason))
                return "COMPLETE"
            if current["used_splits"]>=current["split_budget"]:
                with db:db.execute("UPDATE stages SET complete=1 WHERE idx=?",(level,))
                continue
            axis=select_split_axis(active,stage)
            if axis is None:
                with db:db.execute("UPDATE nodes SET status='depth_limit' WHERE id=?",(active["id"],))
                continue
            split_node(db,active,level,axis)
        counts={r["status"]:r["n"] for r in db.execute(
            "SELECT status,COUNT(*) n FROM nodes WHERE kind='leaf' GROUP BY status")}
        atomic_json(out/"worker_status.json",{
            "status":"CONTINUE_SAME_ORIGINAL_CERTIFICATE",
            "actual_input_binding_sha256":digest(actual),
            "complete_box_evaluations_this_worker":evaluated,"leaf_counts":counts,
            "actual_stage_accounting":[dict(r) for r in db.execute("SELECT * FROM stages ORDER BY idx")],
            "deadline_signal_received":_STOP,"actual_parent":parent,
            "certificate_complete":False,"topic_complete":False,"actual_environment":environment()})
        return "CONTINUE"
    finally:
        db.commit();db.close()
        atomic_json(out/"actual_ledger_identity.json",{
            "actual_input_binding_sha256":digest(actual),
            "ledger_identity":file_identity(ledger),
            "actual_parent":parent,"actual_environment":environment(),"utc":utc()})

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--original-source",required=True)
    p.add_argument("--input-root",required=True)
    p.add_argument("--input-binding",required=True)
    p.add_argument("--parameters",required=True)
    p.add_argument("--out",required=True)
    p.add_argument("--resume-parent")
    args=p.parse_args()
    signal.signal(signal.SIGTERM,_signal)
    signal.signal(signal.SIGINT,_signal)
    try:
        status=work(args)
        print(canonical({"event":"original_certificate_worker_exit","status":status,
                         "utc":utc(),"actual_environment":environment()}),flush=True)
    except BaseException as exc:
        out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
        atomic_json(out/"certificate_failure.json",{
            "status":"FAILED_NO_COMPLETENESS_CLAIM","error_type":type(exc).__name__,
            "error":str(exc),"traceback":traceback.format_exc(),
            "actual_certificate_source":code_identity(),"original_algorithm":CONFIG,
            "actual_environment":environment(),"utc":utc()})
        raise

if __name__=="__main__":
    main()
