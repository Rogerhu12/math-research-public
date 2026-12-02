"""Audit and import a sealed native cycle prefix across a phase-predictor revision."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import re
import shutil

from amplitude_exact_axes_bridge_c813950b import expected_metadata, identity


OLD_SOURCES = {"acc8b37ef68a63144b8880ae27609d954f0f36a9", "f92840498a5bd4726cc983abe683612c1039e204"}
ADDED = ("scripts/amplitude_phase_predictor_c813950b.py", "scripts/amplitude_phase_migration_c813950b.py")
MAY_CHANGE = {"scripts/amplitude_native_cycle_c813950b.py", "scripts/run_amplitude.py", *ADDED}
PHYSICS = {"scripts/"+n for n in ("amplitude_free_spline.py","amplitude_orientation.py","amplitude_stability.py",
           "amplitude_readback.py","amplitude_native_polish.py","amplitude_native_tangent.py","amplitude_native_quadrature.py",
           "q151_geometry.py","koiter.py","q151_ritz.py","phase_mechanics.py")}


def read(path):
    return json.loads(path.read_text())


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def fingerprint(data):
    return hashlib.sha256(json.dumps(data,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()


def descriptor(cross):
    if cross not in ("refresh","secant"):
        raise ValueError("Unknown cross-segment policy")
    return dict(method="native_open_ray_phase_tangent",cross_segment=cross,radius_factor=3.,
                tangent_eigenvalue_floor=1.e-8,selection="original-grid energy and KKT dual Pareto improvement")


def file_at(root, relative):
    path=(root/relative).resolve()
    if not path.is_relative_to(root.resolve()) or path==root.resolve() or not path.is_file():
        raise ValueError("Absent or external archived file: "+str(relative))
    return path


def manifest(parent, frozen, new_source, cross, parent_run, parent_digest, old_key):
    if not re.fullmatch(r"[a-f0-9]{40}",new_source):
        raise ValueError("Pin a full destination numerical commit")
    segment_path=parent/"segment.json"
    if sha(segment_path)!=parent_digest:
        raise ValueError("Original complete segment manifest differs")
    segment=read(segment_path)
    old_source=segment["numerical_source"]
    if (old_source not in OLD_SOURCES or old_source==new_source or str(segment["run_id"])!=str(parent_run)
            or segment["fingerprint"]!=old_key):
        raise ValueError("Requested source, run or fingerprint does not match an admitted old segment")
    files=segment["files_sha256"]
    for relative,digest in files.items():
        if sha(file_at(parent,relative))!=digest:
            raise ValueError("Changed parent segment artifact member: "+relative)
    journals=[f for f in files if f.startswith("out/") and f.endswith("_checkpoint.json")]
    if len(journals)!=1:
        raise ValueError("Expected a unique verified native checkpoint")
    journal=read(file_at(parent,journals[0]))
    if (journal["fingerprint"]!=old_key or fingerprint(journal["recipe"])!=old_key
            or journal["recipe"]["numerical_source_commit"]!=old_source
            or len(journal["steps"])!=segment["accepted_entries"] or not journal["steps"]):
        raise ValueError("Parent trajectory recipe or count differs from its sealed segment")
    prev_entry=None
    prev_state=None
    for i,step in enumerate(journal["steps"]):
        rec=step["record"]
        payload={k:step[k] for k in ("branch","record","parent_entry_sha256")}
        if (step["parent_entry_sha256"]!=prev_entry or fingerprint(payload)!=step["entry_sha256"]
                or not rec.get("accepted_step") or (i and rec["parent_native_state_sha256"]!=prev_state)):
            raise ValueError("Broken archived native predecessor chain")
        states=[rec["state"],rec["solver_state_before_native_polish"]]
        states+= [v["state"] for v in rec.get("step_selection",{}).get("candidate_records",[]) if v.get("native_stable")]
        for item in states:
            if Path(item["file"]).name!=item["file"] or files.get("states/"+item["file"])!=item["sha256"]:
                raise ValueError("Original field or retained candidate is not sealed by its hash")
        prev_entry,prev_state=step["entry_sha256"],rec["state"]["sha256"]
    if prev_entry!=segment["last_entry_sha256"]:
        raise ValueError("Last accepted event differs")
    original_grid=expected_metadata(journal)
    old_recipe=journal["recipe"]
    new_recipe=copy.deepcopy(old_recipe)
    old_code=old_recipe["script_sha256"]
    if not PHYSICS<=set(old_code):
        raise ValueError("Parent recipe did not identify all shell, tangent and integration sources")
    new_code={name:sha(file_at(frozen,name)) for name in sorted(set(old_code)|set(ADDED))}
    changed={name:dict(before=old_code.get(name),after=new_code[name]) for name in new_code
             if old_code.get(name)!=new_code[name]}
    if set(changed)-MAY_CHANGE or "phase_predictor" in old_recipe or old_recipe.get("compact_predictor"):
        raise ValueError("Physical numerical kernels or prior predictor selection changed")
    new_recipe.update(script_sha256=new_code,numerical_source_commit=new_source,phase_predictor=descriptor(cross))
    result=dict(schema=1,kind="explicit_native_phase_predictor_continuation",
                parent_run_id=str(parent_run),parent_segment_sha256=parent_digest,parent_journal=journals[0],
                parent_journal_sha256=files[journals[0]],prior_accepted=len(journal["steps"]),
                prior_last_entry_sha256=prev_entry,prior_last_state_sha256=prev_state,
                old_source=old_source,new_source=new_source,old_fingerprint=old_key,new_fingerprint=fingerprint(new_recipe),
                changed_script_sha256=changed,original_grid=identity(original_grid),phase_predictor=descriptor(cross))
    return result,journal


def import_prefix(parent,request_path,frozen,new_source,cross,recipe,key,grid,states):
    requested=read(request_path)
    current,journal=manifest(parent,frozen,new_source,cross,requested["parent_run_id"],
                             requested["parent_segment_sha256"],requested["old_fingerprint"])
    if current!=requested or current["new_fingerprint"]!=key or fingerprint(recipe)!=key:
        raise ValueError("Authorized transition differs from the actual new trajectory recipe")
    if identity(grid)!=current["original_grid"]:
        raise ValueError("Destination grid differs from original accepted fields")
    states.mkdir(parents=True,exist_ok=True)
    for relative,digest in read(parent/"segment.json")["files_sha256"].items():
        if relative.startswith("states/"):
            name=Path(relative)
            if len(name.parts)!=2 or name.suffix!=".npy":
                raise ValueError("Unexpected state path in prior segment")
            dest=states/name.name
            if dest.exists():
                if sha(dest)!=digest:
                    raise ValueError("Destination state hash collision")
            else:
                tmp=dest.with_suffix(".migration.tmp")
                shutil.copyfile(file_at(parent,relative),tmp)
                if sha(tmp)!=digest:
                    raise ValueError("Copied state failed its archive hash")
                tmp.replace(dest)
    doc=dict(journal, fingerprint=key,recipe=recipe,status="migrated_at_complete_native_step",
             numerical_source_transitions=[*journal.get("numerical_source_transitions",[]),current])
    return doc


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--parent",required=True,type=Path)
    p.add_argument("--frozen",required=True,type=Path)
    p.add_argument("--new-source",required=True)
    p.add_argument("--parent-run",required=True)
    p.add_argument("--parent-segment-sha256",required=True)
    p.add_argument("--old-fingerprint",required=True)
    p.add_argument("--cross-segment",choices=("refresh","secant"),required=True)
    p.add_argument("--out",required=True,type=Path)
    a=p.parse_args()
    result,_=manifest(a.parent,a.frozen,a.new_source,a.cross_segment,a.parent_run,
                      a.parent_segment_sha256,a.old_fingerprint)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
