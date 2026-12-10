"""Read bounded logs after actual q151 job completion or a closed cancelled calculation."""
import argparse
from collections import deque
import codecs
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import time
from urllib.error import HTTPError
from urllib.parse import urlparse
from urllib.request import Request, build_opener, HTTPRedirectHandler

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
REPO="Rogerhu12/math-research-public"
API="https://api.github.com/repos/"+REPO
SCHEMA="q151-actual-closed-job-or-cancelled-step-log-context-v1"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        return None


def require(ok,message):
    if not ok:
        raise ValueError(message)


def signed(path,expected):
    path=Path(path).resolve()
    require(path.is_relative_to(BASE) and path.is_file() and not path.is_symlink(),"Invalid signed plan")
    data=path.read_bytes()
    require(len(data)<100000 and sha256(data).hexdigest()==expected,"Different complete plan")
    return json.loads(data)


def api_open(path,token):
    require(path.startswith(("/actions/jobs/","/actions/runs/")),"Unregistered public API family")
    headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json",
             "X-GitHub-Api-Version":"2022-11-28"}
    for attempt in range(5):
        try:
            return build_opener(NoRedirect()).open(Request(API+path,headers=headers),timeout=45)
        except HTTPError as exc:
            if exc.code in (301,302,303,307,308):
                return exc
            if exc.code not in (429,500,502,503,504) or attempt==4:
                raise
            exc.close()
            time.sleep(min(30,3*2**attempt))


def metadata(path,token):
    with api_open(path,token) as response:
        require(response.status==200,"Unexpected metadata redirect")
        data=response.read(2000001)
    require(len(data)<=2000000,"Metadata exceeds the registered native read limit")
    return json.loads(data)


def clean(line,token):
    line=line.replace(token,"[redacted]")
    line=re.sub(r"(?:github_pat_|gh[pousr]_)[A-Za-z0-9_]+","[redacted]",line)
    line=re.sub(r"(https://[^ \t?]+)\?[^ \t]+",r"\1?[query omitted]",line)
    return line if len(line)<=1400 else line[:1400]+" [line shortened]"


def read_log(job_id,token):
    request=api_open("/actions/jobs/"+str(job_id)+"/logs",token)
    if request.status in (301,302,303,307,308):
        target=request.headers.get("Location","")
        request.close()
        u=urlparse(target)
        require(u.scheme=="https" and u.hostname and u.hostname!="api.github.com",
                "Unexpected native log redirect")
        # The signed storage request never receives the GitHub authorization header.
        response=build_opener().open(Request(target),timeout=45)
    else:
        require(request.status==200,"Unexpected native log status")
        response=request
    tail=deque(maxlen=1200)
    state=codecs.getincrementaldecoder("utf-8")("replace")
    pending=""
    size=0
    count=0
    digest=sha256()
    with response:
        while True:
            block=response.read(65536)
            if not block:
                break
            size+=len(block)
            require(size<=20000000,"Native log exceeds the diagnostic budget")
            digest.update(block)
            pending+=state.decode(block)
            while "\n" in pending:
                line,pending=pending.split("\n",1)
                count+=1
                tail.append((count,clean(line.rstrip("\r"),token)))
        pending+=state.decode(b"",final=True)
        if pending:
            count+=1
            tail.append((count,clean(pending,token)))
    rows=list(tail)
    marks=[i for i,(_,line) in enumerate(rows)
           if re.search(r"error|fatal|traceback|exception|would be overwritten|please commit|"
                        r"no space|permission|conflict|refusing|exit code|cancel",line,re.I)]
    chosen=set(range(max(0,len(rows)-45),len(rows)))
    for i in marks[-40:]:
        chosen.update(range(max(0,i-3),min(len(rows),i+5)))
    selected=[{"line":rows[i][0],"text":rows[i][1]} for i in sorted(chosen)]
    while selected and len(json.dumps(selected,ensure_ascii=False).encode())>27000:
        selected.pop(0)
    return dict(bytes=size,sha256=digest.hexdigest(),total_lines=count,
                examined_tail_lines=len(rows),matching_tail_lines=len(marks),
                selected_error_context=selected,complete_log_exported=False,
                selection="Last45 lines plus bounded context around last40 error/cancel matches in last1200 native lines")


def run(a):
    p=signed(a.plan,a.plan_sha256)
    actual=[HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]
    require(p["schema"]==SCHEMA and p["entry"]==actual and p["repository"]==REPO,
            "Different registered diagnostic")
    token=os.environ.get("HELD10_GH_TOKEN","")
    require(bool(token),"Missing native Actions token")
    result=dict(schema=SCHEMA,entry=actual,request=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256],
        execution=dict(run_id=int(os.environ["GITHUB_RUN_ID"]),attempt=int(os.environ["GITHUB_RUN_ATTEMPT"]),
                       source_commit=os.environ["GITHUB_SHA"],case=os.environ["CASE"]),
        cases=[],new_material_integrations=0,new_equilibria=0,repository_mutations=0)
    for spec in p["jobs"]:
        row=dict(expected=spec)
        try:
            job=metadata("/actions/jobs/"+str(spec["job_id"]),token)
            require(job["id"]==spec["job_id"] and job["run_id"]==spec["run_id"] and
                    job["head_sha"]==spec["source_commit"] and job["name"]==spec["case"] and
                    (job["status"]=="completed" or
                     (p.get("allow_closed_cancelled_step") is True and
                      all(s["status"]=="completed" for s in job["steps"]) and
                      any(s["number"]==7 and s["conclusion"]=="cancelled" for s in job["steps"]) and
                      any(s["name"]=="Complete job" and s["conclusion"]=="success" for s in job["steps"]))),
                    "Different or unfinished original job")
            row["actual_job"]={k:job.get(k) for k in
                ("id","run_id","head_sha","run_attempt","name","status","conclusion","started_at","completed_at")}
            row["steps"]=[{k:s.get(k) for k in
                ("number","name","status","conclusion","started_at","completed_at")} for s in job["steps"]]
            row["log"]=read_log(spec["job_id"],token)
            row["read_complete"]=True
        except Exception as exc:
            row.update(read_complete=False,error=dict(type=type(exc).__name__,
                message=clean(str(exc),token)))
        result["cases"].append(row)
    a.out.mkdir(parents=True,exist_ok=True)
    data=(json.dumps(result,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n").encode()
    require(len(data)<95000,"Bounded diagnostic output too large")
    (a.out/"actual_completed_job_failure_context.json").write_bytes(data)


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ("plan","out"):
        cli.add_argument("--"+key,type=Path,required=True)
    cli.add_argument("--plan-sha256",required=True)
    run(cli.parse_args())
