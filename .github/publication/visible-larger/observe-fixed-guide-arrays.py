"""Read publication 114's original log on GitHub Actions, emitting the observed failure."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import publish as p

PREVIOUS = 'b6b2b81fe7739f3c42689056b8829d30467f57ca'
RUN = 46417141126
JOB = 141842600496
run = p.api(f'actions/runs/{RUN}')
job = p.api(f'actions/jobs/{JOB}')
if job['run_id'] != RUN or run['run_attempt'] != 1:
    raise ValueError('Original job identity differs')
proc = subprocess.run(['gh','api','--allow-escape-sequences','repos/'+p.REPO+'/actions/jobs/'+str(JOB)+'/logs'],
                     env=dict(os.environ, GH_TOKEN=p.api_token), capture_output=True, check=True)
body = proc.stdout
clean = re.sub(r'\x1b\[[0-9;]*[A-Za-z]', '', body.decode('utf8'))
out = {'schema':'original-root-publication-114-failure-v1','run':RUN,'attempt':run['run_attempt'],
       'job':JOB,'source':run['head_sha'],'started_at':job['started_at'],'completed_at':job['completed_at'],
       'host_conclusion':job['conclusion'],'whole_original_log':{'bytes':len(body),'sha256':p.sha(body)},
       'failed_steps':[{key:s.get(key) for key in ('number','name','started_at','completed_at','conclusion')}
                       for s in job['steps'] if s.get('conclusion')=='failure'],'failure_records':[]}
for i,line in enumerate(clean.splitlines(),1):
    if any(term in line.lower() for term in ('traceback','runtimeerror','valueerror','fatal:', 'error:', 'over limit','capacity','exceeded','byte limit','reject','process completed with exit code','conflict','non-fast-forward','assertionerror','raise ','exception:','topic byte','topic size','topic sum')):
        if any(term in line.lower() for term in ('authorization:','gh_token','github_token','http.extraheader','x-access-token','passwd','password','ghp_','github_pat_','ghs_')):
            continue
        out['failure_records'].append({'line':i,'record':line[:650]})
with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
    repo=Path(tmp)/"main"
    p.call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=8","--no-checkout","https://github.com/"+p.REPO+".git",str(repo))
    paths=["README.md",p.TOPIC+"README.md"]
    p.call(repo,"sparse-checkout","init","--no-cone")
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("".join("/"+q+"\n" for q in paths)).encode())
    p.call(repo,"checkout","main")
    p.call(repo,"pull","--rebase","origin","main")
    head=p.line(repo,"rev-parse","HEAD")
    p.call(repo,"fetch","--filter=blob:none","--depth=1","origin",PREVIOUS)
    diff=p.call(repo,"diff",PREVIOUS,head,"--",*paths).stdout.decode("utf8")
    from datetime import datetime, timezone
    out["actual_pull"]={"head":head,"utc":datetime.now(timezone.utc).isoformat(),"previous":PREVIOUS,
                        "readmes":{q:p.line(repo,"rev-parse",head+":"+q) for q in paths},"actual_diff":diff}
raw=(json.dumps(out,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n").encode()
if not 0<len(raw)<100000:
    raise ValueError(f"Complete semantic summary has unexpected size {len(raw)}")
r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
if r["sha"]!=p.gitsha(raw):
    raise ValueError("Summary Git identity differs")
identity={"bytes":len(raw),"sha256":p.sha(raw),"git_blob_sha":r["sha"]}
print(json.dumps(identity),flush=True)
with open(os.environ["GITHUB_OUTPUT"],"a") as stream:
    for k,v in identity.items():
        print(f"{k}={v}",file=stream)
