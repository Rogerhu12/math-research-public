#!/usr/bin/env python3
"""Pure administration: verify the complete published Run159 input, dispatch once."""
from __future__ import annotations
import argparse,base64,datetime,difflib,hashlib,json,os,re,subprocess,sys,tempfile
from pathlib import Path

REPO="Rogerhu12/math-research-public"
WORKFLOW="visible-larger-run159-free-caps.yml"
BOOTSTRAP_REF="refs/heads/visible-larger-run159-launch"
MANIFEST_PATH=".github/administrative/visible-larger-run159/run159-packet-manifest.json"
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
    return json.loads(gh("api","--method","GET","-H","X-GitHub-Api-Version: 2026-03-10",path))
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
        raise RuntimeError("The first launcher requires the actual public repository push event")
    if os.environ.get("GITHUB_REF")!=BOOTSTRAP_REF:
        raise RuntimeError("Only root's dedicated Run159 first-launch ref can dispatch")
    if os.environ.get("GITHUB_RUN_ATTEMPT","1")!="1":
        raise RuntimeError("Do not blindly redispatch an ambiguous first-launch rerun; reconcile its actual receipt")
    if request.get("authorize")!="START_THE_COMPLETE_ORIGINAL_RUN159":
        raise RuntimeError("The root-populated first-launch request is not active")
    if sha(Path(__file__).read_bytes())!=request["launcher_source_sha256"]:
        raise RuntimeError("The actual first-launch executor differs from the reviewed source")
    source=commit(request["source_commit"]);admin=commit(request["admin_source_commit"])
    ref=request["admin_control_ref"]
    if (not isinstance(ref,str) or not ref.startswith("visible-larger-run159-") or
        ref in ("visible-larger-run159-launch","main","visible-larger-root-recovery")):
        raise RuntimeError("A separate reviewed Run159 administrative control ref is required")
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
    # The immutable reviewed administrative manifest supplies the rule pins.
    # Every actual pull, including a failed one after abort, checks those pins
    # immediately before another fetch, reset, file verification or dispatch.
    pull=pull_with_immediate_rule_check(repo,manifest["approved_readmes"],out)
    head=git(repo,"rev-parse","HEAD").strip()
    checked_file(repo,"HEAD",expected_manifest)
    sci=manifest["scientific_files_in_topic"];adm=manifest["administrative_files"]
    if len(sci)!=9 or len(adm)!=7:
        raise RuntimeError("The complete nine scientific files (six Run159 files and three immutable source dependencies) and seven administrative files are required")
    scientific=[];administrative=[]
    for row in sci:
        scientific.append({"main":checked_file(repo,"HEAD",row),"source":checked_file(repo,source,row)})
    for row in adm:
        administrative.append({"main":checked_file(repo,"HEAD",row),"executor":checked_file(repo,admin,row)})
    live=git(repo,"ls-remote","--exit-code","origin","refs/heads/"+ref).strip().split()
    if len(live)!=2 or live[0]!=admin or live[1]!="refs/heads/"+ref:
        raise RuntimeError("The live dedicated control ref is not the reviewed administrative commit")
    registration=gh_json("repos/"+REPO+"/actions/workflows/"+WORKFLOW)
    if registration.get("path")!=".github/workflows/"+WORKFLOW or registration.get("state")!="active":
        raise RuntimeError("The exact original dispatch workflow is not registered and active")
    repository=gh_json("repos/"+REPO)
    if repository.get("default_branch")!="main":
        raise RuntimeError("The repository default branch changed")
    record={"verified_utc":utc(),"actual_pull":pull,
            "actual_source_commit":source,"actual_admin_commit":admin,"actual_live_control_ref":ref,
            "complete_scientific_files":scientific,"complete_administrative_files":administrative,
            "actual_packet_manifest":expected_manifest,"actual_workflow_registration":registration,
            "science_imported_or_executed":False,"main_or_any_ref_modified":False}
    put(out/"actual-whole-input-verification.json",record)
    return record

def prepare(request,out):
    check_bootstrap(request)
    directory=Path(tempfile.mkdtemp(prefix="run159-first-launch-main-"))
    git(None,"clone","--filter=blob:none","--depth=1","--no-checkout","--branch","main",
        "https://github.com/"+REPO+".git",str(directory))
    git(directory,"sparse-checkout","set","--no-cone","/README.md",
        "/topics/visible-flex-larger-amplitude/README.md")
    git(directory,"checkout","main")
    git(directory,"fetch","--filter=blob:none","--depth=1","origin",
        *sorted({request["source_commit"],request["admin_source_commit"]}))
    verified=verify(directory,request,out)
    intent={"schema":"run159-actual-verified-first-launch-intent-v1",
            "root_launcher_run":os.environ["GITHUB_RUN_ID"],"root_launcher_attempt":"1",
            "root_launcher_commit":os.environ["GITHUB_SHA"],
            "actual_launcher_source_sha256":sha(Path(__file__).read_bytes()),
            "actual_request_sha256":sha(json.dumps(request,sort_keys=True,separators=(",",":")).encode()),
            "request":request,"owned_readonly_publication_clone":str(directory),
            "actual_verified_source":verified["actual_source_commit"],
            "actual_verified_admin":verified["actual_admin_commit"],
            "workflow":WORKFLOW,"inputs":{"source_commit":request["source_commit"],
                "admin_source_commit":request["admin_source_commit"],"root_run":"","phase":"design",
                "parent_run":"","parent_attempt":"1","parent_phase":""},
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
    if sha(path.read_bytes())!=os.environ.get("RUN159_PREPARED_INTENT_SHA256"):
        raise RuntimeError("The uploaded original launch intent changed")
    if intent["request"]!=request or str(intent["root_launcher_run"])!=os.environ["GITHUB_RUN_ID"]:
        raise RuntimeError("The prepared first-launch identity changed")
    if (out/"dispatch-attempted.json").exists():
        raise RuntimeError("First dispatch was already attempted; use its actual receipt")
    aid=os.environ.get("RUN159_LAUNCH_INTENT_ARTIFACT_ID")
    if not aid:raise RuntimeError("The actual launch-intent upload must precede dispatch")
    art=gh_json("repos/"+REPO+"/actions/artifacts/"+aid)
    expected_name="run159-first-launch-intent-"+os.environ["GITHUB_RUN_ID"]
    if (str(art.get("id"))!=aid or art.get("name")!=expected_name or
        str(art.get("workflow_run",{}).get("id"))!=os.environ["GITHUB_RUN_ID"] or
        art.get("expired") is not False):
        raise RuntimeError("Actual immutable first-launch intent artifact identity differs")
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
        request=json.loads(Path(a.request).read_text())
        return prepare(request,out) if a.command=="prepare" else dispatch_once(request,out)
    except BaseException as exc:
        error={"utc":utc(),"command":a.command,"type":type(exc).__name__,
               "actual_error":safe(exc),"scientific_run_or_success_not_invented":True}
        put(out/"actual-first-launch-error.json",error)
        print(json.dumps(error),flush=True)
        return 1

if __name__=="__main__":sys.exit(main() or 0)
