"""Plot observed load bounds up to the accepted outgoing angle in each grip case."""
import argparse
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from plot_measured_fold_spaces_and_grip_prefix_bounds_4f20805d import load_source


def draw(receipt, out):
    cases = {(c["thickness_mm"], c["waist"], c["lower_pole"]): c for c in receipt["cases"]}
    total = sum(c["accepted_controls"] for c in cases.values())
    if len(cases) != 16 or total != 219 or receipt["accepted_case_control_pairs"] != total or receipt["complete_first_return_paths"] != 0:
        raise ValueError("Different recorded grip control set")
    data = []
    for thickness in (.2, .4, .6, .8):
        row = []
        for waist, lower in (("fixed", "free_yaw"), ("fixed", "synchronous"), ("compliant", "free_yaw"), ("compliant", "synchronous")):
            case = cases[thickness, waist, lower]
            bounds = case["absolute_load_bounds"]
            last = case["through_outgoing_deg"]
            if abs(last - 5 * (case["accepted_controls"] - 1)) > 1e-8:
                raise ValueError("Different recorded outgoing control")
            opening = max(bounds[name]["absolute_load"] for name in ("plus_open_N", "minus_open_N"))
            torque = bounds["total_torque_Nm"]
            row.append((last, opening, torque["absolute_load"], torque["first_angle_deg"]))
        data.append(row)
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
    fig.suptitle("Natural-A grip trajectories  ·  219 accepted outgoing controls  ·  0/16 complete returns", fontsize=13)
    fig.savefig(out / "grip_first_return_measured_219_load_bounds_and_coverage.png", dpi=150)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--registration", required=True)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    raw = (args.base / args.registration).read_bytes()
    if hashlib.sha256(raw).hexdigest() != args.sha256:
        raise ValueError("Different figure registration")
    plan = json.loads(raw)
    receipt = load_source(args.base, plan["source"])
    args.out.mkdir(parents=True, exist_ok=True)
    draw(receipt, args.out)
    name = "grip_first_return_measured_219_load_bounds_and_coverage.png"
    data = (args.out / name).read_bytes()
    result = {"source": plan["source"], "images": [{"path": name, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}],
              "measured_grip_case_controls": 219, "complete_grip_return_paths": 0, "numerical_evaluations": 0}
    (args.out / "measured_grip_figure_source.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
