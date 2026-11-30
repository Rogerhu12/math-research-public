"""Record the original completed administrative original Run137 science terminal and actual current main pull."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
RUN=46365051426
SOURCE="f7de30e211a972f0b0b784141b13cc447d4e49f4"
out={"schema":"actual-run139-physical-host-allocation-at-observation-v1","run":RUN,"expected_source":SOURCE,"jobs":[]}
meta=p.api("actions/runs/"+str(RUN))
if meta["head_sha"]!=SOURCE:raise ArithmeticError("official source mismatch")
out["official"]={k:meta.get(k) for k in ("head_sha","status","conclusion","run_started_at","updated_at","run_attempt")}
def small_fields(info):
    row={}
    for k,v in info.items():
        if k in ("stage","event"):continue
        if k=="machine":
            row["cpu_identification"]={r["field"]:r.get("data") for r in v.get("lscpu",[]) if r.get("field") in ("Vendor ID:","Model name:","CPU family:","Model:","Stepping:","Architecture:","Flags:")}
        elif k in ("science_report","native_openblas","numpy_runtime") or len(json.dumps(v))<1600:
            row[k]=v
        else:
            b=json.dumps(v,separators=(",",":"),allow_nan=False).encode()
            row[k+"_decoded_identity"]={"bytes":len(b),"sha256":p.sha(b)}
    return row
for job in p.api("actions/runs/"+str(RUN)+"/jobs?per_page=16")["jobs"]:
    one={k:job.get(k) for k in ("id","name","head_sha","status","conclusion","started_at","completed_at")}
    one["scientific_step"]=[{k:s.get(k) for k in ("name","status","conclusion","started_at","completed_at")} for s in job.get("steps",[]) if s["name"]=="Optimize the exact recovered Run137 parent"]
    out["jobs"].append(one)
    if job["status"]!="completed" or job["conclusion"]=="skipped":continue
    with tempfile.TemporaryFile() as buf:
        proc=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job["id"])+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=buf,stderr=subprocess.PIPE)
        if proc.returncode:
            one["log_error"]={"exit":proc.returncode,"error":proc.stderr.decode("utf8","replace")[:400]}
            continue
        buf.seek(0,2);size=buf.tell();buf.seek(0)
        h=hashlib.sha256();g=hashlib.sha1(("blob "+str(size)+"\0").encode());counts={};events={};errs=[]
        for n,b in enumerate(buf,1):
            h.update(b);g.update(b);s=b.decode("utf8","replace");i=s.find("{")
            if "##[error]" in s:errs.append(s[:600].strip())
            if i<0:continue
            try:e=json.loads(s[i:])
            except ValueError:continue
            if not isinstance(e,dict):continue
            name=next((v for v in [e.get("event"),e.get("stage")]+list(e.keys()) if isinstance(v,str) and v.startswith("Run139-")),None)
            if not name:continue
            counts[name]=counts.get(name,0)+1
            if name in ("Run139-original-production-native-runtime","Run139-original-first-collar-start","Run139-original-first-collar-return","Run139-physical-production-family-mismatch","Run139-exact-parent-recovered-on-this-worker","Run139-original-optimizer-entered","Run139-actual-host-return","Run139-reconstructed-original-material-parent","Run139-true-accepted-position","Run139-production-terminal","Run139-actual-minimax-parent","Run139-actual-native-recovery-disposition","Run139-actual-rule-read","Run139-original-launch"):
                r=small_fields(e)
                r.update(original_line=n,utc=s.split(" ",1)[0])
                events.setdefault(name,[]).append(r)
        one["whole_original_log"]={"bytes":size,"sha256":h.hexdigest(),"git_blob_sha":g.hexdigest()}
        if size<100000:
            buf.seek(0);one["complete_original_log_detached"]=put(buf.read())
        one["event_counts"]=counts
        one["errors"]=errs
        b=(json.dumps(events,separators=(",",":"),allow_nan=False)+"\n").encode()
        if len(b)<100000:one["finite_scientific_events"]=put(b)
        else:
            # Only individual scientific group summaries are returned. No raw log partition.
            one["finite_scientific_groups"]={k:{"count":len(v),"first":v[0].get("original_line"),"last":v[-1].get("original_line")} for k,v in events.items()}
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
