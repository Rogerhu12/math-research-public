import os,sys,json,hashlib,urllib.request,urllib.error,subprocess,tempfile,base64,datetime
REPO="Rogerhu12/math-research-public"
API="https://api.github.com/repos/"+REPO
TOKEN=os.environ["ROOT_OBSERVATION_METADATA_TOKEN"]
GIT_TOKEN=os.environ["ROOT_OBSERVATION_TOKEN"]
RUN=46315407518
TOPIC="topics/visible-flex-larger-amplitude/"
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def api(path,data=None):
    b=None if data is None else json.dumps(data,separators=(",",":")).encode()
    q=urllib.request.Request(API+path,data=b,headers={"Authorization":"Bearer "+TOKEN,"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28","User-Agent":"visible-larger-root-observation"})
    with urllib.request.urlopen(q,timeout=90) as r: return r.read()
def blob(b):
    v=json.loads(api("/git/blobs",{"content":b.decode("utf-8"),"encoding":"utf-8"}))
    return {"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest(),"git_blob_sha":v["sha"]}
report={"schema":"root-publication-54-whole-log-and-true-pull-observation-v1","observed_at":now(),"original_run":RUN,"scope":"Read-only diagnostic and actual CLI pull; no cancellation or scientific budget change; no main ref mutation."}
run=json.loads(api("/actions/runs/"+str(RUN)))
report["original_run_metadata"]={k:run.get(k) for k in ["id","head_sha","status","conclusion","created_at","updated_at","run_attempt"]}
jobs=json.loads(api("/actions/runs/"+str(RUN)+"/jobs"))["jobs"]
report["jobs"]=[]
for j in jobs:
    v={k:j.get(k) for k in ["id","status","conclusion","started_at","completed_at","steps"]}
    try:
        b=subprocess.check_output(["gh","api","--allow-escape-sequences","repos/"+REPO+"/actions/jobs/"+str(j["id"])+"/logs"],env=dict(os.environ,GH_TOKEN=TOKEN),stderr=subprocess.PIPE)
        v["whole_log"]={"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
        t=b.decode("utf-8")
        if len(b)<100000: v["whole_log"].update(blob(b))
        else: v["whole_log"]["not_uploaded"]="Whole UTF-8 exceeds repository small-text API limit; raw remains local."
        events=[]
        for line in t.splitlines():
            at=line.find("{")
            if at<0: continue
            try:
                x=json.loads(line[at:])
                if isinstance(x,dict): events.append(x)
            except ValueError: pass
        from collections import Counter
        v["structured_event_counts"]=dict(Counter(str(x.get("event",x.get("kind","untyped"))) for x in events))
        v["true_pull_events"]=[x for x in events if "readme_after_true_pull" in str(x.get("event",x.get("kind","")))][-4:]
        v["non_fast_forward_events_count"]=sum("non_fast_forward" in str(x.get("event",x.get("kind",""))) for x in events)
    except urllib.error.HTTPError as e: v["log_http_status"]=e.code
    except subprocess.CalledProcessError as e: v["log_cli_returncode"]=e.returncode; v["log_cli_diagnostic"]=e.stderr.decode("utf-8",errors="replace")
    report["jobs"].append(v)
env=os.environ.copy()
env.update({"GIT_TERMINAL_PROMPT":"0","GIT_CONFIG_COUNT":"1","GIT_CONFIG_KEY_0":"http.https://github.com/.extraheader","GIT_CONFIG_VALUE_0":"AUTHORIZATION: basic "+base64.b64encode(("x-access-token:"+GIT_TOKEN).encode()).decode()})
with tempfile.TemporaryDirectory(prefix="visible-larger-readonly-pull-") as work:
    def git(*args): return subprocess.check_output(["git",*args],cwd=work,env=env,stderr=subprocess.PIPE).decode().strip()
    git("clone","--filter=blob:none","--no-checkout","--single-branch","--branch","main","https://github.com/"+REPO+".git",".")
    git("sparse-checkout","init","--no-cone")
    git("sparse-checkout","set","--no-cone","/README.md","/"+TOPIC+"README.md")
    git("checkout","main")
    before=git("rev-parse","HEAD")
    git("pull","--rebase","origin","main")
    after=git("rev-parse","HEAD")
    readmes=[]
    for p,expected in [("README.md","99c5ad8d06e939e6cfbbab1afdeffa5463f15f18"),(TOPIC+"README.md","bff8aea253a9e6a7a4fac28d810ac454c5499fec")]:
        actual=git("rev-parse",after+":"+p)
        item={"path":p,"previously_read_git_blob":expected,"actual_git_blob":actual,"changed":actual!=expected}
        if actual!=expected:
            item["whole_diff_from_previously_read"]=git("diff",expected,actual)
        readmes.append(item)
    report["actual_cli_pull"]={"completed_at":now(),"before":before,"head":after,"command":"git pull --rebase origin main","readmes":readmes}
body=(json.dumps(report,ensure_ascii=False,indent=2)+"\n").encode()
if len(body)>=100000: raise RuntimeError("administrative observation exceeds small text bound")
meta=blob(body)
print(json.dumps({"event":"root_observation_complete",**meta},sort_keys=True),flush=True)
with open(os.environ["GITHUB_OUTPUT"],"a") as f:
    for k,v in meta.items(): f.write(str(k)+"="+str(v)+"\n")
