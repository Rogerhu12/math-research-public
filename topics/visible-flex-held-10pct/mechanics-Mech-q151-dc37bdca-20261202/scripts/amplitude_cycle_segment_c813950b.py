"""Verify and package complete-step native cycle segments across Actions workers."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import sys


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def files(root):
    items=sorted((root/"out").glob("*.json"))+sorted((root/"states").glob("*.npy"))
    items += sorted((root/"quadrature").glob("*"))
    if (root/"phase_migration.json").is_file():
        items.append(root/"phase_migration.json")
    return {str(p.relative_to(root)):sha(p) for p in items if p.is_file()}


def settings():
    options=json.loads(os.environ.get("CYCLE_OPTIONS") or "{}")
    allowed={"windows","min_step","refine_jump_fraction","peak_search","parameters","strict_zero_alias","phase_tangent"}
    if not isinstance(options,dict) or not set(options)<=allowed:
        raise ValueError("Unknown cycle request option")
    case,level=os.environ["CYCLE_CASE"],os.environ["CYCLE_LEVEL"]
    if not all(re.fullmatch(r"[A-Za-z0-9._-]+",s) for s in (case,level)):
        raise ValueError("Invalid case or mesh ID")
    step=float(os.environ["CYCLE_STEP"]);low=float(options.get("min_step",.46875))
    windows=options.get("windows",[])
    if not math.isfinite(step) or not (0<low<=step<=180):
        raise ValueError("Invalid angular increments")
    if not isinstance(windows,list) or any(not isinstance(w,list) or len(w)!=3 or
            not (0<=float(w[0])<float(w[1])<=180 and 0<float(w[2])<=step) for w in windows):
        raise ValueError("Invalid angular refinement windows")
    par=options.get("parameters","amplitude_batch_c813950b.json")
    if not re.fullmatch(r"[A-Za-z0-9_-]+\.json",par):
        raise ValueError("Invalid parameter basename")
    peak=options.get("peak_search",False);jump=options.get("refine_jump_fraction")
    if not isinstance(peak,bool) or (jump is not None and (not math.isfinite(jump) or jump<=0)):
        raise ValueError("Invalid peak or jump setting")
    strict=options.get("strict_zero_alias",False)
    if not isinstance(strict,bool):
        raise ValueError("strict_zero_alias must be boolean")
    result=dict(case=case,level=level,step=step,windows=windows,min_step=low,
                peak_search=peak,refine_jump_fraction=jump,parameters=par)
    if strict:
        result["strict_zero_alias"]=True
    mode=options.get("phase_tangent")
    if mode is not None:
        if mode not in ("refresh","secant"):
            raise ValueError("phase_tangent must be refresh or secant")
        result["phase_tangent"]=mode
    return result


def previous_settings(cfg, transition):
    if not transition:
        return cfg
    fixed={key:value for key,value in cfg.items() if key!="phase_tangent"}
    if transition.get("schema")==2:
        expected={"strict_zero_alias":{"before":False,"after":True}}
        if (transition.get("algorithmic_changes")!=expected or fixed.get("strict_zero_alias") is not True
                or transition.get("old_source")!="acc8b37ef68a63144b8880ae27609d954f0f36a9"):
            raise ValueError("Unexpected phase migration algorithm or prior source")
        del fixed["strict_zero_alias"]
    elif transition.get("schema")!=1 or transition.get("algorithmic_changes"):
        raise ValueError("Unknown algorithmic change in the reviewed phase migration")
    return fixed


def prepare(root):
    cfg=settings();parent=os.environ.get("RESUME_ID","").strip();requested=os.environ.get("SOURCE_REF","").strip()
    for name in ("out","states"):
        (root/name).mkdir(parents=True,exist_ok=True)
    previous=None
    transition=None
    reqfile=os.environ.get("Q151_LAUNCH_PARAMETER_PATH")
    req=json.loads(Path(reqfile).read_text()) if reqfile else {}
    step_budget=req.get("max_new_steps_per_segment",10)
    if type(step_budget) is not int or step_budget<1:
        raise ValueError("max_new_steps_per_segment must be a positive integer")
    transition_file=req.get("phase_migration_path")
    transition_hash=req.get("phase_migration_sha256")
    if transition_file or transition_hash:
        if not (parent and requested and cfg.get("phase_tangent") and transition_file and transition_hash):
            raise ValueError("A source migration requires an explicitly pinned parent, new source and predictor")
        task=Path(os.environ["TASK"]).resolve()
        manifest=(task/transition_file).resolve()
        if (not manifest.is_relative_to(task/"parameters") and not manifest.is_relative_to(task/"results")) or manifest.suffix!=".json":
            raise ValueError("Invalid phase migration manifest location")
        if sha(manifest)!=transition_hash:
            raise ValueError("Requested phase migration manifest differs")
        transition=json.loads(manifest.read_text())
    if parent:
        if not parent.isdigit():
            raise ValueError("Invalid previous run ID")
        previous=json.loads((root/"segment.json").read_text())
        expected_cfg=previous_settings(cfg,transition)
        if (str(previous["run_id"])!=parent or previous["settings"]!=expected_cfg or
                files(root)!=previous["files_sha256"] or not previous.get("fingerprint")):
            raise ValueError("Prior artifact identity, settings, or file hashes differ")
        if transition:
            if (transition["kind"]!="explicit_native_phase_predictor_continuation" or transition["parent_run_id"]!=parent
                    or transition["parent_segment_sha256"]!=sha(root/"segment.json")
                    or transition["old_fingerprint"]!=previous["fingerprint"]
                    or transition["old_source"]!=previous["numerical_source"] or transition["new_source"]!=requested
                    or transition["prior_accepted"]!=previous["accepted_entries"]
                    or transition["prior_last_entry_sha256"]!=previous["last_entry_sha256"]
                    or transition["phase_predictor"]["cross_segment"]!=cfg["phase_tangent"]):
                raise ValueError("Reviewed source migration does not match the sealed parent")
            archive=root.parent/"phase-parent"
            if archive.exists():
                raise ValueError("A migrated segment needs a separate, empty worker directory")
            root.rename(archive)
            (root/"out").mkdir(parents=True);(root/"states").mkdir()
            if (archive/"quadrature").is_dir():
                shutil.copytree(archive/"quadrature",root/"quadrature")
            if reqfile:
                shutil.copyfile(reqfile,root/"launch_request.json")
            shutil.copyfile(manifest,root/"phase_migration.json")
        elif requested and requested!=previous["numerical_source"]:
            raise ValueError("Continuation requested a different numerical revision")
    source=requested if transition else (previous["numerical_source"] if previous else requested or os.environ["GITHUB_SHA"])
    if not re.fullmatch(r"[a-f0-9]{40}",source):
        raise ValueError("Use a full numerical source commit")
    job=dict(settings=cfg,numerical_source=source,parent_run_id=parent or None,
             parent_fingerprint=previous["fingerprint"] if previous else None,
             prior_accepted=previous["accepted_entries"] if previous else 0)
    if "max_new_steps_per_segment" in req:
        job["max_new_steps_per_segment"]=step_budget
    if transition:
        job.update(phase_migration_sha256=transition_hash,
                   destination_fingerprint=transition["new_fingerprint"],parent_segment_sha256=transition["parent_segment_sha256"])
    (root.parent/"segment_request.json").write_text(json.dumps(job,indent=2)+"\n")
    if os.environ.get("GITHUB_ENV"):
        with open(os.environ["GITHUB_ENV"],"a") as dest:
            dest.write("CYCLE_SOURCE="+source+"\n")


def command(root,frozen,cache):
    info=json.loads((root.parent/"segment_request.json").read_text());cfg=info["settings"]
    result=[str(frozen/"scripts"/"amplitude_native_cycle_c813950b.py"),"--cache",str(cache),
        "--parameters",str(frozen/"parameters"/cfg["parameters"]),"--case",cfg["case"],"--level",cfg["level"],
        "--out",str(root/"out"),"--states",str(root/"states"),"--step",str(cfg["step"]),
        "--min-step",str(cfg["min_step"]),"--max-new-steps",str(info.get("max_new_steps_per_segment",10)),"--max-seconds","15000"]
    if cfg.get("strict_zero_alias"):
        result.append("--strict-zero-alias")
    if cfg["peak_search"]:
        result.append("--peak-search")
    if cfg["refine_jump_fraction"] is not None:
        result+=["--refine-jump-fraction",str(cfg["refine_jump_fraction"])]
    for w in cfg["windows"]:
        result+=["--window",*map(str,w)]
    if cfg.get("phase_tangent"):
        result+=["--phase-tangent",cfg["phase_tangent"]]
    if info.get("phase_migration_sha256"):
        result+=["--phase-parent-bundle",str(root.parent/"phase-parent"),"--phase-migration-manifest",str(root/"phase_migration.json")]
    expected=info.get("destination_fingerprint") or info.get("parent_fingerprint")
    if expected:
        result+=["--expect-fingerprint",expected]
    return result


def finish(root):
    info=json.loads((root.parent/"segment_request.json").read_text())
    journals=list((root/"out").glob("*_checkpoint.json"))
    if len(journals)!=1:
        raise ValueError("Expected one resumable native trajectory")
    data=json.loads(journals[0].read_text())
    expected=info.get("destination_fingerprint") or info.get("parent_fingerprint")
    if expected and expected!=data["fingerprint"]:
        raise ValueError("Continuation created a different trajectory")
    if info.get("phase_migration_sha256"):
        transition=json.loads((root/"phase_migration.json").read_text())
        lineage=data.get("numerical_source_transitions",[])
        if not lineage or lineage[-1]!=transition or sha(root/"phase_migration.json")!=info["phase_migration_sha256"]:
            raise ValueError("Saved source transition or lineage differs")
    count=len(data["steps"]);prev=None
    for row in data["steps"]:
        rec=row["record"]
        payload={k:row[k] for k in ("branch","record","parent_entry_sha256")}
        raw=json.dumps(payload,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
        checksum=hashlib.sha256(raw).hexdigest()
        if prev!=row["parent_entry_sha256"] or checksum!=row["entry_sha256"]:
            raise ValueError("Broken accepted-step metadata chain")
        for entry in (rec["state"],rec["solver_state_before_native_polish"]):
            if sha(root/"states"/entry["file"])!=entry["sha256"]:
                raise ValueError("Accepted coefficient file differs")
        prev=checksum
    if not info["prior_accepted"]<=count<=info["prior_accepted"]+10:
        raise ValueError("Segment entry count mismatch")
    from amplitude_exact_axes_bridge_c813950b import CERTIFICATE, ARCHIVE, expected_metadata, identity
    witness_dir=root/"quadrature"
    cert=json.loads((witness_dir/CERTIFICATE).read_text())
    if (sha(witness_dir/ARCHIVE)!=cert["npz_sha256"] or
            (count and identity(expected_metadata(data))!=identity(cert["native_quadrature"]))):
        raise ValueError("Completed trajectory has a different native quadrature witness")
    result=dict(grid_witness=dict(npz_sha256=cert["npz_sha256"],
                    integration_sha256=cert["native_quadrature"]["integration_sha256"],
                    peak_rule_sha256=cert["native_quadrature"]["peak_rule_sha256"]),schema=2,run_id=os.environ["GITHUB_RUN_ID"],workflow_commit=os.environ["GITHUB_SHA"],
                fingerprint=data["fingerprint"],status=data["status"],accepted_entries=count,
                accepted_this_segment=count-info["prior_accepted"],last_entry_sha256=prev,files_sha256=files(root),**info)
    temp=root/"segment.tmp";temp.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    temp.replace(root/"segment.json")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("prepare","run","finish"));p.add_argument("--root",type=Path,required=True)
    p.add_argument("--frozen",type=Path);p.add_argument("--cache",type=Path)
    a=p.parse_args()
    if a.action=="prepare":
        prepare(a.root)
    elif a.action=="finish":
        finish(a.root)
    else:
        src=json.loads((a.root.parent/"segment_request.json").read_text())["numerical_source"]
        cfg=settings()
        bridge=Path(__file__).with_name("amplitude_exact_axes_bridge_c813950b.py")
        adapter=[str(bridge),"--frozen",str(a.frozen),"--cache",str(a.cache),
                 "--parameters",str(a.frozen/"parameters"/cfg["parameters"]),
                 "--witness-dir",str(a.root/"quadrature")]
        if os.environ.get("RESUME_ID"):
            info=json.loads((a.root.parent/"segment_request.json").read_text())
            prior=a.root.parent/"phase-parent" if info.get("phase_migration_sha256") else a.root
            journal,=(prior/"out").glob("*_checkpoint.json")
            adapter.extend(("--expected-receipt",str(journal)))
        donor=os.environ.get("Q151_GRID_DONOR")
        if donor:
            adapter.extend(("--donor",donor,"--donor-sha256",os.environ["Q151_GRID_DONOR_SHA256"]))
        env=dict(os.environ,GITHUB_SHA=src,Q151_GRID_CONTROLLER_COMMIT=os.environ["GITHUB_SHA"])
        os.execve(sys.executable,[sys.executable,*adapter,"--",*command(a.root,a.frozen,a.cache)],env)
