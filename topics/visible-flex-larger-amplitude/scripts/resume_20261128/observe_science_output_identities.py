#!/usr/bin/env python3
"""Record source, run, whole-output identities and finite conclusions, with no output copies."""
import argparse
import hashlib
import json
from pathlib import Path

import observe_run48_readme_publications as runner


_hashes = {}
_publish = runner.publish


def identity(path,root):
    with path.open("rb") as stream:
        import os
        st = os.fstat(stream.fileno())
        key = (str(path),st.st_ino,st.st_mtime_ns,st.st_size)
        if key not in _hashes:
            h = hashlib.sha256()
            for block in iter(lambda:stream.read(1<<20),b""):
                h.update(block)
            _hashes[key] = h.hexdigest()
    return dict(path=str(path.relative_to(root)),bytes=st.st_size,sha256=_hashes[key])


def documents(value,note):
    root = Path(value["command"][-1])
    result = {}
    if not root.is_dir():
        return result,{}
    terminal = bool(value.get("terminal"))
    parents = list(sorted(root.rglob("closed-geometry-index.json")))
    paths = list(sorted(root.rglob("*"))) if terminal else (
            list(sorted(root.glob("stage-*-return.json")))+list(sorted(root.glob("stage-*-transfer.json")))+
            [root/"summary.json",root/"checkpoint-latest.json",root/"worker-events.json"]+parents)
    files = []
    for p in paths:
        if p.is_file() and not p.name.endswith(".tmp"):
            files.append(identity(p,root))
    summary = next((item for item in files if item["path"]=="summary.json"),None)
    if summary:
        result["summary"] = dict(file=summary)
    # The identity of the full inventory is available even if its text
    # cannot fit. Never split data or the inventory to fit a public limit.
    inventory = (json.dumps(files,separators=(",",":"),sort_keys=True)+"\n").encode()
    result["runner_output_inventory"] = dict(file_count=len(files),bytes=len(inventory),
                                             sha256=hashlib.sha256(inventory).hexdigest(),
                                             terminal=terminal)
    if len(inventory)<26000:
        result["runner_output_inventory"]["files"] = files
    conclusions = {}
    for p in parents:
        if p.stat().st_size>=100000:
            continue
        try:
            with p.open() as fin:
                obj = json.load(fin)
        except (OSError,ValueError):
            continue
        extrema = obj.get("finite_extrema",{})
        measured = {}
        for k in ("relative_gram_op","abs_principal_curvature","maximum_ordered_inverse_normal_chord",
                  "finite_mesh_hausdorff_lower","possible_extra_contact_pairs"):
            row = extrema.get(k)
            if isinstance(row,dict) and isinstance(row.get("max"),(int,float)):
                measured[k] = row["max"]
        conclusions[str(p.relative_to(root))] = dict(point_sha256=obj.get("point_sha256"),
            all_requested_finite_phases=obj.get("all_phase_measurements_returned"),
            all_requested_meshes=obj.get("complete_requested_meshes"),
            phase_count=obj.get("phase_count"),finite_maxima=measured)
    if conclusions:
        result["finite_terminal_conclusions"] = conclusions
    return result,{}


def publish(value,note):
    clean = dict(value)
    # A physical jet, checkpoint, stage packet or subprocess log is never
    # republished in the attempt note. Whole program log hashes remain.
    clean.pop("latest_observed_scalar_line",None)
    clean.pop("returned_terminal_log_lines",None)
    inv = clean.get("whole_runner_field_files")
    if isinstance(inv,dict):
        clean["whole_runner_field_files"] = {k:v for k,v in inv.items()
              if k in ("complete_inventory","original_file_count")}
    if clean.get("scientific_summary"):
        clean["scientific_summary"] = {"file":clean["scientific_summary"]["file"]}
    return _publish(clean,note)


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--request",type=Path,required=True)
    p.add_argument("--setup-conclusion",required=True)
    args = p.parse_args()
    runner.scientific_documents = documents
    runner.publish = publish
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))


# Common driver formulas retain their caller-supplied dependencies.
def shared_extract(math, root, path):
    value=root
    try:
        for key in path:
            value=value[key]
    except (KeyError,IndexError,TypeError):
        return None
    if isinstance(value,(bool,int,float)) and math.isfinite(value):
        return value
    return None


def shared_json_value(itertools, json, first, chars, keep):
    depth=0
    string=False
    escaped=False
    chunks=[]
    for ch in itertools.chain((first,),chars):
        if not string and depth==0 and ch in ",]}:":
            return (json.loads("".join(chunks)) if keep else None),ch
        if keep:
            chunks.append(ch)
        if string:
            if not escaped and ch=='"':
                string=False
            escaped=not escaped and ch=="\\"
        elif ch=='"':
            string=True
        elif ch in "[{":
            depth+=1
        elif ch in "]}":
            depth-=1
    raise ValueError("incomplete scientific JSON value")


def shared_documents(Path, config_at, identities, json, measured_file, value, note):
    records,docs=identities.documents(value,note)
    root=Path(value["command"][-1])
    summary=root/"summary.json"
    if not summary.is_file():
        return records,docs
    config=config_at(value["source_commit"],value["scientific_inputs"]["parameters"]["path"])
    with summary.open() as handle:
        phase=json.load(handle)
    status={}
    report_ids={}
    metrics={}
    mesh_ids={}
    for mode,raw in phase.get("branches",{}).items():
        status[mode]={k:raw[k] for k in ("pid","started_utc","finished_utc","returncode",
                         "start_failure","returned_exception_type","reports_returned","expected_reports") if k in raw}
        for level in config["levels"]:
            for kind in config["logical_reports"]:
                path=root/mode/(kind+"-"+str(level)+".json")
                if not path.is_file():
                    continue
                row=identities.identity(path,root)
                report_ids[row["path"]]=[row["bytes"],row["sha256"]]
                selects=config["finite_conclusion_paths"].get(kind,{})
                if not selects and kind!="meshes":
                    continue
                try:
                    numeric,meshes=measured_file(str(path),row["sha256"],kind,
                                         json.dumps(selects,sort_keys=True))
                except (ValueError,KeyError,RuntimeError,OSError):
                    continue
                if kind=="meshes":
                    mesh_ids[row["path"]]=meshes
                if numeric:
                    metrics[row["path"]]=numeric
    records["original_processes"]=status
    records["original_report_whole_identities"]=report_ids
    if mesh_ids:
        records["actual_mesh_phase_bytes_sha256"]=mesh_ids
    if metrics:
        records["actual_level_scientific_conclusions"]=metrics
    return records,docs


def shared_measured_file(Path, extract, json, phase_rows, path, whole_sha, kind, selected_json):
    selects=json.loads(selected_json)
    extrema={}
    meshes=[]
    for row in phase_rows(Path(path)):
        phase=extract(row,["phase"])
        if phase is None:
            continue
        if kind=="meshes":
            meshes.append([phase,row["bytes"],row["sha256"]])
        for name,spec in selects.items():
            val=extract(row,spec["value"])
            if val is None:
                continue
            rec=extrema.get(name)
            if rec is None:
                extrema[name]=dict(value=val,phase=phase,finite_phase_count=1)
                continue
            rec["finite_phase_count"]+=1
            if ((spec["reduce"]=="min" and val<rec["value"]) or
                    (spec["reduce"]=="max" and val>rec["value"]) or
                    (spec["reduce"]=="max_abs" and abs(val)>abs(rec["value"]))):
                rec.update(value=val,phase=phase)
    return extrema,meshes


def shared_documents_observe_run132_dynamic_fixed_initial_spheres(Path, durable, identities, re, summarize, value, note):
    root=Path(value["command"][-1])
    records=summarize(root,value["matrix_family"],bool(value.get("terminal")))
    if value.get("child_returncode") not in (None,0):
        log=root.parent/"complete-scientific-stdout-stderr.log"
        if log.is_file():
            with log.open("rb") as stream:
                stream.seek(0,2)
                stream.seek(max(0,stream.tell()-16384))
                lines=stream.read().decode("utf8","replace").splitlines()
            for line in reversed(lines):
                if re.match(r"^[a-zA-Z_][a-zA-Z0-9_.]*(?:Error|Exception):",line):
                    records["last_original_exception"]=line[:500]
                    break
    observed=records.get("terminal")
    if isinstance(observed,dict) and "identity" in observed:
        for m in observed.get("meshes",[]):
            path=root/"terminal"/m["path"]
            if path.is_file():
                m["actual_runner_file"]=identities.identity(path,root)
    return (records if value.get("terminal") else durable(records)),{}


def shared_key_word(json, first, chars):
    if first!='"':
        raise ValueError("expected a stage object key")
    raw=[first]
    escaped=False
    for c in chars:
        raw.append(c)
        if not escaped and c=='"':
            return json.loads("".join(raw))
        escaped=not escaped and c=="\\"
    raise ValueError("incomplete stage key")


def shared_documents_observe_longitude_stage_conclusions(Path, finite_record, identities, selected_fields, value, note):
    records,docs=identities.documents(value,note)
    root=Path(value["command"][-1])
    stages={}
    for path in sorted(root.glob("stage-*-return.json")):
        sha=identities.identity(path,root)["sha256"]
        stages[path.name]=finite_record(str(path),sha)
    if stages:
        records["finite_stage_conclusions"]=stages
    meshes={}
    for path in sorted(root.rglob("closed-geometry-index.json")):
        index=identities.identity(path,root)
        data=selected_fields(path,{"meshes","point_sha256","complete_requested_meshes"})
        rows=[{k:item[k] for k in ("phase","path","bytes","sha256","ply_bytes","ply_sha256")}
              for item in data["meshes"]]
        meshes[index["path"]]=dict(original_index=index,point=data["point_sha256"],
                       all_requested_meshes=data["complete_requested_meshes"],files=rows)
    if meshes:
        records["returned_mesh_identities"]=meshes
    return records,docs


def shared_exception(re, path):
    if not path.is_file():
        return None
    with path.open("rb") as f:
        f.seek(0,2)
        f.seek(max(0,f.tell()-16384))
        tail=f.read().decode("utf8",errors="replace").splitlines()
    for line in reversed(tail):
        if re.match(r"^[a-zA-Z_][a-zA-Z0-9_.]*(?:Error|Exception):",line):
            return line[:500]
    return None


def shared_documents_observe_run116_original_physical_sphere(Path, exception, identities, json, select, summarize, summary_headlines, value, note):
    root=Path(value["command"][-1])
    if not root.is_dir():
        return {},{}
    final=bool(value.get("terminal"))
    records={}
    source=root/"summary.json"
    if source.is_file():
        records["summary"]={"file":identities.identity(source,root)}
        original=json.loads(source.read_text())
        if "original_scientific_pid" in original:
            records["original_scientific_process"]=select(original,("original_scientific_pid","returncode","status"))
        if "branches" in original:
            branches={}
            for name,x in original["branches"].items():
                branch=select(x,("pid","returncode","started_utc","finished_utc","returned_exception_type","reports_returned","expected_reports","start_failure","message"))
                log=root/name/"original-stdout-stderr.log"
                if branch.get("returncode") is not None and log.is_file():
                    branch["stdout_stderr"]=identities.identity(log,root)
                    if branch["returncode"]:
                        branch["exception"]=exception(log)
                branches[name]=branch
            records["original_processes"]=branches
    if final and value.get("child_returncode") not in (None,0):
        records["original_driver_error"]=exception(root.parent/"complete-scientific-stdout-stderr.log")
    records["physical_return"]=summarize(root,terminal=final)
    return (records if final else summary_headlines(records)),{}
