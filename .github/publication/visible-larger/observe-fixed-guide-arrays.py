"""Record the original completed administrative original Run138 science terminal and actual current main pull."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
job=141650536700;run=46359284378
out={"schema":"actual-completed-run138-finite-stage-and-whole-domain-observation-v1","run":run,"job":job,"source":"984eff5e0a4812fd23eb23845e96b55032a305db","original_scientific_job_completed":"2026-11-30T05:49:38Z","events":{}}
with tempfile.TemporaryFile() as buf:
    done=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=buf,stderr=subprocess.PIPE)
    if done.returncode: raise ValueError(done.stderr.decode("utf8",errors="replace")[:300])
    buf.seek(0,2);n=buf.tell();buf.seek(0)
    h=hashlib.sha256();gid=hashlib.sha1(("blob "+str(n)+"\0").encode())
    nlines=0;marker_lines=0;stage_counts={};returned=0;errors=[]
    for raw in buf:
        nlines+=1;h.update(raw);gid.update(raw)
        line=raw.decode("utf8",errors="strict").strip()
        if ("##[error]" in line or "Traceback " in line or "Error:" in line) and len(line)<1600:
            errors.append((nlines,line[:850]))
        i=line.find("{")
        if i<0: continue
        try: info=json.loads(line[i:])
        except (ValueError,TypeError): continue
        if not isinstance(info,dict): continue
        if info.get("stage")=="actual-correlated-chart-Gram-result" and "receipt" in info:
            body={k:v for k,v in info.items() if k not in ("stage","receipt")}
            original=(json.dumps(body,indent=2,allow_nan=False)+"\n").encode()
            if p.sha(original)!=info["receipt"]:
                raise ValueError("Whole-Gram report differs from the original scientific SHA")
            witness={k:body[k] for k in ("whole_domain","all_common_metrics_marked_pair","remaining","passed_upper","true_point_lower","rigorous_upper","strict_whole_descent","bridge_upper_at_most_one_part_per_million","selected_marked_exterior_point","additional_actual_predecessor") if k in body}
            witness.update(original_stdout_line=nlines,whole_original_report_bytes=len(original),whole_original_report_sha256=info["receipt"])
            if len(original)<100000:
                witness["original_report"]=put(original)
            out.setdefault("whole_gram_original",[]).append(witness)
        label=next((x for x in info.values() if isinstance(x,str) and x.startswith("Run138-") and len(x)<120),None)
        if not label:
            label=next((x for x in info if isinstance(x,str) and x.startswith("Run138-") and len(x)<120),None)
        if not label: continue
        marker_lines+=1;stage_counts[label]=stage_counts.get(label,0)+1
        trimmed={"original_line":nlines,"original_utc":line.split(" ",1)[0]}
        for k,v in info.items():
            if k in ("event","stage") or k==label: continue
            if k=="evaluations" and label=="Run138-continuous-all-real-nonlinear-Rayleigh-exchange":
                chosen=min(v,key=lambda x:x["normalized_peak"]) if v else None
                trimmed["line_evaluation_summary"]={"first":v[0] if v else None,"best":chosen,"count":len(v),"tested_negative":sum(x["alpha"]<0 for x in v),"tested_positive":sum(x["alpha"]>0 for x in v),"true_better_than_parent":sum(x["normalized_peak"]<1-1e-8 for x in v),"range":[min((x["alpha"] for x in v),default=None),max((x["alpha"] for x in v),default=None)]}
            elif k in ("files","comparison_parent","history","rational_vs_nominal_jets","scientific_inputs","actual_original_sources"):
                data=json.dumps(v,allow_nan=False,separators=(",",":"),sort_keys=True).encode()
                trimmed[k+"_decoded_json_identity"]={"bytes":len(data),"sha256":p.sha(data),"kind":type(v).__name__}
            else:
                data=json.dumps(v,allow_nan=False,separators=(",",":")).encode()
                if len(data)<4000:
                    trimmed[k]=v
                else:
                    trimmed[k+"_complete_decoded_json_identity"]={"bytes":len(data),"sha256":p.sha(data),"keys":list(v)[:80] if isinstance(v,dict) else None}
        if label=="Run138-actual-host-return": returned+=1
        out["events"].setdefault(label,[]).append(trimmed)
    out["event_counts"]=stage_counts;out["whole_original_log"]={"bytes":n,"sha256":h.hexdigest(),"git_blob_sha":gid.hexdigest(),"lines":nlines}
    if n<100000:
        buf.seek(0);out["whole_original_log_detached"]=put(buf.read())
    out["original_host_return_events"]=returned;out["last_original_errors"]=errors[-10:]
    # Separate complete named event sets, preserving every attempt if the report is large.
    for label,rows in list(out["events"].items()):
        part=(json.dumps(rows,allow_nan=False,separators=(",",":"))+"\n").encode()
        if len(part)>11000:
            if len(part)<99000:
                out["events"][label]={"count":len(rows),"whole_complete_event_set":put(part)}
            else:
                out["events"][label]={"count":len(rows),"whole_finite_set_bytes":len(part),"whole_finite_set_sha256":p.sha(part),"first":rows[0],"last":rows[-1],"all_values_remain_in_original_job":job}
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
