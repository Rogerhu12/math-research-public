"""Collect existing plot PNGs for five verified 145-control free-phase histories."""
import argparse
import csv
import io
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive
import audit_registered_replay_json_candidates_4f20805d as replay_audit

FIGURE_NAMES = ("amplitude_vs_orientation.png", "energies_vs_orientation.png",
                "torque_and_strains_vs_orientation.png")
PREFIX = "phase_history_figures/"


def collect(case, plotter_sha, work, arrays):
    producer = case["producer"]
    key = case["key"]
    status = json.loads(archive.original(archive.BASE / case["status_path"], case["status_sha256"]))
    raw_csv = archive.original(archive.BASE / case["csv_path"], case["csv_sha256"])
    expected = status["evidence"]
    archive.require(status["archive_sha256"] == producer["archive_sha256"]
                    and status["original_history_contract"] == producer["history_contract"]
                    and status["cycle_complete"] and status["accepted_points"] == 145
                    and case["csv_sha256"] == expected["phase_history.csv"]["sha256"],
                    "Different accepted free-phase history " + key)
    rows = list(csv.DictReader(io.StringIO(raw_csv.decode("utf-8"), newline="")))
    archive.require(len(rows) == 145 and all(
        int(row["index"]) == i and float(row["degree"]) == 2.5 * min(i,144-i)
        and row["leg"] == ("out" if i <= 72 else "return")
        and row["source_stationarity_both"] == "True" for i,row in enumerate(rows)),
        "Different angular controls " + key)
    input_zip = work / "original.zip"
    archive.archive_download(producer,input_zip)
    result = {"key":key, "body":case["body"], "h_mm":case["h_mm"], "physical_producer":producer,
              "accepted_csv":case["csv_path"], "accepted_csv_sha256":case["csv_sha256"],
              "accepted_controls":len(rows), "copied":{}, "entries":{}}
    with ZipFile(input_zip) as source:
        names = set(source.namelist())
        archive.require(len(names) == len(source.namelist()) and source.read("phase_history.csv") == raw_csv,
                        "Different archived CSV " + key)
        result["entries"] = {name: PREFIX + name in names for name in ("figures.json",) + FIGURE_NAMES}
        if not result["entries"]["figures.json"]:
            result["status"] = "original_plot_index_absent"
            return result
        raw_index = source.read(PREFIX + "figures.json")
        index = json.loads(raw_index)
        result["original_index"] = {"bytes":len(raw_index), "sha256":archive.digest(raw_index),
                                    "actual_controls":index["actual_controls"]}
        if index["actual_controls"] != len(rows) or not index["full_control_history_complete"]:
            result["status"] = "original_plot_index_for_partial_path"
            return result
        archive.require(index["schema"] == "q151-actual-phase-history-figures-v1"
                        and index["contract"] == producer["history_contract"]
                        and index["h_mm"] == case["h_mm"] and index["size"] == case["body"]
                        and index["actual_controls"] == index["requested_controls"] == len(rows)
                        and index["last_actual_degree"] == 0 and index["last_actual_leg"] == "return"
                        and index["csv_sha256"] == case["csv_sha256"] and index["script_sha256"] == plotter_sha
                        and index["summary_sha256"] == expected["path_summary.json"]["sha256"]
                        and index["source_document_sha256"] == expected["source.json"]["sha256"]
                        and len(index["actual_documents"]) == len(rows), "Different original figure source " + key)
        for row,doc in zip(rows,index["actual_documents"]):
            archive.require(int(row["index"]) == doc["index"] and float(row["degree"]) == doc["degree"]
                            and row["leg"] == doc["leg"] and row["document"] == (doc["document"] or "")
                            and row["document_sha256"] == (doc["document_sha256"] or ""),
                            "Different original plotted row " + key)
        for name in FIGURE_NAMES:
            member = PREFIX + name
            if member not in names:
                continue
            data,declared = source.read(member),index["figures"][member]
            archive.require(data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) == declared["bytes"]
                            and archive.digest(data) == declared["sha256"],"Changed original PNG "+member)
            array_key = key + "__" + Path(name).stem
            arrays[array_key] = np.frombuffer(data, dtype=np.uint8)
            result["copied"][name] = {"original_member":member,"array_key":array_key,**declared}
        result["status"] = "all_three_originals_copied" if len(result["copied"]) == 3 else "some_original_png_members_absent"
    return result


def extract_pngs(artifact, destination):
    status = json.loads((artifact / "original_five_fine_phase_plot_sources.json").read_bytes())
    path = artifact / "original_five_fine_phase_plot_members.npz"
    archive.require(path.stat().st_size == status["arrays"]["bytes"]
                    and archive.digest(path.read_bytes()) == status["arrays"]["sha256"], "Changed plot arrays")
    with np.load(path, allow_pickle=False) as saved:
        exported = set()
        for case in status["shells"]:
            key = case["key"]
            archive.require(key in ("H010", "H020", "H040", "H080", "D150"), "Unknown shell")
            for name, meta in case["copied"].items():
                array_key = key + "__" + Path(name).stem
                archive.require(name in FIGURE_NAMES and meta["array_key"] == array_key
                                and array_key not in exported, "Changed figure member")
                values = saved[array_key]
                archive.require(values.ndim == 1 and values.dtype == np.uint8, "Expected PNG byte array")
                data = values.tobytes()
                archive.require(len(data) == meta["bytes"] and archive.digest(data) == meta["sha256"],
                                "Changed original PNG")
                folder = destination / key
                folder.mkdir(parents=True, exist_ok=True)
                (folder / name).write_bytes(data)
                exported.add(array_key)
        archive.require(exported == set(saved.files), "Unexpected PNG array")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--grid-dir", type=Path)
    parser.add_argument("--extract-from", type=Path, help="Restore original PNG bytes from the downloaded plot NPZ and source JSON")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--registration")
    parser.add_argument("--sha256")
    args = parser.parse_args()
    if args.extract_from is not None:
        extract_pngs(args.extract_from, args.out)
        return
    if not args.registration or not args.sha256 or args.grid_dir is None:
        parser.error("supply --registration, --sha256 and --grid-dir to collect the original archive members")
    plan = json.loads(archive.original(archive.BASE / args.registration,args.sha256))
    args.grid_dir.mkdir(parents=True,exist_ok=True)
    args.out.mkdir(parents=True,exist_ok=True)
    # This inventory is advisory and is independent of the five signed figure archives.
    try:
        candidates = replay_audit.audit(archive.BASE)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        candidates = {"status":"candidate_inventory_unavailable","reason":type(exc).__name__,"changed_repository_paths":0}
    archive.save(args.out / "tracked_replay_json_candidates.json", candidates)
    path = args.out / "original_five_fine_phase_plot_members.npz"
    results, arrays = [], {}
    for case in plan["shells"]:
        with TemporaryDirectory(dir=args.grid_dir) as directory:
            results.append(collect(case,plan["plotter_sha256"],Path(directory),arrays))
    np.savez_compressed(path, **arrays)
    archive.save(args.out / "original_five_fine_phase_plot_sources.json",
                 {"shells":results,"copied_pngs":sum(len(r["copied"]) for r in results),
                  "arrays":{"name":path.name,"bytes":path.stat().st_size,"sha256":archive.digest(path.read_bytes()),
                            "layout":"One one-dimensional uint8 array per complete original PNG file."},
                  "restore":"Pass --extract-from <downloaded-output-directory> --out <PNG-destination> to this script.",
                  "rendered_pngs":0,"new_equilibria":0,"new_source_integrals":0})


if __name__ == "__main__":
    main()
