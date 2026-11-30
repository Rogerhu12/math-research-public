#!/usr/bin/env python3
"""Complete original R1226 rational interval certificate; no sampled immersion."""
from __future__ import annotations
import argparse,base64,datetime,difflib,hashlib,json,os,subprocess,sys,traceback
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
PRE=Path(".github/publication/visible-larger-r1226-proof")
BRANCH="visible-larger-r1226-full-rational"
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
def pair(q):return [q.numerator,q.denominator]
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
    rules=Path(tempfile.mkdtemp(prefix="r1226-rules-"))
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
    out=Path("r1226-proof-output");out.mkdir(exist_ok=True)
    sources=[{"declared":x,"actual":identity(x["path"])} for x in request["complete_sources"]]
    digits=params["sqrt_decimal_digits"];scale=10**digits
    def lo(x):return Q(isqrt(x.numerator*scale*scale//x.denominator),scale)
    rows=[];best=[None,None];failures=[]
    count=params["complete_interval_count"];r=Q(*params["normal_radius"])
    for i in range(count):
        A,B=Q(i,count),Q(i+1,count);j=1-A*A
        U,V=Q(5,2)+Q(3,2)*B,Q(5,2)-Q(3,2)*B
        m=4/(U*(lo(U)+Q(1,scale)));M=4/(V*lo(V))
        kval=(Q(3,2)*(1/lo(U)+1/lo(V))-Q(474,1000))/3
        C=(1+kval*kval*j)/(1-(Q(20,1000)+kval/5)*j)
        T=(M-m)*Q(296,1000)*(1-A)/(3*(1-Q(1384,10000)*j))
        margins=[m-r*(C/(1+Q(338,10000)*A*A)+T),
            Q(9,10)*m+Q(1541,10000)-r*(C+T)]
        row={"interval":i,"A":pair(A),"B":pair(B),"m_lower":pair(m),
            "M_upper":pair(M),"k_upper":pair(kval),"C_upper":pair(C),"T_upper":pair(T),
            "margin_t_09_to_1":pair(margins[0]),"margin_t_0_to_09":pair(margins[1]),
            "both_strictly_positive":all(x>0 for x in margins)}
        rows.append(row)
        for case,value in enumerate(margins):
            if best[case] is None or value<best[case][0]:best[case]=(value,i)
            if value<=0:failures.append({"interval":i,"case":case,"margin":pair(value)})
    raw=write(out/"complete-original-rational-intervals.json",{
        "schema":"r1226-complete-original-rational-intervals-v1",
        "source_commit":os.environ["GITHUB_SHA"],"run":os.environ["GITHUB_RUN_ID"],
        "attempt":os.environ.get("GITHUB_RUN_ATTEMPT","1"),"parameters":params,
        "complete_source_identities":sources,"all_intervals":rows})
    summary={"schema":"r1226-complete-rational-proof-actual-result-v1","utc":utc(),
        "source_commit":os.environ["GITHUB_SHA"],"run":os.environ["GITHUB_RUN_ID"],
        "attempt":os.environ.get("GITHUB_RUN_ATTEMPT","1"),"pid":os.getpid(),
        "requested_intervals":count,"actual_intervals":len(rows),
        "actual_exact_inequalities":2*len(rows),"all_original_intervals_executed":len(rows)==count,
        "all_strictly_positive":not failures,"failure_count":len(failures),
        "failure_records_preserved":"Every interval and exact margin is in the complete original rational report.",
        "minimum_exact_margins":[
            {"case":case,"interval":index,"margin":pair(value)} for case,(value,index) in enumerate(best)],
        "whole_original_rational_report":raw,"complete_source_identities":sources,
        "scope":"Entire original1000-interval rational proof bound, both t ranges. No sampled immersion, fixture, admission gate, or budget reduction. This alone does not build the closed cap.",
        "topic_complete":False}
    write(out/"actual-summary.json",summary)
    return 0 if not failures and len(rows)==count else 1
def publish():
    out=Path("r1226-proof-output")
    summary_path=out/"actual-summary.json"
    summary=json.loads(summary_path.read_text()) if summary_path.exists() else {
        "schema":"r1226-actual-original-exception-observation-v1","utc":utc(),
        "source_commit":os.environ.get("GITHUB_SHA"),"run":os.environ.get("GITHUB_RUN_ID"),
        "all_original_intervals_executed":False,"all_strictly_positive":None,
        "actual_exception":json.loads((out/"actual-exception.json").read_text()) if (out/"actual-exception.json").exists() else None,
        "topic_complete":False}
    params=json.loads((PRE/"parameters.json").read_text())
    summary["actual_artifact"]={"id":os.environ.get("PROOF_ARTIFACT_ID"),
        "digest":os.environ.get("PROOF_ARTIFACT_DIGEST"),"url":os.environ.get("PROOF_ARTIFACT_URL")}
    target=PRE/"actual-result.json"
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
        git(["commit","-m","Record actual full R1226 rational proof and original artifact identity"])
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
        write(Path("r1226-proof-output")/"actual-exception.json",
            {"utc":utc(),"type":type(exc).__name__,"message":clean(str(exc)),
             "traceback":clean(traceback.format_exc()),"source_commit":os.environ.get("GITHUB_SHA")})
        raise
