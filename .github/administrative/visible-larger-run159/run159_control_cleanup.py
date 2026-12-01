#!/usr/bin/env python3
"""Undo only the thirteen unintended push runs caused by our Run159 control fast-forward."""
import hashlib,json,os,subprocess,time
from datetime import datetime,timezone
from pathlib import Path
REPO="Rogerhu12/math-research-public"
BRANCH="visible-larger-run159-control"
HEAD="fe6afcfe18e6db362f2c8a18f69064d9e00a2439"
TARGETS=[{"id":46643025986,"path":".github/workflows/visible-r940c-read-the-saved-timed-position-stage.yml"},{"id":46643026042,"path":".github/workflows/3f95-r262-frozen-initial-rank.yml"},{"id":46643026125,"path":".github/workflows/3f95-root-r447-own-branch.yml"},{"id":46643026580,"path":".github/workflows/3f95-root-r447-discovery-fixed.yml"},{"id":46643026589,"path":".github/workflows/3f95-r262-r447-three-step-own-normal-tube.yml"},{"id":46643026665,"path":".github/workflows/3f95-root-r447-initial-release.yml"},{"id":46643026918,"path":".github/workflows/3f95-short-d2-complete-prefix-proof.yml"},{"id":46643027311,"path":".github/workflows/3f95-r262-r453-fixed-complete.yml"},{"id":46643027356,"path":".github/workflows/3f95-r262-r447-fitted-native-geometry.yml"},{"id":46643027508,"path":".github/workflows/3f95-root-r447-early-freeze.yml"},{"id":46643027525,"path":".github/workflows/3f95-r262-r453-own-frozen-gram.yml"},{"id":46643027631,"path":".github/workflows/3f95-r262-r447-three-step-own-diameter.yml"},{"id":46643027740,"path":".github/workflows/3f95-root-r447-initial-release-higher.yml"}]
OUT=Path("control-cleanup-evidence")
OUT.mkdir(exist_ok=True)
E={"schema":"visible-larger-exact-unintended-control-push-undo-v1",
   "reason":"Our owned Run159 control was fast-forwarded across main commits; unscoped unrelated push workflows were unintentionally triggered. Preserve original main and workflow_dispatch work.",
   "repository":REPO,"causing_branch":BRANCH,"causing_head":HEAD,
   "actual_cleanup_run":os.environ["GITHUB_RUN_ID"],"actual_cleanup_attempt":os.environ["GITHUB_RUN_ATTEMPT"],
   "actual_cleanup_source":os.environ["GITHUB_SHA"],
   "program_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
   "only_explicit_thirteen_push_run_ids":TARGETS,"observations":[],"topic_completion_claimed":False}
def now():return datetime.now(timezone.utc).isoformat()
def save(): (OUT/"actual-cleanup-evidence.json").write_text(json.dumps(E,sort_keys=True,indent=2)+"\n")
def cmd(arguments):
    p=subprocess.run(["gh","api",*arguments],text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    secret=os.environ.get("GH_TOKEN","")
    def safe(s):return s.replace(secret,"[redacted]") if secret else s
    return p.returncode,safe(p.stdout),safe(p.stderr)
def get(run):
    route="repos/"+REPO+"/actions/runs/"+str(run)
    for delay in (0,2,4,8,16,32):
        if delay:time.sleep(delay)
        rc,out,err=cmd([route])
        if not rc:
            try:return json.loads(out)
            except json.JSONDecodeError:pass
    raise RuntimeError("Actual GET could not be read for explicit run "+str(run))
def narrow(d):
    return {k:d.get(k) for k in ("id","event","head_branch","head_sha","path","status","conclusion","created_at","updated_at","html_url")}
def check(d,t):
    if not (d["id"]==t["id"] and d["event"]=="push" and d["head_branch"]==BRANCH
        and d["head_sha"]==HEAD and d["path"]==t["path"]
        and "2026-12-01T12:07:20Z"<=d["created_at"]<="2026-12-01T12:07:35Z"):
        raise RuntimeError("Actual original identity does not match the exact unintended push target "+str(t["id"]))
if not (os.environ["GITHUB_REPOSITORY"]==REPO and os.environ["GITHUB_EVENT_NAME"]=="push"
        and os.environ["GITHUB_REF"]=="refs/heads/visible-larger-control-cleanup-209"
        and os.environ["GITHUB_RUN_ATTEMPT"]=="1"):
    raise RuntimeError("This is an exact one-attempt administrative undo")
save()
for target in TARGETS:
    actual=get(target["id"]);check(actual,target)
    row={"before":narrow(actual),"observed_utc":now(),"cancel_POST_attempted":False}
    E["observations"].append(row);save()
    if actual["status"]=="completed":
        row["action"]="Already completed; preserve all actual logs and artifacts without mutation";save();continue
    row["cancel_POST_attempted"]=True;row["attempt_utc"]=now();save()
    rc,out,err=cmd(["--method","POST","repos/"+REPO+"/actions/runs/"+str(target["id"])+"/cancel"])
    row["actual_POST_returncode"]=rc;row["actual_POST_stdout"]=out;row["actual_POST_stderr"]=err
    row["POST_will_not_be_retried"]=True;save()
for index in range(12):
    incomplete=False
    for target,row in zip(TARGETS,E["observations"]):
        actual=get(target["id"]);check(actual,target);row["after"]=narrow(actual)
        incomplete|=actual["status"]!="completed"
    save()
    if not incomplete:break
    time.sleep(3)
E["finished_utc"]=now()
E["all_explicit_targets_terminal"]=all(x["after"]["status"]=="completed" for x in E["observations"])
E["no_original_main_or_workflow_dispatch_run_targeted"]=True
save()
print(json.dumps(E,sort_keys=True),flush=True)
