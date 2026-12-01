#!/usr/bin/env python3
"""Run160 administrative protocol. No numerical model or budget is implemented here."""
from __future__ import annotations
import base64,datetime,hashlib,json,os,subprocess,tempfile,time,urllib.error,urllib.request
from pathlib import Path
from http.client import IncompleteRead
GET_EVENTS=[]
GET_DELAYS=(2,4,8,16,32,60)
class ReadOnlyMetadataPending(RuntimeError):pass
from run160_topic_metadata_census import count_topic_bytes,execution_identity

TOP="topics/visible-flex-larger-amplitude/"
REPO="Rogerhu12/math-research-public"
TOKEN=os.environ.get("GITHUB_TOKEN","")
API_VERSION="2026-03-10"
def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def safe(x):
    s=str(x)
    if TOKEN:
        s=s.replace(TOKEN,"***")
        s=s.replace(base64.b64encode(("x-access-token:"+TOKEN).encode()).decode(),"***")
    return s
def canonical_artifact_digest(value):
    """Accept the two actual GitHub SHA256 spellings; compare the full digest."""
    if value is None or value=="":
        return None
    if not isinstance(value,str):
        raise RuntimeError("Artifact digest must be a SHA256 string")
    raw=value[7:] if value.startswith("sha256:") else value
    if len(raw)!=64 or any(c not in "0123456789abcdef" for c in raw):
        raise RuntimeError("Artifact digest is not bare 64-hex or sha256:64-hex")
    return "sha256:"+raw

def identity(path):
    p=Path(path); h=hashlib.sha256()
    with p.open("rb") as f:
        while True:
            b=f.read(1024*1024)
            if not b:break
            h.update(b)
    return {"path":str(p),"bytes":p.stat().st_size,"sha256":h.hexdigest()}
def put(path,obj):
    p=Path(path);p.parent.mkdir(parents=True,exist_ok=True)
    raw=(json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
    q=p.with_name(p.name+".tmp");q.write_bytes(raw);os.replace(q,p)
    return identity(p)
def get_json(path):
    return json.loads(Path(path).read_text())
def git(repo,args,check=True):
    auth=base64.b64encode(("x-access-token:"+TOKEN).encode()).decode()
    p=subprocess.run(["git","-c","http.https://github.com/.extraheader=AUTHORIZATION: basic "+auth,*args],
        cwd=str(repo) if repo else None,capture_output=True,text=True,timeout=180)
    if check and p.returncode:
        raise RuntimeError("git "+args[0]+" returned "+str(p.returncode)+": "+safe(p.stderr))
    return p
def read_only_retry(operation,call,allow_404=False):
    """Only retry a complete GET; mutation callers never enter this function."""
    for index in range(len(GET_DELAYS)+1):
        started=utc()
        try:
            value=call()
            GET_EVENTS.append({"operation":operation,"attempt":index+1,
                               "started_utc":started,"returned_utc":utc(),"success":True})
            return value
        except (urllib.error.URLError,TimeoutError,ConnectionError,
                json.JSONDecodeError,IncompleteRead,ReadOnlyMetadataPending) as exc:
            status=exc.code if isinstance(exc,urllib.error.HTTPError) else None
            transient=(status in (408,429,500,502,503,504) or
                       (allow_404 and status==404) or status is None)
            event={"operation":operation,"attempt":index+1,"started_utc":started,
                   "returned_utc":utc(),"http_status":status,"error_type":type(exc).__name__,
                   "success":False,"read_only":True}
            GET_EVENTS.append(event)
            print(json.dumps({"actual_read_retry":event}),flush=True)
            if not transient or index==len(GET_DELAYS):
                raise
            # No token, response body, signed URL or mutation payload is logged.
            time.sleep(GET_DELAYS[index])

def api(path,data=None):
    url=path if path.startswith("https://api.github.com/") else "https://api.github.com/repos/"+REPO+"/"+path
    raw=None if data is None else json.dumps(data).encode()
    def once():
        req=urllib.request.Request(url,data=raw,method="GET" if raw is None else "POST",
            headers={"Authorization":"Bearer "+TOKEN,"Accept":"application/vnd.github+json",
                     "X-GitHub-Api-Version":API_VERSION,"Content-Type":"application/json",
                     "User-Agent":"Run160-original-budget-administration"})
        with urllib.request.urlopen(req,timeout=60) as r:
            body=r.read();status=r.status
        doc=json.loads(body) if body else None
        if raw is None and "/actions/artifacts/" in url and url.rsplit("/",1)[-1].isdigit():
            # Newly created metadata can precede its complete digest projection.
            # Retry the same read; a different real digest is still a hard mismatch.
            if status==200 and isinstance(doc,dict) and doc.get("expired") is False:
                if doc.get("digest") in (None,"") or doc.get("size_in_bytes") is None:
                    raise ReadOnlyMetadataPending("Actual artifact metadata is not complete yet")
        return status,doc
    if raw is not None:
        # A POST can already have succeeded when its response is lost.
        return once()
    return read_only_retry(path,once,allow_404=("/artifacts/" in url or "/artifacts?" in url))


class RulesChanged(RuntimeError):pass
class Capacity(RuntimeError):pass
class InfrastructureRetry(RuntimeError):pass

def require_hex_commit(s):
    if not isinstance(s,str) or len(s)!=40 or any(c not in "0123456789abcdef" for c in s):
        raise RuntimeError("An immutable 40-character commit identity is required")
    return s

def positive_integer(value,label):
    text=str(value)
    if not text.isdigit() or int(text)<=0:raise RuntimeError("Missing actual positive "+label)
    return int(text)

ORIGINAL_SOURCE="e60877cbff16c65cc24cad2903319a8ec06de575"
ORIGINAL_ROOT_RUN=46588052099

def bindings():
    source=require_hex_commit(os.environ["RUN160_SOURCE_COMMIT"])
    admin=require_hex_commit(os.environ["RUN160_ADMIN_SOURCE_COMMIT"])
    actual_admin=git(Path(__file__).resolve().parent,["rev-parse","HEAD"]).stdout.strip()
    if actual_admin!=admin or os.environ.get("GITHUB_WORKFLOW_SHA")!=admin:
        raise RuntimeError("The actual executor and workflow must both equal their reviewed administrative commit")
    original=Path(os.environ["RUN160_ORIGINAL_CHECKOUT"]).resolve()
    actual_original=git(original,["rev-parse","HEAD"]).stdout.strip()
    if actual_original!=ORIGINAL_SOURCE:
        raise RuntimeError("The third original Run158 checkout changed its immutable HEAD")
    root=positive_integer(os.environ.get("RUN160_ROOT_RUN") or os.environ["GITHUB_RUN_ID"],"Run160 root run")
    run=positive_integer(os.environ["GITHUB_RUN_ID"],"current workflow run")
    attempt=positive_integer(os.environ.get("GITHUB_RUN_ATTEMPT","1"),"current workflow attempt")
    unit_text=os.environ.get("RUN160_UNIT","0")
    if not unit_text.isdigit():raise RuntimeError("Invalid original certificate unit index")
    return {"source_commit":source,"admin_source_commit":admin,
            "original_source_commit":actual_original,"original_root_run":ORIGINAL_ROOT_RUN,
            "root_run":str(root),"phase":"certificate","task":"certificate",
            "unit":int(unit_text),"workflow_run":str(run),"workflow_attempt":str(attempt)}

def validate_scientific_source(request,config):
    bound=bindings()
    actual=git(Path.cwd(),["rev-parse","HEAD"]).stdout.strip()
    if actual!=bound["source_commit"]:
        raise RuntimeError("The actual certificate science checkout changed its immutable HEAD")
    rows=[]
    for label,root,items in (
        ("complete independent certificate",Path.cwd(),config["certificate_scientific_files"]),
        ("complete original Run158",Path(os.environ["RUN160_ORIGINAL_CHECKOUT"]),config["original_run158_files"])):
        for item in items:
            path=(root/item["path"]).resolve()
            if not path.is_relative_to(root.resolve()):raise RuntimeError("Declared source escapes its checkout")
            got=identity(path)
            ok=got["bytes"]==item["bytes"] and got["sha256"]==item["sha256"]
            rows.append({"source_set":label,"declared":item,"actual":got,"matches":ok})
    if not all(row["matches"] for row in rows):
        raise RuntimeError("At least one whole original or certificate input differs")
    if request.get("original_source_commit")!=ORIGINAL_SOURCE or request.get("original_root_run")!=ORIGINAL_ROOT_RUN:
        raise RuntimeError("Certificate request identifies a different original scientific execution")
    if request["environment"]["pip_arguments"]!=config["dependencies"]:
        raise RuntimeError("Administrative dependencies changed the reviewed original science environment")
    return rows

def inventory(directory):
    directory=Path(directory)
    return [{**identity(p),"relative_path":str(p.relative_to(directory))}
            for p in sorted(directory.rglob("*")) if p.is_file()]

class Publisher:
    def __init__(self,out,request,config):
        self.out=Path(out);self.request=request;self.config=config;self.bound=bindings()
        self.last_successful_pull_monotonic=None
        self.admin=self.out/"administrative";self.admin.mkdir(parents=True,exist_ok=True)
        self.name="notes/run160-continuous-certificate-"+self.bound["root_run"]+".json"
        self.path=Path(tempfile.mkdtemp(prefix="run160-ordinary-main-"))
        pp=self.admin/"actual-rule-pulls.json"
        self.pulls=get_json(pp) if pp.exists() else []
        self.events=get_json(self.admin/"ordinary-publications.json") if (self.admin/"ordinary-publications.json").exists() else []
        git(None,["clone","--filter=blob:none","--depth=1","--no-checkout",
                  "https://github.com/"+REPO+".git",str(self.path)])
        git(self.path,["sparse-checkout","set","--no-cone",
            "/README.md","/"+TOP+"README.md","/"+TOP+"HANDOFF.md","/"+TOP+self.name])
        git(self.path,["checkout","main"])
        git(self.path,["config","user.name",config["session_name"]])
        git(self.path,["config","user.email","math-research-astra@users.noreply.github.com"])
    def check_after_pull(self,head,main_head,pull_returncode,checked_ref,reason):
        readmes={}
        try:
            for path,old in self.config["approved_readmes"].items():
                new=git(self.path,["rev-parse",head+":"+path]).stdout.strip()
                readmes[path]={"expected":old,"actual":new,"unchanged":old==new}
        except Exception as exc:
            if any(not r["unchanged"] for r in readmes.values()):
                try:
                    put(self.admin/"actual-partial-rule-change.json",{
                        "actual_main_head":main_head,"actual_checked_commit":head,
                        "checked_ref":checked_ref,"readmes_already_checked":readmes,
                        "actual_error":safe(str(exc)),"requires_root_rule_review":True})
                finally:
                    raise RulesChanged("A README changed before the remaining rule check failed") from exc
            raise
        row={"actual_pull_utc":utc(),"actual_main_head":main_head,
             "actual_checked_commit":head,"checked_ref":checked_ref,"readmes":readmes,
             "actual_pull_returncode":pull_returncode,"actual_pull_succeeded":pull_returncode==0,
             "actual_pull_reason":reason,
             "workflow_run":self.bound["workflow_run"],"attempt":self.bound["workflow_attempt"]}
        changed={p:d for p,d in readmes.items() if not d["unchanged"]}
        self.pulls.append(row)
        try:
            put(self.admin/"actual-rule-pulls.json",self.pulls)
        except Exception as exc:
            if changed:
                raise RulesChanged("Known README change; the first pull-journal write failed") from exc
            raise
        if changed:
            import difflib
            differences={};difference_error=None
            try:
                for path,ids in changed.items():
                    old_size=int(git(self.path,["cat-file","-s",ids["expected"]]).stdout)
                    new_size=int(git(self.path,["cat-file","-s",ids["actual"]]).stdout)
                    if old_size>=100000 or new_size>=100000:
                        raise RuntimeError("Changed README exceeds the approved whole-text reading boundary")
                    old=git(self.path,["cat-file","blob",ids["expected"]]).stdout
                    new=git(self.path,["cat-file","blob",ids["actual"]]).stdout
                    differences[path]="".join(difflib.unified_diff(
                        old.splitlines(True),new.splitlines(True),
                        fromfile=ids["expected"]+"/"+path,tofile=ids["actual"]+"/"+path))
            except Exception as exc:
                difference_error={"type":type(exc).__name__,"error":safe(str(exc))}
            try:
                put(self.admin/"actual-rule-change.json",{"pull":row,"actual_differences":differences,
                    "difference_read_error":difference_error,
                    "requires_root_read_and_new_approved_administrative_binding":True,
                    "original_scientific_word_retained":True})
            finally:
                # A known rule change blocks science even if reading its old
                # blob or persisting the difference fails during a network issue.
                raise RulesChanged("Actual README change; the old rules cannot authorize further science")
        return row
    def pull_once(self,reason):
        pulled=git(self.path,["pull","--rebase","origin","main"],False)
        if pulled.returncode:
            git(self.path,["rebase","--abort"],False)
        refs=[]
        for ref in ("origin/main","HEAD"):
            observed=git(self.path,["rev-parse","--verify",ref],False)
            if observed.returncode==0:
                head=observed.stdout.strip()
                if not any(old_head==head for _,old_head in refs):
                    refs.append((ref,head))
        if not refs:
            raise InfrastructureRetry("An actual pull returned but neither HEAD nor origin/main can be confirmed")
        main_head=next((h for r,h in refs if r=="origin/main"),None)
        rows=[]
        for ref,head in refs:
            # No later fetch, reset, publication or retry may precede this
            # immediate immutable-blob check, even after a failed rebase.
            rows.append(self.check_after_pull(head,main_head,pulled.returncode,ref,reason))
        if pulled.returncode==0:
            self.last_successful_pull_monotonic=time.monotonic()
        return pulled,rows[0]
    def actual_pull(self):
        pulled,row=self.pull_once("routine original worker pull")
        if pulled.returncode:
            git(self.path,["fetch","--filter=blob:none","origin","main"])
            # Only the owned temporary publication checkout is reset.
            git(self.path,["reset","--hard","origin/main"])
            pulled,row=self.pull_once("owned checkout recovery pull")
            if pulled.returncode:
                raise InfrastructureRetry("The recovery pull also failed after its actual rule check: "+safe(pulled.stderr))
        return row
    def publish(self,summary):
        while True:
            row=self.actual_pull()
            target=self.path/TOP/self.name
            prior=get_json(target) if target.exists() else {}
            if prior and (prior.get("source_commit")!=self.bound["source_commit"] or
                          str(prior.get("root_run"))!=self.bound["root_run"]):
                raise RuntimeError("Main note identifies a different original scientific chain")
            tasks=dict(prior.get("tasks",{}))
            summary=dict(summary)
            original_sources=summary.pop("original_complete_source_identities",None) or prior.get("original_complete_source_identities")
            request_identity=summary.pop("request_identity",None) or prior.get("request_identity")
            key=summary.get("task",self.bound["task"])
            tasks[key]=summary
            runtime=execution_identity()
            total,census=count_topic_bytes(self.path,TOP,self.admin,git,REPO,TOKEN)
            note={"schema":"run160-actual-continuous-certificate-current-state-v1",
                  "root_run":self.bound["root_run"],"source_commit":self.bound["source_commit"],
                  "observed_utc":utc(),"tasks":tasks,"actual_rule_pull":row,
                  "original_complete_source_identities":original_sources,
                  "request_identity":request_identity,
                  "complete_current_worker_pull_history":identity(self.admin/"actual-rule-pulls.json"),
                  "complete_worker_histories_retained_in_original_full_artifacts":True,
                  "executed_administrative_runtime":runtime,
                  "actual_topic_metadata_census":census,
                  "topic_completion_claimed":False,
                  "original_run158_source_commit":ORIGINAL_SOURCE,
                  "original_run158_root_run":ORIGINAL_ROOT_RUN,
                  "source_scope":"Run160 administers the unchanged Run158 posterior certificate only. Original Run158 and Run159 science keep their own complete sources and budgets."}
            raw=(json.dumps(note,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
            if len(raw)>=90000:raise Capacity("Run160 main note exceeds its declared 90000-byte layout")
            hp=self.path/TOP/"HANDOFF.md";oldh=hp.read_bytes();lines=oldh.decode().splitlines()
            marker="<!--run160-continuous-certificate-->"
            positions=[i for i,s in enumerate(lines) if s.startswith(marker)]
            if len(positions)>1:raise RuntimeError("Duplicate Run160 HANDOFF marker")
            entry=marker+"160 [continuous certificate original full budget]("+self.name+") actual dual-README pull "+row["actual_main_head"]
            if positions:lines[positions[0]]=entry
            else:lines.extend(["",entry])
            hh=("\n".join(lines)+"\n").encode()
            if len(hh)>=10000:raise Capacity("Actual HANDOFF would exceed its 10000-byte rule")
            oldn=target.stat().st_size if target.exists() else 0
            projected=total+len(raw)-oldn+len(hh)-len(oldh)
            if projected>200000000:raise Capacity("Actual topic byte limit would be exceeded")
            target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw);hp.write_bytes(hh)
            git(self.path,["add","--sparse","--",TOP+self.name,TOP+"HANDOFF.md"])
            if git(self.path,["diff","--cached","--quiet"],False).returncode==0:
                return {"unchanged":True,"pull":row}
            git(self.path,["commit","-m","Record actual Run160 full-budget worker and unchanged rules"])
            commit=git(self.path,["rev-parse","HEAD"]).stdout.strip()
            pushed=git(self.path,["push","origin","HEAD:main"],False)
            event={"candidate":commit,"push_returncode":pushed.returncode,"utc":utc(),
                   "actual_pull":row,"topic_projected_bytes":projected}
            if pushed.returncode==0:
                self.events.append(event);put(self.admin/"ordinary-publications.json",self.events)
                return event
            why=safe(pushed.stderr)
            if any(s in why.lower() for s in ("non-fast-forward","fetch first","rejected","remote contains")):
                # A real rejection immediately issues the mandatory rebase and
                # dual-README check. No journal write can precede or prevent it.
                rebased,rebase_rule_check=self.pull_once("immediate non-fast-forward rebase")
                event["actual_immediate_rebase"]={"returncode":rebased.returncode,
                                                  "actual_rule_check":rebase_rule_check}
                self.events.append(event);put(self.admin/"ordinary-publications.json",self.events)
                git(self.path,["fetch","--filter=blob:none","origin","main"])
                git(self.path,["reset","--hard","origin/main"])
            else:
                self.events.append(event);put(self.admin/"ordinary-publications.json",self.events)
                raise RuntimeError("Actual ordinary push failed: "+why)

def dispatch_next(bound,parent_receipt,config,next_unit=None):
    ref=os.environ["RUN160_ADMIN_DISPATCH_REF"]
    workflow=os.environ["RUN160_ADMIN_WORKFLOW_NAME"]
    if ref!=config["dedicated_control_ref"]:
        raise RuntimeError("Run160 must use its specifically reviewed independent control ref")
    status,actual=api("git/ref/heads/"+ref)
    if status!=200 or actual.get("object",{}).get("sha")!=bound["admin_source_commit"]:
        raise RuntimeError("Current dispatch ref no longer equals the reviewed actual administrative source")
    payload={"ref":ref,"inputs":{
        "source_commit":bound["source_commit"],
        "admin_source_commit":bound["admin_source_commit"],
        "root_run":bound["root_run"],"unit":str(bound["unit"]+1 if next_unit is None else next_unit),
        "activation":"BOUND_ACTUAL_PARENT",
        "parent_receipt_json":json.dumps(parent_receipt,sort_keys=True,separators=(",",":"))}}
    status,body=api("actions/workflows/"+workflow+"/dispatches",payload)
    if status not in (200,204):raise RuntimeError("Actual unchanged certificate dispatch returned "+str(status))
    return {"http_status":status,"actual_response_body":body,
            "returned_workflow_run_id":body.get("workflow_run_id") if isinstance(body,dict) else None,
            "actual_dispatched_utc":utc(),"actual_payload":payload,
            "child_started_claimed":False,"topic_completion_claimed":False}
