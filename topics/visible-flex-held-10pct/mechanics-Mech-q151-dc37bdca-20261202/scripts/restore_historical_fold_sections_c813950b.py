"""Rebuild one original fold checkpoint directory without printing coefficient payloads."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
import zipfile

import amplitude_fold_log_checkpoint_c813950b as backup


ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "parameters" / "amplitude_fold_recovery_snapshot_c813950b.json"
HELPER = "2cef677066f8b17db5305c2592bac431f36b92eb9202426dffc92a4ade02f32a"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def selected_lines(stream, label, hashes):
    # A pinned snapshot may precede the last heartbeat. Other hashes are
    # ignored, and no encoded text is forwarded to stdout or an exception.
    for line in stream:
        _, mark, payload = line.partition(backup.MARK)
        if not mark or len(payload) > 29000:
            continue
        try:
            record = json.loads(payload)
        except (ValueError, TypeError):
            continue
        if (isinstance(record, dict) and record.get("run") == backup.RUN
                and record.get("label") == label and record.get("sha256") in hashes):
            yield line


def artifact_states(path, refs, output):
    with zipfile.ZipFile(path) as archive:
        entries = {}
        for entry in archive.infolist():
            name = Path(entry.filename).name
            if entry.is_dir() or name not in refs:
                continue
            if name in entries or entry.file_size > backup.LIMIT:
                raise ValueError("ambiguous or oversized artifact coefficient")
            entries[name] = entry
        if set(entries) != set(refs):
            raise ValueError("artifact lacks coefficients declared in the pinned snapshot")
        for name, (hs, count) in refs.items():
            raw = archive.read(entries[name])
            if backup.sha(raw) != hs:
                raise ValueError("artifact coefficient digest differs from the numerical receipt")
            backup.validate_npy(raw, count)
            with (output / name).open("xb") as stream:
                stream.write(raw)


def complete(args):
    spec = json.loads(args.parameters.read_text())
    if (spec["schema"] != 1 or spec["repository"] != backup.REPOSITORY
            or str(spec["source_run"]) != backup.RUN or spec["numerical_source"] != backup.SOURCE
            or spec["backup_helper_sha256"] != HELPER or digest(Path(backup.__file__)) != HELPER):
        raise ValueError("unsupported checkpoint manifest or backup implementation")
    matches = [row for row in spec["cases"] if row["label"] == args.label]
    if len(matches) != 1 or not backup.LABEL.fullmatch(args.label):
        raise ValueError("one identified original job is required")
    case = matches[0]
    if case["job_id"] != args.job_id:
        raise ValueError("the supplied Actions job does not match the pinned physical case")
    base = args.historical_engineering_root / "results" / "amplitude_c813950b"
    source = base / "runs" / backup.RUN / args.label
    status = base / "status" / (args.label + ".json")
    if digest(status) != case["status_sha256"]:
        raise ValueError("read status and documents from the specified frozen historical commit")
    receipt = json.loads(status.read_text())
    if (receipt["coefficient_log_backup"]["status"] != "verified_incremental_backup_completed"
            or receipt["coefficient_log_backup"]["tested_helper_sha256"] != HELPER
            or str(receipt["run_id"]) != backup.RUN or receipt["label"] != args.label):
        raise ValueError("the snapshot lacks a completed backup receipt for this job")
    for name, field in (("seed_from_A.json", "seed_sha256"), ("sections.json", "sections_sha256")):
        if digest(source / name) != case[field] or receipt["hashes"][name] != case[field]:
            raise ValueError("checkpoint receipt digest differs")
    refs = backup.declared(source, args.label)
    rows = json.loads((source / "sections.json").read_text())["sections"]
    seeds = json.loads((source / "seed_from_A.json").read_text())["records"]
    selected = case["entry"]
    entry = [row for row in rows if row["state"]["sha256"] == selected["state_sha256"]
             and row["C_mm"] == selected["C_mm"] and row["h_mm"] == selected["h_mm"]]
    if (len(rows) != case["expected_sections"] or len(seeds) != case["expected_seeds"]
            or len(refs) != len(rows) + len(seeds) or not entry or not (selected["C_mm"]>0 and selected["h_mm"]>0)):
        raise ValueError("the entry and field inventory do not match the authoritative snapshot")
    if any(not row["native_stationarity_pass"] or row["energy_and_tangent"]!="original_span"
           or not row["section_inertia"].get("full_inertia_checked") or row["section_inertia"]["negative"]
           or row["section_inertia"]["near_zero"] for row in entry):
        raise ValueError("the chosen start lacks a fully positive archived native section")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    if args.out.exists():
        raise FileExistsError("choose a fresh output directory; the existing checkpoint is preserved")
    with tempfile.TemporaryDirectory(prefix="q151-fold-recovery-", dir=args.out.parent) as workspace:
        prepared = Path(workspace) / "prepared"
        physical = prepared / "states"
        data = prepared / "output"
        physical.mkdir(parents=True)
        data.mkdir()
        for name in ("seed_from_A.json", "sections.json"):
            shutil.copyfile(source / name, data / name)
        if args.artifact:
            artifact_states(args.artifact, refs, physical)
            input_kind, input_sha = "historical_artifact_zip", digest(args.artifact)
        else:
            hashes = {hs for hs,count in refs.values()}
            with args.job_log.open("rt", encoding="utf-8", errors="replace") as stream:
                restored = backup.decode(selected_lines(stream, args.label, hashes), data, physical, args.label)
            if restored["missing"]:
                raise ValueError("historical job log lacks one or more pinned coefficient digests")
            input_kind, input_sha = "single_job_log", digest(args.job_log)
        fd = os.open(physical, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            for name,(hs,count) in refs.items():
                backup.read_state(fd,name,hs,count)
        finally:
            os.close(fd)
        audit = dict(status="recovered_all_declared_original_fields",label=args.label,
                     run=backup.RUN,job_id=case["job_id"],snapshot_commit=spec["snapshot_commit"],
                     original_numerical_source=backup.SOURCE,parameters_sha256=digest(args.parameters),
                     seed_sha256=case["seed_sha256"],sections_sha256=case["sections_sha256"],
                     fields_verified=len(refs),entry=selected,input_kind=input_kind,input_sha256=input_sha,
                     decoder_sha256=HELPER,recovery_source_sha256=digest(Path(__file__)))
        (prepared / "resume_inputs.json").write_text(json.dumps(audit, indent=2)+"\n")
        prepared.rename(args.out)
    return audit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameters",type=Path,default=DEFAULT)
    parser.add_argument("--historical-engineering-root",type=Path,required=True)
    parser.add_argument("--label",required=True)
    parser.add_argument("--job-id",type=int,required=True)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--artifact",type=Path)
    source.add_argument("--job-log",type=Path,help="raw text of this exact job, read only inside the recovery worker")
    parser.add_argument("--out",type=Path,required=True)
    print(json.dumps(complete(parser.parse_args()),indent=2))
