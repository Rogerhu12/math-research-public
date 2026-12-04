"""Draw five measured full-to-zero paths on their original 48-ring controls."""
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


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("table", "summary", "out"):
        parser.add_argument("--" + name, required=True, type=Path)
    parser.add_argument("--summary-sha", required=True)
    a = parser.parse_args()
    s = json.loads(a.summary.read_bytes())
    if sha(a.summary) != a.summary_sha or sha(a.table) != s["csv_sha256"]:
        raise ValueError("Table or summary differs from the registration")
    with a.table.open(encoding="utf-8", newline="") as reader:
        rows = list(csv.DictReader(reader))
    angles = (0, 30, 45, 60, 90)
    if len(rows) != 125 or s["full_counts"] != 125 or s["terminal_controls_measured"] != 5:
        raise ValueError("Expected five measured paths, including their own zero endpoints")
    fig, axes = plt.subplots(2, 3, figsize=(12, 7.2), sharex=True, layout="constrained")
    styles = (("U_J", "Total", "#1d2b36", "-"), ("Um_J", "Membrane", "#ac4e19", "-."),
              ("Ub_J", "Bending", "#007783", "--"))
    for angle, ax in zip(angles, axes.flat[:5], strict=True):
        group = [r for r in rows if int(r["degree"]) == angle]
        report = s["by_angle"][str(angle)]
        if ([int(r["i"]) for r in group] != list(range(25))
            or not all(r["previous_field_link"] == "true" and r["incoming_x_sha256"] == prev["x_sha256"]
                       for prev, r in zip(group[:-1], group[1:], strict=True))
            or float(group[-1]["C_over_C0"]) != 0 or not report["terminal_connected_to_reference_zero"]
            or group[-1]["x_sha256"] != report["actual_i24_x_sha256"]):
            raise ValueError(f"Broken measured field chain at {angle} degrees")
        ratio = [float(r["C_over_C0"]) for r in group]
        for key, _, color, pattern in styles:
            ax.plot(ratio, [1000 * float(r[key]) for r in group], linestyle=pattern, color=color,
                    linewidth=1.8 if key == "U_J" else 1.4, marker="o", markersize=2.8, markeredgewidth=0)
        ax.set_title(f"{angle}°", loc="left", fontsize=13, fontweight="semibold")
        ax.set(xlim=(-.035, 1.035), ylim=(0, None), xlabel="Prescribed amplitude  C/C₀")
        ax.set_xticks([0, .25, .5, .75, 1])
        ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
        ax.grid(axis="y", color="#d9dfe0", linewidth=.55)
        ax.tick_params(labelsize=9, labelbottom=True)
        ax.spines[["top", "right"]].set_visible(False)
    for ax in axes[:, 0]:
        ax.set_ylabel("Koiter energy (mJ)")
    legend = axes.flat[-1]
    legend.axis("off")
    handles = [Line2D([], [], label=label, color=color, linestyle=pattern, marker="o", markersize=3)
               for _, label, color, pattern in styles]
    legend.legend(handles=handles, title="Energy", loc="upper left", frameon=False)
    legend.text(.04, .47, "Each path follows 25 controls from full amplitude\n"
                "to its measured zero endpoint. The five ends\nmatch the common reference at this resolution.\n"
                "Adjacent displacement-space convergence is pending.",
                transform=legend.transAxes, va="top", fontsize=9.5, linespacing=1.5)
    fig.suptitle(f'{s["body"]} free shell · Fixed-amplitude energy at five azimuths\n'
                 f'h = {s["h_mm"]:g} mm  ·  {s["displacement_space"]}  ·  48 control rings  ·  '
                 f'{s["source_rule"]}  ·  C₀ = {s["C0_mm"]:.5f} mm', fontsize=13, fontweight="semibold")
    a.out.mkdir(parents=True, exist_ok=True)
    out = a.out / (a.table.stem + ".png")
    fig.savefig(out, dpi=155, facecolor="white")
    plt.close(fig)
    receipt = dict(png=out.name, bytes=out.stat().st_size, png_sha256=sha(out), table_sha256=s["csv_sha256"],
                   summary_sha256=a.summary_sha, renderer_sha256=sha(Path(__file__)),
                   matplotlib_version=matplotlib.__version__, controls=125, positive_amplitudes=120,
                   actual_zero_ends={str(k):s["by_angle"][str(k)]["actual_i24_x_sha256"] for k in angles},
                   terminal_producer=s["sources"]["terminal_producer"], new_source_integrations=0, new_equilibria=0)
    (a.out / (a.table.stem + "_figure_source.json")).write_text(
        json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
