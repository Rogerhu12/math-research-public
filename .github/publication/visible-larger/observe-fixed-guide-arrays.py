"""Preserve actual finite original mast outputs and their official GitHub job dispositions."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
RUN_NUMBER, RUN = 134, 46332716721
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
                actual=value(r,"stage","id","level","status","seed","score","errors"),
                phases=value(m,"requested_phases","completed_full_phase_forms","true_inner_frame_tilt","donor_minimum_positive_density"),
                phase_errors_count=len(m.get("phase_errors") or []),errors=m.get("errors"),
                extrema=value(m.get("physical_extrema") or {},*limits)))
    t=d.get("terminal") or {};x["terminal"]=value(t,"identity","point_sha256","completed_phases","initial_mesh_D","requested_phases","requested_meshes","index_returned","geometry_reports","extrema","errors","initial_diagnostic_errors","phase_errors","latest","topology")
    x["terminal"]["meshes"]=[value(m,"path","phase","bytes","sha256","ply_sha256","ply_bytes","uncompressed_sha256","uncompressed_bytes","actual_runner_file","vertex_le_f64_sha256") for m in t.get("meshes",[])]
    x["terminal"]["detail_files_count"]=len(t.get("detail_files",[]))
    x["family_end"]=d.get("family_end")
    if "last_original_exception" in d:x["last_original_exception"]=d["last_original_exception"]
    return x

import zipfile
RUN_NUMBER, RUN = 134,46332716721
out={"schema":"whole-original-run-log-archive-targeted-finite-terminal-observation-v1","run":RUN,"number":RUN_NUMBER,"families":[]}
r=p.api("actions/runs/"+str(RUN))
out["source"]=r["head_sha"];out["official"]={k:r[k] for k in ("id","run_attempt","status","conclusion","updated_at")}
with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
    repo=Path(tmp)/"main"
    p.call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=8","--no-checkout","https://github.com/"+p.REPO+".git",str(repo))
    p.call(repo,"sparse-checkout","init","--no-cone")
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("/README.md\n/"+p.TOPIC+"README.md\n").encode())
    p.call(repo,"checkout","main")
    head,when,reads=p.pull(repo)
    out["actual_cli_pull"]={"head":head,"utc":when,"readmes":reads}
    with tempfile.TemporaryFile() as stream:
        proc=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/runs/"+str(RUN)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=stream,stderr=subprocess.PIPE)
        stream.seek(0,2);n=stream.tell();stream.seek(0)
        if proc.returncode:
            out["archive_read_error"]={"exit":proc.returncode,"message":proc.stderr.decode("utf8","replace")[:400]}
        elif not zipfile.is_zipfile(stream):
            out["archive_returned"]={"bytes":n,"format":"returned response is not a ZIP archive"}
        else:
            stream.seek(0);h=hashlib.sha256();oid=hashlib.sha1(("blob "+str(n)+"\0").encode())
            while block:=stream.read(1048576):h.update(block);oid.update(block)
            out["archive_identity"]={"bytes":n,"git_blob_sha":oid.hexdigest(),"sha256":h.hexdigest()}
            with zipfile.ZipFile(stream) as z:
                entries={}
                for info in z.infolist():
                    if info.is_dir() or not info.filename.endswith(".txt"):continue
                    for family in ("positive-density","azimuthal-correction","normal-reserve"):
                        if family in info.filename:entries.setdefault(family,[]).append(info)
                for family,items in entries.items():
                    observed={"family":family,"files":[],"actual_terminal_events":[],"diagnostic_errors":[]}
                    for info in items:
                        hh=hashlib.sha256();og=hashlib.sha1(("blob "+str(info.file_size)+"\0").encode())
                        with z.open(info) as f:
                            for line in f:
                                hh.update(line);og.update(line)
                                if b"public-finite-science-terminal-receipt-v1" not in line:continue
                                t=line[line.find(b"{"):].rstrip(b"\r\n")
                                try:ev=json.loads(t)
                                except (ValueError,TypeError):continue
                                if not isinstance(ev,dict) or ev.get("event")!="public-finite-science-terminal-receipt-v1":continue
                                key=digest(t+b"\n")
                                if any(e.get("receipt_identity")==key for e in observed["actual_terminal_events"]):continue
                                fields=ev.get("finite_scientific_documents") or {}
                                data=summarize(fields);tt=data["terminal"]
                                dat=(json.dumps(data,allow_nan=False,separators=(",",":"))+"\n").encode()
                                evmeta={"receipt_identity":key,"execution":ev.get("original_execution"),"actual_source":ev.get("source_commit"),"fields":[len(data[k]) for k in ("stage","frozen","refit")]+[tt.get("completed_phases",tt.get("geometry_reports")),len(tt.get("meshes",[]))],"file":info.filename,"terminal_index":tt.get("identity")}
                                if len(dat)<100000:evmeta["complete_finite_scalars"]=put(dat)
                                else:evmeta["larger_finite_summary_identity"]=digest(dat)
                                observed["actual_terminal_events"].append(evmeta)
                        observed["files"].append({"member":info.filename,"bytes":info.file_size,"sha256":hh.hexdigest(),"git_blob_sha":og.hexdigest()})
                    out["families"].append(observed)
raw=(json.dumps(out,allow_nan=False,separators=(",",":"))+"\n").encode()
meta=put(raw)
with open(os.environ["GITHUB_OUTPUT"],"a") as f:
    for key,value in meta.items():f.write(str(key)+"="+str(value)+"\n")
