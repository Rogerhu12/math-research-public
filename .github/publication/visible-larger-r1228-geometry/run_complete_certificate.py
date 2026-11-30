#!/usr/bin/env python3
"""Run the unchanged complete R1228 geometry certificate and preserve its entire actual return."""
from __future__ import annotations
import argparse,base64,datetime,difflib,hashlib,json,os,subprocess,sys,traceback
import shutil
from pathlib import Path
PRE=Path(".github/publication/visible-larger-r1228-geometry")
BRANCH="visible-larger-r1228-full-geometry"
TOKEN=os.environ.get("GITHUB_TOKEN","")
def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def clean(x):
    if not TOKEN:return str(x)
    return str(x).replace(TOKEN,"***").replace(base64.b64encode(("x-access-token:"+TOKEN).encode()).decode(),"***")
def identity(path):
    p=Path(path);b=p.read_bytes()
    return {"path":str(p),"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest(),
        "git_blob_sha":hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}
def write(path,value):
    p=Path(path);p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(value,sort_keys=True,separators=(",",":"))+"\n")
    return identity(p)
def git(args,check=True):
    header="AUTHORIZATION: basic "+base64.b64encode(("x-access-token:"+TOKEN).encode()).decode()
    r=subprocess.run(["git","-c","http.https://github.com/.extraheader="+header,*args],text=True,capture_output=True)
    if check and r.returncode:raise RuntimeError("git "+args[0]+": "+clean(r.stderr))
    return r
def actual_rule_pull(params):
    r=git(["pull","--rebase","origin",BRANCH],False)
    if r.returncode:
        git(["rebase","--abort"],False)
        git(["fetch","--filter=blob:none","origin",BRANCH])
        git(["reset","--hard","origin/"+BRANCH])
        git(["pull","--rebase","origin",BRANCH])
    branch_head=git(["rev-parse","HEAD"]).stdout.strip()
    # Read main rules through an actual ordinary fetch/pull in a separate owned checkout.
    # This working branch remains the immutable source plus its administrative status.
    import tempfile
    rules=Path(tempfile.mkdtemp(prefix="r1228-rules-"))
    header="AUTHORIZATION: basic "+base64.b64encode(("x-access-token:"+TOKEN).encode()).decode()
    def rg(args):
        z=subprocess.run(["git","-c","http.https://github.com/.extraheader="+header,*args],
            cwd=rules,text=True,capture_output=True)
        if z.returncode:raise RuntimeError("rule git "+args[0]+": "+clean(z.stderr))
        return z.stdout.strip()
    git(["clone","--filter=blob:none","--depth=1","--no-checkout","--branch","main",
        "https://github.com/Rogerhu12/math-research-public.git",str(rules)])
    rg(["sparse-checkout","set","--no-cone","/README.md","/topics/visible-flex-larger-amplitude/README.md"])
    rg(["checkout","main"])
    rg(["pull","--rebase","origin","main"])
    head=rg(["rev-parse","HEAD"]);reads={};diffs={}
    for name,expected in params["expected_readmes"].items():
        actual=rg(["rev-parse","HEAD:"+name])
        reads[name]={"expected":expected,"actual":actual,"unchanged":expected==actual}
        if expected!=actual:
            old=Path(name).read_text();new=(rules/name).read_text()
            diffs[name]="".join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),
                fromfile="original-source/"+name,tofile="actual-main/"+name))
    return {"utc":utc(),"actual_main_head":head,"actual_control_head":branch_head,
        "readmes":reads,"actual_differences":diffs,"rules_unchanged":not diffs}
def compute():
    params=json.loads((PRE/"parameters.json").read_text())
    request=json.loads((PRE/"request.json").read_text())
    out=Path("r1228-proof-output");out.mkdir(exist_ok=True)
    sources=[{"declared":x,"actual":identity(x["path"])} for x in request["complete_sources"]]
    preserved=out/"complete-original-source"
    for src in request["complete_sources"]+[{"path":str(PRE/"request.json")}]:
        source=Path(src["path"]);target=preserved/source
        target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,target)
    source_head=git(["rev-parse","HEAD"]).stdout.strip()
    invocation=[sys.executable,"-u","topics/visible-flex-larger-amplitude/scripts/resume_20261130/r1228_short_ellipse_closed_geometry_certificate.py",
                "--out",str(out/"whole-geometry")]
    with (out/"original-stdout.txt").open("wb") as stdout,(out/"original-stderr.txt").open("wb") as stderr:
        child=subprocess.Popen(invocation,stdout=stdout,stderr=stderr)
        process={"started_utc":utc(),"source_commit":os.environ["GITHUB_SHA"],
                 "actual_checkout_head":source_head,"run":os.environ["GITHUB_RUN_ID"],
                 "attempt":os.environ.get("GITHUB_RUN_ATTEMPT","1"),"supervisor_pid":os.getpid(),
                 "actual_scientific_pid":child.pid,"original_full_invocation":invocation}
        write(out/"actual-process.json",process)
        code=child.wait()
    result_path=out/"whole-geometry"/"full-certificate.json"
    result=json.loads(result_path.read_text()) if result_path.exists() else None
    def streamed_identity(path):
        p=Path(path);size=p.stat().st_size;h=hashlib.sha256()
        g=hashlib.sha1(b"blob "+str(size).encode()+b"\0")
        with p.open("rb") as stream:
            for block in iter(lambda:stream.read(1<<20),b""):
                h.update(block);g.update(block)
        return {"path":str(p),"bytes":size,"sha256":h.hexdigest(),"git_blob_sha":g.hexdigest()}
    files=[streamed_identity(p) for p in sorted(out.rglob("*")) if p.is_file()]
    summary={"schema":"r1228-entire-original-geometry-certificate-actual-v1","utc":utc(),
             **process,"original_scientific_exit_code":code,"complete_sources":sources,
             "complete_parameters":params,"unchanged_original_complete_result":result,
             "whole_original_output_files":files,
             "all_original_comparisons_strictly_positive":result.get("all_strictly_positive") if result else None,
             "scope":"Complete original 512 quadrant cells, all24 interval iterations, and both full512x512 ordered pair classes. No scientific fixture or shortened admission run. Geometry does not assert isometric closed caps.",
             "topic_complete":False}
    write(out/"actual-summary.json",summary)
    return code
def publish():
    out=Path("r1228-proof-output")
    summary_path=out/"actual-summary.json"
    summary=json.loads(summary_path.read_text()) if summary_path.exists() else {
        "schema":"r1228-actual-original-exception-observation-v1","utc":utc(),
        "source_commit":os.environ.get("GITHUB_SHA"),"run":os.environ.get("GITHUB_RUN_ID"),
        "complete_original_geometry_return_present":False,"all_strictly_positive":None,
        "actual_exception":json.loads((out/"actual-exception.json").read_text()) if (out/"actual-exception.json").exists() else None,
        "topic_complete":False}
    params=json.loads((PRE/"parameters.json").read_text())
    summary["actual_artifact"]={"id":os.environ.get("PROOF_ARTIFACT_ID"),
        "digest":os.environ.get("PROOF_ARTIFACT_DIGEST"),"url":os.environ.get("PROOF_ARTIFACT_URL")}
    target=PRE/"actual-result.json"
    git(["checkout","-B",BRANCH,os.environ["GITHUB_SHA"]])
    git(["config","user.name","Astra-larger-e4e2a2bf-20261126"])
    git(["config","user.email","math-research-astra@users.noreply.github.com"])
    pulls=[]
    while True:
        row=actual_rule_pull(params);pulls.append(row);summary["actual_rule_pull_history"]=pulls
        summary["requires_root_new_rule_read"]=not row["rules_unchanged"]
        # Complete result remains true under its recorded original source even if rules changed.
        write(target,summary)
        if target.stat().st_size>=100000:raise RuntimeError("Complete status is not a small text object")
        git(["add","--sparse","--",str(target)])
        if git(["diff","--cached","--quiet"],False).returncode==0:return 0
        git(["commit","-m","Record actual full R1228 geometry proof and complete original artifact identity"])
        pushed=git(["push","origin","HEAD:"+BRANCH],False)
        if pushed.returncode==0:return 0
        reason=clean(pushed.stderr)
        if not any(x in reason.lower() for x in ("non-fast-forward","fetch first","rejected","remote contains")):
            raise RuntimeError("Actual control status push failed: "+reason)
        r=git(["pull","--rebase","origin",BRANCH],False)
        if r.returncode:git(["rebase","--abort"],False)
        git(["fetch","--filter=blob:none","origin",BRANCH])
        git(["reset","--hard","origin/"+BRANCH])
if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--publish",action="store_true")
    args=parser.parse_args()
    try:sys.exit(publish() if args.publish else compute())
    except Exception as exc:
        write(Path("r1228-proof-output")/"actual-exception.json",
            {"utc":utc(),"type":type(exc).__name__,"message":clean(str(exc)),
             "traceback":clean(traceback.format_exc()),"source_commit":os.environ.get("GITHUB_SHA")})
        raise
