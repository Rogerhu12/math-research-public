"""Collect existing plot PNGs for five verified 145-control free-phase histories."""
import argparse
import csv
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_STORED, ZipFile

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive

FIGURE_NAMES = ("amplitude_vs_orientation.png", "energies_vs_orientation.png",
                "torque_and_strains_vs_orientation.png")
PREFIX = "phase_history_figures/"


def collect(case, plotter_sha, work, bundle):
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
        bundle.writestr(key + "/figures.json",raw_index)
        for name in FIGURE_NAMES:
            member = PREFIX + name
            if member not in names:
                continue
            data,declared = source.read(member),index["figures"][member]
            archive.require(data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) == declared["bytes"]
                            and archive.digest(data) == declared["sha256"],"Changed original PNG "+member)
            bundle.writestr(key + "/" + name,data)
            result["copied"][name] = {"original_member":member,"bundle_member":key + "/" + name,**declared}
        result["status"] = "all_three_originals_copied" if len(result["copied"]) == 3 else "some_original_png_members_absent"
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--grid-dir", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--registration", required=True)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    plan = json.loads(archive.original(archive.BASE / args.registration,args.sha256))
    args.grid_dir.mkdir(parents=True,exist_ok=True)
    args.out.mkdir(parents=True,exist_ok=True)
    path = args.out / "original_five_fine_phase_plot_members.zip"
    results = []
    with ZipFile(path,"w",compression=ZIP_STORED) as bundle:
        for case in plan["shells"]:
            with TemporaryDirectory(dir=args.grid_dir) as directory:
                results.append(collect(case,plan["plotter_sha256"],Path(directory),bundle))
    archive.save(args.out / "original_five_fine_phase_plot_sources.json",
                 {"shells":results,"copied_pngs":sum(len(r["copied"]) for r in results),
                  "bundle":{"name":path.name,"bytes":path.stat().st_size,"sha256":archive.digest(path.read_bytes())},
                  "rendered_pngs":0,"new_equilibria":0,"new_source_integrals":0})


if __name__ == "__main__":
    main()
