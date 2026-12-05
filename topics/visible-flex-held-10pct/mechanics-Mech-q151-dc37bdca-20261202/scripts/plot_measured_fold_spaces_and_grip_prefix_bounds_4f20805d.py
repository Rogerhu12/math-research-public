"""Render the recorded M9/M11 fold comparisons and the measured high-order grip load bounds."""
import argparse
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def load_source(base, item):
    data = (base / item["path"]).read_bytes()
    if len(data) != item["bytes"] or hashlib.sha256(data).hexdigest() != item["sha256"]:
        raise ValueError("Changed measured quantity source " + item["path"])
    return json.loads(data)


def make_fold_plot(a45, a90, out):
    center = a45["alpha45"]
    rows = [center["adjacent_M9_M11_centers"]["G5"], a90["M9_to_M11_at_each_own_local_fold"]["G5"]]
    labels = ["45°", "90°"]
    fig = plt.figure(figsize=(8.5, 5.3), constrained_layout=True)
    grid = fig.add_gridspec(2, 2, height_ratios=(1.4, 0.8))
    for col, (field, ylabel, unit) in enumerate((("h_mm", "Fold thickness (µm)", 1000), ("C_mm", "Amplitude at fold (mm)", 1))):
        ax = fig.add_subplot(grid[0, col])
        for j, row in enumerate(rows):
            vals = [row[field][space] * unit for space in ("M9", "M11")]
            ax.plot([j - .09, j + .09], vals, color="#a5adb5", zorder=1)
            for k, value in enumerate(vals):
                ax.scatter(j - .09 + .18*k, value, marker=("o", "D")[k], color=("#215978", "#ac5336")[k],
                           s=47, label=("K65/M9", "K65/M11")[k] if j == 0 else None)
        ax.set(xlim=(-.44, 1.44), xticks=[0, 1], xticklabels=labels, ylabel=ylabel)
        ax.grid(axis="y", alpha=.20)
        ax.spines[["top", "right"]].set_visible(False)
        if col == 0:
            ax.legend(frameon=False, loc="best", fontsize=8)
    fields = ["h_mm", "C_mm", "energy_J", "membrane_J", "bending_J", "mid_abs", "exterior_abs", "interior_abs"]
    values = np.array([[100*abs(row[k]["M9"] - row[k]["M11"])/abs(row[k]["M11"]) for k in fields] for row in rows])
    ax = fig.add_subplot(grid[1, :])
    threshold_colors = np.where((values <= 2.)[:, :, None], [0.86, .92, .93], [0.96, .82, .73])
    ax.imshow(threshold_colors, aspect="auto", interpolation="nearest")
    for (i, j), value in np.ndenumerate(values):
        ax.text(j, i, f"{value:.2f}%", ha="center", va="center", fontsize=9)
    ax.set(yticks=[0, 1], yticklabels=labels, xticks=range(len(fields)),
           xticklabels=["h", "C", "Total U", "Membrane", "Bending", "Mid strain", "Outer strain", "Inner strain"])
    ax.tick_params(length=0, labelsize=8)
    ax.set_title("Relative to M11 at each fold  ·  orange exceeds 2%", fontsize=10)
    fig.suptitle("Measured finite-space fold centers at two prescribed orientations", fontsize=13)
    fig.savefig(out / "measured_fold_centers_M9_M11_and_adjacent_responses.png", dpi=155)
    plt.close(fig)


def make_grip_plot(previous, new, out):
    cases = {(v["thickness_mm"], v["waist"], v["lower_pole"]): v for v in previous["cases"]}
    fixed = cases[.6, "fixed", "free_yaw"]
    rows = new["accepted"]
    opening = fixed["absolute_load_bounds"]["plus_open_N"]
    baseline = int(fixed["accepted_controls"])
    if (len(rows) != 14 or baseline != 11 or opening["first_index"] != baseline-1
            or rows[baseline-1]["endpoint"] != opening["first_endpoint"]
            or [r["index"] for r in rows] != list(range(len(rows)))):
        raise ValueError("Different .6 mm fixed/free natural-A predecessors")
    data = []
    for thickness in (.2, .4, .6, .8):
        row = []
        for waist, lower in (("fixed","free_yaw"), ("fixed","synchronous"), ("compliant","free_yaw"), ("compliant","synchronous")):
            case = cases[thickness, waist, lower]
            bounds = case["absolute_load_bounds"]
            end = case["through_outgoing_deg"]
            op = max(bounds["plus_open_N"]["absolute_load"], bounds["minus_open_N"]["absolute_load"])
            tau = bounds["total_torque_Nm"]["absolute_load"]
            at = bounds["total_torque_Nm"]["first_angle_deg"]
            if case is fixed:
                for r in rows[baseline:]:
                    ob = r["observed"]
                    op = max(op, *map(abs, ob["finger_N"]))
                    t = abs(ob["drive_torque_Nm"])
                    if t > tau:
                        tau, at = t, r["theta_deg"]
                end = rows[-1]["theta_deg"]
            row.append((end,op,tau,at))
        data.append(row)
    if sum(c["accepted_controls"] for c in cases.values()) + len(rows) - baseline != 151:
        raise ValueError("Different accepted control inventory")
    table = np.asarray(data, dtype=float)
    labels = ["Fixed / free", "Fixed / sync", "Soft / free", "Soft / sync"]
    fig, axes = plt.subplots(1, 3, figsize=(11.0,4.1), constrained_layout=True, sharey=True)
    titles = ["Last sampled angle (°)", "Largest opening per finger (N)", "Largest |combined torque| (N·m)"]
    for col, (ax, title) in enumerate(zip(axes,titles)):
        vals = table[:,:,col]
        ax.imshow(vals, cmap="Blues", vmin=0, vmax=vals.max()*1.25, aspect="auto", interpolation="nearest")
        ax.set(xticks=range(4),xticklabels=labels,yticks=range(4),yticklabels=["0.2","0.4","0.6","0.8"],title=title)
        plt.setp(ax.get_xticklabels(), rotation=38, ha="right", fontsize=8)
        ax.tick_params(length=0)
        for (i,j), value in np.ndenumerate(vals):
            label = f"{value:.0f}°" if col == 0 else f"{value:.4g}"
            if col == 2 and abs(table[i,j,3] - table[i,j,0]) > 1e-6:
                label += f"\nat {table[i,j,3]:.0f}°"
            ax.text(j,i,label,ha="center",va="center",fontsize=9,
                    color="white" if value > vals.max()*.77 else "#152a3c")
        ax.title.set_fontsize(10)
    axes[0].set_ylabel("Thickness (mm)")
    fig.suptitle("Natural-A grip trajectories  ·  151 accepted controls  ·  observed load lower bounds", fontsize=13)
    fig.savefig(out / "grip_first_return_measured_151_load_bounds_and_coverage.png", dpi=150)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--registration", required=True)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    raw_plan = (args.base / args.registration).read_bytes()
    if hashlib.sha256(raw_plan).hexdigest() != args.sha256:
        raise ValueError("Different measured figure registration")
    plan = json.loads(raw_plan)
    sources = {k:load_source(args.base,v) for k,v in plan["sources"].items()}
    args.out.mkdir(exist_ok=True,parents=True)
    make_fold_plot(sources["a45"], sources["a90"], args.out)
    make_grip_plot(sources["148"], sources["H6FF"], args.out)
    names = ("measured_fold_centers_M9_M11_and_adjacent_responses.png", "grip_first_return_measured_151_load_bounds_and_coverage.png")
    records = []
    for name in names:
        data = (args.out / name).read_bytes()
        records.append(dict(path=name, bytes=len(data), sha256=hashlib.sha256(data).hexdigest()))
    receipt = dict(sources=plan["sources"], images=records, numerical_evaluations=0,
                   measured_grip_case_controls=151, complete_grip_return_paths=0)
    (args.out / "measured_figure_sources.json").write_text(json.dumps(receipt,indent=2) + "\n",encoding="utf-8")


if __name__ == "__main__":
    main()
