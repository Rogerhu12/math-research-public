"""Record the original completed administrative publication 69 log and actual current main pull."""
import json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
job=141616679549
out={"schema":"completed-original-administration-publication69-log-v1","publication_run":46348606413,"publication_job":job,"control":"f74458374c7493cd28ebccd42dff6b72e9850f34"}
with tempfile.TemporaryFile() as buf:
    done=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=buf,stderr=subprocess.PIPE)
    buf.seek(0,2); n=buf.tell(); buf.seek(0)
    if done.returncode:
        out["capture_error"]={"returncode":done.returncode,"text":done.stderr.decode("utf-8",errors="replace")[:480]}
    elif n<100000:
        out["whole_original_log"]=put(buf.read())
    else:
        import hashlib
        h=hashlib.sha256()
        while b:=buf.read(65536): h.update(b)
        out["whole_original_log"]={"bytes":n,"sha256":h.hexdigest()}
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
