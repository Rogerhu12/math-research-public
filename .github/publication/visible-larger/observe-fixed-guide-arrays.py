"""Record the original completed administrative publication 80 log and actual current main pull."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
def capture(ordinal,run,job,control,status,conclusion):
    out=dict(publication=ordinal,run=run,job=job,control=control,status=status,conclusion=conclusion)
    with tempfile.TemporaryFile() as buf:
        done=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=buf,stderr=subprocess.PIPE)
        buf.seek(0,2); n=buf.tell(); buf.seek(0)
        if done.returncode:
            out["capture_error"]={"returncode":done.returncode,"text":done.stderr.decode("utf-8",errors="replace")[:480]}
        else:
            h=hashlib.sha256(); gid=hashlib.sha1(("blob "+str(n)+"\0").encode())
            commits=[];readouts=[];errors=[]
            for raw in buf:
                h.update(raw);gid.update(raw)
                line=raw.decode("utf8",errors="replace").rstrip("\r\n")
                offset=line.find("{")
                try: obj=json.loads(line[offset:]) if offset!=-1 else {}
                except (ValueError,TypeError): obj={}
                event=obj.get("event") if isinstance(obj,dict) else None
                if event=="published":
                    commits.append({k:obj[k] for k in ("item","source","parent","attempt","pull_utc","topic_before","topic_after")})
                if event=="complete_original_tables_actual_restoration_receipt":
                    readouts.append({k:obj[k] for k in ("schema","count","actual_pull_head","complete_original_rows","gross_saved_bytes","all_original_bytes_equal_after_independent_python_restore","restored_identity_rows_sha256","complete_changed_non_markdown_paths") if k in obj})
                if ("##[error]" in line or "Error:" in line or "Traceback " in line) and len(line)<1400:
                    errors.append(line[:750])
            identity=dict(bytes=n,sha256=h.hexdigest(),git_blob_sha=gid.hexdigest())
            if n<100000:
                buf.seek(0)
                published=put(buf.read())
                if published!=identity: raise ValueError("complete administrative log identity mismatch")
            out.update(whole_original_log=identity,original_blob_returnable=n<100000,
                       published=commits,source_projection_receipts=readouts,errors=errors[-10:])
    return out
out={"schema":"completed-publications-original-ordinary-CLI-events-v1","original_publications":[capture(*r) for r in [[79,46364155852,141665834589,"46d2961f06bbf0c8f07124804151c621e11ec9d3","completed","success"],[81,46366073113,141671964735,"d042cb5afc1e79f2681ddeafd1549afc8648043b","completed","success"],[82,46367215268,141675585900,"9790bdca648f9706e6c3e3981e4402cd72cf7ebe","completed","success"],[83,46368374219,141679258550,"2d9b5b87aa6486f6ce5293f801527713be610176","completed","success"]]]}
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
