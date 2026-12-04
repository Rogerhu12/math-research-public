"""Plot the five measured 0.6 mm D150 amplitude paths, including their verified zero ends."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator


ANGLES = (0, 30, 45, 60, 90)
ENERGIES = (
    ("U_J", "Total", "#1d2b36", "-"),
    ("Um_J", "Membrane", "#ac4e19", "-."),
    ("Ub_J", "Bending", "#007783", "--"),
)
STEM = "D150_h060_L2_125_own_zero_endpoints_4f20805d"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def draw(paths, summary, output):
    figure, axes = plt.subplots(2, 3, figsize=(12, 7.2), sharex=True, layout="constrained")
    for angle, axis in zip(ANGLES, axes.flat[:5], strict=True):
        rows = paths[angle]
        amplitude = [float(row["C_over_C0"]) for row in rows]
        for key, _, color, pattern in ENERGIES:
            energy_mJ = [1000 * float(row[key]) for row in rows]
            axis.plot(amplitude, energy_mJ, color=color, linestyle=pattern,
                      linewidth=1.8 if key == "U_J" else 1.4,
                      marker="o", markersize=2.8, markeredgewidth=0)
        axis.set_title(f"{angle}°", loc="left", fontweight="semibold", fontsize=13)
        axis.set(xlim=(-0.035, 1.035), ylim=(0, None), xlabel="Prescribed amplitude  C/C₀")
        axis.set_xticks([0, 0.25, 0.5, 0.75, 1])
        axis.yaxis.set_major_locator(MaxNLocator(nbins=5))
        axis.tick_params(labelbottom=True, labelsize=9)
        axis.spines[["top", "right"]].set_visible(False)
        axis.grid(axis="y", color="#d9dfe0", linewidth=0.5)
        axis.set_axisbelow(True)
    for axis in axes[:, 0]:
        axis.set_ylabel("Koiter energy (mJ)")
    legend = axes.flat[-1]
    legend.axis("off")
    handles = [Line2D([], [], label=label, color=color, linestyle=pattern, linewidth=1.8,
                      marker="o", markersize=3) for _, label, color, pattern in ENERGIES]
    legend.legend(handles=handles, title="Energy", loc="upper left", frameon=False)
    legend.text(0.04, 0.48,
                "Each path follows 25 measured controls\nfrom full amplitude to zero. All five\n"
                "zero ends match the common reference.",
                transform=legend.transAxes, va="top", fontsize=10, linespacing=1.5)
    figure.suptitle(
        "D150 free shell · Fixed-amplitude energy at five azimuths\n"
        f"h = 0.6 mm  ·  L2, M5, F15  ·  48 control rings  ·  G5 / 128 angles  ·  C₀ = {summary['C0_mm']:.5f} mm",
        fontsize=14, fontweight="semibold",
    )
    figure.savefig(output, dpi=155, facecolor="white")
    plt.close(figure)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", required=True, type=Path)
    parser.add_argument("--summary", required=True, type=Path)
    parser.add_argument("--summary-sha", required=True)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    summary_sha = digest(args.summary)
    table_sha = digest(args.table)
    summary = json.loads(args.summary.read_bytes())
    if summary_sha != args.summary_sha or table_sha != summary["csv_sha256"]:
        raise ValueError("The signed 125-control table or summary has changed")
    if (summary["body"], summary["h_mm"], summary["full_counts"], summary["terminal_controls_measured"]) != (
        "D150", 0.6, 125, 5
    ):
        raise ValueError("The table does not represent the five measured D150 endpoint connections")
    with args.table.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    paths = {angle: [row for row in rows if int(row["degree"]) == angle] for angle in ANGLES}
    if len(rows) != 125:
        raise ValueError("Expected 125 signed control records")
    for angle, group in paths.items():
        claim = summary["by_angle"][str(angle)]
        if ([int(row["i"]) for row in group] != list(range(25))
            or not all(row["previous_field_link"] == "true" for row in group[1:])
            or not claim["terminal_connected_to_reference_zero"]
            or float(group[-1]["C_over_C0"]) != 0
            or group[-1]["x_sha256"] != claim["actual_i24_x_sha256"]):
            raise ValueError(f"The measured field chain is incomplete at {angle} degrees")

    args.out.mkdir(parents=True, exist_ok=True)
    png = args.out / (STEM + ".png")
    draw(paths, summary, png)
    receipt = {
        "table_sha256": table_sha,
        "summary_sha256": summary_sha,
        "renderer_sha256": digest(Path(__file__)),
        "png_filename": png.name,
        "png_bytes": png.stat().st_size,
        "png_sha256": digest(png),
        "matplotlib_version": matplotlib.__version__,
        "sampled_controls": len(rows),
        "positive_amplitude_controls": 120,
        "terminal_producer": summary["sources"]["terminal_producer"],
        "measured_zero_field_x_sha256": {str(k): v[-1]["x_sha256"] for k, v in paths.items()},
        "new_equilibria": 0,
        "new_source_integrations": 0,
    }
    (args.out / (STEM + "_png.json")).write_text(
        json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
