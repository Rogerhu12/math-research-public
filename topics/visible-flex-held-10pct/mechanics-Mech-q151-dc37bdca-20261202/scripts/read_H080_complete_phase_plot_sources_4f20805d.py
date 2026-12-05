"""Publish the three complete H150 orientation plots from the accepted 73-point path."""
import argparse
import csv
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import amplitude_actual_phase_history_figures_4f20805d as plotter
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive

NAMES = ("amplitude_vs_orientation.png", "energies_vs_orientation.png",
         "torque_and_strains_vs_orientation.png")
FOLDER = "phase_history_figures"
INDEX = FOLDER + "/figures.json"


def check_plot_index(index, rows, status, contract, plotter_sha, wall_mm):
    archive.require(index["schema"] == "q151-actual-phase-history-figures-v1"
                    and index["h_mm"] == wall_mm and index["size"] == "H150"
                    and index["contract"] == contract and index["script_sha256"] == plotter_sha
                    and index["actual_controls"] == index["requested_controls"] == len(rows) == 73
                    and index["last_actual_degree"] == 0 and index["last_actual_leg"] == "return"
                    and index["full_control_history_complete"]
                    and index["csv_sha256"] == status["source_csv"]["sha256"]
                    and index["summary_sha256"] == status["source_summary"]["sha256"],
                    "Different source or incomplete plotted history")
    actual = index["actual_documents"]
    archive.require(len(actual) == len(rows), "Incomplete plot provenance")
    for i, (meta, row) in enumerate(zip(actual, rows)):
        archive.require(meta["index"] == int(row["index"]) == i
                        and meta["degree"] == float(row["degree"]) == 5*min(i,72-i)
                        and meta["leg"] == row["leg"]
                        and (meta["document"] or "") == row["document"]
                        and (meta["document_sha256"] or "") == row["document_sha256"],
                        "A plotted point differs from the original CSV")
    archive.require(set(index["figures"]) == {FOLDER + "/" + name for name in NAMES},
                    "Unexpected plot inventory")


def put_png(folder, name, data, identity):
    archive.require(data.startswith(b"\x89PNG\r\n\x1a\n")
                    and 0 < len(data) == identity["bytes"] < 5_000_000
                    and archive.digest(data) == identity["sha256"], "Changed plot " + name)
    (folder/name).write_bytes(data)


def receive(z, registration, status, raw_csv, out, temporary, plotter_sha, wall_mm=0.8):
    names = set(z.namelist())
    archive.require(len(names) == len(z.namelist()), "Duplicate member name")
    rows = list(csv.DictReader(io.StringIO(raw_csv.decode("utf-8"), newline="")))
    archive.require(z.read("phase_history.csv") == raw_csv and len(rows) == 73
                    and status["source_csv"]["sha256"] == archive.digest(raw_csv)
                    and status["cycle_complete"] and status["accepted_rows"] == 73
                    and status["producer"] == registration["archive_sha256"], "Different terminal history")
    original = json.loads(z.read(INDEX)) if INDEX in names else None
    folder = out/FOLDER
    folder.mkdir(parents=True, exist_ok=True)
    contract = registration["history_contract"]
    complete = original is not None and original["full_control_history_complete"]
    copied = []
    if complete:
        check_plot_index(original, rows, status, contract, plotter_sha, wall_mm)
        for name in NAMES:
            key = FOLDER + "/" + name
            if key in names:
                put_png(folder, name, z.read(key), original["figures"][key])
                copied.append(name)
    missing = [name for name in NAMES if name not in copied]
    if missing:
        # A complete registered plot is unavailable for these outputs.
        # Feed the original plotting code its input files in temporary storage only.
        summary_raw = z.read("path_summary.json")
        archive.require(archive.digest(summary_raw) == status["source_summary"]["sha256"],
                        "Different path summary")
        (temporary/"path_summary.json").write_bytes(summary_raw)
        (temporary/"phase_history.csv").write_bytes(raw_csv)
        (temporary/"source.json").write_bytes(z.read("source.json"))
        for i, row in enumerate(rows):
            member = row["document"]
            if not member:
                archive.require(i == 0, "Missing recorded field")
                continue
            archive.require(member == f"points/cycle_{i:03d}/point_result.json", "Unexpected point path")
            data = z.read(member)
            archive.require(archive.digest(data) == row["document_sha256"], "Different original field")
            path = temporary/member
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        plotter.render(temporary)
        result_index = json.loads((temporary/INDEX).read_bytes())
        check_plot_index(result_index, rows, status, contract, plotter_sha, wall_mm)
        for name in missing:
            key = FOLDER + "/" + name
            put_png(folder, name, (temporary/key).read_bytes(), result_index["figures"][key])
        for name in copied:
            key = FOLDER + "/" + name
            result_index["figures"][key] = original["figures"][key]
        archive.save(folder/"figures.json", result_index)
    else:
        (folder/"figures.json").write_bytes(z.read(INDEX))
    final = json.loads((folder/"figures.json").read_bytes())
    return dict(original_run=registration["run_id"], original_archive_id=registration["archive_id"],
                original_archive_sha256=registration["archive_sha256"], actual_controls=len(rows),
                original_plot_index_present=original is not None, complete_original_plot_index=complete,
                original_png_entries=[name for name in NAMES if FOLDER + "/" + name in names],
                copied_original_png=copied, rendered_from_original_fields=missing,
                plot_index_sha256=archive.digest((folder/"figures.json").read_bytes()),
                measured_csv=status["source_csv"], figures=final["figures"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--grid-dir", required=True, type=Path)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--registration", required=True)
    p.add_argument("--sha256", required=True)
    args = p.parse_args()
    plan = json.loads(archive.original(archive.BASE/args.registration, args.sha256))

    def input_bytes(key):
        path, sha = plan[key]
        return archive.original(archive.BASE/path, sha)

    registration = json.loads(input_bytes("producer_registration"))
    status = json.loads(input_bytes("accepted_history"))
    raw_csv = input_bytes("accepted_csv")
    input_bytes("original_plotter")
    args.grid_dir.mkdir(parents=True, exist_ok=True)
    args.out.mkdir(parents=True, exist_ok=True)
    wall_mm = plan.get("wall_mm", 0.8)
    output_name = {0.1: "H010", 0.8: "H080"}[wall_mm] + "_complete_phase_plot_sources.json"
    with TemporaryDirectory(dir=args.grid_dir) as directory:
        temporary = Path(directory)
        zip_path = temporary/"archive.zip"
        archive.archive_download(registration, zip_path)
        with ZipFile(zip_path) as z:
            result = receive(z, registration, status, raw_csv, args.out, temporary, plan["original_plotter"][1], wall_mm)
    archive.save(args.out/output_name, result)


if __name__ == "__main__":
    main()
