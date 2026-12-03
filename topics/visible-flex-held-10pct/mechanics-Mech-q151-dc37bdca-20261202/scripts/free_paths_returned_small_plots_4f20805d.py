"""Render returned H150 and D150 K17 paths from their saved small tables only."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

BASE = Path(__file__).resolve().parents[1]
PLAN = BASE / "parameters/free_paths_small_plot_sources_4f20805d.json"
ANGLES = (0, 30, 45, 60, 90)
COLORS = ("#242f40", "#007f86", "#dc7c1c", "#b23868", "#6557ae")
COMPONENTS = ("total_J", "membrane_J", "bending_J")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_file(entry):
    name = entry["name"]
    if Path(name).name != name:
        raise ValueError("Invalid source filename")
    path = BASE / "results" / name
    if digest(path) != entry["sha256"] or ("size" in entry and path.stat().st_size != entry["size"]):
        raise ValueError(f"Changed published small table: {path}")
    return path


def extra_case(path):
    cfg = json.loads(path.read_bytes())
    name = re.fullmatch(r"free-all-(H150|D150)-h(\d{3})-K17", cfg["case"])
    if not name:
        raise ValueError("Expected a returned H150 or D150 K17 case")
    size, tag = name.groups()
    entry = {"id": f"{size}-h{tag}", "source_case": cfg["case"],
             "parameter_sha256": digest(path), "parameter_name": path.name}
    for field, suffix in (("summary", "summary_4f20805d.json"), ("states_csv", "states_4f20805d.csv")):
        filename = f"free_shell_{size}_h{tag}_K17_{suffix}"
        entry[field] = {"name": filename, "sha256": cfg["output_sha256"][field]}
    return entry


def load_case(entry, plan):
    summary_path = source_file(entry["summary"])
    table_path = source_file(entry["states_csv"])
    summary = json.loads(summary_path.read_bytes())
    size, thickness = entry["id"].split("-h")
    if (summary["case"] != entry["source_case"] or summary["case"] != f"free-all-{entry['id']}-K17"
            or summary["grid"] != plan["grid"] or summary["source_revision"] != plan["source_physics_revision"]
            or str(summary["run"]) != plan["run"] or summary["h_mm"] != int(thickness)/100):
        raise ValueError(f"Mismatch between source summary and requested case {entry['id']}")
    with table_path.open(newline="") as stream:
        reader = csv.DictReader(stream)
        legacy = "history" in reader.fieldnames
        branch = "history" if legacy else "branch"
        angle = "angle_deg" if legacy else "alpha_deg"
        keys = ["native_"+k if legacy else k for k in COMPONENTS]
        series = {}
        ordinal = {"amplitude": 0, "cycle": 0}
        energy_closure = 0.
        for row in reader:
            kind = row["kind"]
            if kind not in ordinal or int(row["ordinal"]) != ordinal[kind]:
                raise ValueError("Missing or unordered path record")
            ordinal[kind] += 1
            control, c = float(row[angle]), float(row["C_over_C0"])
            u, m, b = (float(row[k]) for k in keys)
            if not all(math.isfinite(v) for v in (control, c, u, m, b)):
                raise ValueError("Non-finite saved plot quantity")
            energy_closure = max(energy_closure, abs(u-m-b))
            key = (kind, row[branch], control if kind == "amplitude" else None)
            series.setdefault(key, []).append((control, c, u, m, b))
    if ordinal != {"amplitude": 250, "cycle": 74} or len(series) != 12:
        raise ValueError("Expected ten amplitude branches and the two phase histories")
    for a in ANGLES:
        for branch in ("from-full", "from-revolution"):
            rows = series["amplitude", branch, a]
            if len(rows) != 25 or any(abs(r[1] - ((24-i) if branch=="from-full" else i)/24) > 1e-8
                                      for i, r in enumerate(rows)):
                raise ValueError("Incomplete or mismatched fixed material controls")
    for branch, grid in (("forward", range(0, 181, 5)), ("return", range(180, -1, -5))):
        if [r[0] for r in series["cycle", branch, None]] != list(grid):
            raise ValueError("Incomplete forward or return phase controls")
    source = dict(case=summary["case"], summary_sha256=digest(summary_path), states_csv_sha256=digest(table_path),
                  official_artifact=summary["artifact"], counts=ordinal, native_energy_closure_max_J=energy_closure)
    if "parameter_sha256" in entry:
        source.update(parameter_name=entry["parameter_name"], parameter_sha256=entry["parameter_sha256"])
    return size, summary["h_mm"], series, source


def save_energy(out, case_id, size, h, series):
    fig, axes = plt.subplots(1, 3, figsize=(12.8, 4.6))
    for k, (ax, title) in enumerate(zip(axes, ("Total", "Membrane", "Bending")), 2):
        for angle, color in zip(ANGLES, COLORS):
            for branch, style in (("from-full", "-"), ("from-revolution", "--")):
                rows = series["amplitude", branch, angle]
                ax.plot([r[1] for r in rows], [1000*r[k] for r in rows], color=color, ls=style,
                        marker=".", ms=3.2, lw=1.45, label=f"{angle}°" if branch=="from-full" else None)
        ax.set(xlim=(1.01, -.01), xlabel="Lobe amplitude C / C₀", ylabel=f"{title} energy (mJ)")
    axes[0].legend(frameon=False, ncol=2, fontsize=8)
    fig.suptitle(f"{size}, h = {h:g} mm | Native K17 samples; spatial convergence pending", fontsize=12)
    fig.text(.5, .025, "Solid curves start at full amplitude. Dashed curves start at zero. Markers are saved controls.",
             ha="center", fontsize=8.5)
    fig.tight_layout(rect=(0, .06, 1, .92))
    path = out / f"q151_amplitude_{case_id.replace('-', '_')}_K17_4f20805d.png"
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return path


def save_phase(out, records):
    n = len(records)
    cols = min(3, n)
    fig, axes = plt.subplots(math.ceil(n/cols), cols, figsize=(4.0*cols, 3.25*math.ceil(n/cols)+.75),
                             squeeze=False, sharey=True)
    amplitudes = [row[1] for _, _, curves, _ in records.values() for branch in ("forward", "return")
                  for row in curves["cycle", branch, None]]
    ylim = (min(-.025, min(amplitudes)-.025), max(1.055, max(amplitudes)+.025))
    for ax, (_, (size, h, series, _)) in zip(axes.flat, records.items()):
        for branch, color, style in (("forward", "#007f86", "-"), ("return", "#b23868", "--")):
            rows = series["cycle", branch, None]
            ax.plot([r[0] for r in rows], [r[1] for r in rows], color=color, ls=style,
                    marker=".", ms=3.5, lw=1.4)
        ax.set(title=f"{size}, h = {h:g} mm", xlabel="Controlled azimuth α (deg)", xlim=(0, 180),
               ylim=ylim, xticks=(0, 45, 90, 135, 180))
        if ax.get_subplotspec().is_first_col():
            ax.set_ylabel("Lobe amplitude C / C₀")
    for ax in list(axes.flat)[n:]:
        ax.remove()
    fig.suptitle("Phase-controlled loading and return | Native K17; fine-grid stationarity pending", fontsize=12)
    fig.legend(handles=[Line2D([0],[0],color="#007f86",label="Forward"),
                        Line2D([0],[0],color="#b23868",ls="--",label="Return")],
               loc="lower center", frameon=False, ncol=2)
    fig.tight_layout(rect=(0, .045, 1, .94))
    name = "_".join(records).replace("-", "_")
    path = out / f"q151_phase_only_{name}_K17_4f20805d.png"
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, default=PLAN)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--extra-case-parameters", type=Path, action="append", default=[])
    parser.add_argument("--energy", nargs="+", help="Case IDs for separate energy figures; defaults to all")
    args = parser.parse_args()
    plan = json.loads(args.plan.read_bytes())
    if plan["schema"] != "q151-returned-smalltables-plot-sources-v1":
        raise ValueError("Wrong plot plan")
    cases = plan["cases"] + [extra_case(p) for p in args.extra_case_parameters]
    ids = [c["id"] for c in cases]
    emit = list(ids) if args.energy is None else args.energy
    if not ids or len(set(ids))!=len(ids) or len(set(emit))!=len(emit) or set(emit)-set(ids):
        raise ValueError("Missing, repeated or unknown plot cases")
    records = {c["id"]: load_case(c, plan) for c in cases}
    args.out.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size":10, "axes.spines.top":False, "axes.spines.right":False,
                         "figure.facecolor":"white","axes.grid":True,"grid.alpha":.18})
    paths = [save_energy(args.out, k, *records[k][:3]) for k in emit]
    paths.append(save_phase(args.out, records))
    if any(p.stat().st_size >= 5_000_000 for p in paths):
        raise ValueError("A rendered PNG exceeds the repository figure limit")
    receipt = dict(schema="q151-rendered-small-returned-table-figures-v1", source_run=plan["run"],
                   source_physics_revision=plan["source_physics_revision"], plan_sha256=digest(args.plan),
                   script_sha256=digest(Path(__file__)), matplotlib_version=matplotlib.__version__,
                   inputs={k:v[3] for k,v in records.items()}, new_equilibrium_solves=0, new_integrations=0,
                   physical_convergence_accepted=False, files={p.name:{"bytes":p.stat().st_size,"sha256":digest(p)}
                                                            for p in paths})
    (args.out/"q151_returned_small_tables_plot_receipt_4f20805d.json").write_text(json.dumps(receipt, indent=2)+"\n")


if __name__ == "__main__":
    main()
