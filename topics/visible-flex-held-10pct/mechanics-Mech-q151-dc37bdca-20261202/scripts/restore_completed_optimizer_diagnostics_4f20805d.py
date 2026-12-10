"""Restore original optimizer progress and first-level contact cycle records."""
import csv
import hashlib
import json
import os
import re
from pathlib import Path
import tarfile
import tempfile
from archive_restore_diagnostics_4f20805d import record_failure
from restore_owned_source_tar_archives_from_fixed_git_4f20805d import open_archive


def restore(base, prefix="completed_original_optimizer_diagnostics_4f20805d", member_name="progress.json"):
    folder = base / "results/source_receipts"
    with (folder / (prefix + ".csv")).open() as source:
        records = {r["path"]:r for r in csv.DictReader(source)}
    with open_archive(base, prefix) as archive:
        seen = set()
        for member in archive:
            key = member.name
            path = Path(key)
            name_ok = path.name == member_name if isinstance(member_name, str) else member_name.fullmatch(path.name)
            if (key not in records or key in seen or not member.isfile() or path.is_absolute() or ".." in path.parts
                    or path.parts[:2] != ("results", "runs") or not name_ok):
                raise ValueError("Unexpected optimizer diagnostic member")
            target = base / path
            if target.parent.resolve() != base.resolve() / path.parent or target.is_symlink():
                raise ValueError("Unexpected optimizer diagnostic location")
            data = archive.extractfile(member).read()
            row = records[key]
            if len(data) != int(row["original_bytes"]) or hashlib.sha256(data).hexdigest() != row["original_sha256"]:
                raise ValueError("Original optimizer diagnostic differs: " + key)
            target.parent.mkdir(exist_ok=True, parents=True)
            if target.exists():
                if target.read_bytes() != data:
                    raise ValueError("Different local optimizer diagnostic: " + key)
            else:
                with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as f:
                    f.write(data)
                    tmp = Path(f.name)
                tmp.replace(target)
            seen.add(key)
        if seen != records.keys():
            raise ValueError("Incomplete optimizer diagnostic archive")
    return len(seen)


def main():
    import os
    if os.environ.get("CASE") in ("rules-refresh", "retain-historical-reception-source-signatures",
                                  "receive-H040-soft270-pure-JSON-from-original-532-archive",
                                  "receive-rules-R25-JSON-from-original-successful-archive",
                                  "receive-rules-R27-JSON-from-original-successful-archive",
                                  "receive-H080-soft275-original-537-failed-reader-JSON",
                                  "receive-H080-soft275-original-541-successful-reader-JSON",
                                  "preserve-H080-pressure36-original-15823038465-ZIP-bytes",
                                  "receive-rules-R28-JSON-from-original-successful-archive",
                                  "receive-rules-R34-JSON-from-original-successful-archive",
                                  "receive-H080-sync657-original-558-successful-reader-JSON",
                                  "read-H080-free50-548-saved-model-scalars-and-ordinary-decisions",
                                  "receive-H080-free50-original-570-saved-model-JSON",
                                  "receive-H080-free265-original-577-saved-force-JSON",
                                  "receive-H080-free275-original-577-saved-force-JSON",
                                  "preserve-H080-fixed-free50-original-K32-and-K36-measured-archives",
                                  "preserve-H040-soft-free270-original-pressure-512-1024-2048-sources",
                                  "preserve-H040-sync-frame-and-accepted-fixed-return105-field",
                                  "preserve-H040-return105-fine-pad-weights-and-penalty-field",
                                  "plot-six-complete-Q3-C-alpha-histories",
                                  "preserve-H060-original-pressure-directions-and-the-twelve-phase-modes",
                                  "preserve-H080-sync-M20-original-15826895782-and-signed-H0",
                                  "receive-H020-free295-original-542-successful-reader-JSON",
                                  "read-H080-free-M20-A-H0-from-preserved-sync-bytes",
                                  "preserve-H080-return310-original-1024-source-before-expiry",
                                  "preserve-H080-plus12-plus3-original-inputs",
                                  "preserve-H080-native-phase-border-and-geometry-capture"):
        print(os.environ["CASE"] + ": no numerical archive restoration requested")
        return
    from restore_registered_historical_reception_sources_page2_4f20805d import run as restore_historical_reception_sources_page2
    restore_historical_reception_sources_page2()
    from restore_registered_historical_batch_records_page3_4f20805d import run as restore_historical_batch_records_page3
    restore_historical_batch_records_page3()
    from restore_H080_soft_sync90_657_historical_semantic_pages_4f20805d import run as restore_h080_historical_semantic_pages
    restore_h080_historical_semantic_pages()
    from restore_H080_soft_sync90_657_487_semantic_pages_4f20805d import run as restore_h080_487_semantic_pages
    restore_h080_487_semantic_pages()
    from restore_H040_return105_506_semantic_records_4f20805d import run as restore_h040_506_records
    restore_h040_506_records()
    from restore_original_H080_fixed_free_native_cycle_location_4f20805d import run as restore_h080_fixed_free_native_cycle
    restore_h080_fixed_free_native_cycle()
    from restore_original_H080_soft_free_native_cycle_location_4f20805d import run as restore_h080_soft_free_native_cycle
    restore_h080_soft_free_native_cycle()
    from restore_original_H080_soft_sync_native_cycle_location_4f20805d import run as restore_h080_soft_sync_native_cycle
    restore_h080_soft_sync_native_cycle()
    from restore_original_H080_fixed_sync_native_cycle_location_4f20805d import run as restore_h080_fixed_sync_native_cycle
    restore_h080_fixed_sync_native_cycle()
    from restore_original_H060_fixed_free_native_cycle_location_4f20805d import run as restore_h060_fixed_free_native_cycle
    restore_h060_fixed_free_native_cycle()
    from restore_original_H060_fixed_sync_native_cycle_location_4f20805d import run as restore_h060_fixed_sync_native_cycle
    restore_h060_fixed_sync_native_cycle()
    from restore_original_H060_soft_free_native_cycle_location_4f20805d import run as restore_h060_soft_free_native_cycle
    restore_h060_soft_free_native_cycle()
    from restore_original_H060_soft_sync_native_cycle_location_4f20805d import run as restore_h060_soft_sync_native_cycle
    restore_h060_soft_sync_native_cycle()
    from restore_original_H040_soft_sync_native_cycle_location_4f20805d import run as restore_h040_soft_sync_native_cycle
    restore_h040_soft_sync_native_cycle()
    from restore_original_H040_fixed_free_native_cycle_location_4f20805d import run as restore_h040_fixed_free_native_cycle
    restore_h040_fixed_free_native_cycle()
    from restore_original_H020_fixed_sync_native_cycle_location_4f20805d import run as restore_h020_fixed_sync_native_cycle
    restore_h020_fixed_sync_native_cycle()
    from restore_original_H020_soft_sync_native_cycle_location_4f20805d import run as restore_h020_soft_sync_native_cycle
    restore_h020_soft_sync_native_cycle()
    from restore_original_H040_fixed_sync_native_cycle_location_4f20805d import run as restore_h040_fixed_sync_native_cycle
    restore_h040_fixed_sync_native_cycle()
    from restore_original_H020_soft_free_native_cycle_location_4f20805d import run as restore_h020_soft_free_native_cycle
    restore_h020_soft_free_native_cycle()
    from restore_original_H020_fixed_free_native_cycle_location_4f20805d import run as restore_h020_fixed_free_native_cycle
    restore_h020_fixed_free_native_cycle()
    base = Path(__file__).resolve().parents[1]
    print("Original completed optimizer diagnostics:", restore(base))
    print("Original first-level contact cycles:",
          restore(base, "contact_first_level_original_cycles_4f20805d", "cycle.json"))

    print("Original baseline records:",
          restore(base, "original_free_native_path_records_4f20805d", re.compile(r"4f20805d-(?:amplitude|cycle)-[A-Za-z0-9_.-]+(?:\.json|-readback\.csv)")))

    print("Original completed records:",
          restore(base, "completed_intermediate_solver_records_4f20805d", re.compile(r"(?:branch_details\.json|branch_summary\.json|connection\.json|current_fixed_spectrum\.json|current_soft_spectrum\.json|fold\.json|fold_search\.json|measured_profile\.json|path_segment_summary\.json|peak_source_result\.json|point\.json|point_result\.json|progress\.json|radial_equilibrium\.json|result\.json|ritz_result\.json|ritz_summary\.json|rule_pair\.json|source_result\.json|spectrum\.json)")))


if __name__ == "__main__":
    if os.environ.get("CASE") in (
            "rules-refresh",
            "inspect-owned-publication-receipts-for-required-capacity",
            "inspect-exact-historical-material-body-duplicates-for-capacity",
            "inspect-historical-note-and-run-body-capacity",
            "read-actual-H060-second-cancellation-context",
            "read-actual-H060-observed-worker-cancellation-context",
            "read-H080-sync657-actual-592-failure-context",
            "read-H080-sync657-615-reader-failure-context",
            "read-H080-sync657-615-verified-solver-error",
            "read-H040-return105-70-real-steps-predict-held-out-gradients",
            "read-H040-return105-stored-positive-block-model-on-70-steps",
            "inspect-H080-sync657-saved-652-models-and-W-step-scale",
            "read-H060-original-M28-recorded-runtime-and-frozen-source-identities"):
        print("This read-only administrative job does not consume numerical archive bodies.")
    else:
        with record_failure("completed_optimizer_diagnostics"):
            from restore_historical_complete_outputs_capacity_598_4f20805d import restore as restore_complete_outputs
            print(json.dumps(restore_complete_outputs(), sort_keys=True))
            from restore_historical_readback_outputs_capacity_39cd8ae5_4f20805d import restore as restore_readback_outputs
            print(json.dumps(restore_readback_outputs(), sort_keys=True))
            from restore_historical_readback_outputs_capacity_bbfb86ff_4f20805d import restore as restore_older_readbacks
            print(json.dumps(restore_older_readbacks(), sort_keys=True))
            from restore_historical_progress_logs_capacity_c42c15de_4f20805d import restore as restore_older_progress
            print(json.dumps(restore_older_progress(), sort_keys=True))
            main()
