"""Plot the original 145 held equilibria of the 0.8 mm compliant, synchronous case."""
import argparse
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

import read_compact_H080_and_H060_completed_path_receipts_from_256_4f20805d as compact

source = compact.received
require = source.require


def read_cycle(plan, scratch):
    record = source.signed(plan["measured_record"])
    source_plan = source.signed(plan["archive_plan"])
    require(source.digest(Path(compact.__file__).read_bytes()) == plan["compact_reader_sha256"],
            "Original numeric-column reader differs")
    require(source.digest(Path(source.__file__).read_bytes()) == source_plan["producer"][1],
            "Original archive reader differs")
    require(record["first_return_reached"] and record["accepted_count"] == 145
            and record["new_source_integrations"] == record["new_equilibria"] == 0,
            "The source does not contain this measured return")
    archive = scratch / "signed_original.zip"
    source.held.archive.archive_download(source_plan["archive"], archive)
    rows = []
    with ZipFile(archive) as z:
        names = z.namelist()
        require(len(names) == len(set(names)), "Repeated archive member")
        for part in record["checked_original_parts"]:
            block = source.checked(z, part)
            require(part["member"].startswith("H080_soft_sync/accepted_")
                    and part["first"] == len(rows) and part["stop"] == len(rows) + len(block),
                    "Unexpected held-path interval")
            for node in block:
                i = len(rows)
                require(node["index"] == i and abs(node["theta_deg"] - source.both_legs(i)) < 1e-10,
                        "Unexpected chronological control")
                if i:
                    require(node["source_predecessor"] == rows[-1]["endpoint"], "Broken predecessor")
                rows.append(node)
    require(len(rows) == 145 and rows[-1] == record["last_accepted"]
            and source.extrema(rows) == record["interval_extrema"], "Terminal field or extrema differ")
    require(rows[0]["x"] == rows[-1]["x"] and rows[0]["d"] == rows[-1]["d"],
            "The measured terminal field differs from the original natural A")
    values = [[r["index"], r["theta_deg"], Path(r["endpoint"]).stem, *compact.response(r)] for r in rows]
    require(values[record["previously_published_controls"]:] == record["added_controls"],
            "The original per-control loads or recorded engineering outputs differ")
    return record, source_plan, values


def make_figure(values, path):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.labelcolor": "#263a44",
                         "xtick.color": "#40535b", "ytick.color": "#40535b", "svg.fonttype": "none"})
    figure, axes = plt.subplots(3, 2, figsize=(12, 8.3), sharex=True)
    figure.subplots_adjust(left=.095, right=.985, bottom=.105, top=.865, hspace=.49, wspace=.23)
    figure.suptitle("First held cycle of the 0.8 mm shell", x=.095, y=.98,
                    ha="left", fontsize=19, fontweight="bold", color="#153642")
    figure.text(.095, .921, "Compliant fingers (1 N/mm each)  |  Synchronous polar rotation  |  "
                "145 measured equilibria at 5° intervals", fontsize=11, color="#40535b")
    steps = [v[0] * 5 for v in values]
    # Positional column IDs follow measured_record.added_columns, checked in main().
    panels = [
        ("Finger opening force", "N per finger",
         [(3, 1, "Finger 1"), (4, 1, "Finger 2")]),
        ("Polar drive torque", "N m",
         [(5, 1, "Upper"), (6, 1, "Lower"), (7, 1, "Total")]),
        ("Second-harmonic lobe amplitude", "Amplitude / natural amplitude",
         [(8, 1, "Magnitude")]),
        ("Potential and shell energies", "J",
         [(11, 1, "Total potential"), ("shell", 1, "Shell elastic"), (10, 1, "Bending")]),
        ("Shell membrane energy", "mJ",
         [(9, 1000, "Membrane")]),
        ("Peak absolute strain by layer", "% strain",
         [(12, 100, "Middle"), (13, 100, "Outer"), (14, 100, "Inner")]),
    ]
    colors = ["#126488", "#b25116", "#32775a"]
    styles = ["-", "--", "-."]
    for ax, (title, unit, series) in zip(axes.flat, panels):
        ax.axvspan(360, 720, color="#eef3f5", zorder=0)
        ax.axvline(360, color="#a8b7bd", linewidth=.7, zorder=1)
        for j, (column, scale, label) in enumerate(series):
            ys = ([v[9] + v[10] for v in values] if column == "shell" else
                  [v[column] * scale for v in values])
            ax.plot(steps, ys, color=colors[j],
                    linestyle=styles[j], linewidth=1.65, label=label,
                    marker=("o", "s", "^")[j], markevery=(j*2, 12), markersize=2.7,
                    markerfacecolor="white", markeredgewidth=.65, zorder=3+j)
        ax.set_title(title, loc="left", fontsize=11, fontweight="bold", pad=5)
        ax.set_ylabel(unit)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
        ax.grid(axis="y", color="#d8e1e3", linewidth=.6)
        ax.margins(x=0, y=.15)
        ax.set_xlim(0, 720)
        if len(series) > 1:
            ax.legend(loc="upper right", frameon=False, ncol=len(series),
                      fontsize=7.6, handlelength=2.1, columnspacing=.8)
    ticks = list(range(0, 721, 90))
    labels = ["0°", "90°", "180°", "270°", "360°", "270°", "180°", "90°", "0°"]
    for ax in axes[-1]:
        ax.set_xticks(ticks)
        ax.set_xticklabels(labels)
    figure.text(.53, .036, "Controlled angle in acquisition order     •     Outgoing 0°–360°  |  Return 360°–0° (shaded)",
                ha="center", color="#263a44", fontsize=10)
    # Keep the original CSV unchanged when selecting a raster size for publication.
    for dpi in (120, 108, 96, 84):
        figure.savefig(path, dpi=dpi, facecolor="white")
        if path.stat().st_size <= 295000:
            break
    plt.close(figure)
    require(path.stat().st_size <= 295000, "PNG exceeds its publication allowance")
    return dpi


def main(a):
    plan = source.signed([str(a.plan), a.plan_sha256])
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as directory:
        record, archive_plan, values = read_cycle(plan, Path(directory))
    columns = ["index", "theta_deg", "endpoint_sha256", "opening_0_N", "opening_1_N", "upper_Nm",
               "lower_Nm", "total_Nm", "amplitude_ratio", "membrane_J", "bending_J",
               "total_potential_J", "middle_abs", "exterior_abs", "interior_abs"]
    require(record["added_columns"] == columns, "Unexpected engineering units or column order")
    table = a.out / "H080_soft_sync_145_actual_held_controls.csv"
    with table.open("w", encoding="utf8", newline="") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(values)
    png = a.out / "H080_soft_sync_145_actual_held_cycle.png"
    dpi = make_figure(values, png)
    output = {"archive": archive_plan["archive"], "measured_record": plan["measured_record"],
              "rows": len(values), "control_step_deg": 5, "first_index": 0, "turn_index": 72,
              "terminal_index": 144, "case": "0.8 mm, compliant fingers, synchronous poles",
              "shell_elastic_J": "membrane_J + bending_J",
              "total_potential_J": "held-system total potential, including the finger springs",
              "strains": "source quadrature absolute extrema in the middle, outer and inner layers",
              "amplitude": "second-harmonic magnitude divided by its natural A magnitude",
              "png_dpi": dpi, "new_equilibria": 0, "new_source_integrations": 0,
              "outputs": {f.name: {"bytes": f.stat().st_size, "sha256": source.digest(f.read_bytes())}
                          for f in (table, png)}}
    (a.out / "actual_held_cycle_figure.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("plan", "out", "grid-dir"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    main(parser.parse_args())
