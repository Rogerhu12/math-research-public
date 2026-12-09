"""Restore only the returned continuous cell cover; never repeat a producer."""
import hashlib,json,os,subprocess,sys,time,zipfile
from pathlib import Path,PurePosixPath

def digest(path):
    with path.open("rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()

def safe(path):
    p=PurePosixPath(path)
    if p.is_absolute() or ".." in p.parts:raise ArithmeticError("Unsafe retained member path")
    return Path(str(p))

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_bytes())
    root.mkdir(exist_ok=True);out.mkdir(exist_ok=True)
    prefix="repos/"+os.environ["GITHUB_REPOSITORY"]+"/actions/"
    def pause(seconds):
        for _ in range((seconds+29)//30):time.sleep(30)
    def api(path,binary_target=None):
        for attempt in range(5):
            if attempt:pause(720 if b"403" in p.stderr or b"rate limit" in p.stderr.lower() else 30)
            if binary_target is None:p=subprocess.run(["gh","api",prefix+path],capture_output=True)
            else:
                with binary_target.open("wb") as stream:p=subprocess.run(["gh","api",prefix+path],stdout=stream,stderr=subprocess.PIPE)
            if p.returncode==0:return json.loads(p.stdout) if binary_target is None else None
        raise RuntimeError(p.stderr.decode()[:600])
    parent=cfg["group_parent"];deadline=time.monotonic()+cfg["maximum_parent_wait_seconds"]
    while True:
        run=api("runs/"+str(parent["run"]))
        if run["head_sha"]!=parent["trigger"] or run["run_attempt"]!=parent["run_attempt"]:
            raise ArithmeticError("The unique grouped producer changed")
        if run["status"]=="completed":
            if run["conclusion"]!="success":raise ArithmeticError("The actual grouped producer did not finish successfully")
            break
        if time.monotonic()>deadline:raise TimeoutError("The actual cells are still running; no cell was replayed")
        print("WAITING_ONLY_FOR_ACTUAL_CONTINUOUS_CORE_CELLS",json.dumps(dict(run=parent["run"],status=run["status"])),flush=True)
        pause(cfg["parent_poll_seconds"])
    all_meta=api("runs/"+str(parent["run"])+"/artifacts")["artifacts"]
    entries=list(cfg["restore"]);groups=[]
    for group,depths in enumerate(parent["depth_groups"]):
        name=parent["artifact_name_pattern"].format(group=group)
        matches=[a for a in all_meta if a["name"]==name]
        if len(matches)!=1 or matches[0]["expired"]:raise ArithmeticError("Missing actual group artifact")
        a=matches[0]
        if not a["digest"].startswith("sha256:"):raise ArithmeticError("Missing actual artifact digest")
        members=["actual-untouched-core-depth-group-summary.json","receipt.json","resolved-effective-input.json"]
        for iz in depths:
            members.extend(["depth-%02d/actual-continuous-core-cell-summary.json"%iz,
                "depth-%02d/actual-continuous-core-cell-bounds.npz"%iz])
        entry=dict(run=parent["run"],trigger=parent["trigger"],run_attempt=parent["run_attempt"],
            artifact_id=a["id"],artifact_bytes=a["size_in_bytes"],artifact_sha256=a["digest"][7:],
            destination_subdir="group-%d"%group,members=members,group_index=group)
        entries.append(entry);groups.append(entry)
    receipts=[]
    for entry in entries:
        run=api("runs/"+str(entry["run"]))
        if run["head_sha"]!=entry["trigger"] or run["status"]!="completed" or run["conclusion"]!="success":
            raise ArithmeticError("Actual retained producer identity or status mismatch")
        if run["run_attempt"]!=entry.get("run_attempt",1):raise ArithmeticError("Actual retained producer attempt changed")
        matches=[a for a in api("runs/"+str(entry["run"])+"/artifacts")["artifacts"] if a["id"]==entry["artifact_id"]]
        if len(matches)!=1:raise ArithmeticError("Actual artifact is not owned by this producer")
        meta=matches[0]
        if meta["expired"] or meta["size_in_bytes"]!=entry["artifact_bytes"] or meta["digest"]!="sha256:"+entry["artifact_sha256"]:
            raise ArithmeticError("Actual artifact metadata mismatch")
        archive=Path("actual-retained-artifact-%d.zip"%meta["id"]);api("artifacts/"+str(meta["id"])+"/zip",archive)
        if archive.stat().st_size!=entry["artifact_bytes"] or digest(archive)!=entry["artifact_sha256"]:
            raise ArithmeticError("Actual artifact bytes mismatch")
        destination=root/safe(entry.get("destination_subdir",""));destination.mkdir(parents=True,exist_ok=True)
        with zipfile.ZipFile(archive) as z:
            for member in z.namelist():safe(member)
            for member in entry["members"]:z.extract(member,destination)
        archive.unlink()
        receipts.append(dict(run=entry["run"],trigger=entry["trigger"],artifact=meta["id"],bytes=meta["size_in_bytes"],
            sha256=entry["artifact_sha256"],destination_subdir=entry.get("destination_subdir",""),members=entry["members"]))
        if "receipt_expectations" in entry:
            native=json.loads((destination/"receipt.json").read_bytes())
            effective=destination/"resolved-effective-input.json"
            if native["trigger"]!=entry["trigger"] or native["status"]!="completed" or int(native["attempt"])!=entry["run_attempt"]:
                raise ArithmeticError("Actual cell native producer mismatch")
            for key,want in entry["receipt_expectations"].items():
                if native[key]!=want:raise ArithmeticError("Actual cell receipt binding mismatch: "+key)
            if digest(effective)!=native["config_sha256"]:raise ArithmeticError("Actual cell effective input bytes changed")
    p=subprocess.run(["git","cat-file","blob",parent["configuration_blob"]],capture_output=True,check=True)
    config_bytes=p.stdout
    if hashlib.sha1(b"blob "+str(len(config_bytes)).encode()+b"\0"+config_bytes).hexdigest()!=parent["configuration_blob"]:
        raise ArithmeticError("Grouped producer original configuration changed")
    original=json.loads(config_bytes)
    if original["position_sha256"]!=cfg["position_sha256"] or original["primitive_sha256"]!=cfg["primitive_sha256"]:
        raise ArithmeticError("The grouped producer belongs to another frozen position or true waist")
    cells=[e["cell"] for e in entries if "cell" in e]
    for entry in groups:
        dest=root/entry["destination_subdir"];g=entry["group_index"];depths=parent["depth_groups"][g]
        native=json.loads((dest/"receipt.json").read_bytes());effective=dest/"resolved-effective-input.json";eff=json.loads(effective.read_bytes())
        if native["trigger"]!=parent["trigger"] or native["source_blob"]!=parent["source_blob"] or native["status"]!="completed":
            raise ArithmeticError("Grouped native source identity changed")
        if int(native["run"])!=parent["run"] or int(native["attempt"])!=parent["run_attempt"]:
            raise ArithmeticError("Grouped native run or attempt changed")
        if native["original_configuration_sha256"]!=hashlib.sha256(config_bytes).hexdigest() or native["config_sha256"]!=digest(effective):
            raise ArithmeticError("Grouped native configuration binding changed")
        if eff["waist_Taylor_sha256"]!=parent["waist_Taylor_sha256"]:
            raise ArithmeticError("The actual common true-waist cache changed")
        if eff["group_index"]!=g or eff["depth_cells"]!=depths or eff["dependency_blobs"]!=parent["expected_dependency_blobs"]:
            raise ArithmeticError("Grouped effective cell partition or dependencies changed")
        for key in ("position_sha256","primitive_sha256","precision_bits","total_Taylor_degree","depth_subdivisions","angular_batch"):
            if eff[key]!=original[key]:raise ArithmeticError("Grouped arithmetic input changed: "+key)
        result=json.loads((dest/"actual-untouched-core-depth-group-summary.json").read_bytes())
        if result["status"]!="complete_depth_group" or result["completed_depth_cells"]!=depths or result["unstarted_depth_cells"] or result["unfinished_depth_cells"]:
            raise ArithmeticError("The actual group is incomplete; no bound was inferred")
        if result["actual_position_sha256"]!=cfg["position_sha256"] or result["true_waist_Taylor_sha256"]!=parent["waist_Taylor_sha256"]:
            raise ArithmeticError("The actual group belongs to another geometric object")
        for iz in depths:
            sub=entry["destination_subdir"]+"/depth-%02d"%iz
            cell=dict(depth_cell=iz,summary_member=sub+"/actual-continuous-core-cell-summary.json",
                bounds_member=sub+"/actual-continuous-core-cell-bounds.npz")
            summary=json.loads((root/cell["summary_member"]).read_bytes())
            if summary["depth_cell"]!=iz or summary["status"]!="complete_continuous_bounds" or summary["unproved_rectangles"]!=0:
                raise ArithmeticError("The actual depth cell is incomplete")
            matched=[r for r in result["depth_results"] if r["depth_cell"]==iz]
            if len(matched)!=1 or summary!=matched[0] or digest(root/cell["bounds_member"])!=summary["bounds_sha256"]:
                raise ArithmeticError("The actual cell and its group receipt disagree")
            cells.append(cell)
    cells.sort(key=lambda e:e["depth_cell"])
    if [e["depth_cell"] for e in cells]!=list(range(80)):raise ArithmeticError("The actual eighty-cell cover is incomplete")
    for entry in cfg["restore"]:
        if "cell" in entry and digest(root/entry["cell"]["bounds_member"])!=entry["cell"]["bounds_sha256"]:
            raise ArithmeticError("An already certified endpoint bound changed")
    cfg["actual_complete_cells"]=cells;cfg["resolved_group_artifacts"]=groups
    (out/"resolved-effective-input.json").write_text(json.dumps(cfg,indent=2)+"\n")
    (out/"input-provenance.json").write_text(json.dumps(receipts,indent=2)+"\n")
    print("ACTUAL_CONTINUOUS_CORE_COVER_RESTORED",json.dumps(dict(actual_cells=80,position=cfg["position_sha256"],
        producers=receipts,no_old_producer_replayed=True)),flush=True)

if __name__=="__main__":main()
