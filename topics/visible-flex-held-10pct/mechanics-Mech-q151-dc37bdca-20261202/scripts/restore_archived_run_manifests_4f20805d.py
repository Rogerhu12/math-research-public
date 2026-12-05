"""Restore original run manifests and completed optimizer records from immutable Git commits."""
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import subprocess

def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)

def main():
    task = Path(__file__).resolve().parents[1]
    receipts = task / "results" / "source_receipts"
    catalogs = (
        ("archived_run_manifest_bodies_4f20805d.json", "q151-exact-git-manifest-recovery-v1", "run.json"),
        ("archived_completed_progress_bodies_4f20805d.json", "q151-exact-git-progress-recovery-v1", "progress.json"),
        ("archived_completed_fold_block_indexes_4f20805d.json", "q151-exact-git-fold-block-index-v1", "index.json"),
        ("archived_old_held_ritz_summaries_4f20805d.json", "q151-exact-git-held-ritz-summary-v1", "ritz_summary.json"),
        ("archived_prior_history_restorations_4f20805d.json", "q151-exact-git-history-restoration-v1", "restoration.json"),
        ("archived_prior_boundary_replay_receipts_4f20805d.json", "q151-exact-git-boundary-replay-v1", "receipt.json"),
        ("archived_prior_cache_and_closed_point_diagnostics_4f20805d.json", "q151-exact-git-superseded-cache-and-accepted-progress-v1", "prior_case_diagnostic"),
        ("archived_prior_phase_summaries_4f20805d.json", "q151-exact-git-prior-measured-phase-summaries-v1", "path_summary.json"),
    )
    records = []
    for filename, schema, member in catalogs:
        registry = receipts / filename
        if not registry.exists():
            continue
        data = json.loads(registry.read_bytes())
        if data["schema"] != schema or data["owner_session"] != "Mech-q151-4f20805d-20261202":
            raise ValueError("Different recovery schema or owner")
        for item in data["files"]:
            source = item["source_commit"] if member in ("run.json", "path_summary.json") else data["source_commit"]
            records.append((source, item, member))
    root = Path(git(task, "rev-parse", "--show-toplevel").decode().strip())
    relative = task.relative_to(root).as_posix()
    pending = defaultdict(list)
    def verify(item, member):
        name = Path(item["path"])
        matches = name.name == member
        if member == "prior_case_diagnostic":
            old_record = name.parent.name == "output" and name.name in (
                "cache_driver.json", "captured_native_replay.json", "fixed_sample_transport.json",
                "material_registration.json", "source_phase_times.json")
            closed_point = (name.name == "progress.json" and name.parent.name.startswith("cycle_")
                            and name.parent.parent.name == "points" and item["path"].startswith(
                                "results/runs/47481123765/extension-1-H020-return155-actual-iteration3-mapped-current-source/output/points/"))
            matches = old_record or closed_point
        if name.is_absolute() or ".." in name.parts or not item["path"].startswith("results/runs/") or not matches:
            raise ValueError("Out-of-scope recovery path")
        if member == "index.json" and ("/states/blocks/" not in item["path"] or "/extension-1-fold-" not in item["path"]):
            raise ValueError("Out-of-scope completed fold block index")
        if member == "ritz_summary.json" and ("/extension-1-contact-" not in item["path"] or name.parent.name != "output"):
            raise ValueError("Out-of-scope held Ritz summary")
        if member == "path_summary.json" and name.parent.name != "output":
            raise ValueError("Out-of-scope archived phase summary")
        if member == "restoration.json" and name.parent.name != "output":
            raise ValueError("Out-of-scope completed history import")
        if member == "receipt.json" and name.parent.parts[-2:] != ("output", "boundary_replay"):
            raise ValueError("Out-of-scope completed boundary replay")
        path = task/name
        if not path.exists():
            return False
        raw = path.read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if len(raw) != item["bytes"] or hashlib.sha256(raw).hexdigest() != item["sha256"] or blob != item["git_blob"]:
            raise ValueError("Existing local body differs from the archived original: " + item["path"])
        return True
    for source, item, member in records:
        if not verify(item, member):
            pending[source].append((item, member))
    restored = 0
    restored_progress = 0
    restored_indexes = 0
    restored_summaries = 0
    restored_history_records = 0
    restored_prior_diagnostics = 0
    restored_phase_summaries = 0
    for source, items in pending.items():
        if len(source) != 40 or any(c not in "0123456789abcdef" for c in source):
            raise ValueError("Invalid immutable source commit")
        probe = subprocess.run(["git", "cat-file", "-e", source+"^{commit}"], cwd=root,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if probe.returncode:
            subprocess.check_call(["git", "fetch", "--filter=blob:none", "--depth=1", "--no-tags", "origin", source], cwd=root)
        paths = [relative+"/"+item["path"] for item, _ in items]
        subprocess.check_call(["git", "restore", "--source="+source, "--worktree", "--", *paths], cwd=root)
        for item, member in items:
            if not verify(item, member):
                raise ValueError("Restoration did not produce the original body")
        restored += len(items)
        restored_progress += sum(member == "progress.json" for _, member in items)
        restored_indexes += sum(member == "index.json" for _, member in items)
        restored_summaries += sum(member == "ritz_summary.json" for _, member in items)
        restored_history_records += sum(member in ("restoration.json", "receipt.json") for _, member in items)
        restored_prior_diagnostics += sum(member == "prior_case_diagnostic" for _, member in items)
        restored_phase_summaries += sum(member == "path_summary.json" for _, member in items)
    print(json.dumps(dict(restored_original_manifest_bodies=restored - restored_progress - restored_indexes - restored_summaries - restored_history_records - restored_prior_diagnostics - restored_phase_summaries,
                          restored_prior_phase_summaries=restored_phase_summaries,
                          restored_prior_numerical_cache_and_accepted_point_records=restored_prior_diagnostics,
                          restored_original_history_import_and_boundary_replay_records=restored_history_records,
                          restored_original_held_ritz_summaries=restored_summaries,
                          restored_original_fold_block_indexes=restored_indexes,
                          restored_original_progress_bodies=restored_progress,
                          verified_registered_bodies=len(records), numerical_recomputations=0)))

if __name__ == "__main__":
    main()
