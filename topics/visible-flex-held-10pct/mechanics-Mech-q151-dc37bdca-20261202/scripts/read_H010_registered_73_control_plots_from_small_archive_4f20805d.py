"""Restore the three complete H010 plot files from their published small job archive."""
import argparse
import csv
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H150_complete_phase_plot_sources_4f20805d as plots
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive


def registered(item):
    path, sha = item
    return archive.original(archive.BASE / path, sha)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--grid-dir", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--registration", required=True)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    plan = json.loads(registered([args.registration, args.sha256]))
    inputs = json.loads(registered(plan["plot_read_registration"]))
    source = json.loads(registered(inputs["producer_registration"]))
    status = json.loads(registered(inputs["accepted_history"]))
    csv_bytes = registered(inputs["accepted_csv"])
    rows = list(csv.DictReader(io.StringIO(csv_bytes.decode("utf-8"), newline="")))
    registered(inputs["original_plotter"])
    archive.require(status["source_csv"]["sha256"] == archive.digest(csv_bytes)
                    and status["source_csv"]["bytes"] == len(csv_bytes)
                    and status["producer"] == source["archive_sha256"]
                    and status["cycle_complete"] and status["accepted_rows"] == len(rows) == 73
                    and inputs["wall_mm"] == 0.1, "Different H010 completed control history")
    folder = args.out / plots.FOLDER
    folder.mkdir(parents=True, exist_ok=True)
    args.grid_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.grid_dir) as tmp:
        path = Path(tmp) / "registered_plots.zip"
        archive.archive_download(plan, path)
        with ZipFile(path) as z:
            names = z.namelist()
            archive.require(len(names) == len(set(names)), "Repeated ZIP member")
            receipt_bytes = z.read(plan["plot_receipt"])
            receipt = json.loads(receipt_bytes)
            index_bytes = z.read(plan["plot_index"])
            index = json.loads(index_bytes)
            archive.require(receipt["original_run"] == source["run_id"]
                            and receipt["original_archive_id"] == source["archive_id"]
                            and receipt["original_archive_sha256"] == source["archive_sha256"]
                            and receipt["actual_controls"] == 73
                            and receipt["measured_csv"] == status["source_csv"]
                            and receipt["plot_index_sha256"] == archive.digest(index_bytes)
                            and receipt["figures"] == index["figures"],
                            "Different original plot archive or index")
            plots.check_plot_index(index, rows, status, source["history_contract"],
                                   inputs["original_plotter"][1], inputs["wall_mm"])
            for name in plots.NAMES:
                member = plots.FOLDER + "/" + name
                plots.put_png(folder, name, z.read(member), index["figures"][member])
            (folder / "figures.json").write_bytes(index_bytes)
            (args.out / plan["plot_receipt"]).write_bytes(receipt_bytes)
    archive.save(args.out / "H010_registered_73_control_plot_recovery.json", {
        "source_commit": plan["source_commit"], "run_id": plan["run_id"],
        "job_id": plan["job_id"], "archive_id": plan["archive_id"],
        "archive_sha256": plan["archive_sha256"], "archive_bytes": plan["archive_bytes"],
        "actual_controls": len(rows), "csv_sha256": archive.digest(csv_bytes),
        "archive_receipt_sha256": archive.digest(receipt_bytes),
        "original_plot_index_sha256": archive.digest(index_bytes), "figures": index["figures"],
    })


if __name__ == "__main__":
    main()
