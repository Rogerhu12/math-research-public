#!/usr/bin/env python3
"""Run162 complete true parent restoration and original-audit prefix bindings."""
from __future__ import annotations
import argparse,hashlib,json,os,shutil,stat,tempfile,traceback,urllib.error,urllib.parse,urllib.request,zipfile
from pathlib import Path,PurePosixPath
from run162_admin import (
    ORIGINAL_SOURCE,ORIGINAL_ROOT_RUN,REPO,TOKEN,API_VERSION,
    bindings,api,put,get_json,identity,safe,utc,positive_integer,
    require_hex_commit,canonical_artifact_digest,InfrastructureRetry)

INITIAL={
 "run_id":46603395507,"run_attempt":1,"artifact_id":15465355615,
 "artifact_name":"run158-full-46588052099-audit-46603395507-1",
 "archive_bytes":26057739,
 "archive_sha256":"06f3107cd42bf4b432f72006a236288483b493dd5897958790e731034f4e2945",
 "source_commit":ORIGINAL_SOURCE,"admin_source_commit":ORIGINAL_SOURCE}

def artifact_name(bound):
    return "run162-full-%s-audit-%s-%s-%s"%(bound["root_run"],bound["attempt_index"],
                                         bound["workflow_run"],bound["workflow_attempt"])

def initial_receipt():
    # Every field is the observed original public artifact, verified again on
    # download. This is never a receipt for a local or presumed future output.
    return {"schema":"run162-actual-uploaded-audit-parent-v1","kind":"original_failed_audit",
            "original_source_commit":ORIGINAL_SOURCE,"original_root_run":ORIGINAL_ROOT_RUN,**INITIAL}

def receipt_from_environment():
    if os.environ.get("RUN162_ACTIVATION")!="BOUND_ACTUAL_PARENT":
        raise RuntimeError("INACTIVE does not authorize original audit continuation")
    rec=json.loads(os.environ["RUN162_PARENT_RECEIPT_JSON"])
    if (not isinstance(rec,dict) or rec.get("schema")!="run162-actual-uploaded-audit-parent-v1" or
        rec.get("kind") not in ("original_failed_audit","audit_continuation")):
        raise RuntimeError("A real original failed audit or actual uploaded continuation is required")
    if rec.get("original_source_commit")!=ORIGINAL_SOURCE or rec.get("original_root_run")!=ORIGINAL_ROOT_RUN:
        raise RuntimeError("Actual parent names a different original Run158 input")
    return rec

def validate_receipt(rec,bound):
    run=positive_integer(rec.get("run_id"),"actual artifact run")
    attempt=positive_integer(rec.get("run_attempt"),"actual artifact attempt")
    aid=positive_integer(rec.get("artifact_id"),"actual artifact id")
    size=positive_integer(rec.get("archive_bytes"),"whole artifact ZIP size")
    head=require_hex_commit(rec.get("admin_source_commit"))
    source=require_hex_commit(rec.get("source_commit"))
    digest=canonical_artifact_digest(rec.get("archive_sha256"))
    if digest is None:raise RuntimeError("Actual full ZIP digest is absent")
    if rec.get("kind")=="original_failed_audit":
        if any(rec.get(k)!=v for k,v in INITIAL.items()):
            raise RuntimeError("Initial original failed full audit artifact changed")
    elif rec.get("kind")=="audit_continuation":
        if (source!=bound["source_commit"] or str(rec.get("root_run"))!=bound["root_run"] or
            rec.get("original_source_commit")!=ORIGINAL_SOURCE or rec.get("original_root_run")!=ORIGINAL_ROOT_RUN):
            raise RuntimeError("Actual continuation belongs to a different source or original chain")
        if type(rec.get("attempt_index")) is not int or rec["attempt_index"]+1!=bound["attempt_index"]:
            raise RuntimeError("Continuation index does not follow its true uploaded predecessor")
        expected="run162-full-%s-audit-%s-%s-%s"%(bound["root_run"],rec["attempt_index"],run,attempt)
        if rec.get("artifact_name")!=expected:raise RuntimeError("Actual continuation artifact name differs")
    else:raise RuntimeError("Unknown actual audit parent kind")
    return run,attempt,aid,size,head,digest

def artifact_metadata(rec,bound,uploaded_current=False):
    expected={**bound,"attempt_index":bound["attempt_index"]+1} if uploaded_current else bound
    run,attempt,aid,size,head,digest=validate_receipt(rec,expected)
    status,doc=api("actions/artifacts/"+str(aid))
    status2,workflow=api("actions/runs/"+str(run)+"/attempts/"+str(attempt))
    wr=doc.get("workflow_run",{}) if isinstance(doc,dict) else {}
    if (status!=200 or status2!=200 or doc.get("id")!=aid or doc.get("name")!=rec["artifact_name"] or
        doc.get("expired") is not False or doc.get("size_in_bytes")!=size or
        wr.get("id")!=run or wr.get("head_sha")!=head):
        raise RuntimeError("Actual artifact id/name/size/run/source differs")
    if (workflow.get("id")!=run or workflow.get("run_attempt")!=attempt or workflow.get("head_sha")!=head or
        workflow.get("repository",{}).get("full_name","").lower()!=REPO.lower()):
        raise RuntimeError("Exact actual workflow attempt or source differs")
    actual=canonical_artifact_digest(doc.get("digest"))
    if actual is None:raise InfrastructureRetry("Actual complete artifact digest is not yet available")
    if actual!=digest:raise RuntimeError("Actual API full ZIP digest differs from the parent receipt")
    return doc,workflow

def download_complete(rec,bound,destination,receipt_path):
    """Download and extract every actual ZIP member, without an authorization redirect."""
    metadata,workflow=artifact_metadata(rec,bound)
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
    fd,name=tempfile.mkstemp(prefix="run162-complete-parent-",suffix=".zip");os.close(fd)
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
        record={"schema":"run162-verified-complete-parent-download-v1",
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
    value=identity(path);return {k:value[k] for k in ("bytes","sha256")}

def inside(root,relative):
    if not isinstance(relative,str):raise RuntimeError("An actual original relative path is required")
    p=PurePosixPath(relative)
    if p.is_absolute() or ".." in p.parts or "\\" in relative or "\x00" in relative:
        raise RuntimeError("Unsafe original member path")
    got=(Path(root)/Path(*p.parts)).resolve()
    if not got.is_relative_to(Path(root).resolve()):raise RuntimeError("Member escapes its original restored root")
    return got

def original_roles():
    return {
      "frozen_record":"scientific/frozen/frozen_metric.json",
      "frozen_input":"scientific/frozen/frozen_input.npz",
      "F1_complete":"scientific/refinements/F1/complete.npz",
      "F2_complete":"scientific/refinements/F2/complete.npz",
      "F3_complete":"scientific/refinements/F3/complete.npz",
      "refinement_record":"scientific/refinements/refinement_complete.json"}

def original_prefixes(root):
    directory=Path(root)/"scientific"/"audit"
    files={};counts={}
    for name in ("F1-A1","F2-A1","F3-A1","F3-A2","normal_pairs"):
        series=directory/(name+".times");times=sorted(series.glob("time-*.json"))
        counts[name]=len(times)
        for path in [series/"series-identity.json",*times,directory/(name+".json")]:
            if path.exists():files[str(path.relative_to(root))]=compact_identity(path)
    failure=directory/"audit_failure.json"
    if failure.exists():files[str(failure.relative_to(root))]=compact_identity(failure)
    return {"actual_time_prefix_counts":counts,"immutable_existing_original_prefix_files":files}

def verify_real_failed_producer(root):
    result=get_json(Path(root)/"worker-result.json")
    if (result.get("phase")!="audit" or result.get("scientific_task_complete") is not False or
        result.get("source_commit")!=ORIGINAL_SOURCE or result.get("admin_source_commit")!=ORIGINAL_SOURCE or
        str(result.get("root_run"))!=str(ORIGINAL_ROOT_RUN) or
        str(result.get("workflow_run"))!=str(INITIAL["run_id"]) or
        str(result.get("workflow_attempt"))!=str(INITIAL["run_attempt"])):
        raise RuntimeError("Original artifact lacks its actual failed audit producer result")
    hp=Path(root)/"administrative"/"worker-history.json";history=get_json(hp);found=[]
    target="topics/visible-flex-larger-amplitude/scripts/run158_spindle_cores/run158_spindle_audit.py"
    for worker in history:
        if (str(worker.get("workflow_run"))!=str(INITIAL["run_id"]) or
            str(worker.get("workflow_attempt"))!=str(INITIAL["run_attempt"])):continue
        if (worker.get("source_commit")!=ORIGINAL_SOURCE or worker.get("admin_source_commit")!=ORIGINAL_SOURCE or
            worker.get("phase")!="audit" or str(worker.get("root_run"))!=str(ORIGINAL_ROOT_RUN)):
            raise RuntimeError("Actual original audit child has a different source binding")
        for child in worker.get("child_history",[]):
            command=child.get("command",[])
            if isinstance(command,list) and command.count(target)==1 and child.get("returncode")==1:
                positive_integer(child.get("pid"),"actual original failing audit child PID")
                found.append(child)
    if not found:raise RuntimeError("Actual original failing audit child and its true exit are absent")
    return {"actual_original_worker_result":compact_identity(Path(root)/"worker-result.json"),
            "actual_original_history":compact_identity(hp),"actual_failed_original_child":found[-1]}

def make_base(out,bound,root,download,config,request):
    files={role:{"path":path,**compact_identity(inside(root,path))} for role,path in original_roles().items()}
    if {k:files["frozen_record"][k] for k in ("bytes","sha256")}!=request["observed_original_frozen_record"]:
        raise RuntimeError("Actual original unique frozen record changed")
    if {k:files["refinement_record"][k] for k in ("bytes","sha256")}!=request["observed_original_refinement_record"]:
        raise RuntimeError("Actual original complete refinement record changed")
    frozen=get_json(root/"scientific"/"frozen"/"frozen_metric.json")
    refined=get_json(root/"scientific"/"refinements"/"refinement_complete.json")
    if (frozen.get("sha256")!=request["original_frozen_metric_sha256"] or
        refined.get("frozen_metric_hash")!=frozen["sha256"] or refined.get("stages_complete")!=["F1","F2","F3"]):
        raise RuntimeError("Original metric or whole F1-F3 selection changed")
    prefixes=original_prefixes(root)
    for name,n in request["known_completed_initial_time_prefixes"].items():
        if prefixes["actual_time_prefix_counts"][name]<n:
            raise RuntimeError("An already-completed original time prefix was not restored")
    base={"schema":"run162-immutable-original-audit-word-v1",
          "original_source_commit":ORIGINAL_SOURCE,"original_root_run":ORIGINAL_ROOT_RUN,
          "adapter_source_commit":bound["source_commit"],
          "initial_failed_original_artifact":INITIAL,"files":files,
          "initial_original_time_prefix":prefixes,"actual_original_failed_producer":verify_real_failed_producer(root),
          "whole_initial_download_identity":download,
          "original_input_relative_root":str(root.relative_to(out)),
          "adapter_request_identity":compact_identity(Path(config["science_request"])),
          "same_original_audit_budget":request["entire_original_audit"]}
    put(out/"bindings"/"original-audit-word.json",base)
    return base

def verify_base(out,bound,config,request,expected_identity=None):
    path=Path(out)/"bindings"/"original-audit-word.json"
    if expected_identity is not None and compact_identity(path)!=expected_identity:
        raise RuntimeError("Original audit word binding differs from its real uploaded parent")
    base=get_json(path)
    if (base.get("schema")!="run162-immutable-original-audit-word-v1" or
        base.get("original_source_commit")!=ORIGINAL_SOURCE or base.get("original_root_run")!=ORIGINAL_ROOT_RUN or
        base.get("adapter_source_commit")!=bound["source_commit"] or
        base.get("initial_failed_original_artifact")!=INITIAL or
        base.get("adapter_request_identity")!=compact_identity(Path(config["science_request"])) or
        base.get("same_original_audit_budget")!=request["entire_original_audit"]):
        raise RuntimeError("Original source, explicit adapter, first failed parent, request or audit budget changed")
    root=inside(out,base["original_input_relative_root"])
    for role,path in original_roles().items():
        item=base["files"][role]
        if item.get("path")!=path or compact_identity(inside(root,path))!={k:item[k] for k in ("bytes","sha256")}:
            raise RuntimeError("Actual original frozen/refinement state changed across audit continuation")
    for path,want in base["initial_original_time_prefix"]["immutable_existing_original_prefix_files"].items():
        if compact_identity(inside(root,path))!=want:
            raise RuntimeError("An original complete prefix or original failure record was modified")
    if verify_real_failed_producer(root)!=base["actual_original_failed_producer"]:
        raise RuntimeError("The original failed execution evidence changed")
    return base,root

def ready_from_base(out,bound,parent,config,request):
    base_path=Path(out)/"bindings"/"original-audit-word.json"
    if not base_path.exists():return None
    expected=parent.get("original_word_identity") if parent["kind"]=="audit_continuation" else None
    base,root=verify_base(out,bound,config,request,expected)
    binding={"schema":"run162-actual-original-audit-parent-v1",
        "original_source_commit":ORIGINAL_SOURCE,"original_root_run":ORIGINAL_ROOT_RUN,
        "adapter_source_commit":bound["source_commit"],
        "initial_failed_original_artifact":INITIAL,"actual_current_parent_artifact":parent,
        "files":base["files"],"immutable_original_word_identity":compact_identity(base_path)}
    binding_path=Path(out)/"bindings"/("actual-audit-parent-"+bound["workflow_run"]+"-"+bound["workflow_attempt"]+".json")
    if binding_path.exists():
        if get_json(binding_path)!=binding:raise RuntimeError("Current actual parent binding may not be rewritten")
    else:put(binding_path,binding)
    provenance=Path(out)/"layout-executions"/("run-"+bound["workflow_run"]+"-attempt-"+bound["workflow_attempt"])
    return {"schema":"run162-actual-audit-input-ready-v1",**bound,
       "actual_parent_receipt":parent,"original_root":str(root),
       "original_word_identity":compact_identity(base_path),
       "parent_binding":str(binding_path),"parent_binding_identity":compact_identity(binding_path),
       "provenance_directory":str(provenance),"native_audit_directory":str(root/"scientific"/"audit"),
       "actual_frozen_metric_sha256":request["original_frozen_metric_sha256"],
       "all_original_members_and_current_audit_prefix_retained":True}

def download_original(out,bound,config,request,recovered=False):
    root=Path(out)/"original-input"
    if recovered:root=root/("recovered-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
    receipt=Path(out)/"original-provenance"/(
        "initial-full-download-"+bound["workflow_run"]+"-"+bound["workflow_attempt"]+".json")
    downloaded=download_complete(initial_receipt(),bound,root,receipt)
    record={"actual_initial_receipt":initial_receipt(),
            "complete_download_record":str(receipt.relative_to(out)),
            "complete_download_record_identity":compact_identity(receipt),
            "complete_archive_bytes":downloaded["complete_archive_bytes"],
            "complete_archive_sha256":downloaded["complete_archive_sha256"]}
    return make_base(Path(out),bound,root,record,config,request)

def restore(args):
    bound=bindings();parent=receipt_from_environment()
    request=get_json(args.request);config=get_json(args.config)
    out=Path(args.out).resolve();live=Path(args.live).resolve();live.mkdir(parents=True,exist_ok=True)
    if out.exists() and any(out.iterdir()):raise RuntimeError("Existing actual raw output cannot be overwritten")
    if out.exists():out.rmdir()
    staging=Path(tempfile.mkdtemp(prefix="run162-complete-restore-",dir=out.parent))
    put(live/"restore-started.json",{**bound,"actual_incomplete_staging_directory":str(staging),"utc":utc(),
        "actual_original_input_ready":False})
    try:
        if parent["kind"]=="original_failed_audit":
            if bound["attempt_index"]!=0:raise RuntimeError("Only first audit worker accepts the initial parent directly")
            if parent!=initial_receipt():raise RuntimeError("The first actual original parent changed")
            download_original(staging,bound,config,request)
        else:
            if bound["attempt_index"]<=0:raise RuntimeError("First worker cannot inherit a presumed continuation")
            downloaded=download_complete(parent,bound,staging,live/"actual-complete-continuation-download.json")
            if (staging/"bindings"/"original-audit-word.json").exists():
                verify_base(staging,bound,config,request,parent.get("original_word_identity"))
            else:
                if parent.get("actual_input_ready") or parent.get("original_word_identity") is not None:
                    raise RuntimeError("The actual uploaded complete original binding is missing")
                download_original(staging,bound,config,request,recovered=True)
        os.replace(staging,out)
        worker=out/"administrative"/("worker-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
        worker.mkdir(parents=True,exist_ok=True);put(worker/"actual-parent-receipt.json",parent)
        receipt=live/"actual-complete-continuation-download.json"
        if receipt.exists():shutil.copyfile(receipt,worker/receipt.name)
        ready=ready_from_base(out,bound,parent,config,request)
        if ready is None:raise RuntimeError("Whole actual original audit input did not become ready")
        if Path(ready["provenance_directory"]).exists():
            raise RuntimeError("This actual worker's new execution provenance already exists")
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
