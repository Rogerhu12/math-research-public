#!/usr/bin/env python3
"""Pure administration: resume original Run160 unit2 after a proven pre-POST metadata failure."""
from __future__ import annotations
import argparse,base64,datetime,difflib,hashlib,json,os,re,subprocess,sys,tempfile,time
from pathlib import Path

REPO="Rogerhu12/math-research-public"
WORKFLOW="visible-larger-run160-continuous-certificate.yml"
BOOTSTRAP_REF="refs/heads/visible-larger-run160-unit2-recovery"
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
def gh_json(path):
    # Read-only propagation retries never repeat a workflow POST.
    for delay in (0,1,2,4,8,16,32,32):
        if delay:time.sleep(delay)
        r=subprocess.run(["gh","api","--method","GET","-H",
            "X-GitHub-Api-Version: 2026-03-10",path],capture_output=True,text=True,timeout=120)
        if r.returncode==0:return json.loads(r.stdout)
        if not any(code in r.stderr for code in ("HTTP 404","HTTP 429","HTTP 500","HTTP 502","HTTP 503","HTTP 504")):
            raise RuntimeError("gh GET returned "+str(r.returncode)+": "+safe(r.stderr))
    raise RuntimeError("Read-only metadata remains unavailable after propagation retries: "+safe(r.stderr))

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
    if request.get("authorize")!="CONTINUE_ORIGINAL_RUN160_FROM_COMPLETE_UNIT1":
        raise RuntimeError("The complete-parent recovery request remains inactive")
    if sha(Path(__file__).read_bytes())!=request["launcher_source_sha256"]:
        raise RuntimeError("Actual recovery executor changed")
    source=commit(request["source_commit"]);admin=commit(request["admin_source_commit"])
    expected="ab0349d391b7007facf9c58a3c7d96ca6a8e3343"
    if source!=expected or admin!=expected:
        raise RuntimeError("The actual original science and administrative executor must remain unchanged")
    actual=git(Path(__file__).resolve().parent,"rev-parse","HEAD").strip()
    if actual!=os.environ.get("GITHUB_SHA") or actual!=os.environ.get("GITHUB_WORKFLOW_SHA"):
        raise RuntimeError("Actual recovery checkout and workflow do not share their push commit")
    ref=request["admin_control_ref"]
    if ref!="visible-larger-run160-control":raise RuntimeError("Original control ref changed")
    original=commit(request["original_source_commit"])
    if original!="e60877cbff16c65cc24cad2903319a8ec06de575" or request["original_root_run"]!=46588052099:
        raise RuntimeError("Original Run158 source or root changed")
    if str(request["root_run"])!="46608349857" or request["next_unit"]!=2:
        raise RuntimeError("This recovery is only the original unit2 successor")
    parent=request["parent_receipt"]
    required={"schema":"run160-actual-uploaded-parent-v1","kind":"certificate",
        "source_commit":source,"admin_source_commit":admin,"original_source_commit":original,
        "original_root_run":46588052099,"root_run":"46608349857","unit":1,
        "run_id":46613975836,"run_attempt":1,"artifact_id":15472037947,
        "artifact_name":"run160-full-46608349857-unit-1-46613975836-1",
        "archive_bytes":26754317,
        "archive_sha256":"cc18c1a52d49e4100fc5f76d53872f7aebab4b3bb91849fcae5f3d1a2590e83d",
        "has_scientific_ledger":True,"actual_input_ready":True,
        "ledger_identity":{"bytes":917504,"sha256":"27837458c1d750cdbe42020a731b59d1d749f182eeba87dea8c132c0bf9c2e37"}}
    if any(parent.get(key)!=value for key,value in required.items()):
        raise RuntimeError("The real complete original unit1 parent or whole ledger identity changed")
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
        raise RuntimeError("Actual unit2-recovery pull returned without a confirmable HEAD or origin/main")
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
        run.get("head_sha")!=parent["admin_source_commit"] or run.get("status")!="completed" or
        run.get("repository",{}).get("full_name","").lower()!=REPO.lower()):
        raise RuntimeError("Actual original parent workflow attempt or source changed")
    # Preserve the actual state as observation. The Run160 full-parent executor
    # restores the complete ZIP and checks its real original worker-result/F1-F3.
    return {"receipt":parent,"actual_artifact_metadata":art,"actual_workflow_attempt":run,
            "archive_read_by_bootstrap":False,"scientific_completion_claimed_by_bootstrap":False}

def no_existing_first_dispatch(admin,ref):
    query=("repos/"+REPO+"/actions/workflows/"+WORKFLOW+"/runs?event=workflow_dispatch"
           "&head_sha="+admin+"&branch="+ref+"&per_page=100")
    observed=gh_json(query)
    rows=observed.get("workflow_runs")
    if not isinstance(rows,list) or observed.get("total_count")!=len(rows):
        raise RuntimeError("The complete original dispatch inventory is not a single complete metadata page")
    if set(x.get("id") for x in rows)!={46608349857,46613975836} or len(rows)!=2:
        raise RuntimeError("A successor exists or the original chain changed; reconcile actual runs, never dispatch blindly")
    for row in rows:
        if (row.get("head_sha")!=admin or row.get("head_branch")!=ref or
            row.get("path")!=".github/workflows/"+WORKFLOW or row.get("run_attempt")!=1 or
            row.get("status")!="completed"):
            raise RuntimeError("An original predecessor is live or its actual identity changed")
    return {"actual_query":query,"actual_total_count":observed["total_count"],
            "complete_original_run_ids":[x["id"] for x in rows],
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
    if len(sci)!=6 or len(adm)!=9 or len(orig)!=6:
        raise RuntimeError("All six original certificate inputs, nine unchanged administrative payloads, their manifest and six original Run158 inputs are required")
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
    directory=Path(tempfile.mkdtemp(prefix="run160-unit2-recovery-main-"))
    git(None,"clone","--filter=blob:none","--depth=1","--no-checkout","--branch","main",
        "https://github.com/"+REPO+".git",str(directory))
    git(directory,"sparse-checkout","set","--no-cone","/README.md",
        "/topics/visible-flex-larger-amplitude/README.md")
    git(directory,"checkout","main")
    git(directory,"fetch","--filter=blob:none","--depth=1","origin",
        *sorted({request["source_commit"],request["admin_source_commit"],request["original_source_commit"]}))
    verified=verify(directory,request,out)
    intent={"schema":"run160-actual-verified-unit2-recovery-intent-v1",
            "root_launcher_run":os.environ["GITHUB_RUN_ID"],"root_launcher_attempt":"1",
            "root_launcher_commit":os.environ["GITHUB_SHA"],
            "actual_launcher_source_sha256":sha(Path(__file__).read_bytes()),
            "actual_request_sha256":sha(json.dumps(request,sort_keys=True,separators=(",",":")).encode()),
            "request":request,"owned_readonly_publication_clone":str(directory),
            "actual_verified_source":verified["actual_source_commit"],
            "actual_verified_admin":verified["actual_admin_commit"],
            "workflow":WORKFLOW,"inputs":{"source_commit":request["source_commit"],
                "admin_source_commit":request["admin_source_commit"],"root_run":str(request["root_run"]),"unit":str(request["next_unit"]),
                "activation":"BOUND_ACTUAL_PARENT",
                "parent_receipt_json":json.dumps(request["parent_receipt"],sort_keys=True,separators=(",",":"))},
            "gh_version":gh("--version"),"actual_launcher_python":sys.version,
            "actual_executed_path":str(Path(__file__).resolve()),"prepared_utc":utc(),
            "dispatch_attempted":False,"science_executed":False}
    put(out/"unit2-recovery-intent.json",intent)
    digest=sha((out/"unit2-recovery-intent.json").read_bytes())
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"],"a") as f:
            f.write("intent_sha256="+digest+"\n")
    print(json.dumps({"event":"complete_original_unit2_recovery_prepared","intent_sha256":digest,
                      "actual_main":verified["actual_pull"]["actual_main_head"],"science_executed":False}),flush=True)

def dispatch_once(request,out):
    check_bootstrap(request)
    path=out/"unit2-recovery-intent.json";intent=json.loads(path.read_text())
    if sha(path.read_bytes())!=os.environ.get("RUN160_PREPARED_INTENT_SHA256"):
        raise RuntimeError("The uploaded original launch intent changed")
    if intent["request"]!=request or str(intent["root_launcher_run"])!=os.environ["GITHUB_RUN_ID"]:
        raise RuntimeError("The prepared unit2-recovery identity changed")
    if (out/"dispatch-attempted.json").exists():
        raise RuntimeError("Recovery dispatch was already attempted; use its actual receipt")
    aid=os.environ.get("RUN160_LAUNCH_INTENT_ARTIFACT_ID")
    if not aid:raise RuntimeError("The actual launch-intent upload must precede dispatch")
    art=gh_json("repos/"+REPO+"/actions/artifacts/"+aid)
    expected_name="run160-unit2-recovery-intent-"+os.environ["GITHUB_RUN_ID"]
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
        raise RuntimeError("Actual immutable unit2-recovery intent artifact or workflow attempt differs")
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
        put(out/"actual-unit2-recovery-error.json",error)
        print(json.dumps(error),flush=True)
        return 1

if __name__=="__main__":sys.exit(main() or 0)
