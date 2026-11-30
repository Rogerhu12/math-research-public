"""Record the original completed administrative original Run137 science terminal and actual current main pull."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
job=141616891703
out=dict(original_run=46348673087,original_job=job,original_scientific_source="08da3184f0dbbeab30044e039dd610e0d2f056dc",original_log_sha256="56a3fc19c374c47ed6cb66b9620f38af1d5b9172e02e81ac2101e4e88650c6c3")
with tempfile.TemporaryFile() as buf:
    subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=buf,check=True)
    buf.seek(0);h=hashlib.sha256();found=[]
    for idx,raw_line in enumerate(buf,1):
        h.update(raw_line)
        if b"actual-correlated-chart-Gram-result" not in raw_line: continue
        line=raw_line.decode("utf8","strict");start=line.find("{")
        try:doc=json.loads(line[start:])
        except ValueError:continue
        if doc.get("stage")!="actual-correlated-chart-Gram-result":continue
        sha=doc.pop("receipt");doc.pop("stage")
        if sha!="8de1f643064583ea1def0abb28a8365f070bc1da7a5077da3f3ac63c45514434":continue
        # The original writer used precisely these JSON options before emitting
        # dict(stage=...,receipt=...,**out). No binary state is reconstructed.
        content=(json.dumps(doc,indent=2,allow_nan=False)+"\n").encode()
        if len(content)!=9089 or p.sha(content)!=sha:
            raise ValueError("Original correlated-Gram JSON whole identity did not reproduce")
        found.append(dict(original_stdout_line=idx,token_accurate_original_report=put(content)))
    if h.hexdigest()!=out["original_log_sha256"] or len(found)!=1:
        raise ValueError("Missing or ambiguous original Run137 terminal geometry proof")
    out.update(original_report=found[0])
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
