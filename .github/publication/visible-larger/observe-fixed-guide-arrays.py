"""Record the original completed administrative original Run137 science terminal and actual current main pull."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
job=141616891703;run=46348673087
out={"schema":"actual-completed-run137-finite-stage-and-whole-domain-observation-v1","run":run,"job":job,"source":"08da3184f0dbbeab30044e039dd610e0d2f056dc","original_scientific_job_completed":"2026-11-30T04:52:29Z","events":{}}
with tempfile.TemporaryFile() as buf:
    done=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=buf,stderr=subprocess.PIPE)
    if done.returncode: raise ValueError(done.stderr.decode("utf8",errors="replace")[:300])
    buf.seek(0,2);n=buf.tell();buf.seek(0)
    h=hashlib.sha256();gid=hashlib.sha1(("blob "+str(n)+"\0").encode())
    nlines=0;marker_lines=0;stage_counts={};returned=0
    for raw in buf:
        nlines+=1;h.update(raw);gid.update(raw)
        line=raw.decode("utf8",errors="strict").strip()
        i=line.find("{")
        if i<0: continue
        try: info=json.loads(line[i:])
        except (ValueError,TypeError): continue
        if not isinstance(info,dict): continue
        label=next((x for x in info.values() if isinstance(x,str) and x.startswith("Run137-") and len(x)<120),None)
        if not label:
            label=next((x for x in info if isinstance(x,str) and x.startswith("Run137-") and len(x)<120),None)
        if not label: continue
        marker_lines+=1;stage_counts[label]=stage_counts.get(label,0)+1
        trimmed={"original_line":nlines,"original_utc":line.split(" ",1)[0]}
        for k,v in info.items():
            if k in ("event","stage") or k==label: continue
            if k in ("files","comparison_parent","history","rational_vs_nominal_jets","scientific_inputs","actual_original_sources"):
                data=json.dumps(v,allow_nan=False,separators=(",",":"),sort_keys=True).encode()
                trimmed[k+"_decoded_json_identity"]={"bytes":len(data),"sha256":p.sha(data),"kind":type(v).__name__}
            else:
                data=json.dumps(v,allow_nan=False,separators=(",",":")).encode()
                if len(data)<4000:
                    trimmed[k]=v
                else:
                    trimmed[k+"_complete_decoded_json_identity"]={"bytes":len(data),"sha256":p.sha(data),"keys":list(v)[:80] if isinstance(v,dict) else None}
        if label=="Run137-actual-host-return": returned+=1
        out["events"].setdefault(label,[]).append(trimmed)
    out["event_counts"]=stage_counts;out["whole_original_log"]={"bytes":n,"sha256":h.hexdigest(),"git_blob_sha":gid.hexdigest(),"lines":nlines}
    if n<100000:
        buf.seek(0);out["whole_original_log_detached"]=put(buf.read())
    if returned!=1: raise ValueError("missing original host-return event; parsed "+str(marker_lines)+" markers in "+str(nlines)+" lines")
    # Separate complete named event sets, preserving every attempt if the report is large.
    for label,rows in list(out["events"].items()):
        part=(json.dumps(rows,allow_nan=False,separators=(",",":"))+"\n").encode()
        if len(part)>11000:
            if len(part)<99000:
                out["events"][label]={"count":len(rows),"whole_complete_event_set":put(part)}
            else:
                parts=[]
                for k in range(0,len(rows),8):
                    group=(json.dumps(rows[k:k+8],allow_nan=False,separators=(",",":"))+"\n").encode()
                    parts.append(put(group))
                out["events"][label]={"count":len(rows),"complete_ordered_event_groups":parts}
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
