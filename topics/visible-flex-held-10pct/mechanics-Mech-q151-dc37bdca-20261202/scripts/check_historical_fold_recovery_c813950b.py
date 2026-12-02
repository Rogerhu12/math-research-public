"""Check historical checkpoint recovery against the 13 pinned coarse-30 worker files."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import zipfile

import amplitude_fold_log_checkpoint_c813950b as backup
import restore_historical_fold_sections_c813950b as restore


LABEL = "fold-H150-a30-P-F24-L12x16"
JOB = 143646939362
SNAPSHOT = "09858fe74f8e663d63d8a52127dfb92639f045c5"


def check(args):
    spec = json.loads(restore.DEFAULT.read_text())
    case = next(row for row in spec["cases"] if row["label"] == LABEL)
    if (spec["snapshot_commit"] != SNAPSHOT or case["job_id"] != JOB
            or case["expected_seeds"] != 3 or case["expected_sections"] != 10):
        raise ValueError("unexpected recovery fixture")
    original = restore.ROOT / "results" / "amplitude_c813950b" / "runs" / backup.RUN / LABEL
    if (restore.digest(args.existing_output / "seed_from_A.json") != case["seed_sha256"]
            or restore.digest(original / "sections.json") != case["sections_sha256"]):
        raise ValueError("the active worker and frozen snapshot have different original physical seeds")
    current, _ = backup.loads_file(args.existing_output / "sections.json")
    frozen, _ = backup.loads_file(original / "sections.json")
    if (str(current["run"]) != backup.RUN or current["source"] != backup.SOURCE
            or current["seed_sha256"] != case["seed_sha256"]
            or current["sections"][:10] != frozen["sections"]
            or current["mesh"] != frozen["mesh"] or current["alpha_deg"] != 30):
        raise ValueError("the active worker lacks the exact ten historical sections")
    declared = backup.declared(original, LABEL)
    if len(declared) != 13:
        raise ValueError("expected exactly three full-amplitude branch seeds and ten native sections")
    fd = os.open(args.existing_states, os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW)
    try:
        raw = {name: backup.read_state(fd, name, hs, count)
               for name, (hs, count) in declared.items()}
    finally:
        os.close(fd)
    with tempfile.TemporaryDirectory(prefix="q151-13-fields-") as temp:
        base = Path(temp)
        path = base / "test.zip"
        mock = base / "synthetic-job-local.log"
        # Only these original numerical files enter the temporary test payload.
        # All outputs outside this private directory contain only small metadata.
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive, mock.open("xt") as stream:
            for name, (_, count) in sorted(declared.items()):
                archive.writestr("states/" + name, raw[name])
                stream.write("2026-12-02T21:00:00.000Z " + backup.encoded_line(LABEL, raw[name], count) + "\n")
            stream.write(backup.MARK + json.dumps(dict(run=backup.RUN, label=LABEL, sha256="0"*64)) + "\n")
        outcomes = []
        for i in range(2):
            out = base / ("replay-%d" % i)
            opts = SimpleNamespace(parameters=restore.DEFAULT, historical_engineering_root=restore.ROOT,
                                   label=LABEL, job_id=JOB, out=out,
                                   artifact=path if i == 0 else None, job_log=mock if i == 1 else None)
            report = restore.complete(opts)
            if (report["fields_verified"] != 13 or report["entry"] != case["entry"]
                    or any((out/"states"/name).read_bytes() != raw[name] for name in raw)):
                raise ValueError("one recovery path failed the all-field bytewise comparison")
            outcomes.append(report["input_kind"])
    list_hash = hashlib.sha256("\n".join(name+":"+declared[name][0] for name in sorted(raw)).encode()).hexdigest()
    return dict(status="passed", fixture="three actual branch seeds and ten actual native coarse-30 sections",
                source_run=backup.RUN, source_job=JOB, snapshot_commit=SNAPSHOT,
                tested_paths=outcomes, byte_identical_fields_per_path=len(raw),
                state_name_and_digest_list_sha256=list_hash, selected_entry=case["entry"],
                receipt_sha256=case["sections_sha256"], backup_helper_sha256=restore.HELPER,
                recovery_helper_sha256=restore.digest(Path(restore.__file__)),
                test_sha256=restore.digest(Path(__file__)), real_job_logs_read=0, equilibrium_solves=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--existing-output", type=Path, required=True)
    parser.add_argument("--existing-states", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        value = check(args)
    except Exception as error:
        value = dict(status="failed", error_type=type(error).__name__, real_job_logs_read=0)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.out.with_suffix(".writing")
    tmp.write_text(json.dumps(value, indent=2) + "\n")
    tmp.replace(args.out)
    print(json.dumps(dict(status=value["status"], real_job_logs_read=0)))
    raise SystemExit(0 if value["status"] == "passed" else 1)
