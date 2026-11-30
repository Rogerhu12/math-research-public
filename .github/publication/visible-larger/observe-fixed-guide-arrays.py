"""Record the original completed administrative original Run137 science terminal and actual current main pull."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))

logs=[(141616891703,"56a3fc19c374c47ed6cb66b9620f38af1d5b9172e02e81ac2101e4e88650c6c3"),(141650536700,"392d1af9b7a29c81383d57c24ebdd2bb5e588045415bd5ead995870937413c50")]
def public_value(v):
    raw=json.dumps(v,ensure_ascii=True,separators=(",",":")).encode()
    return v if len(raw)<=320 else {"decoded_bytes":len(raw),"sha256":p.sha(raw)}
def rows(job,h):
    with tempfile.TemporaryFile() as b:
        r=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=b,stderr=subprocess.PIPE)
        if r.returncode: raise ValueError(r.stderr.decode(errors="replace")[:280])
        b.seek(0);raw=b.read()
    if p.sha(raw)!=h: raise ValueError("original job log identity")
    events=[];meta=[];beg=False
    for i,rawline in enumerate(raw.decode("utf8").splitlines(),1):
        line=rawline.partition(" ")[2]
        if any(k in line.lower() for k in ("image version","image:","version: 2026","runner image","virtual environment","amd epyc","intel(r)","avx","openblas config","cpu model","cpu architecture")):
            meta.append([i,line[:220]])
        try: d=json.loads(line[line.index("{"):])
        except (ValueError,TypeError): continue
        if not isinstance(d,dict): continue
        k=d.get("stage") or d.get("event") or next(iter(d),"")
        if k=="checkpoint-index" or next(iter(d),"")=="checkpoint-index": beg=True
        if not beg: continue
        if str(k).startswith("Run137-") or str(k).startswith("Run138-"): break
        events.append((i,k,d))
    return events,meta
try:
    a,meta_a=rows(*logs[0]);b,meta_b=rows(*logs[1])
    if not a or not b: raise ValueError(("missing production",len(a),len(b)))
    from difflib import SequenceMatcher
    import re
    def clean(z):
        if isinstance(z,str): return re.sub(r"run13[78]-host","runN-host",z)
        if isinstance(z,dict): return {k:clean(v) for k,v in z.items()}
        if isinstance(z,list): return [clean(v) for v in z]
        return z
    def differences(x,y,path=()):
        if type(x)!=type(y):
            yield [list(path),public_value(x),public_value(y)]
        elif isinstance(x,dict):
            for k in list(x)+[k for k in y if k not in x]:
                if k in x and k in y: yield from differences(x[k],y[k],path+(k,))
                else: yield [list(path+(k,)),public_value(x.get(k)),public_value(y.get(k))]
        elif isinstance(x,list):
            if len(x)!=len(y): yield [list(path)+["length"],len(x),len(y)]
            for j,(v,w) in enumerate(zip(x,y)): yield from differences(v,w,path+(j,))
        elif x!=y: yield [list(path),public_value(x),public_value(y)]
    out={"schema":"two-complete-production-logs-first-field-difference","jobs":logs,"normalization":"Only run137-host/run138-host in path strings normalized before comparing each original decoded JSON field. Terminal arrays never read from a SHA.","environment_lines":[meta_a,meta_b],"before_first_delta":[],"differing_events":[],"unaligned":[],"matched_labels":[],"n":[len(a),len(b)]}
    for tag,i,j,s,t in SequenceMatcher(None,[x[1] for x in a],[x[1] for x in b],autojunk=False).get_opcodes():
        if tag!="equal":
            out["unaligned"].append([tag,[(r[0],r[1]) for r in a[i:j]],[(r[0],r[1]) for r in b[s:t]]]); continue
        for x,y in zip(a[i:j],b[s:t]):
            ds=list(differences(clean(x[2]),clean(y[2])))
            out["matched_labels"].append([x[0],y[0],x[1],len(ds)])
            if ds and len(out["differing_events"])<32:
                out["differing_events"].append({"lines":[x[0],y[0]],"stage":x[1],"n":len(ds),"fields":ds[:(30 if len(out["differing_events"])<4 else 5)]})
            elif not ds and not out["differing_events"]: out["before_first_delta"].append([x[0],y[0],x[1]])
except Exception as exc:
    import traceback
    out={"comparison_error":type(exc).__name__,"message":str(exc)[:1500],"stack":traceback.format_exc()[-3000:]}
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
