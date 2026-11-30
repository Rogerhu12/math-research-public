"""Record the original completed administrative original Run137 science terminal and actual current main pull."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))

out={"schema":"intact-original-whole-domain-measurements-at-the-two-actual-physical-fields","runs":[]}
inputs=[[137,46348673087,141616891703,181840,"56a3fc19c374c47ed6cb66b9620f38af1d5b9172e02e81ac2101e4e88650c6c3",9089,"8de1f643064583ea1def0abb28a8365f070bc1da7a5077da3f3ac63c45514434"],[139,46365051426,141669405750,511171,"3059575f37178c1d0e488596de1353620fdaf0a8c5ba4742c658a8571f020d28",9268,"6631ab30a8660d22ab5a21c84bcbbb07b309b181385a1de02022c6ff25543135"]]
for number,run,job,expected_n,expected_digest,expected_report_n,expected_report_digest in inputs:
    row={"number":number,"run":run,"job":job,"whole_original_output":None}
    with tempfile.TemporaryFile() as buf:
        info=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=buf,stderr=subprocess.PIPE)
        if info.returncode:row["log_error"]=info.stderr.decode("utf8","replace")[:400]
        else:
            buf.seek(0);h=hashlib.sha256();n=0;seen=[]
            for line,b in enumerate(buf,1):
                n+=len(b);h.update(b);pos=b.find(b"{")
                if pos<0:continue
                try:ev=json.loads(b[pos:])
                except (ValueError,UnicodeError):continue
                if not isinstance(ev,dict) or ev.get("stage")!="actual-correlated-chart-Gram-result":continue
                row["record_line"]=line
                rec=ev.pop("receipt",None);ev.pop("stage",None)
                rb=(json.dumps(ev,indent=2,allow_nan=False)+"\n").encode()
                row["returned_named_event"]={"claimed_original_sha256":rec,"reassembled_sha256":p.sha(rb),"bytes":len(rb)}
                if len(rb)==expected_report_n and rec==p.sha(rb)==expected_report_digest:seen.append(rb)
            if n!=expected_n or h.hexdigest()!=expected_digest:raise ArithmeticError("original host log identity differs")
            if len(seen)==1:row["whole_original_output"]=put(seen[0])
            row["original_log"]={"bytes":n,"sha256":h.hexdigest()}
    out["runs"].append(row)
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
