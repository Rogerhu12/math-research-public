#!/usr/bin/env python3
"""Pure administration: recover the actual complete unit2 parent and dispatch unit3 once."""
from __future__ import annotations
import argparse,base64,datetime,difflib,hashlib,json,os,re,shutil,stat,subprocess,sys,tempfile,time,urllib.error,urllib.parse,urllib.request,zipfile
from pathlib import Path,PurePosixPath
from http.client import IncompleteRead
class ReadOnlyMetadataPending(RuntimeError):pass
READ_EVENTS=[]
READ_DELAYS=(2,4,8,16,32,60)
S="ab0349d391b7007facf9c58a3c7d96ca6a8e3343"
O="e60877cbff16c65cc24cad2903319a8ec06de575"
ROOT="46608349857"
PARENT_RUN=46631625352
PARENT_JOB=142587391538

REPO="Rogerhu12/math-research-public"
WORKFLOW="visible-larger-run160-continuous-certificate.yml"
BOOTSTRAP_REF="refs/heads/visible-larger-run160-unit3-recovery"
MANIFEST_PATH=".github/administrative/visible-larger-run160/run160-administrative-manifest.json"
CONFIG_PATH=".github/administrative/visible-larger-run160/run160-admin-config.json"
TOKEN=os.environ.get("GH_TOKEN","")
BASIC=base64.b64encode(("x-access-token:"+TOKEN).encode()).decode()

class RulesChanged(RuntimeError):pass

def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def safe(s):return str(s).replace(TOKEN,"***").replace(BASIC,"***") if TOKEN else str(s)
def sha(raw):return hashlib.sha256(raw).hexdigest()
def put(path,value):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+".tmp")
    tmp.write_text(json.dumps(value,sort_keys=True,indent=2,allow_nan=False)+"\n")
    os.replace(tmp,path)
def command(argv,cwd=None,input_text=None):
    r=subprocess.run(argv,cwd=cwd,input=input_text,capture_output=True,text=True,timeout=240)
    if r.returncode:
        raise RuntimeError(argv[0]+" returned "+str(r.returncode)+": "+safe(r.stderr))
    return r.stdout
def git_result(repo,*args):
    return subprocess.run(["git","-c","http.https://github.com/.extraheader=AUTHORIZATION: basic "+BASIC,*args],
                          cwd=str(repo) if repo else None,capture_output=True,text=True,timeout=240)
def git(repo,*args):
    r=git_result(repo,*args)
    if r.returncode:
        raise RuntimeError("git "+args[0]+" returned "+str(r.returncode)+": "+safe(r.stderr))
    return r.stdout
def gh(*args):
    return command(["gh",*args])
def read_retry(label,call,allow404=False):
    for index in range(len(READ_DELAYS)+1):
        try:
            value=call()
            READ_EVENTS.append({"operation":label,"attempt":index+1,"utc":utc(),"success":True})
            return value
        except (urllib.error.URLError,TimeoutError,ConnectionError,IncompleteRead,
                json.JSONDecodeError,subprocess.TimeoutExpired,ReadOnlyMetadataPending) as exc:
            status=exc.code if isinstance(exc,urllib.error.HTTPError) else None
            event={"operation":label,"attempt":index+1,"utc":utc(),"success":False,
                   "http_status":status,"type":type(exc).__name__,"read_only":True}
            READ_EVENTS.append(event);print(json.dumps({"actual_GET_retry":event}),flush=True)
            if status not in (None,408,429,500,502,503,504) and not(allow404 and status==404):raise
            if index==len(READ_DELAYS):raise
            time.sleep(READ_DELAYS[index])

def gh_json(path):
    def once():
        request=urllib.request.Request("https://api.github.com/"+path,method="GET",
            headers={"Authorization":"Bearer "+TOKEN,"Accept":"application/vnd.github+json",
                     "Accept-Encoding":"identity","X-GitHub-Api-Version":"2026-03-10"})
        with urllib.request.urlopen(request,timeout=90) as response:
            raw=response.read()
        doc=json.loads(raw)
        if "/actions/artifacts/" in path and path.rsplit("/",1)[-1].isdigit():
            if isinstance(doc,dict) and doc.get("expired") is False and (
                doc.get("digest") in (None,"") or doc.get("size_in_bytes") is None):
                raise ReadOnlyMetadataPending("The actual artifact digest projection is not yet complete")
        return doc
    return read_retry(path,once,allow404=("/artifacts/" in path or "/artifacts?" in path))


def commit(s):
    if not isinstance(s,str) or re.fullmatch(r"[0-9a-f]{40}",s) is None:
        raise RuntimeError("An actual immutable forty-character commit is required")
    return s
def blob(repo,spec):
    n=int(git(repo,"cat-file","-s",spec))
    if n>=100000:
        raise RuntimeError("Original continuation only reads complete original files smaller than 100 KB")
    raw=git(repo,"cat-file","blob",spec).encode()
    if len(raw)!=n:
        raise RuntimeError("Complete text blob byte count changed during reading")
    return raw
def checked_file(repo,ref,row):
    path=row["path"]
    actual=git(repo,"rev-parse",ref+":"+path).strip()
    raw=blob(repo,ref+":"+path)
    if actual!=row.get("git_blob_sha",row.get("git_blob")) or len(raw)!=row["bytes"] or sha(raw)!=row["sha256"]:
        raise RuntimeError("The complete published input identity differs at "+path+" on "+ref)
    return {"path":path,"git_blob_sha":actual,"bytes":len(raw),"sha256":sha(raw)}

def check_bootstrap(request):
    if not TOKEN:raise RuntimeError("Actual public Actions token unavailable")
    if (os.environ.get("GITHUB_REPOSITORY")!=REPO or
        os.environ.get("GITHUB_EVENT_NAME")!="push" or os.environ.get("GITHUB_REF")!=BOOTSTRAP_REF):
        raise RuntimeError("Only the actual dedicated public recovery push may dispatch")
    if os.environ.get("GITHUB_RUN_ATTEMPT","1")!="1":
        raise RuntimeError("Reconcile an ambiguous recovery attempt before any redispatch")
    if request.get("authorize")!="CONTINUE_ORIGINAL_RUN160_FROM_COMPLETE_UNIT2":
        raise RuntimeError("The complete-parent recovery request remains inactive")
    if sha(Path(__file__).read_bytes())!=request["launcher_source_sha256"]:
        raise RuntimeError("Actual recovery executor changed")
    source=commit(request["source_commit"]);admin=commit(request["admin_source_commit"])
    if source!=S or admin==S or request.get("parent_admin_source_commit")!=S:
        raise RuntimeError("Original scientific S and old parent A1 must remain fixed; executor A2 is separate")
    actual=git(Path(__file__).resolve().parent,"rev-parse","HEAD").strip()
    if actual!=os.environ.get("GITHUB_SHA") or actual!=os.environ.get("GITHUB_WORKFLOW_SHA"):
        raise RuntimeError("Actual bootstrap checkout and workflow do not share their own push commit")
    ref=request["admin_control_ref"]
    if ref!="visible-larger-run160-control-a2":raise RuntimeError("The reviewed independent A2 control ref changed")
    original=commit(request["original_source_commit"])
    if original!=O or request["original_root_run"]!=46588052099:
        raise RuntimeError("Original Run158 source or root changed")
    if str(request["root_run"])!=ROOT or request["next_unit"]!=3:
        raise RuntimeError("This recovery only continues the unchanged original unit3")
    raw=request["actual_parent_raw"]
    expected={"source_commit":S,"admin_source_commit":S,"run_id":PARENT_RUN,"run_attempt":1,
        "artifact_id":15484443081,
        "artifact_name":"run160-full-46608349857-unit-2-46631625352-1",
        "archive_bytes":27337342,
        "archive_sha256":"0fd5272104096caf6696ce01e950af79083e635a2a907f37731c701366d61f25"}
    if any(raw.get(key)!=value for key,value in expected.items()):
        raise RuntimeError("The actual full original unit2 archive changed")
    receipt=request["actual_failure_receipt"]
    expected={"run_id":PARENT_RUN,"run_attempt":1,"admin_source_commit":S,
        "artifact_id":15484502877,
        "artifact_name":"run160-receipt-46608349857-unit-2-46631625352-1",
        "archive_bytes":939,
        "archive_sha256":"762b720a106b2c157d68b7d23e8c26a8bbf197fc0fef4addb5a708d0135f2be7"}
    if any(receipt.get(key)!=value for key,value in expected.items()):
        raise RuntimeError("The actual unit2 failure receipt identity changed")
    expected_manifest={"bytes":6429,"git_blob_sha":"5324bd868edae68dd5496d2e145ee9d54f743657",
                       "sha256":"0a875fc666f2751fe314ccfe177717b2c1cfb403bb3e134833dfff30e0e6be0f"}
    if request["original_A1_manifest"]!=expected_manifest:
        raise RuntimeError("The historical full A1 administrative manifest changed")
    return source,admin,ref


def pull_with_immediate_rule_check(repo,approved,out):
    result=git_result(repo,"pull","--rebase","origin","main")
    if result.returncode:
        git_result(repo,"rebase","--abort")
    snapshots=[]
    for ref in ("origin/main","HEAD"):
        observed=git_result(repo,"rev-parse","--verify",ref)
        if observed.returncode==0:
            head=observed.stdout.strip()
            if not any(z["commit"]==head for z in snapshots):
                snapshots.append({"ref":ref,"commit":head})
    if not snapshots:
        raise RuntimeError("Actual unit3-recovery pull returned without a confirmable HEAD or origin/main")
    checks=[];differences={};errors=[]
    for snapshot in snapshots:
        readmes={}
        for path,old in approved.items():
            try:
                new=git(repo,"rev-parse",snapshot["commit"]+":"+path).strip()
                readmes[path]={"expected":old,"actual":new,"unchanged":old==new}
                if new!=old:
                    key=snapshot["ref"]+":"+path
                    try:
                        before=blob(repo,old).decode();after=blob(repo,new).decode()
                        differences[key]="".join(difflib.unified_diff(
                            before.splitlines(True),after.splitlines(True),
                            fromfile=old+"/"+path,tofile=new+"/"+path))
                    except Exception as exc:
                        differences[key]={"actual_read_error":safe(exc)}
            except Exception as exc:
                readmes[path]={"actual_check_error":safe(exc)}
                errors.append({"snapshot":snapshot,"path":path,"actual_error":safe(exc)})
        checks.append({**snapshot,"dual_readmes":readmes})
    main_head=next((z["commit"] for z in snapshots if z["ref"]=="origin/main"),snapshots[0]["commit"])
    pull={"actual_pull_utc":utc(),"actual_main_head":main_head,
          "actual_pull_returncode":result.returncode,"actual_pull_stderr":safe(result.stderr),
          "immediate_confirmed_rule_checks":checks,"actual_rule_check_errors":errors}
    history_path=out/"actual-rule-pulls.json"
    history=json.loads(history_path.read_text()) if history_path.exists() else []
    history.append(pull)
    try:
        put(history_path,history)
    except Exception as exc:
        if differences:
            raise RulesChanged("Known README change; the first launch pull journal could not be saved") from exc
        raise
    if differences:
        try:
            put(out/"actual-rule-differences.json",{"pull":pull,"differences":differences})
        finally:
            raise RulesChanged("Actual rules changed; root must apply the recorded differences before first science")
    if errors:
        raise RuntimeError("An immediate dual-README check failed; no first dispatch is authorized")
    if result.returncode:
        raise RuntimeError("The actual pull failed after its immediate rule check: "+safe(result.stderr))
    return pull

def artifact_metadata(parent):
    art=gh_json("repos/"+REPO+"/actions/artifacts/"+str(parent["artifact_id"]))
    run=gh_json("repos/"+REPO+"/actions/runs/"+str(parent["run_id"])+"/attempts/"+str(parent["run_attempt"]))
    wr=art.get("workflow_run",{})
    digest=art.get("digest")
    if isinstance(digest,str) and digest.startswith("sha256:"):digest=digest[7:]
    if (art.get("id")!=parent["artifact_id"] or art.get("name")!=parent["artifact_name"] or
        art.get("size_in_bytes")!=parent["archive_bytes"] or art.get("expired") is not False or
        digest!=parent["archive_sha256"] or wr.get("id")!=parent["run_id"] or
        wr.get("head_sha")!=parent["admin_source_commit"]):
        raise RuntimeError("Actual full original artifact identity changed")
    if (run.get("id")!=parent["run_id"] or run.get("run_attempt")!=parent["run_attempt"] or
        run.get("head_sha")!=parent["admin_source_commit"] or run.get("status")!="completed" or
        run.get("repository",{}).get("full_name","").lower()!=REPO.lower()):
        raise RuntimeError("Actual original workflow attempt or administrative source changed")
    return {"declared":parent,"actual_artifact_metadata":art,"actual_workflow_attempt":run}

def parent_metadata(request):
    return {"actual_full_raw":artifact_metadata(request["actual_parent_raw"]),
            "actual_failure_receipt":artifact_metadata(request["actual_failure_receipt"]),
            "scientific_completion_inferred_from_job":False}


def complete_run_inventory(head):
    base=("repos/"+REPO+"/actions/workflows/"+WORKFLOW+"/runs?event=workflow_dispatch"
          "&head_sha="+head+"&per_page=100")
    rows=[];page=1;total=None
    while True:
        doc=gh_json(base+"&page="+str(page))
        part=doc.get("workflow_runs")
        if not isinstance(part,list) or type(doc.get("total_count")) is not int:
            raise RuntimeError("Actual dispatch inventory is not a complete metadata table")
        if total is None:total=doc["total_count"]
        if doc["total_count"]!=total:raise RuntimeError("Dispatch inventory changed during the complete read")
        rows.extend(part)
        if len(part)<100:break
        page+=1
    if len(rows)!=total or len({x["id"] for x in rows})!=len(rows):
        raise RuntimeError("Complete dispatch metadata pagination was inconsistent")
    return base,rows

def no_existing_first_dispatch(admin,ref):
    old_query,old=complete_run_inventory(S)
    if {x.get("id") for x in old}!={46608349857,46613975836,46631625352} or len(old)!=3:
        raise RuntimeError("An original successor exists or the historical chain changed; reconcile actual runs")
    for row in old:
        if (row.get("head_sha")!=S or row.get("head_branch")!="visible-larger-run160-control" or
            row.get("path")!=".github/workflows/"+WORKFLOW or row.get("run_attempt")!=1 or
            row.get("status")!="completed"):
            raise RuntimeError("An original predecessor is live or its actual identity changed")
    query,new=complete_run_inventory(admin)
    if new:raise RuntimeError("A2 already has a dispatch; reconcile it instead of issuing a duplicate")
    return {"old_A1_query":old_query,"old_A1_completed_run_ids":[x["id"] for x in old],
            "new_A2_query":query,"new_A2_run_count":0,
            "successor_absent":True,"observed_utc":utc()}


def verify(repo,request,out):
    source,admin,ref=check_bootstrap(request)
    original=commit(request["original_source_commit"])
    expected_manifest={**request["packet_manifest"],"path":MANIFEST_PATH}
    checked_file(repo,admin,expected_manifest)
    manifest=json.loads(blob(repo,admin+":"+MANIFEST_PATH))
    config_rows=[row for row in manifest["files"] if row["path"]==CONFIG_PATH]
    if len(config_rows)!=1:
        raise RuntimeError("The reviewed manifest must bind exactly its original complete configuration")
    checked_file(repo,admin,config_rows[0])
    config=json.loads(blob(repo,admin+":"+CONFIG_PATH))
    # This immutable reviewed configuration supplies the current rule pins.
    # Every actual pull checks both immediately, before any following verification.
    pull=pull_with_immediate_rule_check(repo,config["approved_readmes"],out)
    checked_file(repo,"HEAD",expected_manifest)
    sci=manifest["certificate_scientific_files"];adm=manifest["files"]
    orig=config["original_run158_files"]
    if len(sci)!=6 or len(adm)!=9 or len(orig)!=6 or len(manifest.get("recovery_bootstrap_code_files",[]))!=2:
        raise RuntimeError("All six original certificate inputs, nine administrative payloads, two recovery code files, their manifest and six original Run158 inputs are required")
    def declared(row):
        return (row["path"],row["bytes"],row.get("git_blob_sha",row.get("git_blob")),row["sha256"])
    if sorted(map(declared,sci))!=sorted(map(declared,config["certificate_scientific_files"])):
        raise RuntimeError("The manifest and original configuration declare different complete scientific identities")
    if (config["original_source_commit"]!=original or
        config["original_root_run"]!=request["original_root_run"] or
        manifest["original_run158_source_commit"]!=original or
        manifest["original_run158_root_run"]!=request["original_root_run"] or
        config["dedicated_control_ref"]!=ref or manifest["control_ref"]!=ref or
        config["workflow_file"]!=".github/workflows/"+WORKFLOW or
        manifest["workflow"]!=".github/workflows/"+WORKFLOW):
        raise RuntimeError("The reviewed original/configuration/manifest dispatch binding changed")
    scientific=[];administrative=[];original_inputs=[]
    for row in sci:
        scientific.append({"main":checked_file(repo,"HEAD",row),"source":checked_file(repo,source,row)})
    for row in adm:
        administrative.append({"main":checked_file(repo,"HEAD",row),"executor":checked_file(repo,admin,row)})
    for row in orig:
        original_inputs.append({"main":checked_file(repo,"HEAD",row),"original_source":checked_file(repo,original,row)})
    bootstrap=[]
    for row in manifest["recovery_bootstrap_code_files"]:
        bootstrap.append({"main":checked_file(repo,"HEAD",row),"executor":checked_file(repo,admin,row),
                          "actual_launch_commit":checked_file(repo,os.environ["GITHUB_SHA"],row)})
    historical_manifest={**request["original_A1_manifest"],"path":MANIFEST_PATH}
    checked_file(repo,S,historical_manifest)
    historical=json.loads(blob(repo,S+":"+MANIFEST_PATH))
    historical_rows=[checked_file(repo,S,row) for row in historical["files"]]
    live=git(repo,"ls-remote","--exit-code","origin","refs/heads/"+ref).strip().split()
    if len(live)!=2 or live[0]!=admin or live[1]!="refs/heads/"+ref:
        raise RuntimeError("The live dedicated control ref is not the reviewed administrative commit")
    registration=gh_json("repos/"+REPO+"/actions/workflows/"+WORKFLOW)
    if registration.get("path")!=".github/workflows/"+WORKFLOW or registration.get("state")!="active":
        raise RuntimeError("The exact original dispatch workflow is not registered and active")
    repository=gh_json("repos/"+REPO)
    if repository.get("default_branch")!="main":
        raise RuntimeError("The repository default branch changed")
    parent=parent_metadata(request)
    duplicate_check=no_existing_first_dispatch(admin,ref)
    record={"verified_utc":utc(),"actual_pull":pull,
            "actual_source_commit":source,"actual_admin_commit":admin,"actual_original_commit":original,
            "actual_live_control_ref":ref,"complete_scientific_files":scientific,
            "complete_administrative_payloads":administrative,"complete_original_inputs":original_inputs,
            "complete_recovery_code_files":bootstrap,"historical_A1_administration":historical_rows,
            "actual_packet_manifest":expected_manifest,"actual_workflow_registration":registration,
            "actual_original_parent":parent,"actual_no_previous_dispatch":duplicate_check,
            "science_imported_or_executed":False,"main_or_any_ref_modified":False}
    put(out/"actual-whole-input-verification.json",record)
    return record


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None
NO_REDIRECT=urllib.request.build_opener(NoRedirect())

def checked_storage_url(location):
    parsed=urllib.parse.urlparse(location or "")
    host=(parsed.hostname or "").lower()
    if (parsed.scheme!="https" or parsed.username or parsed.password or
        not any(host.endswith(suffix) for suffix in (
            ".blob.core.windows.net",".actions.githubusercontent.com",
            ".githubusercontent.com",".amazonaws.com"))):
        raise RuntimeError("Unexpected signed storage host; GitHub authorization is never forwarded")
    return location

def signed_redirect(path):
    req=urllib.request.Request("https://api.github.com/repos/"+REPO+"/"+path,method="GET",
        headers={"Authorization":"Bearer "+TOKEN,"Accept":"application/vnd.github+json",
                 "Accept-Encoding":"identity","X-GitHub-Api-Version":"2026-03-10"})
    try:
        response=NO_REDIRECT.open(req,timeout=60)
    except urllib.error.HTTPError as exc:
        if exc.code not in (301,302,303,307,308):raise
        return checked_storage_url(exc.headers.get("Location"))
    else:
        response.close()
        raise RuntimeError("The original download API did not issue an explicit storage redirect")

def file_id(path):
    p=Path(path);h=hashlib.sha256();n=0
    with p.open("rb") as stream:
        while True:
            part=stream.read(1024*1024)
            if not part:break
            n+=len(part);h.update(part)
    return {"bytes":n,"sha256":h.hexdigest()}

def restore_whole_archive(declared,destination,evidence):
    metadata=artifact_metadata(declared)
    fd,name=tempfile.mkstemp(prefix="run160-unit3-original-",suffix=".zip");os.close(fd)
    archive=Path(name);destination=Path(destination)
    def once():
        location=signed_redirect("actions/artifacts/"+str(declared["artifact_id"])+"/zip")
        h=hashlib.sha256();n=0
        req=urllib.request.Request(location,method="GET",headers={"Accept-Encoding":"identity"})
        # This independent signed request has no GitHub authorization header.
        with urllib.request.urlopen(req,timeout=120) as response,archive.open("wb") as output:
            checked_storage_url(response.geturl())
            if response.status!=200:raise RuntimeError("Full original ZIP GET did not return HTTP 200")
            while True:
                block=response.read(1024*1024)
                if not block:break
                output.write(block);n+=len(block);h.update(block)
        if n<declared["archive_bytes"]:raise IncompleteRead(b"",declared["archive_bytes"]-n)
        if n!=declared["archive_bytes"] or h.hexdigest()!=declared["archive_sha256"]:
            raise RuntimeError("The complete original ZIP size or SHA256 differs")
        return {"bytes":n,"sha256":h.hexdigest()}
    try:
        whole=read_retry("complete-original-ZIP-"+str(declared["artifact_id"]),once,allow404=True)
        if destination.exists() and any(destination.iterdir()):
            raise RuntimeError("A complete original archive may not overwrite existing state")
        destination.mkdir(parents=True,exist_ok=True)
        rows=[];seen=set();dirs=0
        with zipfile.ZipFile(archive) as z:
            for info in z.infolist():
                spelling=getattr(info,"orig_filename",info.filename)
                if "\x00" in spelling or "\\" in spelling:
                    raise RuntimeError("Unsafe original ZIP member spelling")
                rel=PurePosixPath(info.filename)
                if rel.is_absolute() or not rel.parts or ".." in rel.parts or ":" in rel.parts[0]:
                    raise RuntimeError("Unsafe complete archive member path")
                mode=(info.external_attr>>16)&0xffff
                if stat.S_ISLNK(mode) or stat.S_IFMT(mode) not in (0,stat.S_IFREG,stat.S_IFDIR):
                    raise RuntimeError("The original ZIP contains a special file")
                target=(destination/Path(*rel.parts)).resolve()
                if not target.is_relative_to(destination.resolve()):
                    raise RuntimeError("Original ZIP member escaped its owned restore root")
                if info.is_dir():
                    if target.exists() and not target.is_dir():raise RuntimeError("ZIP directory collides with file")
                    target.mkdir(parents=True,exist_ok=True);dirs+=1;continue
                if str(rel) in seen or target.exists():raise RuntimeError("Duplicate or overwriting ZIP member")
                seen.add(str(rel));target.parent.mkdir(parents=True,exist_ok=True)
                h=hashlib.sha256();n=0
                with z.open(info) as source,target.open("wb") as output:
                    while True:
                        block=source.read(1024*1024)
                        if not block:break
                        h.update(block);n+=len(block);output.write(block)
                if n!=info.file_size:raise RuntimeError("Original member was not restored completely")
                rows.append({"path":str(rel),"bytes":n,"sha256":h.hexdigest(),
                             "zip_crc32":info.CRC,"zip_uncompressed_size":info.file_size})
        record={"schema":"run160-unit3-complete-original-archive-read-v1",
            **metadata,"complete_archive_identity":whole,"all_members_restored":True,
            "members":rows,"file_count":len(rows),"directory_count":dirs,
            "actual_recovery_run":os.environ["GITHUB_RUN_ID"],
            "actual_recovery_commit":os.environ["GITHUB_SHA"],"completed_utc":utc(),
            "scientific_objects_recomputed":False,"original_archive_unchanged":True}
        put(evidence,record)
        return record
    finally:
        archive.unlink(missing_ok=True)

def original_small_text(source,destination,expected=None):
    source=Path(source);size=source.stat().st_size
    metadata={"path":str(source),"bytes":size,"read_whole":False}
    if size>=100000:
        raise RuntimeError("An original small administrative/report body is not below 100 KB")
    raw=source.read_bytes()
    if len(raw)!=size:raise RuntimeError("Original text size changed during its complete read")
    text=raw.decode("utf-8")
    actual={"bytes":len(raw),"sha256":sha(raw)}
    if expected is not None and actual!=expected:
        raise RuntimeError("A complete original small report differs from its observed identity")
    destination=Path(destination);destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_bytes(raw)
    return {**metadata,**actual,"read_whole":True,"retained_original_path":str(destination)},text

def read_original_job_evidence(out):
    job=gh_json("repos/"+REPO+"/actions/jobs/"+str(PARENT_JOB))
    if (job.get("id")!=PARENT_JOB or job.get("run_id")!=PARENT_RUN or
        job.get("head_sha")!=S or job.get("status")!="completed"):
        raise RuntimeError("The observed original unit2 job identity differs")
    rows={x["number"]:x for x in job.get("steps",[])}
    for number,conclusion in ((6,"success"),(7,"success"),(8,"success"),
                              (9,"failure"),(10,"success"),(11,"skipped"),(12,"skipped")):
        if rows.get(number,{}).get("conclusion")!=conclusion:
            raise RuntimeError("The actual original unit2 step history changed; do not assume POST absence")
    put(out/"original-job-metadata.json",job)
    result={"actual_job_id":PARENT_JOB,"actual_run_id":PARENT_RUN,
            "actual_step_conclusions":{str(n):rows[n]["conclusion"] for n in (6,7,8,9,10,11,12)},
            "original_POST_step_skipped":True,"job_log_read":False}
    # The specific exception also exists in the complete small receipt. A log
    # read failure or a large/unknown log is not a new scientific admission gate.
    try:
        location=read_retry("original-job-log-redirect",
                            lambda:signed_redirect("actions/jobs/"+str(PARENT_JOB)+"/logs"),allow404=True)
        def head_once():
            req=urllib.request.Request(location,method="HEAD",headers={"Accept-Encoding":"identity"})
            with urllib.request.urlopen(req,timeout=60) as response:
                checked_storage_url(response.geturl())
                return {"http_status":response.status,"content_length":response.headers.get("Content-Length"),
                        "content_type":response.headers.get("Content-Type"),
                        "content_encoding":response.headers.get("Content-Encoding")}
        head=read_retry("original-job-log-HEAD",head_once,allow404=True)
        result["actual_log_metadata"]=head
        length=head["content_length"]
        if not isinstance(length,str) or not length.isdigit():
            result["not_read_reason"]="No complete original log byte count supplied by HEAD"
        elif int(length)>=100000:
            result["not_read_reason"]="The whole original log is at least 100000 bytes"
        elif head["content_encoding"] not in (None,"","identity"):
            result["not_read_reason"]="Original HEAD describes encoded rather than direct text bytes"
        else:
            def read_once():
                req=urllib.request.Request(location,method="GET",headers={"Accept-Encoding":"identity"})
                with urllib.request.urlopen(req,timeout=60) as response:
                    checked_storage_url(response.geturl())
                    declared=response.headers.get("Content-Length")
                    if declared!=length or response.headers.get("Content-Encoding") not in (None,"","identity"):
                        raise RuntimeError("Original log GET metadata differs from HEAD")
                    raw=response.read()
                if len(raw)!=int(length):raise RuntimeError("The whole original log byte count differs")
                raw.decode("utf-8")
                return raw
            raw=read_retry("whole-original-small-job-log",read_once,allow404=True)
            target=out/"original-unit2-job.log";target.write_bytes(raw)
            result.update({"job_log_read":True,"whole_identity":{"bytes":len(raw),"sha256":sha(raw)},
                           "retained_original_path":str(target)})
            print("BEGIN WHOLE ORIGINAL UNIT2 JOB LOG",flush=True)
            print(raw.decode("utf-8"),end="" if raw.endswith(b"\n") else "\n",flush=True)
            print("END WHOLE ORIGINAL UNIT2 JOB LOG",flush=True)
    except Exception as exc:
        result["actual_log_read_error"]={"type":type(exc).__name__,"error":safe(exc)}
    put(out/"actual-original-job-log-reading.json",result)
    return result

def recover_actual_parent(request,config,out):
    job=read_original_job_evidence(out)
    root=Path(tempfile.mkdtemp(prefix="run160-unit3-complete-actual-parent-"))
    rawroot=root/"original-unit2-full";errors=out/"original-unit2-error-receipt"
    full=restore_whole_archive(request["actual_parent_raw"],rawroot,out/"original-unit2-full-read.json")
    error_read=restore_whole_archive(request["actual_failure_receipt"],errors,out/"original-unit2-receipt-read.json")
    original_reports=out/"original-unit2-small-reports"
    bodies={};reports=[]
    required={
        "worker-result.json":None,
        "preupload-snapshot.json":None,
        "certificate/worker_status.json":{"bytes":1831,"sha256":"4982cd24ce866e6608c8015e8dc05d2166c3d5b52657a11140ed51f57f1848d1"},
        "certificate/actual_ledger_identity.json":{"bytes":1186,"sha256":"cd5967ef5ba3a1736dec25d6e7deece3112eaeafdf337c6ee323e34a9bec5bdc"},
        "bindings/actual-final-parent.json":None}
    for path,expected in required.items():
        report,text=original_small_text(rawroot/path,original_reports/path,expected)
        reports.append({**report,"original_relative_path":path})
        bodies[path]=json.loads(text)
    result=bodies["worker-result.json"];snapshot=bodies["preupload-snapshot.json"]
    binding=bodies["bindings/actual-final-parent.json"]
    expected={"source_commit":S,"admin_source_commit":S,"original_source_commit":O,
              "original_root_run":46588052099,"root_run":ROOT,"unit":2,
              "workflow_run":str(PARENT_RUN),"workflow_attempt":"1"}
    for doc,schema in ((result,"run160-actual-unit-result-v1"),(snapshot,"run160-actual-preupload-snapshot-v1")):
        if doc.get("schema")!=schema or any(str(doc.get(key))!=str(value) for key,value in expected.items()):
            raise RuntimeError("The current full original unit2 result or snapshot binding differs")
    if file_id(rawroot/"worker-result.json")!=snapshot["worker_result_identity"]:
        raise RuntimeError("The full original worker result differs from its actual preupload snapshot")
    if (result.get("actual_child_still_running") or not snapshot.get("scientific_child_quiescent_before_snapshot")):
        raise RuntimeError("The actual current unit2 snapshot was not quiescent")
    ledger=rawroot/"certificate"/"continuous-proof.sqlite3"
    if not snapshot.get("has_scientific_ledger") or not ledger.is_file():
        raise RuntimeError("The real original unit2 full ledger is absent")
    ledger_identity=file_id(ledger)
    if ledger_identity!=snapshot["ledger_identity"]:
        raise RuntimeError("The entire original unit2 scientific ledger differs from its uploaded snapshot")
    input_identity=file_id(rawroot/"bindings"/"actual-final-parent.json")
    if input_identity!=snapshot["actual_input_binding_identity"]:
        raise RuntimeError("The full immutable original input binding differs")
    if (binding.get("original_source_commit")!=O or binding.get("original_root_run")!=46588052099 or
        binding.get("certificate_source_commit")!=S):
        raise RuntimeError("The actual complete binding belongs to a different original input")
    params=[x for x in config["certificate_scientific_files"] if x["path"].endswith("/run158-continuous-certificate-parameters.json")]
    if len(params)!=1 or binding.get("parameter_identity")!={k:params[0][k] for k in ("bytes","sha256")}:
        raise RuntimeError("The preserved whole original parameter identity differs")
    bound_files=[]
    for role,row in binding["files"].items():
        relative=PurePosixPath(row["path"])
        if relative.is_absolute() or ".." in relative.parts:
            raise RuntimeError("An immutable original input role escapes its actual parent")
        path=rawroot/"original-input"/Path(*relative.parts)
        actual=file_id(path)
        if actual!={k:row[k] for k in ("bytes","sha256")}:
            raise RuntimeError("A whole original frozen/F1-F3 input differs at "+role)
        bound_files.append({"role":role,"path":row["path"],**actual})
    previous=result["actual_parent_receipt"]
    expected_previous=request["actual_previous_unit1_parent"]
    for key,value in expected_previous.items():
        if previous.get(key)!=value:
            raise RuntimeError("The actual unit2 worker's original unit1 parent receipt differs")
    previous_metadata=artifact_metadata(previous)
    original_parents=[]
    for parent in binding["actual_parent_artifacts"]:
        spec={"run_id":parent["run_id"],"run_attempt":parent["run_attempt"],
              "admin_source_commit":parent["actual_administrative_head"],
              "artifact_id":parent["artifact_id"],"artifact_name":parent["artifact_name"],
              "archive_bytes":parent["archive_bytes"],"archive_sha256":parent["download_sha256"]}
        original_parents.append(artifact_metadata(spec))
    if not original_parents:raise RuntimeError("The original full refinement parent binding is absent")
    console="administrative/worker-46631625352-1/supervision/science.log"
    report,_=original_small_text(rawroot/console,original_reports/console,
        {"bytes":71238,"sha256":"466c7ca82f46594e51073f624b5b0a0e75058df5faa7a376035fcf03a5363ddd"})
    reports.append({**report,"original_relative_path":console})
    exception_path=errors/"actual-administrative-exception.json"
    report,text=original_small_text(exception_path,out/"original-unit2-exception.json")
    exception=json.loads(text)
    if (str(exception.get("actual_run"))!=str(PARENT_RUN) or str(exception.get("actual_attempt"))!="1" or
        exception.get("actual_scientific_source")!=S or exception.get("actual_administrative_source")!=S or
        exception.get("command")!="record-upload"):
        raise RuntimeError("The actual original after-upload exception binding differs")
    print("BEGIN WHOLE ORIGINAL UNIT2 AFTER-UPLOAD EXCEPTION",flush=True)
    print(text,end="" if text.endswith("\n") else "\n",flush=True)
    print("END WHOLE ORIGINAL UNIT2 AFTER-UPLOAD EXCEPTION",flush=True)
    # Exactly the original after-upload continuation semantics. No replacement
    # gate on box counts, scientific values, status-field approximations or mesh.
    if not(result.get("continue_same_original_budget") and
           not result.get("science_failed") and not result.get("rule_change") and
           snapshot.get("actual_input_ready")):
        raise RuntimeError("The real original unit2 producer did not authorize continuation from this full parent")
    parent={"schema":"run160-actual-uploaded-parent-v1","kind":"certificate",
        "source_commit":S,"admin_source_commit":S,"original_source_commit":O,
        "original_root_run":46588052099,"root_run":ROOT,"unit":2,
        "run_id":PARENT_RUN,"run_attempt":1,
        **{key:request["actual_parent_raw"][key] for key in (
            "artifact_id","artifact_name","archive_bytes","archive_sha256")},
        "has_scientific_ledger":True,"ledger_identity":ledger_identity,
        "actual_input_ready":True}
    recovered={"schema":"run160-unit3-actual-full-parent-recovery-v1",
        "parent_receipt":parent,"old_parent_administrative_commit":S,
        "new_executor_administrative_commit":request["admin_source_commit"],
        "actual_recovery_run":os.environ["GITHUB_RUN_ID"],"actual_recovery_attempt":1,
        "actual_recovery_workflow_commit":os.environ["GITHUB_SHA"],
        "actual_scientific_pid":result.get("actual_scientific_pid"),
        "actual_scientific_returncode":result.get("actual_scientific_returncode"),
        "actual_producer_reported_input_binding_sha256":result.get("actual_input_binding_sha256"),
        "actual_original_continuation":{key:result.get(key) for key in (
            "scientific_unit_outcome","scientific_algorithm_complete","continue_same_original_budget",
            "science_failed","rule_change","returned_utc")},
        "actual_original_job_evidence":job,"actual_original_exception":exception,
        "whole_original_exception_identity":report,"all_original_small_reports":reports,
        "whole_frozen_and_refinement_files":bound_files,
        "original_unit1_parent_metadata":previous_metadata,
        "original_Run158_parent_metadata":original_parents,
        "full_original_raw_read_identity":file_id(out/"original-unit2-full-read.json"),
        "full_original_receipt_read_identity":file_id(out/"original-unit2-receipt-read.json"),
        "all_original_raw_members_retained_in_original_artifact":True,
        "whole_parent_restored_at":str(rawroot),"recomputed_scientific_objects":False,
        "ledger_numerically_queried":False,"old_unit_reexecuted":False,
        "completion_inferred_from_API_job":False,"recovered_utc":utc()}
    put(out/"actual-unit2-parent-recovery.json",recovered)
    return recovered


def prepare(request,out):
    check_bootstrap(request)
    directory=Path(tempfile.mkdtemp(prefix="run160-unit3-recovery-main-"))
    git(None,"clone","--filter=blob:none","--depth=1","--no-checkout","--branch","main",
        "https://github.com/"+REPO+".git",str(directory))
    git(directory,"sparse-checkout","set","--no-cone","/README.md",
        "/topics/visible-flex-larger-amplitude/README.md")
    git(directory,"checkout","main")
    git(directory,"fetch","--filter=blob:none","--depth=1","origin",
        *sorted({request["source_commit"],request["admin_source_commit"],request["original_source_commit"],os.environ["GITHUB_SHA"]}))
    verified=verify(directory,request,out)
    manifest=json.loads(blob(directory,request["admin_source_commit"]+":"+MANIFEST_PATH))
    config=json.loads(blob(directory,request["admin_source_commit"]+":"+CONFIG_PATH))
    recovered=recover_actual_parent(request,config,out)
    intent={"schema":"run160-actual-verified-unit3-recovery-intent-v1",
            "root_launcher_run":os.environ["GITHUB_RUN_ID"],"root_launcher_attempt":"1",
            "root_launcher_commit":os.environ["GITHUB_SHA"],
            "actual_launcher_source_sha256":sha(Path(__file__).read_bytes()),
            "actual_request_sha256":request["_actual_request_file_identity"]["sha256"],
            "actual_request_file_identity":request["_actual_request_file_identity"],
            "request":request,"owned_readonly_publication_clone":str(directory),
            "actual_verified_source":verified["actual_source_commit"],
            "actual_verified_admin":verified["actual_admin_commit"],
            "actual_parent_recovery":recovered,
            "workflow":WORKFLOW,"inputs":{"source_commit":request["source_commit"],
                "admin_source_commit":request["admin_source_commit"],"root_run":str(request["root_run"]),"unit":str(request["next_unit"]),
                "activation":"BOUND_ACTUAL_PARENT",
                "parent_receipt_json":json.dumps(recovered["parent_receipt"],sort_keys=True,separators=(",",":"))},
            "gh_version":gh("--version"),"actual_launcher_python":sys.version,
            "actual_executed_path":str(Path(__file__).resolve()),"prepared_utc":utc(),
            "dispatch_attempted":False,"science_executed":False}
    put(out/"unit3-recovery-intent.json",intent)
    digest=sha((out/"unit3-recovery-intent.json").read_bytes())
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"],"a") as f:
            f.write("intent_sha256="+digest+"\n")
    print(json.dumps({"event":"complete_original_unit3_recovery_prepared","intent_sha256":digest,
                      "actual_main":verified["actual_pull"]["actual_main_head"],"science_executed":False}),flush=True)

def dispatch_once(request,out):
    check_bootstrap(request)
    path=out/"unit3-recovery-intent.json";intent=json.loads(path.read_text())
    if sha(path.read_bytes())!=os.environ.get("RUN160_PREPARED_INTENT_SHA256"):
        raise RuntimeError("The uploaded original launch intent changed")
    if intent["request"]!=request or str(intent["root_launcher_run"])!=os.environ["GITHUB_RUN_ID"]:
        raise RuntimeError("The prepared unit3-recovery identity changed")
    if (out/"dispatch-attempted.json").exists():
        raise RuntimeError("Recovery dispatch was already attempted; use its actual receipt")
    aid=os.environ.get("RUN160_LAUNCH_INTENT_ARTIFACT_ID")
    if not aid:raise RuntimeError("The actual launch-intent upload must precede dispatch")
    art=gh_json("repos/"+REPO+"/actions/artifacts/"+aid)
    expected_name="run160-unit3-recovery-intent-"+os.environ["GITHUB_RUN_ID"]
    digest=art.get("digest")
    if isinstance(digest,str) and digest.startswith("sha256:"):digest=digest[7:]
    action_digest=os.environ.get("RUN160_LAUNCH_INTENT_ARTIFACT_DIGEST","")
    if action_digest.startswith("sha256:"):action_digest=action_digest[7:]
    actual_attempt=gh_json("repos/"+REPO+"/actions/runs/"+os.environ["GITHUB_RUN_ID"]+"/attempts/1")
    if (str(art.get("id"))!=aid or art.get("name")!=expected_name or
        str(art.get("workflow_run",{}).get("id"))!=os.environ["GITHUB_RUN_ID"] or
        art.get("workflow_run",{}).get("head_sha")!=os.environ["GITHUB_SHA"] or
        art.get("expired") is not False or type(art.get("size_in_bytes")) is not int or
        art["size_in_bytes"]<=0 or re.fullmatch(r"[0-9a-f]{64}",action_digest) is None or
        digest!=action_digest or str(actual_attempt.get("id"))!=os.environ["GITHUB_RUN_ID"] or
        actual_attempt.get("run_attempt")!=1 or actual_attempt.get("head_sha")!=os.environ["GITHUB_SHA"] or
        actual_attempt.get("repository",{}).get("full_name","").lower()!=REPO.lower()):
        raise RuntimeError("Actual immutable unit3-recovery intent artifact or workflow attempt differs")
    if intent["actual_request_file_identity"]!=request["_actual_request_file_identity"]:
        raise RuntimeError("The complete active request changed after the uploaded intent")
    if json.loads(intent["inputs"]["parent_receipt_json"])!=intent["actual_parent_recovery"]["parent_receipt"]:
        raise RuntimeError("The exact recovered whole parent changed before POST")
    verified=verify(Path(intent["owned_readonly_publication_clone"]),request,out)
    attempted={"attempted_utc":utc(),"actual_intent_artifact":art,"inputs":intent["inputs"],
               "actual_live_control_ref":request["admin_control_ref"],
               "actual_main_at_dispatch":verified["actual_pull"]["actual_main_head"],
               "actual_launcher_run":os.environ["GITHUB_RUN_ID"],"science_started_claimed":False}
    put(out/"dispatch-attempted.json",attempted)
    argv=["gh","workflow","run",WORKFLOW,"--repo",REPO,
          "--ref",request["admin_control_ref"],"--json"]
    try:
        run=subprocess.run(argv,input=json.dumps(intent["inputs"]),capture_output=True,text=True,timeout=240)
    except BaseException as exc:
        receipt={**attempted,"returned_utc":utc(),"actual_cli_command":argv,
            "actual_exception":{"type":type(exc).__name__,"error":safe(exc)},
            "dispatch_accepted":None,"acknowledgement_ambiguous":True,
            "POST_will_not_be_retried":True,"science_started_claimed":False}
        put(out/"actual-first-dispatch-receipt.json",receipt)
        raise
    receipt={**attempted,"returned_utc":utc(),"actual_cli_command":argv,"returncode":run.returncode,
             "actual_stdout":safe(run.stdout),"actual_stderr":safe(run.stderr),
             "dispatch_accepted":run.returncode==0,"science_started_claimed":False,
             "actual_returned_run_urls":re.findall(r"https://github\.com/Rogerhu12/math-research-public/actions/runs/[0-9]+",run.stdout),
             "interpretation":"CLI acceptance and any actually returned run URL are retained. No child PID or completed scientific result is invented."}
    put(out/"actual-first-dispatch-receipt.json",receipt)
    print(json.dumps(receipt),flush=True)
    return 0 if run.returncode==0 else 1

def main():
    p=argparse.ArgumentParser()
    p.add_argument("command",choices=("prepare","dispatch"))
    p.add_argument("--request",required=True);p.add_argument("--out",required=True)
    a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    try:
        raw=Path(a.request).read_bytes()
        request=json.loads(raw)
        request["_actual_request_file_identity"]={"path":a.request,"bytes":len(raw),"sha256":sha(raw)}
        return prepare(request,out) if a.command=="prepare" else dispatch_once(request,out)
    except BaseException as exc:
        error={"utc":utc(),"command":a.command,"type":type(exc).__name__,
               "actual_error":safe(exc),"scientific_run_or_success_not_invented":True}
        put(out/"actual-unit3-recovery-error.json",error)
        print(json.dumps(error),flush=True)
        return 1
    finally:
        put(out/"actual-read-only-GET-history.json",{"events":READ_EVENTS,"utc":utc(),
            "POST_retried_by_this_policy":False})

if __name__=="__main__":sys.exit(main() or 0)
