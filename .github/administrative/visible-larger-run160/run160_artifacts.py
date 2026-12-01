#!/usr/bin/env python3
"""Run160 complete actual artifact restoration; no scientific model is executed."""
from __future__ import annotations
import argparse,hashlib,json,os,shutil,stat,tempfile,traceback,urllib.error,urllib.parse,urllib.request,zipfile
from pathlib import Path,PurePosixPath
from http.client import IncompleteRead
from run160_admin import (
    ORIGINAL_SOURCE,ORIGINAL_ROOT_RUN,REPO,TOKEN,API_VERSION,
    bindings,api,put,get_json,identity,safe,utc,positive_integer,
    require_hex_commit,canonical_artifact_digest,InfrastructureRetry,read_only_retry,GET_EVENTS)

def artifact_name(bound):
    return "run160-full-%s-unit-%s-%s-%s"%(bound["root_run"],bound["unit"],
                                         bound["workflow_run"],bound["workflow_attempt"])

def receipt_from_environment():
    if os.environ.get("RUN160_ACTIVATION")!="BOUND_ACTUAL_PARENT":
        raise RuntimeError("The inactive launch template does not authorize scientific execution")
    rec=json.loads(os.environ["RUN160_PARENT_RECEIPT_JSON"])
    if not isinstance(rec,dict) or rec.get("schema")!="run160-actual-uploaded-parent-v1":
        raise RuntimeError("An actual complete original or certificate parent receipt is required")
    return rec

def validate_receipt(rec,bound):
    if rec.get("kind") not in ("original_refine","certificate"):
        raise RuntimeError("Unknown actual parent kind")
    run=positive_integer(rec.get("run_id"),"artifact run")
    attempt=positive_integer(rec.get("run_attempt"),"artifact attempt")
    aid=positive_integer(rec.get("artifact_id"),"artifact id")
    size=positive_integer(rec.get("archive_bytes"),"whole archive size")
    head=require_hex_commit(rec.get("admin_source_commit"))
    source=require_hex_commit(rec.get("source_commit"))
    if rec.get("original_source_commit")!=ORIGINAL_SOURCE or int(rec.get("original_root_run",0))!=ORIGINAL_ROOT_RUN:
        raise RuntimeError("Actual parent belongs to a different original Run158 input")
    digest=canonical_artifact_digest(rec.get("archive_sha256"))
    if digest is None:raise RuntimeError("Actual whole parent archive digest is absent")
    if rec["kind"]=="original_refine":
        expected="run158-full-%s-refine-%s-%s"%(ORIGINAL_ROOT_RUN,run,attempt)
        if source!=ORIGINAL_SOURCE or bound["unit"]!=0:
            raise RuntimeError("Only original unit zero may inherit the actual completed Run158 refinement")
    else:
        if source!=bound["source_commit"] or str(rec.get("root_run"))!=bound["root_run"]:
            raise RuntimeError("Certificate parent changed its original source or chain")
        if type(rec.get("unit")) is not int or rec["unit"]+1!=bound["unit"]:
            raise RuntimeError("Certificate units do not follow their actual uploaded predecessor")
        expected="run160-full-%s-unit-%s-%s-%s"%(bound["root_run"],rec["unit"],run,attempt)
    if rec.get("artifact_name")!=expected:
        raise RuntimeError("Actual parent name does not encode the declared run, attempt and unit")
    return run,attempt,aid,size,head,digest

def artifact_metadata(rec,bound,uploaded_current=False):
    expected={**bound,"unit":bound["unit"]+1} if uploaded_current else bound
    run,attempt,aid,size,head,digest=validate_receipt(rec,expected)
    status,doc=api("actions/artifacts/"+str(aid))
    status2,workflow=api("actions/runs/"+str(run)+"/attempts/"+str(attempt))
    wr=doc.get("workflow_run",{}) if isinstance(doc,dict) else {}
    if (status!=200 or status2!=200 or doc.get("id")!=aid or
        doc.get("name")!=rec["artifact_name"] or doc.get("expired") is not False or
        doc.get("size_in_bytes")!=size or wr.get("id")!=run or wr.get("head_sha")!=head):
        raise RuntimeError("Actual artifact id/name/run/source/whole size no longer matches its receipt")
    if (workflow.get("id")!=run or workflow.get("run_attempt")!=attempt or
        workflow.get("head_sha")!=head or
        workflow.get("repository",{}).get("full_name","").lower()!=REPO.lower()):
        raise RuntimeError("Actual API workflow attempt or administrative source differs")
    actual_digest=canonical_artifact_digest(doc.get("digest"))
    if actual_digest is None:
        raise InfrastructureRetry("The actual complete archive digest is not yet available from the API")
    if actual_digest!=digest:
        raise RuntimeError("Actual API and complete receipt archive digests differ")
    return doc,workflow

def download_complete(rec,bound,destination,receipt_path):
    """Download and extract every actual ZIP member, without an authorization redirect."""
    metadata,workflow=artifact_metadata(rec,bound)
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*args,**kw):return None
    opener=urllib.request.build_opener(NoRedirect())
    fd,name=tempfile.mkstemp(prefix="run160-complete-parent-",suffix=".zip");os.close(fd)
    archive=Path(name);destination=Path(destination)
    def read_whole_archive():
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
        digest=hashlib.sha256();size=0
        # A read retry obtains a new signed GET and replaces only this owned
        # incomplete ZIP; extraction starts only after the whole original hash.
        with urllib.request.urlopen(urllib.request.Request(location),timeout=120) as src,archive.open("wb") as dst:
            if src.status!=200:raise InfrastructureRetry("Complete artifact download returned non-200")
            while True:
                block=src.read(1024*1024)
                if not block:break
                dst.write(block);digest.update(block);size+=len(block)
        if size<rec["archive_bytes"]:raise IncompleteRead(b"",rec["archive_bytes"]-size)
        if size!=metadata["size_in_bytes"] or size!=rec["archive_bytes"]:
            raise RuntimeError("Complete downloaded ZIP size differs from both actual metadata and receipt")
        if canonical_artifact_digest(digest.hexdigest())!=canonical_artifact_digest(rec["archive_sha256"]):
            raise RuntimeError("The complete downloaded ZIP failed its actual SHA256")
        return size,digest
    try:
        size,digest=read_only_retry("complete-original-artifact-GET-"+str(rec["artifact_id"]),
                                   read_whole_archive,allow_404=True)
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
        record={"schema":"run160-verified-complete-parent-download-v1",
                "actual_receipt":rec,"actual_artifact_metadata":metadata,
                "actual_workflow_attempt":workflow,"complete_archive_bytes":size,
                "complete_archive_sha256":digest.hexdigest(),
                "all_members_restored":True,"members":files,
                "file_count":len(files),"directory_entries":directories,
                "completed_utc":utc(),"scientific_state_changed":False,
                "actual_read_only_GET_history":list(GET_EVENTS)}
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

def make_initial_binding(staging,bound,rec,download,config,request):
    original=staging/"original-input"
    result=get_json(original/"worker-result.json")
    if (result.get("phase")!="refine" or result.get("scientific_task_complete") is not True or
        result.get("source_commit")!=ORIGINAL_SOURCE or
        str(result.get("root_run"))!=str(ORIGINAL_ROOT_RUN) or
        str(result.get("workflow_run"))!=str(rec["run_id"]) or
        str(result.get("workflow_attempt"))!=str(rec["run_attempt"]) or
        result.get("admin_source_commit")!=rec["admin_source_commit"]):
        raise RuntimeError("The complete original artifact lacks its actual completed refinement result")
    files={role:{"path":path,**compact_identity(original/path)} for role,path in original_file_roles().items()}
    params=get_json(request["parameters"])
    if {k:files["frozen_record"][k] for k in ("bytes","sha256")}!=params["expected_frozen_record"]:
        raise RuntimeError("Actual original once-only frozen record differs from its declared whole identity")
    refine=get_json(original/original_file_roles()["refinement_record"])
    if refine.get("stages_complete")!=["F1","F2","F3"] or refine.get("frozen_metric_hash")!=params["expected_frozen_metric_sha256"]:
        raise RuntimeError("The actual original F3 budget or metric is not complete")
    certificate_files={}
    for row in config["certificate_scientific_files"]:
        name=Path(row["path"]).name
        if name in ("run158_certificate_arithmetic.py","run158_certificate_geometry.py","run158_certificate_driver.py"):
            certificate_files[name]=compact_identity(Path(row["path"]))
    if len(certificate_files)!=3:raise RuntimeError("All three complete certificate sources must be bound")
    binding={
      "schema":"run158-actual-final-certificate-parent-v1",
      "original_source_commit":ORIGINAL_SOURCE,"original_root_run":ORIGINAL_ROOT_RUN,
      "certificate_source_commit":bound["source_commit"],
      "actual_parent_artifacts":[{
        "run_id":int(rec["run_id"]),"artifact_id":int(rec["artifact_id"]),
        "artifact_name":rec["artifact_name"],"archive_bytes":download["complete_archive_bytes"],
        "download_sha256":download["complete_archive_sha256"],
        "run_attempt":int(rec["run_attempt"]),"actual_administrative_head":rec["admin_source_commit"]}],
      "files":files,"certificate_files":certificate_files,
      "parameter_identity":compact_identity(Path(request["parameters"]))}
    put(staging/"bindings"/"actual-final-parent.json",binding)

def restore(args):
    bound=bindings();rec=receipt_from_environment()
    request=get_json(args.request);config=get_json(args.config)
    out=Path(args.out).resolve();live=Path(args.live).resolve();live.mkdir(parents=True,exist_ok=True)
    if out.exists() and any(out.iterdir()):
        raise RuntimeError("A restored actual scientific output may not be overwritten")
    if out.exists():out.rmdir()
    staging=Path(tempfile.mkdtemp(prefix="run160-complete-restore-",dir=out.parent))
    receipt=live/"actual-complete-parent-download.json"
    try:
        target=staging/"original-input" if rec["kind"]=="original_refine" else staging
        downloaded=download_complete(rec,bound,target,receipt)
        if rec["kind"]=="original_refine":
            make_initial_binding(staging,bound,rec,downloaded,config,request)
        else:
            binding=get_json(staging/"bindings"/"actual-final-parent.json")
            if (binding.get("original_source_commit")!=ORIGINAL_SOURCE or
                binding.get("certificate_source_commit")!=bound["source_commit"] or
                binding.get("original_root_run")!=ORIGINAL_ROOT_RUN):
                raise RuntimeError("Restored certificate state changed its full original binding")
            ledger=staging/"certificate"/"continuous-proof.sqlite3"
            if bool(ledger.exists())!=bool(rec.get("has_scientific_ledger")):
                raise RuntimeError("Actual uploaded parent ledger presence differs from its receipt")
            if ledger.exists() and compact_identity(ledger)!=rec.get("ledger_identity"):
                raise RuntimeError("Actual restored whole scientific ledger differs from its uploaded parent")
            if binding.get("parameter_identity")!=compact_identity(Path(request["parameters"])):
                raise RuntimeError("Actual restored ledger belongs to different original parameters")
        # Retain every original member and raw history, then add only new owned
        # administrative records. No existing unknown input is deleted.
        os.replace(staging,out)
        worker_dir=out/"administrative"/("worker-"+bound["workflow_run"]+"-"+bound["workflow_attempt"])
        worker_dir.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(receipt,worker_dir/"actual-complete-parent-download.json")
        put(worker_dir/"actual-parent-receipt.json",rec)
        ledger=out/"certificate"/"continuous-proof.sqlite3"
        resume=None
        if ledger.exists():
            resume=out/"bindings"/("resume-parent-"+bound["workflow_run"]+"-"+bound["workflow_attempt"]+".json")
            put(resume,{
              "schema":"run158-certificate-actual-worker-parent-v1",
              "run_id":int(rec["run_id"]),"artifact_id":int(rec["artifact_id"]),
              "artifact_name":rec["artifact_name"],"archive_bytes":downloaded["complete_archive_bytes"],
              "download_sha256":downloaded["complete_archive_sha256"],
              "ledger_identity":compact_identity(ledger)})
        ready={"schema":"run160-actual-input-ready-v1",**bound,
               "input_root":str(out/"original-input"),
               "input_binding":str(out/"bindings"/"actual-final-parent.json"),
               "resume_parent":str(resume) if resume else None,
               "actual_parent_receipt":rec,
               "actual_full_archive_bytes":downloaded["complete_archive_bytes"],
               "actual_full_archive_sha256":downloaded["complete_archive_sha256"],
               "all_original_members_retained":True}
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
