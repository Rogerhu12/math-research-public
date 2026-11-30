"""Preserve actual finite original mast outputs and their official GitHub job dispositions."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
RUN_NUMBER, RUN = 136, 46337214243
def unpack(d,k):
    if isinstance(d.get(k),list) and d[k]:return d[k]
    table=(d.get("typed_complete_row_tables") or {}).get(k)
    if not table:return []
    out=[]
    for idx in range(len(table["row_labels"])):
        record={};pattern=table["presence_patterns"][table["row_presence_pattern"][idx]]
        for j,path in enumerate(table["column_paths"]):
            if ("present" in pattern and j not in pattern["present"]) or ("absent" in pattern and j in pattern["absent"]):continue
            here=record
            for u,key in enumerate(path[:-1]):
                child=[] if isinstance(path[u+1],int) else {}
                if isinstance(here,list):
                    while len(here)<=key:here.append(None)
                    if here[key] is None:here[key]=child
                elif key not in here:here[key]=child
                here=here[key]
            key=path[-1]
            if isinstance(here,list):
                while len(here)<=key:here.append(None)
            here[key]=table["values"][idx][j]
        out.append(record)
    return out
def value(x,*keys):
    return {k:x[k] for k in keys if k in x}
def digest(raw):
    return dict(bytes=len(raw),sha256=p.sha(raw),git_blob_sha=p.gitsha(raw))
def summarize(d):
    x={}
    limits=("original_initial_relative_gram","own_initial_relative_gram","principal_absmax","inverse_normal_chord","held_over_initial_D","grip_over_initial_D","finite_PL_euclidean_lower","finite_PL_held_lower","area_ratio_minimum","possible_triangle_contacts","coincident_material_pairs","chord_length_defect")
    for k in ("stage","frozen","refit"):
        x[k]=[]
        for row in unpack(d,k):
            r=row.get("record") or {};m=r.get("measurements") or {}
            x[k].append(dict(identity=row.get("identity"),point=r.get("point") or r.get("field_identity"),
                actual=value(r,"stage","id","level","status","seed","score","errors"), solver=value(r.get("solver") or {},"status","message","actual_evaluations","admissible_trial_evaluations","last_admissible_evaluation","last_rejected_physical_trial"),
                phases=value(m,"requested_phases","completed_full_phase_forms","true_inner_frame_tilt","donor_minimum_positive_density"),
                phase_errors_count=len(m.get("phase_errors") or []),errors=m.get("errors"),
                extrema=m.get("physical_extrema") or {}))
    t=d.get("terminal") or {};x["terminal"]=value(t,"identity","point_sha256","completed_phases","initial_mesh_D","requested_phases","requested_meshes","index_returned","geometry_reports","extrema","errors","initial_diagnostic_errors","phase_errors","latest","topology")
    x["terminal"]["meshes"]=[value(m,"path","phase","bytes","sha256","ply_sha256","ply_bytes","uncompressed_sha256","uncompressed_bytes","actual_runner_file","vertex_le_f64_sha256") for m in t.get("meshes",[])]
    x["terminal"]["detail_files_count"]=len(t.get("detail_files",[]))
    x["family_end"]=d.get("family_end")
    if "last_original_exception" in d:x["last_original_exception"]=d["last_original_exception"]
    return x
def read_log(job):
    out={};finite=None;errors=[]
    with tempfile.TemporaryFile() as buf:
        proc=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=buf,stderr=subprocess.PIPE)
        if proc.returncode:return {"log_error":proc.stderr.decode("utf8","replace")[:500]},None
        buf.seek(0,2);n=buf.tell();buf.seek(0);h=hashlib.sha256();g=hashlib.sha1(("blob "+str(n)+"\0").encode());count=0;size=[]
        for line in buf:
            count+=1;h.update(line);g.update(line);body=line.decode("utf8","replace").rstrip("\r\n")
            if "##[error]" in body:errors.append(body[:440])
            if "public-finite-science-terminal-receipt-v1" not in body:continue
            i=body.find("{")
            if i<0:continue
            try:r=json.loads(body[i:])
            except ValueError:continue
            if not isinstance(r,dict) or r.get("event")!="public-finite-science-terminal-receipt-v1":continue
            raw=(body[i:]+"\n").encode()
            size.append(digest(raw));data=r.get("finite_scientific_documents") or {}
            finite=summarize(data)
            out["original_execution"]=r.get("original_execution")
            b=r.get("complete_public_source_bindings") or {}
            out["complete_source_binding_counts"]=[len(b.get("declared_sources") or {}),sum(len(v) for v in (b.get("matching_frozen_roles_by_worktree_root") or {}).values())]
            out["source_exceptions"]=b.get("other_observed_frozen_records") or {}
        out.update(whole_log={"bytes":n,"git_blob_sha":g.hexdigest(),"sha256":h.hexdigest(),"lines":count},terminal_event_identities=size,last_errors=errors[-6:])
    return out,finite

orig=p.api("actions/runs/"+str(RUN))
jobs=p.api("actions/runs/"+str(RUN)+"/jobs?per_page=16")["jobs"]
out={"schema":"original-mast-terminal-and-live-primary-scope-v2","number":RUN_NUMBER,"official":value(orig,"id","head_sha","run_attempt","status","conclusion","run_started_at","updated_at"),"families":[]}
with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
    repo=Path(tmp)/"main"
    p.call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=8","--no-checkout","https://github.com/"+p.REPO+".git",str(repo))
    p.call(repo,"sparse-checkout","init","--no-cone")
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("/README.md\n/"+p.TOPIC+"README.md\n").encode())
    p.call(repo,"checkout","main")
    head,when,reads=p.pull(repo)
    out["actual_cli_pull"]=dict(head=head,utc=when,readmes=reads)
    tree=subprocess.check_output(["git","-C",str(repo),"ls-tree",head+":"+p.TOPIC+"notes"]).decode().splitlines()
    entries=[]
    for line in tree:
        info,path=line.split("\t",1);mode,kind,sha=info.split()
        if path.startswith("run"+str(RUN_NUMBER)+"-") and path.endswith("-"+str(RUN)+"-1.json"):
            n=int(subprocess.check_output(["git","-C",str(repo),"cat-file","-s",sha]))
            entries.append((path,sha,n))
    for path,sha,n in entries:
        if not n<100000:raise ValueError("Unexpected large original mast primary; inspect metadata before returning its full content")
        raw=subprocess.check_output(["git","-C",str(repo),"cat-file","blob",sha]); j=json.loads(raw);family=j["matrix_family"]
        assert len(raw)==n and p.gitsha(raw)==sha and j["source_commit"]==orig["head_sha"] and int(j["run"])==RUN
        job=next(q for q in jobs if family in q["name"]);obs,terminal=({},None)
        if job["status"]=="completed":obs,terminal=read_log(job["id"])
        d=summarize(j["scientific_documents"]);returned={}
        for k in ("stage","frozen","refit"):
            values={x["identity"]["path"]:x for x in d[k] if x.get("identity")}
            for x in (terminal or {}).get(k,[]):
                if x.get("identity"):values[x["identity"]["path"]]=x
            returned[k]=list(values.values())
        early=d["terminal"];late=(terminal or {}).get("terminal",{})
        t=late if late.get("identity") or (not early.get("identity") and len(late.get("meshes",[]))>len(early.get("meshes",[]))) else early
        returned["terminal"]=t;returned["family_end"]=(terminal or {}).get("family_end") or d.get("family_end")
        outrecord=dict(family=family,job=value(job,"id","name","status","conclusion","started_at","completed_at"),
           terminal_log_observation=obs,primary={"path":p.TOPIC+"notes/"+path,**digest(raw)},primary_disposition=value(j,"observed_utc","phase","terminal","child_pid","child_started_utc","child_returned_utc","child_returncode","stdout_stderr"),
           counts=[len(returned["stage"]),len(returned["frozen"]),len(returned["refit"]),t.get("completed_phases",t.get("geometry_reports",t.get("detail_files_count"))),len(t.get("meshes",[]))],
           summary_sha=put((json.dumps(returned,allow_nan=False,separators=(",",":"))+"\n").encode()),terminal_extent=value(t,"identity","point_sha256","initial_mesh_D","completed_phases","errors","phase_errors"),
           actual_terminal_extrema=t.get("extrema") or {},family_end=returned["family_end"])
        out["families"].append(outrecord)
raw=(json.dumps(out,separators=(",",":"))+"\n").encode()
meta=put(raw)
print(json.dumps(meta),flush=True)
with open(os.environ["GITHUB_OUTPUT"],"a") as f:
    for key,value in meta.items(): f.write(str(key)+"="+str(value)+"\n")
