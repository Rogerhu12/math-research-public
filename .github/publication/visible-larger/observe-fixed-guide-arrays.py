"""Record the original completed administrative original Run137 science terminal and actual current main pull."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))

jobs=[141540923098,141511376674,141528232458,141378513864,141374497415,141616891703,141650536700]
out={"schema":"original-reproducibility-receipts-native-host-and-first-collar","jobs":{}}
for job in jobs:
    with tempfile.TemporaryFile() as b:
        run=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=b,stderr=subprocess.PIPE)
        if run.returncode:
            out["jobs"][str(job)]={"error":run.stderr.decode(errors="replace")[:250]};continue
        b.seek(0);raw=b.read()
    rec={"bytes":len(raw),"sha256":p.sha(raw),"git_blob_sha":p.gitsha(raw),"hardware":[],"upstream":[]}
    for i,rawline in enumerate(raw.decode("utf8").splitlines(),1):
        line=rawline.partition(" ")[2]
        if i<32 and line.startswith(("Region:","Image:","Version:","Worker ID:")): rec["hardware"].append([i,line])
        try: d=json.loads(line[line.index("{"):])
        except (ValueError,TypeError): continue
        if not isinstance(d,dict): continue
        k=d.get("stage") or d.get("event") or next(iter(d),"")
        if k=="actual-runtime-and-native-trace":
            rec["hardware"].append([i,k,d.get("machine"),d.get("probe")])
        if k in ("M15-feedback","M15-array-identities","M15-port-identity","replay-parent","physical-backend-branch") and len(rec["upstream"])<32:
            if k=="replay-parent" and d.get("name") not in ("frozen","collar"): continue
            rec["upstream"].append([i,k,{key:value for key,value in d.items() if key in ("independent","sha256","name","sha","identities","historical","historical_equal","accepted_steps")}])
    out["jobs"][str(job)]=rec
with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
    repo=Path(tmp)/"main"
    p.call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=8","--no-checkout","https://github.com/"+p.REPO+".git",str(repo))
    p.call(repo,"sparse-checkout","init","--no-cone")
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("/README.md\n/"+p.TOPIC+"README.md\n").encode())
    p.call(repo,"checkout","main")
    head,when,reads=p.pull(repo)
    out["actual_cli_pull"]=dict(head=head,utc=when,readmes=reads)
raw=(json.dumps(out,separators=(",",":"))+"\n").encode()
meta=put(raw)
print(json.dumps(meta),flush=True)
with open(os.environ["GITHUB_OUTPUT"],"a") as f:
    for key,value in meta.items(): f.write(str(key)+"="+str(value)+"\n")
