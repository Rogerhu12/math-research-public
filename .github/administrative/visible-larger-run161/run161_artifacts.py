#!/usr/bin/env python3
"""Run161 whole original artifact restoration; no scientific model is executed."""
from __future__ import annotations
import argparse,hashlib,json,os,shutil,stat,tempfile,traceback,urllib.error,urllib.parse,urllib.request,zipfile
from pathlib import Path,PurePosixPath
from run161_admin import (
    ORIGINAL_SOURCE,ORIGINAL_ROOT_RUN,REPO,TOKEN,API_VERSION,
    bindings,api,put,get_json,identity,safe,utc,positive_integer,
    require_hex_commit,canonical_artifact_digest,InfrastructureRetry)

def artifact_name(bound):
    return "run161-full-%s-attempt-%s-%s-%s"%(bound["root_run"],bound["attempt_index"],
                                            bound["workflow_run"],bound["workflow_attempt"])

def receipt_from_environment():
    if os.environ.get("RUN161_ACTIVATION")!="BOUND_ACTUAL_PARENT":
        raise RuntimeError("INACTIVE does not authorize posterior execution")
    rec=json.loads(os.environ["RUN161_PARENT_RECEIPT_JSON"])
    if not isinstance(rec,dict) or rec.get("schema")!="run161-actual-parent-binding-v1":
        raise RuntimeError("An actual whole original or posterior parent binding is required")
    if rec.get("kind") not in ("original_run159_pair","posterior_attempt"):
        raise RuntimeError("Unknown Run161 actual parent kind")
    if (rec.get("original_source_commit")!=ORIGINAL_SOURCE or
        rec.get("original_root_run")!=ORIGINAL_ROOT_RUN):
        raise RuntimeError("Actual parent belongs to a different original Run159 input")
    return rec

def require_sha(s):
    if not isinstance(s,str) or len(s)!=64 or any(c not in "0123456789abcdef" for c in s):
        raise RuntimeError("A complete lower-case SHA256 identity is required")
    return s

def validate_artifact_receipt(rec,bound,kind):
    run=positive_integer(rec.get("run_id"),"artifact run")
    attempt=positive_integer(rec.get("run_attempt"),"artifact attempt")
    aid=positive_integer(rec.get("artifact_id"),"artifact id")
    size=positive_integer(rec.get("archive_bytes"),"whole archive size")
    head=require_hex_commit(rec.get("admin_source_commit"))
    source=require_hex_commit(rec.get("source_commit"))
    digest=canonical_artifact_digest(rec.get("archive_sha256"))
    if digest is None:raise RuntimeError("Actual complete archive digest is absent")
    if kind=="original_refine":
        if source!=ORIGINAL_SOURCE or head!=ORIGINAL_SOURCE:
            raise RuntimeError("Original Run159 science and administrative producer are not their actual fixed source")
        expected="run159-full-%s-refine-%s-%s"%(ORIGINAL_ROOT_RUN,run,attempt)
    elif kind=="posterior_attempt":
        if (source!=bound["source_commit"] or
            str(rec.get("root_run"))!=bound["root_run"] or
            rec.get("original_source_commit")!=ORIGINAL_SOURCE or
            rec.get("original_root_run")!=ORIGINAL_ROOT_RUN):
            raise RuntimeError("Prior posterior changed the original source or chain")
        if type(rec.get("attempt_index")) is not int or rec["attempt_index"]+1!=bound["attempt_index"]:
            raise RuntimeError("Whole posterior retries do not follow their actual uploaded predecessor")
        expected="run161-full-%s-attempt-%s-%s-%s"%(bound["root_run"],rec["attempt_index"],run,attempt)
    else:raise RuntimeError("Unexpected complete artifact role")
    if rec.get("artifact_name")!=expected:
        raise RuntimeError("Actual artifact name does not encode its true run, attempt and role")
    return run,attempt,aid,size,head,digest

def artifact_metadata(rec,bound,kind,uploaded_current=False):
    expected={**bound,"attempt_index":bound["attempt_index"]+1} if uploaded_current else bound
    run,attempt,aid,size,head,digest=validate_artifact_receipt(rec,expected,kind)
    status,doc=api("actions/artifacts/"+str(aid))
    status2,workflow=api("actions/runs/"+str(run)+"/attempts/"+str(attempt))
    wr=doc.get("workflow_run",{}) if isinstance(doc,dict) else {}
    if (status!=200 or status2!=200 or doc.get("id")!=aid or
        doc.get("name")!=rec["artifact_name"] or doc.get("expired") is not False or
        doc.get("size_in_bytes")!=size or wr.get("id")!=run or wr.get("head_sha")!=head):
        raise RuntimeError("Actual artifact id/name/run/source/whole size differs from its receipt")
    if (workflow.get("id")!=run or workflow.get("run_attempt")!=attempt or
        workflow.get("head_sha")!=head or
        workflow.get("repository",{}).get("full_name","").lower()!=REPO.lower()):
        raise RuntimeError("Actual API workflow attempt or administrative source differs")
    actual_digest=canonical_artifact_digest(doc.get("digest"))
    if actual_digest is None:
        raise InfrastructureRetry("Actual complete archive digest is not yet available")
    if actual_digest!=digest:
        raise RuntimeError("Actual API and complete receipt archive digests differ")
    return doc,workflow

def download_complete(rec,bound,destination,receipt_path,kind):
    """Download and extract every actual ZIP member, without an authorization redirect."""
    metadata,workflow=artifact_metadata(rec,bound,kind)
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*args,**kw):return None
    opener=urllib.request.build_opener(NoRedirect())
    req=urllib.request.Request(
        "https://api.github.com/repos/"+REPO+"/actions/artifacts/"+str(rec["artifact_id"])+"/zip",
        headers={"Authorization":"Bearer "+TOKEN,"Accept":"application/vnd.github+json",
                 "X-GitHub-Api-Version":API_VERSION})
    try:
        response=opener.open(req,timeout=60)
    except urllib.error.HTTPError as exc:
        if exc.code not in (301,302,303,307,308):raise
        location=exc.headers.get("Location")
    else:
        response.close()
        raise RuntimeError("Artifact API did not return an explicit unauthenticated download redirect")
    parsed=urllib.parse.urlparse(location or "");host=(parsed.hostname or "").lower()
    if (parsed.scheme!="https" or parsed.username or parsed.password or
        not any(host.endswith(s) for s in (
           ".blob.core.windows.net",".actions.githubusercontent.com",
           ".githubusercontent.com",".amazonaws.com"))):
        raise RuntimeError("Unexpected archive host; GitHub credentials are never forwarded")
    fd,name=tempfile.mkstemp(prefix="run161-complete-parent-",suffix=".zip");os.close(fd)
    archive=Path(name);destination=Path(destination)
    try:
        digest=hashlib.sha256();size=0
        # No GitHub authorization header is present in the signed-URL request.
        with urllib.request.urlopen(urllib.request.Request(location),timeout=120) as src,archive.open("wb") as dst:
            if src.status!=200:raise InfrastructureRetry("Complete artifact download returned non-200")
            while True:
                block=src.read(1024*1024)
                if not block:break
                dst.write(block);digest.update(block);size+=len(block)
        if size!=metadata["size_in_bytes"] or size!=rec["archive_bytes"]:
            raise RuntimeError("Complete downloaded ZIP size differs from both actual metadata and receipt")
        if canonical_artifact_digest(digest.hexdigest())!=canonical_artifact_digest(rec["archive_sha256"]):
            raise RuntimeError("The complete downloaded ZIP failed its actual SHA256")
        destination.mkdir(parents=True,exist_ok=True)
        files=[];seen=set();directories=0
        with zipfile.ZipFile(archive) as z:
            for info in z.infolist():
                original=getattr(info,"orig_filename",info.filename)
                if "\x00" in original or "\\" in original:
                    raise RuntimeError("Unsafe original ZIP member spelling")
                rel=PurePosixPath(info.filename)
                if rel.is_absolute() or ".." in rel.parts or not rel.parts or ":" in rel.parts[0]:
                    raise RuntimeError("Unsafe original ZIP member path")
                key=str(rel)
                mode=(info.external_attr>>16)&0xffff;kind=stat.S_IFMT(mode)
                if stat.S_ISLNK(mode) or kind not in (0,stat.S_IFREG,stat.S_IFDIR):
                    raise RuntimeError("The original archive contains an unexpected special file")
                target=(destination/Path(*rel.parts)).resolve()
                if not target.is_relative_to(destination.resolve()):
                    raise RuntimeError("An original archive member escapes the complete restored root")
                if info.is_dir():
                    if target.exists() and not target.is_dir():raise RuntimeError("Archive directory collides with a file")
                    target.mkdir(parents=True,exist_ok=True);directories+=1;continue
                if key in seen or target.exists():raise RuntimeError("Duplicate or overwriting original archive file")
                seen.add(key);target.parent.mkdir(parents=True,exist_ok=True)
                h=hashlib.sha256();n=0
                with z.open(info) as src,target.open("wb") as dst:
                    while True:
                        block=src.read(1024*1024)
                        if not block:break
                        h.update(block);n+=len(block);dst.write(block)
                if n!=info.file_size:raise RuntimeError("A complete original member was truncated")
                files.append({"path":key,"bytes":n,"sha256":h.hexdigest(),
                              "zip_crc32":info.CRC,"zip_uncompressed_size":info.file_size})
        record={"schema":"run161-verified-complete-parent-download-v1",
                "actual_receipt":rec,"actual_artifact_metadata":metadata,
                "actual_workflow_attempt":workflow,"complete_archive_bytes":size,
                "complete_archive_sha256":digest.hexdigest(),
                "all_members_restored":True,"members":files,
                "file_count":len(files),"directory_entries":directories,
                "completed_utc":utc(),"scientific_state_changed":False}
        put(receipt_path,record)
        return record
    finally:
        archive.unlink(missing_ok=True)

def compact_identity(path):
    got=identity(path);return {"bytes":got["bytes"],"sha256":got["sha256"]}

def original_file_roles():
    return {
      "frozen_record":"scientific/frozen/frozen_metric.json",
      "frozen_input":"scientific/frozen/frozen_input.npz",
      "F1_complete":"scientific/refinements/F1/complete.npz",
      "F2_complete":"scientific/refinements/F2/complete.npz",
      "F3_complete":"scientific/refinements/F3/complete.npz",
      "refinement_record":"scientific/refinements/refinement_complete.json"}

def inside(root,relative):
    if not isinstance(relative,str):raise RuntimeError("Actual member path is absent")
    part=PurePosixPath(relative)
    if part.is_absolute() or ".." in part.parts or "\\" in relative or "\x00" in relative:
        raise RuntimeError("An original member escaped its verified complete artifact")
    path=(Path(root)/Path(*part.parts)).resolve()
    if not path.is_relative_to(Path(root).resolve()):raise RuntimeError("Unsafe restored member path")
    return path

def expected_files(rec):
    files=rec.get("expected_original_files")
    roles=original_file_roles()
    if not isinstance(files,dict) or set(files)!=set(roles):
        raise RuntimeError("The first receipt must bind all six entire original final inputs")
    for role,path in roles.items():
        row=files[role]
        if row.get("path")!=path:raise RuntimeError("An original member role changed")
        positive_integer(row.get("bytes"),"whole original member size")
        require_sha(row.get("sha256"))
    require_sha(rec.get("expected_frozen_metric_sha256"))
    return files

def successful_child(root,rec,operation,config):
    history_path=Path(root)/"administrative"/"worker-history.json"
    history=get_json(history_path)
    if not isinstance(history,list):raise RuntimeError("Original whole worker history is absent")
    candidates=[]
    for row in history:
        if (str(row.get("workflow_run"))!=str(rec["run_id"]) or
            str(row.get("workflow_attempt"))!=str(rec["run_attempt"])):
            continue
        if (row.get("source_commit")!=ORIGINAL_SOURCE or
            row.get("admin_source_commit")!=ORIGINAL_SOURCE or
            str(row.get("root_run"))!=str(ORIGINAL_ROOT_RUN) or row.get("phase")!="refine"):
            raise RuntimeError("A claimed original producing worker has different bound sources")
        for child in row.get("child_history",[]):
            cmd=child.get("command",[])
            if not isinstance(cmd,list) or cmd.count(config["original_solver"])!=1:continue
            j=cmd.index(config["original_solver"])
            if len(cmd)<=j+1 or cmd[j+1]!=operation:continue
            if child.get("returncode")!=0:continue
            positive_integer(child.get("pid"),"actual original scientific PID")
            if not child.get("started_utc") or not child.get("returned_utc"):
                raise RuntimeError("A successful original child lacks its actual execution times")
            candidates.append({"actual_producer_run":int(rec["run_id"]),
                "actual_producer_attempt":int(rec["run_attempt"]),
                "actual_original_supervisor_pid":row.get("supervisor_pid"),
                "actual_original_child":child,"actual_history":compact_identity(history_path)})
    if not candidates:
        raise RuntimeError("No actually successful original "+operation+" child exists in this producing run/attempt")
    return candidates[-1]

def check_original_pair(staging,rec,roots,config):
    """Verify actual freeze and refinement producer histories without importing science."""
    wanted=expected_files(rec)
    freeze=roots["freeze"];refine=roots["refine"]
    freeze_child=successful_child(freeze,rec["freeze"],"freeze",config)
    refine_child=successful_child(refine,rec["refine"],"refine",config)
    result=get_json(refine/"worker-result.json")
    r=rec["refine"]
    if (result.get("phase")!="refine" or result.get("scientific_task_complete") is not True or
        result.get("source_commit")!=ORIGINAL_SOURCE or
        result.get("admin_source_commit")!=ORIGINAL_SOURCE or
        str(result.get("root_run"))!=str(ORIGINAL_ROOT_RUN) or
        str(result.get("workflow_run"))!=str(r["run_id"]) or
        str(result.get("workflow_attempt"))!=str(r["run_attempt"])):
        raise RuntimeError("Actual final original artifact lacks its complete refinement result")
    files={}
    for role,path in original_file_roles().items():
        actual=compact_identity(inside(refine,path))
        if actual!={k:wanted[role][k] for k in ("bytes","sha256")}:
            raise RuntimeError("The actual complete original "+role+" differs from the first binding")
        files[role]={"path":str(inside(refine,path).relative_to(staging)),**actual}
    for role in ("frozen_record","frozen_input"):
        actual=compact_identity(inside(freeze,original_file_roles()[role]))
        if actual!={k:files[role][k] for k in ("bytes","sha256")}:
            raise RuntimeError("Actual freeze and final refinement artifacts have different frozen input bytes")
    frozen=get_json(freeze/original_file_roles()["frozen_record"])
    refined=get_json(refine/original_file_roles()["refinement_record"])
    if (frozen.get("sha256")!=rec["expected_frozen_metric_sha256"] or
        refined.get("frozen_metric_hash")!=frozen["sha256"] or
        refined.get("stages_complete")!=["F1","F2","F3"]):
        raise RuntimeError("Original fixed metric or complete refinement selection differs")
    return files,freeze_child,refine_child

def make_initial_binding(staging,bound,rec,downloads,roots,config,request):
    files,freeze_child,refine_child=check_original_pair(staging,rec,roots,config)
    binding={
      "schema":"run161-actual-complete-original-word-v1",
      "posterior_source_commit":bound["source_commit"],
      "original_source_commit":ORIGINAL_SOURCE,"original_root_run":ORIGINAL_ROOT_RUN,
      "initial_actual_parent_pair":rec,"actual_original_files":files,
      "actual_freeze_producer":freeze_child,"actual_refine_producer":refine_child,
      "actual_frozen_metric_sha256":rec["expected_frozen_metric_sha256"],
      "frozen_directory":str((roots["freeze"]/"scientific"/"frozen").relative_to(staging)),
      "refinements_directory":str((roots["refine"]/"scientific"/"refinements").relative_to(staging)),
      "original_artifact_directories":{k:str(p.relative_to(staging)) for k,p in roots.items()},
      "actual_complete_archive_downloads":downloads,
      "posterior_request_identity":compact_identity(Path(config["science_request"])),
      "whole_budget":request["budget"],
      "same_actual_artifact_for_both_roles":rec["freeze"]["artifact_id"]==rec["refine"]["artifact_id"],
      "scientific_resume_claimed":False}
    put(staging/"bindings"/"actual-original-word.json",binding)
    return binding

def verify_original_binding(staging,bound,expected_identity,config,request):
    path=staging/"bindings"/"actual-original-word.json"
    if compact_identity(path)!=expected_identity:
        raise RuntimeError("Restored original word binding differs from the actual uploaded predecessor")
    binding=get_json(path)
    if (binding.get("schema")!="run161-actual-complete-original-word-v1" or
        binding.get("original_source_commit")!=ORIGINAL_SOURCE or
        binding.get("original_root_run")!=ORIGINAL_ROOT_RUN or
        binding.get("posterior_source_commit")!=bound["source_commit"] or
        binding.get("posterior_request_identity")!=compact_identity(Path(config["science_request"])) or
        binding.get("whole_budget")!=request["budget"]):
        raise RuntimeError("Restored posterior parent changed its complete original source, word or budget")
    initial=binding["initial_actual_parent_pair"]
    roots={k:inside(staging,p) for k,p in binding["original_artifact_directories"].items()}
    files,freezer,refiner=check_original_pair(staging,initial,roots,config)
    if (files!=binding["actual_original_files"] or freezer!=binding["actual_freeze_producer"] or
        refiner!=binding["actual_refine_producer"]):
        raise RuntimeError("A restored original member or real producing child differs from its bound identity")
    return binding

def input_ready_from_binding(out,bound,parent,config,request):
    path=Path(out)/"bindings"/"actual-original-word.json"
    if not path.exists():return None
    observed=compact_identity(path)
    if parent["kind"]=="original_run159_pair":
        pair=parent
    else:
        pair=parent.get("initial_original_parent_pair")
        expected=parent.get("original_binding_identity")
        if expected is not None and observed!=expected:
            raise RuntimeError("Current original word differs from the actual uploaded parent binding")
    binding=verify_original_binding(Path(out),bound,observed,config,request)
    if binding["initial_actual_parent_pair"]!=pair:
        raise RuntimeError("The actual restored input changed its first whole original parent pair")
    return {
      "schema":"run161-actual-original-input-ready-v1",**bound,
      "actual_parent_receipt":parent,"input_binding":str(path),
      "input_binding_identity":observed,
      "frozen_directory":str(inside(out,binding["frozen_directory"])),
      "refinements_directory":str(inside(out,binding["refinements_directory"])),
      "output_directory":str(Path(out)/"posterior-attempts"/("run-"+bound["workflow_run"]+"-attempt-"+bound["workflow_attempt"])),
      "original_freeze_run":binding["actual_freeze_producer"]["actual_producer_run"],
      "original_refine_run":binding["actual_refine_producer"]["actual_producer_run"],
      "actual_original_files":binding["actual_original_files"],
      "actual_frozen_metric_sha256":binding["actual_frozen_metric_sha256"],
      "all_original_members_and_prior_outputs_retained":True,
      "whole_original_budget_is_restarted":True,"scientific_resume_claimed":False}

def restore_original_pair(staging,bound,pair,config,request,recovered=False):
    if (pair.get("schema")!="run161-actual-parent-binding-v1" or
        pair.get("kind")!="original_run159_pair" or
        pair.get("original_source_commit")!=ORIGINAL_SOURCE or
        pair.get("original_root_run")!=ORIGINAL_ROOT_RUN):
        raise RuntimeError("The preserved first actual parent pair is invalid")
    expected_files(pair)
    base=staging/"original-input"
    if recovered:base=base/("recovered-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
    downloads={};roots={};seen={}
    for role in ("freeze","refine"):
        item=pair.get(role)
        if not isinstance(item,dict):raise RuntimeError("Actual "+role+" artifact is absent")
        key=(item.get("run_id"),item.get("run_attempt"),item.get("artifact_id"))
        if key in seen:
            previous,root,record=seen[key]
            if previous!=item:raise RuntimeError("Two roles disagree about the same actual complete artifact")
            roots[role]=root;downloads[role]=record;continue
        target=base/("artifact-"+str(item.get("artifact_id")))
        receipt=staging/"original-provenance"/(
            bound["workflow_run"]+"-"+bound["workflow_attempt"]+"-artifact-"+str(item.get("artifact_id"))+".json")
        downloaded=download_complete(item,bound,target,receipt,"original_refine")
        record={"artifact_receipt":item,"complete_download_record":str(receipt.relative_to(staging)),
                "complete_download_record_identity":compact_identity(receipt),
                "complete_archive_bytes":downloaded["complete_archive_bytes"],
                "complete_archive_sha256":downloaded["complete_archive_sha256"]}
        roots[role]=target;downloads[role]=record;seen[key]=(item,target,record)
    return make_initial_binding(staging,bound,pair,downloads,roots,config,request)

def restore(args):
    bound=bindings();rec=receipt_from_environment()
    request=get_json(args.request);config=get_json(args.config)
    out=Path(args.out).resolve();live=Path(args.live).resolve();live.mkdir(parents=True,exist_ok=True)
    if out.exists() and any(out.iterdir()):
        raise RuntimeError("Existing actual posterior output may not be overwritten")
    if out.exists():out.rmdir()
    staging=Path(tempfile.mkdtemp(prefix="run161-complete-restore-",dir=out.parent))
    put(live/"restore-started.json",{**bound,"actual_incomplete_staging_directory":str(staging),"utc":utc(),
        "actual_scientific_input_ready":False})
    try:
        if rec["kind"]=="original_run159_pair":
            if bound["attempt_index"]!=0:raise RuntimeError("Only first attempt directly accepts the original pair")
            binding=restore_original_pair(staging,bound,rec,config,request)
        else:
            if bound["attempt_index"]<=0:raise RuntimeError("First attempt may not pretend to inherit a posterior")
            downloaded=download_complete(rec,bound,staging,live/"actual-complete-retry-download.json","posterior_attempt")
            binding_path=staging/"bindings"/"actual-original-word.json"
            if binding_path.exists():
                binding=verify_original_binding(staging,bound,rec.get("original_binding_identity"),config,request)
            else:
                if rec.get("actual_input_ready") or rec.get("original_binding_identity") is not None:
                    raise RuntimeError("An actual uploaded ready original binding is missing")
                # A failed complete download is preserved in this restored raw
                # parent. Re-download the SAME true original pair into a fresh
                # directory, retaining every old partial byte and history.
                pair=rec.get("initial_original_parent_pair")
                if not isinstance(pair,dict):raise RuntimeError("Interrupted restoration lost its original actual pair")
                binding=restore_original_pair(staging,bound,pair,config,request,recovered=True)
        os.replace(staging,out)
        worker=out/"administrative"/("worker-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
        worker.mkdir(parents=True,exist_ok=True)
        put(worker/"actual-parent-receipt.json",rec)
        retry_download=live/"actual-complete-retry-download.json"
        if retry_download.exists():shutil.copyfile(retry_download,worker/retry_download.name)
        # All previous outputs remain immutable. This is a whole new attempt,
        # not an invocation of an invented partial scientific resume interface.
        result_dir=out/"posterior-attempts"/("run-"+bound["workflow_run"]+"-attempt-"+bound["workflow_attempt"])
        if result_dir.exists():raise RuntimeError("A new real posterior attempt directory already exists")
        ready=input_ready_from_binding(out,bound,rec,config,request)
        put(live/"input-ready.json",ready)
        return ready
    except BaseException:
        put(live/"restore-failure.json",{"error":safe(traceback.format_exc()),
            "actual_incomplete_staging_directory":str(staging),"utc":utc(),
            "actual_scientific_input_ready":False})
        raise

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--request",required=True);p.add_argument("--config",required=True)
    p.add_argument("--out",required=True);p.add_argument("--live",required=True)
    args=p.parse_args()
    try:restore(args)
    except BaseException as exc:
        put(Path(args.live)/"restore-error-classification.json",{
          "type":type(exc).__name__,"error":safe(str(exc)),"utc":utc(),
          "infrastructure_retry":isinstance(exc,(InfrastructureRetry,urllib.error.URLError,TimeoutError,OSError)),
          "complete_original_input_claimed":False})
        raise

if __name__=="__main__":main()
