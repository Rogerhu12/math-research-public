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


REFERENCE_093 = "093b3bdce9144e775fbf868f15e6754bb9cdf166"
REFERENCE_QA_DIR = "results/amplitude_c813950b/runs/46933018738/fold-H150-a30-P-F24-L12x16"
REFERENCE_QA = {
    "native_phase_and_default": ("continuation_selfcheck_093b3bdc_c813950b.json",
        "f534bb993bdf61b5fc3a28c1c19e903784a55707ac75fbcc6f34e1c94ddf59f7"),
    "strict_zero_driver": ("continuation_selfcheck_093b3bdc_strict_c813950b.json",
        "be1e16d9f249fd31e625d6e58dde495df0b711e88e787b7a0ee8a59383c81f03")}
# Common physical and algorithm bytes from both independently published 093b QA receipts.
REFERENCE_KERNEL_SHA256 = {
    "scripts/amplitude_free_spline.py": "823290e69da04d85319f8d027939eb4cfb7d656f30a33b44837a61e65b825e89",
    "scripts/amplitude_orientation.py": "0fa1f58029a984ca7b771efbb6a1e37400e783d3c26bfde196a039386f244ec2",
    "scripts/amplitude_stability.py": "028bb1ff0bc22e0d166c73f9c049ffa7d1c44c6e528bbbe4d82cc9f1bfafd561",
    "scripts/amplitude_readback.py": "2a33276fcb609e67a6e755447b47a42b07011b2f6132f3060981060f1c5f5956",
    "scripts/amplitude_native_polish.py": "9d71c178ca32331339b5e76f694840b86f522967c701083efab3df0c79c00911",
    "scripts/amplitude_native_tangent.py": "0a7f8fa526fdd4909379d47a980944b786963ae6fd185f2e0d7101d604bb1d2c",
    "scripts/amplitude_native_quadrature.py": "bb5fba2d4dcad8f8cac2ca7fc04e98ec798e17a0f8c0c225f0519663823889f5",
    "scripts/q151_geometry.py": "56834750742c1fe53230b4da86162ad7bf211415b5c2559d70cb60107de3b38d",
    "scripts/koiter.py": "a059669909425aeea84c04817e9f8cad3637bf1c87ed582dca7fe2663a49c1da",
    "scripts/q151_ritz.py": "9d46ca7605d3bedaad7f45886dca3c4fa9500a250f7b30827ad0a7c8099ccf5e",
    "scripts/phase_mechanics.py": "3cb1c1ebdf4b4d379d9861f0e9e528ec1f06f1dab817401e65086f466f3f2418",
    "scripts/run_amplitude.py": "179c8a4c02275576c44d4356d301d581d7138babb0e6b987f4fd5cec00962506",
    "scripts/amplitude_native_cycle_c813950b.py": "0488b278247e85338410697a6748c5bdcd5b43df49a2337b37af330a4ffea579",
    "scripts/amplitude_phase_predictor_c813950b.py": "a26b9b72dc8a56bd0e267d70c0c76afb3092c60e20a409844e8aca9228ea6638",
    "scripts/amplitude_strict_zero_alias_c813950b.py": "5dccc1367f31f6a8af26ff2594021320717104eebbecabd6aa9ea97a0f1962b1",
}
STRICT_UPGRADE = {"strict_zero_alias": {"before":False, "after":True}}


def upgrade_evidence(frozen):
    actual={name:sha(file_at(frozen,name)) for name in REFERENCE_KERNEL_SHA256}
    if actual!=REFERENCE_KERNEL_SHA256:
        raise ValueError("The strict-zero source transition differs from the previously tested 093b kernels")
    return dict(tested_kernel_source=REFERENCE_093,
        prior_software_checks={key:dict(path=REFERENCE_QA_DIR+"/"+name,sha256=digest)
                               for key,(name,digest) in REFERENCE_QA.items()},
        identical_kernel_sha256=actual, actual_migration_helper_sha256=sha(frozen/ADDED[1]))


def verify_reference_qa(frozen,task):
    """Require both real old-source QA documents and all 15 unchanged kernels."""
    evidence=upgrade_evidence(frozen)
    for key,(name,digest) in REFERENCE_QA.items():
        path=file_at(task,REFERENCE_QA_DIR+"/"+name)
        if sha(path)!=digest:
            raise ValueError("Original 093b software receipt changed")
        doc=read(path)
        if doc.get("status")!="passed" or doc.get("test_source_commit")!=REFERENCE_093:
            raise ValueError("Original algorithm QA was not accepted on 093b")
        entries=(["check_amplitude_zero_alias_driver_c813950b.py"] if key=="strict_zero_driver" else
                 ["check_amplitude_phase_predictor_c813950b.py","check_amplitude_native_cycle_c813950b.py"])
        for entry in entries:
            row,=[r for r in doc["checks"] if r["entrypoint"]==entry]
            if row["exit_code"]!=0 or row.get("passed") is not True or row["entrypoint_sha256"]!=sha(frozen/"scripts"/entry):
                raise ValueError("Failed or changed original test entrypoint: "+entry)
        if any(doc["script_sha256"].get(Path(k).name)!=h for k,h in evidence["identical_kernel_sha256"].items()):
            raise ValueError("Previously tested algorithm bytes differ from active solver")
    return evidence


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


def manifest(parent, frozen, new_source, cross, parent_run, parent_digest, old_key, *, enable_strict_zero=False):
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
    additions=set(ADDED)
    allowed=set(MAY_CHANGE)
    if not isinstance(enable_strict_zero,bool):
        raise ValueError("The strict-zero transition flag must be boolean")
    if enable_strict_zero:
        if (old_source!="acc8b37ef68a63144b8880ae27609d954f0f36a9" or old_recipe.get("strict_zero_alias",False) is not False
                or "scripts/amplitude_strict_zero_alias_c813950b.py" in old_code or new_source==REFERENCE_093):
            raise ValueError("Only an explicitly requested old-acc8 false-to-true strict-zero handoff is admitted")
        proof=upgrade_evidence(frozen)
        additions.add("scripts/amplitude_strict_zero_alias_c813950b.py")
        allowed.add("scripts/amplitude_strict_zero_alias_c813950b.py")
        new_recipe["strict_zero_alias"]=True
    new_code={name:sha(file_at(frozen,name)) for name in sorted(set(old_code)|additions)}
    changed={name:dict(before=old_code.get(name),after=new_code[name]) for name in new_code
             if old_code.get(name)!=new_code[name]}
    if set(changed)-allowed or "phase_predictor" in old_recipe or old_recipe.get("compact_predictor"):
        raise ValueError("Physical numerical kernels or prior predictor selection changed")
    new_recipe.update(script_sha256=new_code,numerical_source_commit=new_source,phase_predictor=descriptor(cross))
    result=dict(schema=1,kind="explicit_native_phase_predictor_continuation",
                parent_run_id=str(parent_run),parent_segment_sha256=parent_digest,parent_journal=journals[0],
                parent_journal_sha256=files[journals[0]],prior_accepted=len(journal["steps"]),
                prior_last_entry_sha256=prev_entry,prior_last_state_sha256=prev_state,
                old_source=old_source,new_source=new_source,old_fingerprint=old_key,new_fingerprint=fingerprint(new_recipe),
                changed_script_sha256=changed,original_grid=identity(original_grid),phase_predictor=descriptor(cross))
    if enable_strict_zero:
        result.update(schema=2,algorithmic_changes=copy.deepcopy(STRICT_UPGRADE),reference_qa=proof)
    return result,journal


def import_prefix(parent,request_path,frozen,new_source,cross,recipe,key,grid,states):
    requested=read(request_path)
    upgrade=requested.get("schema")==2
    if upgrade and requested.get("algorithmic_changes")!=STRICT_UPGRADE:
        raise ValueError("Unapproved change to the archived solver algorithm")
    current,journal=manifest(parent,frozen,new_source,cross,requested["parent_run_id"],
                             requested["parent_segment_sha256"],requested["old_fingerprint"],enable_strict_zero=upgrade)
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
    p.add_argument("--enable-strict-zero-alias",action="store_true")
    p.add_argument("--qa-project",type=Path,help="Project checkout containing the two original 093b QA receipts")
    a=p.parse_args()
    if a.enable_strict_zero_alias:
        verify_reference_qa(a.frozen,a.qa_project or a.frozen)
    result,_=manifest(a.parent,a.frozen,a.new_source,a.cross_segment,a.parent_run,
                      a.parent_segment_sha256,a.old_fingerprint,enable_strict_zero=a.enable_strict_zero_alias)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
