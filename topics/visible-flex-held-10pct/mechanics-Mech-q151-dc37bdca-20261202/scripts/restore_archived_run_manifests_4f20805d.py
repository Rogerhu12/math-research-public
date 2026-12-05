"""Restore original run manifests and completed optimizer records from immutable Git commits."""
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import subprocess
from archive_restore_diagnostics_4f20805d import git_transfer, record_failure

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
        ("archived_prior_joint_half_iteration_histories_4f20805d.json", "q151-exact-git-retired-fixed-half-iterations-v1", "prior_half_iteration"),
        ("archived_free_phase_iterations_with_retained_points_4f20805d.json", "q151-exact-git-retired-free-phase-iterations-v1", "retired_free_iteration"),
        ("archived_prior_history_restorations_4f20805d.json", "q151-exact-git-history-restoration-v1", "restoration.json"),
        ("archived_prior_boundary_replay_receipts_4f20805d.json", "q151-exact-git-boundary-replay-v1", "receipt.json"),
        ("archived_prior_cache_and_closed_point_diagnostics_4f20805d.json", "q151-exact-git-superseded-cache-and-accepted-progress-v1", "prior_case_diagnostic"),
        ("archived_completed_contact_details_with_retained_summaries_4f20805d.json", "q151-exact-git-completed-contact-details-v1", "completed_contact_detail"),
        ("archived_superseded_positive_contact_spectra_4f20805d.json", "q151-exact-git-superseded-positive-contact-spectra-v1", "earlier_positive_spectrum"),
        ("archived_completed_L2_amplitude_path_summaries_4f20805d.json", "q151-exact-git-finished-L2-path-summaries-v1", "finished_L2_path_summary"),
        ("archived_retired_work_diagnostics_4f20805d.json", "q151-exact-git-retired-work-diagnostics-v1", "retired_working_check"),
        ("archived_retired_held_point_spectra_4f20805d.json", "q151-exact-git-retired-contact-spectra-v1", "retired_held_spectrum"),
        ("archived_superseded_partial_sweep_plots_4f20805d.json", "q151-exact-git-retired-prefix-render-v1", "completed_output_record"),
        ("archived_positive_amplitude_plots_and_first_33_controls_after_complete_curves_4f20805d.json", "q151-exact-git-retired-prefix-render-v1", "completed_output_record"),
        ("archived_provisional_H060_K17_render_figures_4f20805d.json", "q151-exact-git-retired-prefix-render-v1", "completed_output_record"),
        ("archived_free_orientation_prefix_plots_after_complete_returns_4f20805d.json", "q151-exact-git-retired-prefix-render-v1", "completed_output_record"),
        ("archived_completed_grip_replays_and_phase_plot_records_4f20805d.json", "q151-exact-git-completed-grip-replay-render-and-storage-metadata-v1", "completed_output_record"),
        ("archived_prior_phase_summaries_4f20805d.json", "q151-exact-git-prior-measured-phase-summaries-v1", "path_summary.json"),
    )
    search_names = ("corrector_resume_cache_use.json", "material_increment_predictor.json",
                    "material_increment_preserved_source.json")
    records = []
    for filename, schema, member in catalogs:
        registry = receipts / filename
        if not registry.exists():
            continue
        data = json.loads(registry.read_bytes())
        if data["schema"] != schema or data["owner_session"] != "Mech-q151-4f20805d-20261202":
            raise ValueError("Different recovery schema or owner")
        for item in data["files"]:
            if member in ("run.json", "path_summary.json"):
                source = item["source_commit"]
            else:
                source = item.get("source_commit", data["source_commit"])
            records.append((source, item, member))
    phase_search = receipts / "archived_accepted_phase_search_diagnostics_4f20805d.json"
    if phase_search.exists():
        data = json.loads(phase_search.read_bytes())
        if (data["schema"] != "q151-exact-git-accepted-phase-search-records-v1"
                or data["owner_session"] != "Mech-q151-4f20805d-20261202"
                or tuple(data["filenames"]) != search_names):
            raise ValueError("Different completed phase-search registry")
        for prefix, items in data["histories"].items():
            directory = Path(prefix)
            if (directory.parts[:2] != ("results", "runs") or len(directory.parts) != 6
                    or not directory.parts[2].isdigit() or not directory.parts[3].startswith("extension-1-")
                    or directory.parts[-2:] != ("output", "points")):
                raise ValueError("Different completed history directory")
            for index, kind, size, oid, digest in items:
                if not (0 <= index < 145 and 0 <= kind < len(search_names)):
                    raise ValueError("Invalid completed phase-search record")
                name = directory / f"cycle_{index:03d}" / search_names[kind]
                item = dict(path=name.as_posix(), bytes=size, git_blob=oid, sha256=digest)
                records.append((data["source_commit"], item, "accepted_phase_search"))
    root = Path(git(task, "rev-parse", "--show-toplevel").decode().strip())
    relative = task.relative_to(root).as_posix()
    pending = defaultdict(list)
    def verify(item, member):
        name = Path(item["path"])
        matches = name.name == member
        if member == "prior_half_iteration":
            parts = name.parts
            cases = (
                "47464909476/extension-1-H080-five-half-fields-original-iterations-mapped-source-axis-replay",
                "47468397611/extension-1-H150-h010-five-actual-half-fields-mapped-source-trial-energy-resume",
                "47468397611/extension-1-H150-h020-five-actual-half-fields-mapped-source-trial-energy-resume",
                "47468397611/extension-1-H150-h040-five-actual-half-fields-mapped-source-trial-energy-resume",
                "47477186826/extension-1-H060-five-half-fields-continue-from-current-force-and-inverse",
                "47491015309/extension-1-H020-five-half-fields-short-G3-search-from-measured-force-and-inverse",
                "47504220341/extension-1-H010-five-half-fields-short-G3-search-from-measured-force-and-inverse",
                "47504220341/extension-1-H040-five-half-fields-short-G3-search-from-measured-force-and-inverse",
                "47504220341/extension-1-H060-a0-a30-half-fields-actual-coefficient-checkpoint",
                "47504220341/extension-1-H060-a45-a60-a90-half-fields-actual-coefficient-checkpoint",
                "47504220341/extension-1-H080-five-half-fields-short-G3-search-on-actual-material-axes",
                "47536379766/extension-1-H040-five-half-fields-four-G5-and-current-zero-degree-G3-readback",
            )
            matches = (len(parts) == 8 and parts[:2] == ("results", "runs")
                       and "/".join(parts[2:4]) in cases and parts[4:6] == ("output", "fields")
                       and parts[6] in ("a0", "a30", "a45", "a60", "a90") and parts[7] == "progress.json")
        if member == "retired_free_iteration":
            parts = name.parts
            matches = (len(parts) == 8 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                       and parts[3].startswith("extension-1-") and parts[4:6] == ("output", "points")
                       and len(parts[6]) == 9 and parts[6].startswith("cycle_") and parts[6][6:].isdigit()
                       and int(parts[6][6:]) <= 144 and int(parts[6][6:]) not in (5, 6)
                       and parts[7] == "progress.json")
        if member == "path_summary.json" and item.get("kind") == "hash_only_restoration_ledger":
            from archive_prior_phase_summaries_4f20805d import RESTORATION_LEDGER
            expected = RESTORATION_LEDGER.get(item["path"])
            matches = bool(expected and expected == (item["bytes"], item["git_blob"], item["producer_script"]))
        if member == "completed_output_record":
            parts = name.parts
            own_output = (len(parts) >= 6 and parts[:2] == ("results", "runs")
                          and parts[2].isdigit() and parts[3].startswith("extension-1-")
                          and parts[4] == "output")
            run_id = int(parts[2]) if own_output else 0
            if item["kind"] == "original_provisional_H060_K17_plot":
                matches = (parts[:-1] == ("results", "runs", "46957360340",
                                          "extension-1-render-H060-K17-provisional-free-paths", "output", "figures")
                           and name.name in ("free_amplitude_energy_4f20805d.png",
                               "free_amplitude_partition_H150_h0p6_4f20805d.png",
                               "free_barrier_ratio_4f20805d.png", "free_fold_resolution_4f20805d.png",
                               "free_phase_cycle_4f20805d.png"))
            elif item["kind"] == "native_grip_resume":
                matches = (own_output and 46978155586 <= run_id <= 47149935428
                           and parts[3].startswith(("extension-1-contact-", "extension-1-resume-contact-"))
                           and parts[5:] == ("contact_resume.json",))
            elif item["kind"] == "retired_radial_detail":
                matches = (own_output and 47453163981 <= run_id <= 47498768423
                           and parts[3].startswith("extension-1-contact-H020-soft-free-out295-")
                           and parts[5:] == ("ritz_result.json",))
            elif item["kind"] == "superseded_plot_metadata":
                matches = (own_output and 47270394616 <= run_id <= 47453163981
                           and parts[5:] == ("phase_history_figures", "figures.json"))
            elif item["kind"] == "superseded_prefix_png":
                registered_prefix = 47270394616 <= run_id <= 47453163981 or parts[2:4] in (
                    ("47458606490", "extension-1-H060-actual-step2p5-return142p5-source-iterate32-to-original-zero"),
                    ("47462810417", "extension-1-H010-own-45-degree-zero-face-actual-outgoing-and-return-history"),
                    ("47470335805", "extension-1-H060-fine-return135-from-measured-137p5-and-stopped30-to-original-zero"),
                )
                matches = (own_output and registered_prefix
                           and len(parts) == 7 and parts[5] == "phase_history_figures"
                           and parts[6] in ("amplitude_vs_orientation.png", "energies_vs_orientation.png",
                                            "torque_and_strains_vs_orientation.png"))
            elif item["kind"] == "superseded_complete_curve_png":
                closed_amplitude = (
                    run_id == 47267791095
                    and parts[3] == "extension-1-H150-h010-a60-seven-actual-material-peaks-and-two-thickness-E-C-tables"
                    and len(parts) == 7 and parts[5] == "H150_positive_240"
                    and parts[6] in ("H150_h010_L2_120_positive_fixed_amplitudes.png",
                                     "H150_h020_L2_120_positive_fixed_amplitudes.png"))
                closed_phase = (
                    run_id == 47484218549
                    and parts[3] == "extension-1-H010-out160-actual-iteration65-mapped-current-source"
                    and len(parts) == 7 and parts[5] == "phase_history_figures"
                    and parts[6] in ("amplitude_vs_orientation.png", "energies_vs_orientation.png",
                                     "torque_and_strains_vs_orientation.png"))
                matches = own_output and (closed_amplitude or closed_phase)
            elif item["kind"] == "applied_storage_plan":
                matches = (own_output and run_id in (47461397725, 47470826871, 47475712151,
                                                     47485623108, 47487654057)
                           and parts[3] == "extension-1-archive-old-owned-run-manifest-bodies"
                           and parts[5:] == ("archival_plan.json",))
        if member == "retired_working_check":
            parts = name.parts
            old_case = (len(parts) >= 5 and parts[:2] == ("results", "runs")
                        and parts[2].isdigit() and int(parts[2]) <= 47414895521
                        and parts[3].startswith("extension-1-"))
            case_output = old_case and parts[4] == "output"
            historical_output = ("pad_replay_components.json", "native_runtime_attempts.json",
                                 "cache_driver.json", "single_force_progress.json",
                                 "accepted_field_replay.json", "sync_newton_progress.json")
            matches = (
                (old_case and len(parts) == 5 and name.name == "source_manifest_merge_4f20805d.json")
                or (case_output and len(parts) == 6 and name.name in historical_output)
                or (case_output and len(parts) == 8 and parts[5] == "native_runtime"
                    and parts[6].startswith("mode_") and name.name == "native_runtime_probe.json")
                or (case_output and len(parts) == 8 and parts[5] == "fields"
                    and parts[3].startswith("extension-1-contact-") and name.name == "initial.json")
                or (case_output and len(parts) == 7 and parts[5] == "moving_pad"
                    and parts[3].startswith("extension-1-contact-") and name.name == "same_field.json")
                or (case_output and parts[5:] == ("points", "D150_h060-a90-i00",
                                                  "corrector_resume_cache_use.json")))
        if member == "earlier_positive_spectrum":
            parts = name.parts
            case_output = (len(parts) >= 6 and parts[:2] == ("results", "runs")
                           and parts[2].isdigit() and int(parts[2]) <= 47501539093
                           and parts[3].startswith("extension-1-contact-") and parts[4] == "output")
            direct_names = ("compliant_spectrum.json", "thin_fixed_peak_spectrum.json",
                            "current_soft_spectrum.json", "spectrum.json")
            matches = case_output and ((len(parts) == 6 and name.name in direct_names)
                                       or parts[5:] == ("field", "spectrum.json"))
        if member == "finished_L2_path_summary":
            parts = name.parts
            matches = (len(parts) == 6 and parts[:2] == ("results", "runs")
                       and parts[2].isdigit() and 47156224346 <= int(parts[2]) <= 47249054908
                       and parts[3].startswith(("extension-1-D150-", "extension-1-H150-"))
                       and parts[4:] == ("output", "path_summary.json"))
        if member == "retired_held_spectrum":
            parts = name.parts
            in_case = (len(parts) >= 6 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                       and parts[3].startswith("extension-1-contact-") and parts[4] == "output")
            top_names = ("current_fixed_spectrum.json", "current_soft_spectrum.json", "finer_pad_spectrum.json")
            matches = in_case and ((len(parts) == 6 and name.name in top_names)
                                  or (len(parts) == 8 and parts[5] in ("branches", "fields")
                                      and name.name == "spectrum.json"))
        if member == "completed_contact_detail":
            parts = name.parts
            at_output = (len(parts) >= 6 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                         and parts[3].startswith("extension-1-contact-") and parts[4] == "output")
            main_details = ("contact_grid_result.json", "penalty_result.json", "order20_result.json",
                            "compliant_source_result.json", "thin_fixed_peak_result.json",
                            "fine_pad_result.json")
            matches = at_output and ((len(parts) == 6 and name.name in main_details)
                                     or (len(parts) == 8 and parts[5] == "branches"
                                         and name.name == "branch_details.json"))
        if member == "accepted_phase_search":
            matches = name.name in search_names and name.parent.parent.name == "points"
        if member == "prior_case_diagnostic":
            old_record = name.parent.name == "output" and name.name in (
                "cache_driver.json", "captured_native_replay.json", "fixed_sample_transport.json",
                "material_registration.json", "source_phase_times.json", "fixed_geometry_cache.json",
                "phase_sample_cache_stats.json", "anchor_mapped_samples.json",
                "fixed_source_cache.json", "geometry_cache.json",
                "immutable_sample_cache.json", "mapped_samples.json",
                "mapped_source_cache.json", "material_sample_cache.json",
                "new_wall_mapped_samples.json", "sample_cache.json")
            source_timing = (name.name == "source_phase_times.json" and name.parent.name == "G3"
                             and "/output/" in item["path"] and "/extension-1-" in item["path"])
            closed_point = (name.name == "progress.json" and name.parent.name.startswith("cycle_")
                            and name.parent.parent.name == "points" and item["path"].startswith(
                                "results/runs/47481123765/extension-1-H020-return155-actual-iteration3-mapped-current-source/output/points/"))
            independent_cache = (name.name == "independent_geometry_cache.json" and len(name.parts) == 6
                                 and name.parent.name == "output" and (name.parts[2], name.parts[3]) in (
                                     ("47506555501", "extension-1-contact-H020-fixed-free-first-return-from-actual-3-chronological"),
                                     ("47506555501", "extension-1-contact-H020-soft-free-first-return-from-actual-3-chronological"),
                                     ("47506555501", "extension-1-contact-H080-fixed-sync-first-return-from-actual-5-chronological"),
                                     ("47522775808", "extension-1-contact-H060-soft-sync-real-i5-and-next-iterate-to-first-return"),
                                     ("47522775808", "extension-1-contact-H080-fixed-free-real-i8-and-next-iterate-to-first-return"),
                                     ("47527596385", "extension-1-contact-H020-soft-sync-real-i4-G5-material-carry-to-first-return"),
                                     ("47529887235", "extension-1-contact-H080-soft-sync-real-i12-from-measured-191-to-first-return"),
                                 ))
            matches = old_record or source_timing or closed_point or independent_cache
        if name.is_absolute() or ".." in name.parts or not item["path"].startswith("results/runs/") or not matches:
            raise ValueError("Out-of-scope recovery path")
        if member == "index.json":
            parts = name.parts
            fold_index = "/states/blocks/" in item["path"] and "/extension-1-fold-" in item["path"]
            full_section = parts[-5:] in (("G3", "states", "blocks", "full_section", "index.json"),
                                          ("G5", "states", "blocks", "full_section", "index.json"))
            zero_face = (len(parts) == 11 and parts[2] in ("47350839421", "47391155818", "47394422287", "47398014025", "47450905019", "47457971285")
                         and parts[3].startswith("extension-1-") and parts[4:6] == ("output", "tangents"))
            old_escape = (len(parts) == 12 and parts[2] in ("47161130215", "47180386168", "47228614340", "47238973475")
                          and parts[3].startswith("extension-1-escape-a90-")
                          and parts[4:6] == ("output", "points")
                          and parts[6].split("-")[0] in ("minimum", "saddle"))
            if not (fold_index or (full_section and (zero_face or old_escape))):
                raise ValueError("Out-of-scope completed section index")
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
    restored_contact_details = 0
    restored_held_spectra = 0
    restored_old_output_records = 0
    sources = sorted(pending)
    if any(len(s) != 40 or any(c not in "0123456789abcdef" for c in s) for s in sources):
        raise ValueError("Invalid immutable source commit")
    missing = list(sources)
    if sources:
        # An ordinary cat-file probe may fetch a missing commit in a partial clone.
        # An older Git without this option uses the explicit shallow fetch for every donor.
        capability = subprocess.run(["git", "--no-lazy-fetch", "--version"], cwd=root,
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if capability.returncode == 0:
            queries = "\n".join(sources) + "\n"
            states = subprocess.check_output(
                ["git", "--no-lazy-fetch", "cat-file", "--batch-check=%(objectname) %(objecttype)"],
                cwd=root, input=queries, text=True).splitlines()
            missing = []
            if len(states) != len(sources):
                raise ValueError("Incomplete local donor probe")
            for source, state in zip(sources, states):
                if state == source + " missing":
                    missing.append(source)
                elif state != source + " commit":
                    raise ValueError("Unexpected archived donor object type: " + source)
    if missing:
        git_transfer(root, "fetch", "--filter=blob:none", "--depth=1", "--no-tags", "origin", *missing)
    for source, items in pending.items():
        paths = [relative+"/"+item["path"] for item, _ in items]
        git_transfer(root, "restore", "--source="+source, "--worktree", "--", *paths)
        for item, member in items:
            if not verify(item, member):
                raise ValueError("Restoration did not produce the original body")
        restored += len(items)
        restored_progress += sum(member in ("progress.json", "retired_free_iteration", "prior_half_iteration") for _, member in items)
        restored_indexes += sum(member == "index.json" for _, member in items)
        restored_summaries += sum(member == "ritz_summary.json" for _, member in items)
        restored_history_records += sum(member in ("restoration.json", "receipt.json") for _, member in items)
        restored_prior_diagnostics += sum(member in ("prior_case_diagnostic", "accepted_phase_search", "retired_working_check") for _, member in items)
        restored_phase_summaries += sum(member in ("path_summary.json", "finished_L2_path_summary") for _, member in items)
        restored_held_spectra += sum(member in ("retired_held_spectrum", "earlier_positive_spectrum") for _, member in items)
        restored_contact_details += sum(member == "completed_contact_detail" for _, member in items)
        restored_old_output_records += sum(member == "completed_output_record" for _, member in items)
    print(json.dumps(dict(restored_original_manifest_bodies=restored - restored_progress - restored_indexes - restored_summaries - restored_history_records - restored_prior_diagnostics - restored_phase_summaries - restored_contact_details - restored_held_spectra - restored_old_output_records,
                          restored_old_output_records=restored_old_output_records,
                          restored_retired_held_point_spectra=restored_held_spectra,
                          restored_completed_contact_details=restored_contact_details,
                          restored_prior_phase_summaries=restored_phase_summaries,
                          restored_prior_numerical_cache_and_accepted_point_records=restored_prior_diagnostics,
                          restored_original_history_import_and_boundary_replay_records=restored_history_records,
                          restored_original_held_ritz_summaries=restored_summaries,
                          restored_original_fold_block_indexes=restored_indexes,
                          restored_original_progress_bodies=restored_progress,
                          verified_registered_bodies=len(records), immutable_donors_needed=len(sources),
                          immutable_donors_fetched=len(missing), numerical_recomputations=0)))

if __name__ == "__main__":
    with record_failure("archived_run_manifests"):
        main()
