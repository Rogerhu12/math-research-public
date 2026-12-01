#!/usr/bin/env python3
"""Pure administration: verify the published Run162 layout continuation, dispatch once."""
from __future__ import annotations
import argparse,base64,datetime,difflib,hashlib,json,os,re,subprocess,sys,tempfile
from pathlib import Path

REPO="Rogerhu12/math-research-public"
WORKFLOW="visible-larger-run162-original-audit-layout.yml"
BOOTSTRAP_REF="refs/heads/visible-larger-run162-launch"
MANIFEST_PATH=".github/administrative/visible-larger-run162/run162-administrative-manifest.json"
CONFIG_PATH=".github/administrative/visible-larger-run162/run162-admin-config.json"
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
    if actual!=row.get("git_blob_sha",row.get("git_blob")) or len(raw)!=row["bytes"] or sha(raw)!=row["sha256"]:
        raise RuntimeError("The complete published input identity differs at "+path+" on "+ref)
    return {"path":path,"git_blob_sha":actual,"bytes":len(raw),"sha256":sha(raw)}

def check_bootstrap(request):
    if not TOKEN:raise RuntimeError("The actual repository Actions token is unavailable")
    if os.environ.get("GITHUB_REPOSITORY")!=REPO or os.environ.get("GITHUB_EVENT_NAME")!="push":
        raise RuntimeError("The first launcher requires the actual public repository push event")
    if os.environ.get("GITHUB_REF")!=BOOTSTRAP_REF:
        raise RuntimeError("Only root's dedicated Run162 first-launch ref can dispatch")
    if os.environ.get("GITHUB_RUN_ATTEMPT","1")!="1":
        raise RuntimeError("Do not blindly redispatch an ambiguous first-launch rerun; reconcile its actual receipt")
    if request.get("authorize")!="START_THE_COMPLETE_ORIGINAL_AUDIT_RUN162":
        raise RuntimeError("The root-populated first-launch request is not active")
    if sha(Path(__file__).read_bytes())!=request["launcher_source_sha256"]:
        raise RuntimeError("The actual first-launch executor differs from the reviewed source")
    source=commit(request["source_commit"]);admin=commit(request["admin_source_commit"])
    if source!="1793f2389b7c70e628805c6d0a029f7014687ad5":
        raise RuntimeError("First launch must retain the actual reviewed Run162 scientific publication")
    actual_bootstrap=git(Path(__file__).resolve().parent,"rev-parse","HEAD").strip()
    if actual_bootstrap!=os.environ.get("GITHUB_SHA") or actual_bootstrap!=os.environ.get("GITHUB_WORKFLOW_SHA"):
        raise RuntimeError("Actual bootstrap checkout and workflow must share their real push commit")
    ref=request["admin_control_ref"]
    if (not isinstance(ref,str) or not ref.startswith("visible-larger-run162-") or
        ref in ("visible-larger-run162-launch","main","visible-larger-root-recovery")):
        raise RuntimeError("A separate reviewed Run162 administrative control ref is required")
    git(None,"check-ref-format","refs/heads/"+ref)
    original=commit(request["original_source_commit"])
    if original!="e60877cbff16c65cc24cad2903319a8ec06de575" or request["original_root_run"]!=46588052099:
        raise RuntimeError("First launch changed the original Run158 scientific source or design root")
    parent=request["parent_receipt"]
    if (parent.get("schema")!="run162-actual-uploaded-audit-parent-v1" or
        parent.get("kind")!="original_failed_audit" or
        parent.get("source_commit")!=original or
        parent.get("admin_source_commit")!=original or
        parent.get("original_source_commit")!=original or
        parent.get("original_root_run")!=request["original_root_run"]):
        raise RuntimeError("The first dispatch requires the reviewed actual original failed full-audit parent")
    for key in ("original_root_run","run_id","run_attempt","artifact_id","archive_bytes"):
        if type(parent.get(key)) is not int or parent[key]<=0:
            raise RuntimeError("The complete original parent lacks an actual positive integer "+key)
    if re.fullmatch(r"[0-9a-f]{64}",parent.get("archive_sha256","")) is None:
        raise RuntimeError("The actual complete parent archive SHA256 is required")
    expected="run158-full-%s-audit-%s-%s"%(parent["original_root_run"],parent["run_id"],parent["run_attempt"])
    if parent.get("artifact_name")!=expected:
        raise RuntimeError("The parent name does not bind the actual original root/run/attempt")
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

def parent_metadata(request):
    parent=request["parent_receipt"]
    art=gh_json("repos/"+REPO+"/actions/artifacts/"+str(parent["artifact_id"]))
    run=gh_json("repos/"+REPO+"/actions/runs/"+str(parent["run_id"])+"/attempts/"+str(parent["run_attempt"]))
    wr=art.get("workflow_run",{})
    digest=art.get("digest")
    if isinstance(digest,str) and digest.startswith("sha256:"):digest=digest[7:]
    if (art.get("id")!=parent["artifact_id"] or art.get("name")!=parent["artifact_name"] or
        art.get("size_in_bytes")!=parent["archive_bytes"] or art.get("expired") is not False or
        digest!=parent["archive_sha256"] or wr.get("id")!=parent["run_id"] or
        wr.get("head_sha")!=parent["admin_source_commit"]):
        raise RuntimeError("Actual full original parent artifact identity changed")
    if (run.get("id")!=parent["run_id"] or run.get("run_attempt")!=parent["run_attempt"] or
        run.get("head_sha")!=parent["admin_source_commit"] or
        run.get("repository",{}).get("full_name","").lower()!=REPO.lower()):
        raise RuntimeError("Actual original parent workflow attempt or source changed")
    # Preserve the actual state as observation. The Run162 full-parent executor
    # restores the complete ZIP and checks its real original worker-result/F1-F3.
    return {"receipt":parent,"actual_artifact_metadata":art,"actual_workflow_attempt":run,
            "archive_read_by_bootstrap":False,"scientific_completion_claimed_by_bootstrap":False}

def no_existing_first_dispatch(admin,ref):
    query=("repos/"+REPO+"/actions/workflows/"+WORKFLOW+"/runs?event=workflow_dispatch"
           "&head_sha="+admin+"&branch="+ref+"&per_page=1")
    observed=gh_json(query)
    if observed.get("total_count")!=0 or observed.get("workflow_runs"):
        raise RuntimeError("A dispatch already exists or is ambiguous for this fixed Run162 source/ref; reconcile its actual receipt instead of launching again")
    return {"actual_query":query,"actual_total_count":observed["total_count"],
            "observed_utc":utc()}

def verify(repo,request,out):
    source,admin,ref=check_bootstrap(request)
    original=commit(request["original_source_commit"])
    expected_manifest={**request["packet_manifest"],"path":MANIFEST_PATH}
    checked_file(repo,admin,expected_manifest)
    manifest=json.loads(blob(repo,admin+":"+MANIFEST_PATH))
    config_rows=[row for row in manifest["complete_administrative_files"] if row["path"]==CONFIG_PATH]
    if len(config_rows)!=1:
        raise RuntimeError("The reviewed manifest must bind exactly its original complete configuration")
    checked_file(repo,admin,config_rows[0])
    config=json.loads(blob(repo,admin+":"+CONFIG_PATH))
    # This immutable reviewed configuration supplies the current rule pins.
    # Every actual pull checks both immediately, before any following verification.
    pull=pull_with_immediate_rule_check(repo,config["approved_readmes"],out)
    checked_file(repo,"HEAD",expected_manifest)
    sci=manifest["adapter_scientific_files"];adm=manifest["complete_administrative_files"]
    orig=config["original_run158_files"]
    if len(sci)!=3 or len(adm)!=9 or len(orig)!=6:
        raise RuntimeError("All three explicit adapter inputs, nine administrative payloads, their manifest and six original Run158 inputs are required")
    def declared(row):
        return (row["path"],row["bytes"],row.get("git_blob_sha",row.get("git_blob")),row["sha256"])
    if sorted(map(declared,sci))!=sorted(map(declared,config["adapter_scientific_files"])):
        raise RuntimeError("The manifest and original configuration declare different complete scientific identities")
    if (config["original_source_commit"]!=original or
        config["original_root_run"]!=request["original_root_run"] or
        manifest["original_source_commit"]!=original or
        manifest["original_root_run"]!=request["original_root_run"] or
        config["dedicated_control_ref"]!=ref or manifest["control_ref"]!=ref or
        config["workflow_file"]!=".github/workflows/"+WORKFLOW or
        manifest["workflow"]!=".github/workflows/"+WORKFLOW):
        raise RuntimeError("The reviewed original/configuration/manifest dispatch binding changed")
    initial=config["initial_failed_original_artifact"]
    if any(request["parent_receipt"].get(k)!=v for k,v in initial.items()):
        raise RuntimeError("The real initial failed full-audit artifact differs from the reviewed configuration")
    scientific=[];administrative=[];original_inputs=[]
    for row in sci:
        scientific.append({"main":checked_file(repo,"HEAD",row),"source":checked_file(repo,source,row)})
    for row in adm:
        administrative.append({"main":checked_file(repo,"HEAD",row),"executor":checked_file(repo,admin,row)})
    for row in orig:
        original_inputs.append({"main":checked_file(repo,"HEAD",row),"original_source":checked_file(repo,original,row)})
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
            "actual_packet_manifest":expected_manifest,"actual_workflow_registration":registration,
            "actual_original_parent":parent,"actual_no_previous_dispatch":duplicate_check,
            "science_imported_or_executed":False,"main_or_any_ref_modified":False}
    put(out/"actual-whole-input-verification.json",record)
    return record

def prepare(request,out):
    check_bootstrap(request)
    directory=Path(tempfile.mkdtemp(prefix="run162-first-launch-main-"))
    git(None,"clone","--filter=blob:none","--depth=1","--no-checkout","--branch","main",
        "https://github.com/"+REPO+".git",str(directory))
    git(directory,"sparse-checkout","set","--no-cone","/README.md",
        "/topics/visible-flex-larger-amplitude/README.md")
    git(directory,"checkout","main")
    git(directory,"fetch","--filter=blob:none","--depth=1","origin",
        *sorted({request["source_commit"],request["admin_source_commit"],request["original_source_commit"]}))
    verified=verify(directory,request,out)
    intent={"schema":"run162-actual-verified-first-launch-intent-v1",
            "root_launcher_run":os.environ["GITHUB_RUN_ID"],"root_launcher_attempt":"1",
            "root_launcher_commit":os.environ["GITHUB_SHA"],
            "actual_launcher_source_sha256":sha(Path(__file__).read_bytes()),
            "actual_request_sha256":sha(json.dumps(request,sort_keys=True,separators=(",",":")).encode()),
            "request":request,"owned_readonly_publication_clone":str(directory),
            "actual_verified_source":verified["actual_source_commit"],
            "actual_verified_admin":verified["actual_admin_commit"],
            "workflow":WORKFLOW,"inputs":{"source_commit":request["source_commit"],
                "admin_source_commit":request["admin_source_commit"],"root_run":"","attempt_index":"0",
                "activation":"BOUND_ACTUAL_PARENT",
                "parent_receipt_json":json.dumps(request["parent_receipt"],sort_keys=True,separators=(",",":"))},
            "gh_version":gh("--version"),"actual_launcher_python":sys.version,
            "actual_executed_path":str(Path(__file__).resolve()),"prepared_utc":utc(),
            "dispatch_attempted":False,"science_executed":False}
    put(out/"first-launch-intent.json",intent)
    digest=sha((out/"first-launch-intent.json").read_bytes())
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"],"a") as f:
            f.write("intent_sha256="+digest+"\n")
    print(json.dumps({"event":"complete_original_audit_first_launch_prepared","intent_sha256":digest,
                      "actual_main":verified["actual_pull"]["actual_main_head"],"science_executed":False}),flush=True)

def dispatch_once(request,out):
    check_bootstrap(request)
    path=out/"first-launch-intent.json";intent=json.loads(path.read_text())
    if sha(path.read_bytes())!=os.environ.get("RUN162_PREPARED_INTENT_SHA256"):
        raise RuntimeError("The uploaded original launch intent changed")
    if intent["request"]!=request or str(intent["root_launcher_run"])!=os.environ["GITHUB_RUN_ID"]:
        raise RuntimeError("The prepared first-launch identity changed")
    if (out/"dispatch-attempted.json").exists():
        raise RuntimeError("First dispatch was already attempted; use its actual receipt")
    aid=os.environ.get("RUN162_LAUNCH_INTENT_ARTIFACT_ID")
    if not aid:raise RuntimeError("The actual launch-intent upload must precede dispatch")
    art=gh_json("repos/"+REPO+"/actions/artifacts/"+aid)
    expected_name="run162-first-launch-intent-"+os.environ["GITHUB_RUN_ID"]
    digest=art.get("digest")
    if isinstance(digest,str) and digest.startswith("sha256:"):digest=digest[7:]
    action_digest=os.environ.get("RUN162_LAUNCH_INTENT_ARTIFACT_DIGEST","")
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
        raise RuntimeError("Actual immutable first-launch intent artifact or workflow attempt differs")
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
