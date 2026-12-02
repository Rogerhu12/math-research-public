"""Exercise sealed-segment publication contracts with synthetic scalar records.

No shell solve, coefficient array parsing, or physical acceptance is performed.
The byte fixtures deliberately test file integrity independently of NPY decoding.
"""
import argparse
import copy
import datetime
import hashlib
import json
from pathlib import Path
import sys
import tempfile

import amplitude_ci_receipt as publisher
import check_amplitude_serial_source_epochs_c813950b as fixture


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def put(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")


def contents(root):
    return {str(p.relative_to(root)): p.read_bytes()
            for p in root.rglob("*") if p.is_file()}


def make(root, schema, inherited=False):
    out, states = root / "out", root / "states"
    out.mkdir(parents=True)
    states.mkdir()
    old = dict(numerical_source_commit=fixture.OLD,
               script_sha256={"curve.py": fixture.digest("old")})
    new = dict(numerical_source_commit=fixture.NEW,
               script_sha256={"curve.py": fixture.digest("new")})
    steps = fixture.entries()[:2 if schema == 1 else 3]
    previous = None
    for i, row in enumerate(steps):
        row["record"]["state"]["file"] = f"scalar-byte-fixture-{i}.npy"
        (states / row["record"]["state"]["file"]).write_bytes(f"synthetic state {i}".encode())
        row["parent_entry_sha256"] = previous
        row["entry_sha256"] = fixture.stamp({k: row[k] for k in
                                               ("branch", "record", "parent_entry_sha256")})
        previous = row["entry_sha256"]
    transitions = []
    if schema == 2:
        transition = dict(kind="explicit_native_phase_predictor_continuation", prior_accepted=2,
                          old_source=fixture.OLD, new_source=fixture.NEW,
                          old_fingerprint=fixture.stamp(old), new_fingerprint=fixture.stamp(new),
                          prior_last_entry_sha256=steps[1]["entry_sha256"],
                          prior_last_state_sha256=steps[1]["record"]["state"]["sha256"],
                          parent_run_id=fixture.OLD_RUN,
                          parent_segment_sha256=fixture.digest("parent segment"),
                          parent_journal_sha256=fixture.digest("parent journal"),
                          changed_script_sha256={"curve.py": {"before": fixture.digest("old"),
                                                                "after": fixture.digest("new")}})
        transitions.append(transition)
        put(root / "phase_migration.json", transition)
        (root / "quadrature").mkdir()
        archive = root / "quadrature" / "native_axes.npz"
        archive.write_bytes(b"synthetic quadrature byte witness")
        grid = dict(integration_sha256=fixture.digest("positive axes"),
                    peak_rule_sha256=fixture.digest("peak axes"))
        put(root / "quadrature" / "native_axes.json",
            dict(npz_sha256=sha(archive.read_bytes()), native_quadrature=grid))
    recipe = old if schema == 1 else new
    fixture.write_input(out, recipe, steps, transitions)
    files = {name: sha(raw) for name, raw in contents(root).items()}
    segment = dict(schema=schema, run_id=fixture.NEW_RUN, workflow_commit="c" * 40,
                   numerical_source=recipe["numerical_source_commit"], fingerprint=fixture.stamp(recipe),
                   settings=dict(case=fixture.CASE, level=fixture.LEVEL),
                   accepted_entries=len(steps), last_entry_sha256=steps[-1]["entry_sha256"],
                   files_sha256=files)
    if schema == 2:
        segment["grid_witness"] = dict(npz_sha256=files["quadrature/native_axes.npz"], **grid)
        if not inherited:
            segment["phase_migration_sha256"] = files["phase_migration.json"]
    put(root / "segment.json", segment)
    return segment


def publish(root, dest):
    return publisher.stage_sealed_cycle(root / "out", root / "states", dest,
                                        fixture.CASE, fixture.LEVEL, fixture.NEW_RUN, "c" * 40,
                                        f"serial-{fixture.CASE}-{fixture.LEVEL}-{fixture.NEW_RUN}")


def require_rejection(root, dest):
    try:
        publish(root, dest)
    except ValueError:
        return
    raise AssertionError("Changed or inconsistent sealed member was accepted")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    checks = {}
    with tempfile.TemporaryDirectory(prefix="q151-sealed-publication-check-") as directory:
        temporary = Path(directory)
        for name, schema, inherited in (("schema1", 1, False), ("schema2_transition", 2, False),
                                         ("schema2_inherited_transition", 2, True)):
            root, dest = temporary / name, temporary / (name + "-published")
            segment = make(root, schema, inherited)
            before = contents(root)
            metadata, derived = publish(root, dest)
            assert contents(root) == before, "Publication changed the sealed bundle"
            assert (dest / "segment.json").read_bytes() == before["segment.json"]
            assert metadata["sealed_members_verified"] == len(segment["files_sha256"])
            table = json.loads((dest / "post_seal" / "serial_native_accepted_small.json").read_bytes())
            assert table["accepted_steps"] == segment["accepted_entries"]
            assert all(sha((dest / name).read_bytes()) == digest for name, digest in derived.items())
            checks[name + "_preserves_seal_and_complete_scalar_rows"] = True
        root = temporary / "tampered_state"
        make(root, 1)
        next((root / "states").glob("*.npy")).write_bytes(b"changed")
        require_rejection(root, temporary / "tampered-state-published")
        checks["changed_sealed_state_rejected"] = True
        root = temporary / "extra_file"
        make(root, 2)
        put(root / "out" / "unsealed.json", {})
        require_rejection(root, temporary / "extra-file-published")
        checks["extra_unsealed_member_rejected"] = True
        root = temporary / "wrong_epoch"
        segment = make(root, 2, True)
        transition = json.loads((root / "phase_migration.json").read_bytes())
        transition["new_source"] = "d" * 40
        put(root / "phase_migration.json", transition)
        segment["files_sha256"]["phase_migration.json"] = sha((root / "phase_migration.json").read_bytes())
        put(root / "segment.json", segment)
        require_rejection(root, temporary / "wrong-epoch-published")
        checks["resigned_epoch_inconsistent_with_journal_rejected"] = True
        root = temporary / "wrong_grid"
        segment = make(root, 2)
        segment["grid_witness"]["integration_sha256"] = fixture.digest("different axes")
        put(root / "segment.json", segment)
        require_rejection(root, temporary / "wrong-grid-published")
        checks["grid_identity_inconsistent_with_certificate_rejected"] = True
    result = dict(status="passed", at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  scope="sealed native-cycle publication contracts; synthetic scalar/byte fixtures",
                  checks=checks, publisher_sha256=sha(Path(publisher.__file__).read_bytes()),
                  check_sha256=sha(Path(__file__).read_bytes()), python=sys.version.split()[0],
                  shell_models_constructed=0, coefficient_arrays_parsed=0, new_physical_solves=0)
    if args.out:
        put(args.out, result)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
