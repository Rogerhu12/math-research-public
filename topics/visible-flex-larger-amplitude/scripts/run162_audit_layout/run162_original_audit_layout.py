#!/usr/bin/env python3
"""Run162: resume the original Run158 audit with one explicit stride-layout repair.

All numerical functions, grids, sources, states and complete-time checkpoints
belong to the unchanged original Run158. Only negative-stride NumPy arguments
to its existing tt conversion receive an exact C-order memory copy.
"""
from __future__ import annotations
import argparse,datetime,hashlib,importlib,json,os,subprocess,sys,traceback
from pathlib import Path

REPO="Rogerhu12/math-research-public"
ORIGINAL_SOURCE="e60877cbff16c65cc24cad2903319a8ec06de575"
ORIGINAL_ROOT="46588052099"
INITIAL_FAILED_RUN=46603395507
INITIAL_FAILED_ATTEMPT=1
INITIAL_FAILED_ARTIFACT=15465355615
INITIAL_ARCHIVE_BYTES=26057739
INITIAL_ARCHIVE_SHA256="06f3107cd42bf4b432f72006a236288483b493dd5897958790e731034f4e2945"
TOP="topics/visible-flex-larger-amplitude/"

def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()

def identity(path):
    p=Path(path);h=hashlib.sha256();size=p.stat().st_size
    g=hashlib.sha1();g.update(("blob "+str(size)).encode("ascii")+b"\0")
    with p.open("rb") as f:
        while True:
            b=f.read(1024*1024)
            if not b:break
            h.update(b);g.update(b)
    return {"bytes":size,"sha256":h.hexdigest(),"git_blob":g.hexdigest()}

def compact(path):
    d=identity(path);return {k:d[k] for k in ("bytes","sha256")}

def read(path):return json.loads(Path(path).read_text())

def write(path,value):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+".tmp")
    tmp.write_text(json.dumps(value,sort_keys=True,indent=2,allow_nan=False)+"\n")
    os.replace(tmp,path)

def head(path):
    return subprocess.check_output(["git","-C",str(path),"rev-parse","HEAD"],text=True).strip()

def inner(root,relative):
    part=Path(relative)
    if part.is_absolute() or ".." in part.parts:raise RuntimeError("Input path escapes its original root")
    path=(Path(root)/part).resolve()
    if not path.is_relative_to(Path(root).resolve()):raise RuntimeError("Unsafe original relative input path")
    return path

def public_execution():
    if (os.environ.get("GITHUB_ACTIONS")!="true" or
        os.environ.get("GITHUB_REPOSITORY","").lower()!=REPO.lower() or
        not os.environ.get("GITHUB_RUN_ID","").isdigit() or
        not os.environ.get("GITHUB_RUN_ATTEMPT","").isdigit()):
        raise RuntimeError("This original complete scientific continuation executes only in its real public Actions run")
    return {"actual_workflow_run":os.environ["GITHUB_RUN_ID"],
            "actual_workflow_attempt":os.environ["GITHUB_RUN_ATTEMPT"],
            "actual_workflow_source_head":os.environ.get("GITHUB_SHA"),
            "actual_workflow_definition_head":os.environ.get("GITHUB_WORKFLOW_SHA"),
            "actual_adapter_source_declared":os.environ.get("RUN162_SOURCE_COMMIT"),
            "actual_administrative_source_declared":os.environ.get("RUN162_ADMIN_SOURCE_COMMIT"),
            "pid":os.getpid(),"utc":utc()}

def validate_inputs(args,request):
    repo=Path(args.original_repo).resolve();parent=Path(args.parent_root).resolve()
    source_repo=Path(__file__).resolve().parents[4]
    if head(repo)!=ORIGINAL_SOURCE:raise RuntimeError("Original Run158 checkout changed its immutable HEAD")
    actual_s=head(source_repo)
    if actual_s!=os.environ.get("RUN162_SOURCE_COMMIT"):
        raise RuntimeError("Actual adapter checkout differs from the declared separate scientific source")
    rows=[]
    for item in request["original_complete_sources"]:
        path=inner(repo,item["path"]);got=identity(path)
        if got!={k:item[k] for k in ("bytes","sha256","git_blob")}:
            raise RuntimeError("Whole original source changed: "+item["path"])
        rows.append({"path":item["path"],**got})
    for item in request["complete_adapter_sources"]:
        path=inner(source_repo,item["path"])
        if identity(path)!={k:item[k] for k in ("bytes","sha256","git_blob")}:
            raise RuntimeError("Complete declared adapter or contract differs")
    bound=read(args.parent_binding)
    initial=bound.get("initial_failed_original_artifact",{})
    required={"run_id":INITIAL_FAILED_RUN,"run_attempt":INITIAL_FAILED_ATTEMPT,
        "artifact_id":INITIAL_FAILED_ARTIFACT,"archive_bytes":INITIAL_ARCHIVE_BYTES,
        "archive_sha256":INITIAL_ARCHIVE_SHA256,"source_commit":ORIGINAL_SOURCE,
        "admin_source_commit":ORIGINAL_SOURCE,
        "artifact_name":"run158-full-46588052099-audit-46603395507-1"}
    if (bound.get("schema")!="run162-actual-original-audit-parent-v1" or
        bound.get("original_source_commit")!=ORIGINAL_SOURCE or
        str(bound.get("original_root_run"))!=ORIGINAL_ROOT or
        any(initial.get(k)!=v for k,v in required.items())):
        raise RuntimeError("Continuation is not bound to the real original failed full audit artifact")
    if bound.get("adapter_source_commit")!=actual_s:
        raise RuntimeError("The actual parent binding names a different explicit layout adapter")
    current=bound.get("actual_current_parent_artifact",{})
    for key in ("run_id","run_attempt","artifact_id","archive_bytes"):
        if type(current.get(key)) is not int or current[key]<=0:
            raise RuntimeError("An actually uploaded complete current parent is required")
    digest=current.get("archive_sha256","")
    if len(digest)!=64 or any(c not in "0123456789abcdef" for c in digest):
        raise RuntimeError("The complete actual current parent archive digest is absent")
    roles={
      "frozen_record":"scientific/frozen/frozen_metric.json",
      "frozen_input":"scientific/frozen/frozen_input.npz",
      "F1_complete":"scientific/refinements/F1/complete.npz",
      "F2_complete":"scientific/refinements/F2/complete.npz",
      "F3_complete":"scientific/refinements/F3/complete.npz",
      "refinement_record":"scientific/refinements/refinement_complete.json"}
    if set(bound.get("files",{}))!=set(roles):raise RuntimeError("All six actual original state files must be bound")
    actual_files={}
    for role,path in roles.items():
        item=bound["files"][role];got=compact(inner(parent,path))
        if item.get("path")!=path or got!={k:item.get(k) for k in ("bytes","sha256")}:
            raise RuntimeError("A complete original state differs from its actual artifact binding")
        actual_files[role]={"path":path,**got}
    expected=request["observed_original_frozen_record"]
    if compact(parent/roles["frozen_record"])!=expected:
        raise RuntimeError("The original unique frozen record changed")
    frozen=read(parent/roles["frozen_record"])
    if frozen["sha256"]!=request["original_frozen_metric_sha256"]:
        raise RuntimeError("The actual original frozen metric changed")
    fd=parent/"scientific"/"frozen";ref=parent/"scientific"/"refinements"
    out=parent/"scientific"/"audit";provenance=Path(args.provenance_out).resolve()
    if any(provenance==p or provenance.is_relative_to(p) for p in (repo,source_repo,fd,ref,out)):
        raise RuntimeError("Execution provenance must be separate from original source, states and native audit files")
    if provenance.exists() and any(provenance.iterdir()):
        raise RuntimeError("A distinct actual execution provenance directory is required")
    provenance.mkdir(parents=True,exist_ok=True)
    return repo,parent,out,provenance,actual_s,bound,rows,actual_files

def prefix_inventory(out):
    """Whole identities of original immutable complete prefixes, not a new grid."""
    rows={}
    counts={}
    for name in ("F1-A1","F2-A1","F3-A1","F3-A2","normal_pairs"):
        directory=Path(out)/(name+".times")
        timefiles=sorted(directory.glob("time-*.json"))
        counts[name]=len(timefiles)
        paths=[directory/"series-identity.json",*timefiles,Path(out)/(name+".json")]
        for path in paths:
            if path.exists():rows[str(path.relative_to(out))]=compact(path)
    return {"complete_time_file_counts":counts,"whole_existing_prefix_files":rows}

def require_original_prefixes(out,request):
    observed=prefix_inventory(out)
    for name,count in request["known_completed_initial_time_prefixes"].items():
        actual=observed["complete_time_file_counts"][name]
        if actual<count:
            raise RuntimeError("The actual already-completed original "+name+" prefix was not restored")
    return observed

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--request",required=True);p.add_argument("--original-repo",required=True)
    p.add_argument("--parent-root",required=True);p.add_argument("--parent-binding",required=True)
    p.add_argument("--provenance-out",required=True)
    args=p.parse_args()
    runtime=public_execution();request=read(args.request)
    provenance=Path(args.provenance_out).resolve()
    repo,parent,out,provenance,actual_s,bound,source_rows,files=validate_inputs(args,request)
    original_env={k:os.environ.get(k) for k in ("RUN158_SOURCE_COMMIT","RUN158_ROOT_RUN")}
    os.environ["RUN158_SOURCE_COMMIT"]=ORIGINAL_SOURCE
    os.environ["RUN158_ROOT_RUN"]=ORIGINAL_ROOT
    record={"schema":"run162-explicit-original-audit-layout-execution-v1",
        "runtime":runtime,"adapter_source_commit":actual_s,"adapter_file":identity(__file__),
        "request_identity":identity(args.request),"original_source_commit":ORIGINAL_SOURCE,
        "original_root_run":ORIGINAL_ROOT,"actual_parent_binding":identity(args.parent_binding),
        "actual_initial_failed_original_artifact":bound["initial_failed_original_artifact"],
        "actual_current_parent_artifact":bound["actual_current_parent_artifact"],
        "whole_original_sources":source_rows,"whole_original_state_files":files,
        "original_environment_aliases_before":original_env,
        "original_environment_aliases_used":{"RUN158_SOURCE_COMMIT":ORIGINAL_SOURCE,"RUN158_ROOT_RUN":ORIGINAL_ROOT},
        "actual_GITHUB_RUN_ID_not_relabelled":os.environ["GITHUB_RUN_ID"],
        "change":"Only exact C-order copies of negative-stride float64 NumPy arguments at original tt conversion.",
        "numerical_formula_grid_budget_state_and_frozen_metric_changed":False,
        "original_source_bytes_preserved":True,"actual_execution_is_not_claimed_unmodified":True,
        "all_original_audit_operations_completed":False,"topic_complete":False,
        "status":"STARTED"}
    write(provenance/"layout-execution.json",record)
    saved_argv=list(sys.argv)
    conversion={"all_tt_calls":0,"negative_stride_copy_calls":0}
    try:
        before=require_original_prefixes(out,request)
        write(provenance/"actual-prefix-before.json",before)
        sys.path.insert(0,str(repo/TOP/"scripts"/"run158_spindle_cores"))
        G=importlib.import_module("run158_spindle_geometry")
        old_tt=G.tt
        np=G.np
        copy_log=provenance/"actual-negative-stride-copies.jsonl"
        def layout_tt(x):
            conversion["all_tt_calls"]+=1
            a=np.asarray(x,dtype=np.float64)
            if any(stride<0 for stride in a.strides):
                shape=a.shape;strides=a.strides
                logical_hash=hashlib.sha256(a.tobytes(order="C")).hexdigest()
                a=a.copy(order="C")
                conversion["negative_stride_copy_calls"]+=1
                event={"copy_index":conversion["negative_stride_copy_calls"],
                       "actual_tt_call_index":conversion["all_tt_calls"],
                       "shape":list(shape),"input_strides_bytes":list(strides),
                       "output_strides_bytes":list(a.strides),"dtype":a.dtype.str,
                       "whole_logical_C_order_bytes":a.nbytes,
                       "whole_logical_C_order_sha256":logical_hash,
                       "whole_copied_bytes_sha256":hashlib.sha256(a.tobytes(order="C")).hexdigest(),
                       "actual_utc":utc()}
                with copy_log.open("a") as log:
                    log.write(json.dumps(event,sort_keys=True,separators=(",",":"))+"\n")
            # The original converter still performs its actual torch.as_tensor
            # call. Positive-stride/scalar inputs retain their original shape.
            return old_tt(a)
        G.tt=layout_tt
        # Import afterwards: both original from-import aliases now name this
        # same explicitly recorded conversion wrapper; their source files stay O.
        S=importlib.import_module("run158_spindle_solver")
        A=importlib.import_module("run158_spindle_audit")
        if S.tt is not layout_tt or A.tt is not layout_tt:
            raise RuntimeError("The three actual tt entry aliases were not bound to the explicit repair")
        expected_python={Path(row["path"]).name:{k:row[k] for k in ("bytes","sha256")}
                         for row in source_rows if row["path"].endswith(".py")}
        if S.source_identity()!=expected_python:
            raise RuntimeError("Original source_identity changed instead of preserving the actual original files")
        record["actual_original_source_identity"]=S.source_identity()
        record["actual_original_environment"]=S.environment_identity()
        record["actual_unchanged_audit_budget"]={
            "levels":list(A.AUDIT_LEVELS),"normal_pairs":A.PAIR_BUDGET,"mesh_times":list(A.MESH_TIMES)}
        record["actual_runtime_aliases"]={
            "geometry_tt":G.tt is layout_tt,"solver_tt":S.tt is layout_tt,"audit_tt":A.tt is layout_tt}
        record["actual_original_main_command"]=[
            str(repo/TOP/"scripts"/"run158_spindle_cores"/"run158_spindle_audit.py"),
            "--frozen",str(parent/"scientific"/"frozen"),
            "--refinements",str(parent/"scientific"/"refinements"),"--out",str(out)]
        write(provenance/"layout-execution.json",record)
        sys.argv=record["actual_original_main_command"]
        A.main()
        for path,old in before["whole_existing_prefix_files"].items():
            if compact(out/path)!=old:
                raise RuntimeError("An already-completed original audit prefix was rewritten")
        final=read(out/"audit.json")
        if (final.get("run")!=158 or final.get("metric_sha256")!=request["original_frozen_metric_sha256"] or
            final.get("source_identity")!=expected_python or final.get("topic_complete") is not False):
            raise RuntimeError("Original returned audit has a different source, metric or scope")
        after=prefix_inventory(out)
        expected_counts={"F1-A1":33,"F2-A1":33,"F3-A1":33,"F3-A2":65,"normal_pairs":17}
        if after["complete_time_file_counts"]!=expected_counts:
            raise RuntimeError("The actual native audit did not finish all original complete time series")
        manifest=read(out/"mesh_manifest.json")
        if len(manifest.get("frames",[]))!=5:
            raise RuntimeError("The actual native audit did not account for all five original whole material frames")
        write(provenance/"actual-prefix-after.json",after)
        record.update({"status":"ORIGINAL_FULL_AUDIT_COMPLETED_WITH_EXPLICIT_LAYOUT_REPAIR",
            "all_original_audit_operations_completed":True,
            "actual_native_audit_identity":identity(out/"audit.json"),
            "actual_native_artifact_identity":identity(out/"artifact_identity.json"),
            "actual_native_status":final.get("status"),
            "all_reported_sampled_checks_pass":final.get("all_reported_sampled_checks_pass"),
            "actual_failed_sampled_checks":final.get("failed_sampled_checks"),
            "actual_all_five_material_frames_delivered":manifest.get("all_five_material_frames_delivered"),
            "whole_existing_original_prefix_bytes_unchanged":True,
            "continuous_all_time_certificate":False,"global_reach_lower_bound":None,
            "delta_E_proved":False,"topic_complete":False})
    except BaseException as exc:
        record.update({"status":"ACTUAL_LAYOUT_CONTINUATION_FAILED",
            "all_original_audit_operations_completed":False,
            "actual_error":{"type":type(exc).__name__,"message":str(exc),
                            "traceback":traceback.format_exc()},
            "topic_complete":False})
        write(provenance/"actual-layout-failure.json",record)
        raise
    finally:
        sys.argv=saved_argv
        record["actual_tt_conversion_counts"]=conversion
        record["returned_utc"]=utc()
        record["actual_original_state_files_after"]={
            role:compact(parent/value["path"]) for role,value in files.items()}
        record["actual_original_states_unchanged"]=all(
            record["actual_original_state_files_after"][role]=={k:value[k] for k in ("bytes","sha256")}
            for role,value in files.items())
        write(provenance/"layout-execution.json",record)
        print(json.dumps({k:record.get(k) for k in (
            "status","all_original_audit_operations_completed","actual_native_status",
            "actual_tt_conversion_counts","actual_original_states_unchanged","topic_complete")}),flush=True)

if __name__=="__main__":main()
