#!/usr/bin/env python3
"""Pure administration: verify the complete published Run163 seed00 recovery input, dispatch once."""
from __future__ import annotations
import argparse,base64,datetime,difflib,hashlib,json,os,re,subprocess,sys,tempfile,time
from pathlib import Path
from urllib.parse import quote
GET_EVENTS=[]
REQUEST_FILE_IDENTITY=None

REPO="Rogerhu12/math-research-public"
WORKFLOW="visible-larger-run163-lost-runner-recovery.yml"
BOOTSTRAP_REF="refs/heads/visible-larger-run163-lost-runner-launch"
MANIFEST_PATH=".github/administrative/visible-larger-run163/run163-lost-runner-recovery-manifest.json"
SPEC_PATH=".github/administrative/visible-larger-run163/run163-lost-runner-recovery-spec.json"
REQUEST_PATH=".github/administrative/visible-larger-run163/run163-lost-runner-first-launch-request.json"
SOURCE="ec15f4cfd2cfd82484cd9eb3f7cb9cb1effb633e"
ORIGINAL_ADMIN="a3010f44b1cf3d61b83774b1273dd241142edb03"
ORIGINAL_ROOT="46643287633"
RECOVERY_MANIFEST_SHA256="5321af12c1441bbc8d0232ec794bd7b9d35d822287df22084c9bab802ba7c635"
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
def gh_json(path):
    """Bounded GET-only retry. The workflow-dispatch CLI is never retried."""
    delays=(2,4,8,16,32,60)
    for attempt in range(len(delays)+1):
        status=None;started=utc()
        try:
            r=subprocess.run(["gh","api","--method","GET","-H",
                "X-GitHub-Api-Version: 2026-03-10",path],
                capture_output=True,text=True,timeout=90)
            if r.returncode==0:
                doc=json.loads(r.stdout)
                GET_EVENTS.append({"path":path,"attempt":attempt+1,"started_utc":started,
                                   "returned_utc":utc(),"success":True})
                return doc
            error=safe(r.stderr)
            match=re.search(r"HTTP\s+(\d{3})",error)
            status=int(match.group(1)) if match else None
            transient=status in (408,429,500,502,503,504) or (
                status==404 and "/artifacts/" in path)
            if status is None:
                transient=any(x in error.lower() for x in (
                    "timeout","timed out","connection","eof","tls","temporarily","network"))
        except (subprocess.TimeoutExpired,json.JSONDecodeError) as exc:
            transient=True;error=type(exc).__name__
        event={"path":path,"attempt":attempt+1,"started_utc":started,"returned_utc":utc(),
               "http_status":status,"success":False,"read_only":True}
        GET_EVENTS.append(event);print(json.dumps({"actual_get_retry":event}),flush=True)
        if not transient or attempt==len(delays):
            raise RuntimeError("Actual GET failed: "+path+": "+error)
        time.sleep(delays[attempt])

def raw_identity(raw,path):
    return {"path":str(path),"bytes":len(raw),"sha256":sha(raw),
            "git_blob_sha":hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()}

def no_prior_initial_design(admin,ref):
    """All actual recovery runs at this A2, including a native CLI launch."""
    page=1;observed=[]
    while True:
        path=("repos/"+REPO+"/actions/workflows/"+WORKFLOW+
              "/runs?head_sha="+admin+"&event=workflow_dispatch&per_page=100&page="+str(page))
        doc=gh_json(path);runs=doc.get("workflow_runs")
        if not isinstance(runs,list):
            raise RuntimeError("Incomplete actual recovery-run listing")
        for run in runs:
            observed.append(run)
            if run.get("head_sha")==admin and run.get("event")=="workflow_dispatch":
                raise RuntimeError("The reviewed A2 already has actual recovery run "+
                    str(run.get("id"))+"; reconcile it instead of duplicate first-launching")
        if len(runs)<100:break
        page+=1
    return {"checked_utc":utc(),"workflow":WORKFLOW,"admin_source_commit":admin,
            "control_ref":ref,"actual_complete_run_rows":observed,
            "no_existing_recovery_at_this_immutable_A2_on_any_branch":True}

def commit(s):
    if not isinstance(s,str) or re.fullmatch(r"[0-9a-f]{40}",s) is None:
        raise RuntimeError("An actual immutable forty-character commit is required")
    return s
def blob(repo,spec):
    n=int(git(repo,"cat-file","-s",spec))
    if n>=100000:
        raise RuntimeError("First launch only reads complete original files smaller than 100 KB")
    raw=git(repo,"cat-file","blob",spec).encode()
    if len(raw)!=n:
        raise RuntimeError("Complete text blob byte count changed during reading")
    return raw
def checked_file(repo,ref,row):
    path=row["path"]
    actual=git(repo,"rev-parse",ref+":"+path).strip()
    raw=blob(repo,ref+":"+path)
    if actual!=row["git_blob_sha"] or len(raw)!=row["bytes"] or sha(raw)!=row["sha256"]:
        raise RuntimeError("The complete published input identity differs at "+path+" on "+ref)
    return {"path":path,"git_blob_sha":actual,"bytes":len(raw),"sha256":sha(raw)}

def check_bootstrap(request):
    if not TOKEN:raise RuntimeError("The actual repository Actions token is unavailable")
    if os.environ.get("GITHUB_REPOSITORY")!=REPO or os.environ.get("GITHUB_EVENT_NAME")!="push":
        raise RuntimeError("The recovery first launcher requires this repository's real push event")
    if os.environ.get("GITHUB_REF")!=BOOTSTRAP_REF:
        raise RuntimeError("Only root's dedicated lost-runner launch branch may activate this fallback")
    if os.environ.get("GITHUB_RUN_ATTEMPT","1")!="1":
        raise RuntimeError("A rerun cannot replace reconciliation of a possibly accepted dispatch")
    if request.get("authorize")!="START_ONLY_ORIGINAL_RUN163_SEED00_RECOVERY":
        raise RuntimeError("The main/inactive request does not authorize a dispatch")
    if sha(Path(__file__).read_bytes())!=request["launcher_source_sha256"]:
        raise RuntimeError("Actual bootstrap code differs from the reviewed complete source")
    source=commit(request["source_commit"]);admin=commit(request["admin_source_commit"])
    bootstrap=commit(request["bootstrap_source_commit"])
    if source!=SOURCE or request.get("original_root_run")!=ORIGINAL_ROOT or request.get("seed")!=0:
        raise RuntimeError("This fallback is restricted to the same original S/root/seed00")
    if request["packet_manifest"]["sha256"]!=RECOVERY_MANIFEST_SHA256:
        raise RuntimeError("This fallback cannot select a different reviewed recovery packet")
    ref=request["admin_control_ref"]
    if (not isinstance(ref,str) or not ref.startswith("visible-larger-run163-") or
        ref in ("visible-larger-run163-lost-runner-launch","main","visible-larger-root-recovery")):
        raise RuntimeError("A separately reviewed real A2 control branch is required")
    if (os.environ.get("GITHUB_SHA")!=os.environ.get("GITHUB_WORKFLOW_SHA") or
        git(Path.cwd(),"rev-parse","HEAD").strip()!=os.environ.get("GITHUB_SHA")):
        raise RuntimeError("Actual activated request checkout and push workflow differ")
    git(None,"check-ref-format","refs/heads/"+ref)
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
        raise RuntimeError("Actual first-launch pull returned without a confirmable HEAD or origin/main")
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

def verify(repo,request,out):
    source,admin,ref=check_bootstrap(request)
    expected_manifest={**request["packet_manifest"],"path":MANIFEST_PATH}
    checked_file(repo,admin,expected_manifest)
    manifest=json.loads(blob(repo,admin+":"+MANIFEST_PATH))
    if (manifest["original_source_commit"]!=SOURCE or
        manifest["original_administrative_commit"]!=ORIGINAL_ADMIN or
        manifest["original_root_run"]!=ORIGINAL_ROOT or manifest["only_reconstructed_seed"]!=0):
        raise RuntimeError("The immutable recovery packet identifies another original input")
    files=manifest["recovery_files"]
    if len(files)!=5:
        raise RuntimeError("All five complete reviewed A2 recovery implementation files are required")
    spec_row=next(row for row in files if row["path"]==SPEC_PATH)
    checked_file(repo,admin,spec_row)
    spec=json.loads(blob(repo,admin+":"+SPEC_PATH))
    if (spec["original_source_commit"]!=SOURCE or spec["original_admin_commit"]!=ORIGINAL_ADMIN or
        spec["original_root_run"]!=ORIGINAL_ROOT):
        raise RuntimeError("The complete fixed recovery specification differs")
    config_path=".github/administrative/visible-larger-run163/run163-admin-config.json"
    config_row=next(row for row in spec["current_unchanged_administrative_files"]
                    if row["path"]==config_path)
    checked_file(repo,admin,config_row)
    config=json.loads(blob(repo,admin+":"+config_path))
    pull=pull_with_immediate_rule_check(repo,config["approved_readmes"],out)
    checked_file(repo,"HEAD",expected_manifest)
    source_rows=spec["original_scientific_files"]
    if len(source_rows)!=8:
        raise RuntimeError("The complete eight original scientific files are required unchanged")
    scientific=[{"main":checked_file(repo,"HEAD",row),"source":checked_file(repo,source,row)}
                for row in source_rows]
    recovery=[{"main":checked_file(repo,"HEAD",row),"A2":checked_file(repo,admin,row)}
              for row in files]
    old_admin=[{"original_A1":checked_file(repo,ORIGINAL_ADMIN,row)}
               for row in spec["original_administrative_files"]]
    unchanged=[{"main":checked_file(repo,"HEAD",row),"A2":checked_file(repo,admin,row)}
               for row in spec["current_unchanged_administrative_files"]]
    bootstrap=request["bootstrap_code_files"]
    if len(bootstrap)!=2:
        raise RuntimeError("The independent whole bootstrap helper and workflow are required")
    boot=commit(request["bootstrap_source_commit"])
    activated=commit(os.environ["GITHUB_SHA"])
    if sorted(git(repo,"diff","--name-only",boot,activated).splitlines())!=[REQUEST_PATH]:
        raise RuntimeError("Root's launch child must change only this complete request from the published bootstrap B")
    bootstrap_actual=[]
    for row in bootstrap:
        main_code=checked_file(repo,"HEAD",row)
        boot_code=checked_file(repo,boot,row)
        active_code=checked_file(repo,activated,row)
        current=raw_identity(Path(row["path"]).read_bytes(),row["path"])
        if any(current[k]!=row[k] for k in ("bytes","sha256","git_blob_sha")):
            raise RuntimeError("Actually executed independent bootstrap differs from published B")
        bootstrap_actual.append({"main":main_code,"bootstrap_B":boot_code,
                                 "active_request_child":active_code,"executed":current})
    main_request=json.loads(blob(repo,"HEAD:"+REQUEST_PATH))
    if main_request.get("authorize")!="DO_NOT_START" or main_request.get("status")!="INACTIVE_MAIN_SOURCE":
        raise RuntimeError("Main's fallback request must remain inactive")
    live=git(repo,"ls-remote","--exit-code","origin","refs/heads/"+ref).strip().split()
    if len(live)!=2 or live[0]!=admin or live[1]!="refs/heads/"+ref:
        raise RuntimeError("The actual recovery control ref is not the reviewed A2")
    registration=gh_json("repos/"+REPO+"/actions/workflows/"+WORKFLOW)
    if registration.get("path")!=".github/workflows/"+WORKFLOW or registration.get("state")!="active":
        raise RuntimeError("The exact reviewed recovery workflow is not registered active")
    repository=gh_json("repos/"+REPO)
    if repository.get("default_branch")!="main":
        raise RuntimeError("Repository default branch differs")
    initial_guard=no_prior_initial_design(admin,ref)
    record={"verified_utc":utc(),"actual_pull":pull,"actual_source_commit":source,
            "actual_original_admin_A1":ORIGINAL_ADMIN,"actual_admin_commit":admin,
            "actual_bootstrap_B":boot,"actual_active_request_child":activated,
            "actual_live_control_ref":ref,"complete_scientific_files":scientific,
            "complete_recovery_files":recovery,"original_A1_files":old_admin,
            "unchanged_A2_files":unchanged,"actual_packet_manifest":expected_manifest,
            "actual_workflow_registration":registration,
            "complete_independent_bootstrap_files":bootstrap_actual,
            "actual_no_prior_recovery_check":initial_guard,"actual_read_events":list(GET_EVENTS),
            "science_imported_or_executed":False,"main_or_any_ref_modified":False}
    put(out/"actual-whole-input-verification.json",record)
    return record

def prepare(request,out):
    check_bootstrap(request)
    directory=Path(tempfile.mkdtemp(prefix="run163-lost-runner-first-launch-main-"))
    git(None,"clone","--filter=blob:none","--depth=1","--no-checkout","--branch","main",
        "https://github.com/"+REPO+".git",str(directory))
    git(directory,"sparse-checkout","set","--no-cone","/README.md",
        "/topics/visible-flex-larger-amplitude/README.md")
    git(directory,"checkout","main")
    git(directory,"fetch","--filter=blob:none","--depth=1","origin",
        *sorted({request["source_commit"],request["admin_source_commit"],
                 request["bootstrap_source_commit"],ORIGINAL_ADMIN,os.environ["GITHUB_SHA"]}))
    verified=verify(directory,request,out)
    intent={"schema":"run163-lost-runner-actual-verified-first-launch-intent-v1",
            "root_launcher_run":os.environ["GITHUB_RUN_ID"],"root_launcher_attempt":"1",
            "root_launcher_commit":os.environ["GITHUB_SHA"],
            "actual_independent_bootstrap_B":request["bootstrap_source_commit"],
            "fixed_original_scientific_S":SOURCE,"fixed_original_root_run":ORIGINAL_ROOT,
            "only_original_design_seed":0,
            "actual_launcher_source_sha256":sha(Path(__file__).read_bytes()),
            "actual_request_sha256":sha(json.dumps(request,sort_keys=True,separators=(",",":")).encode()),
            "request":request,"actual_whole_request_identity":REQUEST_FILE_IDENTITY,
            "actual_workflow_sha":os.environ.get("GITHUB_WORKFLOW_SHA"),
            "owned_readonly_publication_clone":str(directory),
            "actual_verified_source":verified["actual_source_commit"],
            "actual_verified_admin":verified["actual_admin_commit"],
            "workflow":WORKFLOW,"inputs":{"admin_source_commit":request["admin_source_commit"],
                "recovery_manifest_sha256":RECOVERY_MANIFEST_SHA256,
                "authorize_recovery":"RECONSTRUCT_ONLY_ORIGINAL_RUN163_SEED00",
                "parent_run":"","parent_attempt":"1"},
            "gh_version":gh("--version"),"actual_launcher_python":sys.version,
            "actual_executed_path":str(Path(__file__).resolve()),"prepared_utc":utc(),
            "dispatch_attempted":False,"science_executed":False}
    put(out/"first-launch-intent.json",intent)
    digest=sha((out/"first-launch-intent.json").read_bytes())
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"],"a") as f:
            f.write("intent_sha256="+digest+"\n")
    print(json.dumps({"event":"complete_original_first_launch_prepared","intent_sha256":digest,
                      "actual_main":verified["actual_pull"]["actual_main_head"],"science_executed":False}),flush=True)

def dispatch_once(request,out):
    check_bootstrap(request)
    path=out/"first-launch-intent.json";intent=json.loads(path.read_text())
    if sha(path.read_bytes())!=os.environ.get("RUN163_RECOVERY_PREPARED_INTENT_SHA256"):
        raise RuntimeError("The uploaded original launch intent changed")
    if (intent["request"]!=request or intent.get("actual_whole_request_identity")!=REQUEST_FILE_IDENTITY or
        str(intent["root_launcher_run"])!=os.environ["GITHUB_RUN_ID"]):
        raise RuntimeError("The prepared first-launch identity changed")
    if (out/"dispatch-attempted.json").exists():
        raise RuntimeError("First dispatch was already attempted; use its actual receipt")
    aid=os.environ.get("RUN163_RECOVERY_LAUNCH_INTENT_ARTIFACT_ID")
    if not aid:raise RuntimeError("The actual launch-intent upload must precede dispatch")
    art=gh_json("repos/"+REPO+"/actions/artifacts/"+aid)
    expected_name="run163-lost-runner-first-launch-intent-"+os.environ["GITHUB_RUN_ID"]
    if (str(art.get("id"))!=aid or art.get("name")!=expected_name or
        str(art.get("workflow_run",{}).get("id"))!=os.environ["GITHUB_RUN_ID"] or
        art.get("expired") is not False or
        art.get("workflow_run",{}).get("head_sha")!=os.environ["GITHUB_SHA"]):
        raise RuntimeError("Actual immutable first-launch intent artifact identity differs")
    expected_digest=os.environ.get("RUN163_RECOVERY_LAUNCH_INTENT_ARTIFACT_DIGEST","")
    def canonical(value):
        raw=value[7:] if isinstance(value,str) and value.startswith("sha256:") else value
        if not isinstance(raw,str) or re.fullmatch(r"[0-9a-f]{64}",raw) is None:
            raise RuntimeError("Actual intent artifact lacks a complete SHA256 digest")
        return raw
    if canonical(art.get("digest"))!=canonical(expected_digest):
        raise RuntimeError("The actual uploaded launch-intent archive digest changed")
    verified=verify(Path(intent["owned_readonly_publication_clone"]),request,out)
    attempted={"attempted_utc":utc(),"actual_intent_artifact":art,"inputs":intent["inputs"],
               "actual_live_control_ref":request["admin_control_ref"],
               "actual_main_at_dispatch":verified["actual_pull"]["actual_main_head"],
               "actual_launcher_run":os.environ["GITHUB_RUN_ID"],"science_started_claimed":False}
    put(out/"dispatch-attempted.json",attempted)
    argv=["gh","workflow","run",WORKFLOW,"--repo",REPO,
          "--ref",request["admin_control_ref"],"--json"]
    run=subprocess.run(argv,input=json.dumps(intent["inputs"]),capture_output=True,text=True,timeout=240)
    receipt={**attempted,"returned_utc":utc(),"actual_cli_command":argv,"returncode":run.returncode,
             "actual_stdout":safe(run.stdout),"actual_stderr":safe(run.stderr),
             "dispatch_accepted":run.returncode==0,"science_started_claimed":False,
             "dispatch_acceptance_unknown":run.returncode!=0,"automatic_dispatch_retry":False,
             "actual_returned_run_urls":re.findall(r"https://github\.com/Rogerhu12/math-research-public/actions/runs/[0-9]+",run.stdout),
             "interpretation":"CLI acceptance and any actually returned run URL are retained. No child PID or completed scientific result is invented."}
    put(out/"actual-first-dispatch-receipt.json",receipt)
    print(json.dumps(receipt),flush=True)
    return 0 if run.returncode==0 else 1

def main():
    global REQUEST_FILE_IDENTITY
    p=argparse.ArgumentParser()
    p.add_argument("command",choices=("prepare","dispatch"))
    p.add_argument("--request",required=True);p.add_argument("--out",required=True)
    a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    try:
        raw=Path(a.request).read_bytes()
        REQUEST_FILE_IDENTITY=raw_identity(raw,a.request)
        request=json.loads(raw)
        return prepare(request,out) if a.command=="prepare" else dispatch_once(request,out)
    except BaseException as exc:
        error={"utc":utc(),"command":a.command,"type":type(exc).__name__,
               "actual_error":safe(exc),"scientific_run_or_success_not_invented":True,
               "dispatch_acceptance_unknown":(out/"dispatch-attempted.json").exists() and
                   not (out/"actual-first-dispatch-receipt.json").exists(),
               "automatic_dispatch_retry":False}
        put(out/"actual-first-launch-error.json",error)
        print(json.dumps(error),flush=True)
        return 1

if __name__=="__main__":sys.exit(main() or 0)
