"""Recover the two actually observed material-slip readbacks from the signed L1 archive.

This is fixed-field integration only. No equilibrium is re-solved.
"""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile
import time
import sys

from contact_archive_audit_4f20805d import recover, require, sha
from contact_run_4f20805d import run, write_json

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ORIGINAL_RECEIPT_BLOB = "f3ea4591db420bf8659456861c8d251a131654c3"


def git_blob(path):
    raw = path.read_bytes()
    return hashlib.sha1(("blob %d\0" % len(raw)).encode() + raw).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--grid-dir", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--archive-dir", type=Path)
    p.add_argument("--budget-minutes", type=float, default=300.)
    a = p.parse_args()
    require(a.budget_minutes > 0, "Positive time budget required")
    a.mode = "material"
    a.source_run = "46921753317"
    a.source_attempt = "1"
    a.source_case = "contact-h060-compliant-free-L1"
    a.source_commit = "2dbfd5ae0002e0ccff069ff78026f31084988ea0"
    a.artifact_id = 15629495708
    a.zip_sha = "16dc02d33494b58aee9f81233a3283c7df437eb00ebff7862eabd74dded02e7a"
    original = BASE/"results/runs"/a.source_run/("extension-1-"+a.source_case)/"run.json"
    require(git_blob(original) == ORIGINAL_RECEIPT_BLOB, "Original receipt Git blob differs")
    a.source_receipt_sha = sha(original)
    a.out.mkdir(parents=True, exist_ok=True)
    receipt = a.out/"material_archive_audit.json"
    worker = HERE/"contact_material_phase_4f20805d.py"
    summary = HERE/"contact_material_phase_summary_4f20805d.py"
    audit = dict(schema="q151-material-archive-recovery-v1", stage="recover",
        status="in_progress", readback_only=True,
        source_code_sha256={f.name:sha(f) for f in
            (Path(__file__), worker, summary, HERE/"contact_archive_audit_4f20805d.py",
             HERE/"contact_run_4f20805d.py")},
        original_receipt_git_blob=ORIGINAL_RECEIPT_BLOB)
    write_json(receipt, audit)
    deadline = time.monotonic()+60*a.budget_minutes
    try:
        with tempfile.TemporaryDirectory(prefix="q151-material-recovery-") as tmp:
            doc, states, cycle, count, prior, frozen = recover(a, Path(tmp), audit)
            require(doc["parameters"]["gap"] == "compliant" and
                    doc["parameters"]["end"] == "free" and doc["parameters"]["h"] == .6,
                    "Incorrect physical source")
            common = [sys.executable, worker, "--cache", a.cache, "--grid-dir", a.grid_dir,
                      "--cycle", cycle, "--states", states, "--frozen-free-shell", frozen,
                      "--release-indices", "1,3", "--order", "4"]
            configurations = [
                ("uniform", a.out/"independent_nr16_nr32.json",
                 ["--nr", "16", "--nt", "128", "--contact-radial", "12",
                  "--contact-angular", "384", "--levels", "2", "--halfwidths-deg", "2,1,.5,.25"]),
                ("source-spans", a.out/"full_source_G4_u128.json",
                 ["--nr", "8", "--nt", "128", "--contact-radial", "8",
                  "--contact-angular", "384", "--levels", "1", "--halfwidths-deg", ".5,.25",
                  "--source-knots"])
            ]
            audit["requests"] = []
            for label, output, args in configurations:
                audit.update(stage=label)
                audit["requests"].append(dict(label=label, script_sha256=sha(worker),
                    arguments=list(map(str, common[2:]+args+["--out", output]))))
                write_json(receipt, audit)
                run(common+args+["--out", output], deadline)
                require(output.is_file(), "No complete fixed-field readback output")
                doc = json.loads(output.read_bytes())
                expected = 2 if label == "uniform" else 1
                require(len(doc["levels"]) == expected and len(doc["states"]) == 2,
                        "Incomplete readback levels or selected states")
            audit.update(stage="summary")
            write_json(receipt, audit)
            run([sys.executable, summary,
                 "--uniform", configurations[0][1], "--source", configurations[1][1],
                 "--observed", BASE/"results/material_phase_observed_4f20805d.json",
                 "--phase-reference", BASE/"results/runs/46709564962/phase-fine/phase_summary_n512_g4.json",
                 "--out", a.out/"material_phase_summary.json",
                 "--csv", a.out/"material_phase_summary.csv"], deadline)
            audit.update(stage="done", status="completed",
                outputs_sha256={f.name:sha(f) for f in a.out.iterdir()
                    if f.is_file() and f != receipt},
                engineering_release_endpoint_accepted=False,
                complete_hand_cycle_accepted=False)
    except Exception as exc:
        audit.update(status="incomplete", diagnostic=str(exc))
        raise
    finally:
        write_json(receipt, audit)


if __name__ == "__main__":
    main()
