"""Render only the actual signed prefix of a canonical material phase history.

This postprocessor reads small result documents and the published CSV. It does
not read coefficient arrays, solve a shell state, or decide stability/convergence.
"""
import argparse
import csv
import hashlib
import json
import math
import os
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def signed_document(out, name, checksum):
    relative = Path(name)
    require(not relative.is_absolute() and ".." not in relative.parts, "Invalid result member")
    path = out / relative
    require(path.is_file() and not path.is_symlink() and sha(path) == checksum,
            "Changed actual point document: " + name)
    return json.loads(path.read_bytes())


def prepare(out):
    table = out / "phase_history.csv"
    source_path, summary_path = out / "source.json", out / "path_summary.json"
    if not all(p.is_file() for p in (table, source_path, summary_path)):
        return None
    source = json.loads(source_path.read_bytes())
    summary = json.loads(summary_path.read_bytes())
    if not ("fixed_dictionary_chart" in source and "actual_rows" in summary
            and "expected_degrees" in summary):
        return None
    expected, actual = summary["expected_degrees"], summary["actual_rows"]
    require(source["contract"] == summary["contract"] and source["degrees"] == expected,
            "Different actual history contract")
    with table.open(newline="") as stream:
        csv_rows = list(csv.DictReader(stream))
    require(len(csv_rows) == len(actual) <= len(expected) and len(actual) > 0,
            "Different completed history prefix")
    metrics = ("C_mm", "C_over_C0", "total_J", "membrane_J", "bending_J", "torque_Nm",
               "membrane_peak_abs", "exterior_peak_abs", "interior_peak_abs", "maximum_surface_abs")
    result_names = dict(C_mm="C_mm", C_over_C0="C_over_C0", total_J="total_J",
        membrane_J="membrane_J", bending_J="bending_J", torque_Nm="torque_Nm",
        membrane_peak_abs="quadrature_mid_abs", exterior_peak_abs="quadrature_exterior_abs",
        interior_peak_abs="quadrature_interior_abs", maximum_surface_abs="maximum_surface_abs")
    records, rows = [], []
    nout = expected.index(max(expected))
    for i, (raw, record) in enumerate(zip(csv_rows, actual)):
        require(int(raw["index"]) == record["index"] == i
                and float(raw["degree"]) == record["degree"] == expected[i]
                and raw["leg"] == record["leg"] == ("out" if i <= nout else "return"),
                "A plotted row does not follow the actual loading order")
        require(raw["source_stationarity_both"] == "True" and record["source_stationarity_both"],
                "A plotted prefix contains an unresolved point")
        row = dict(index=i, degree=record["degree"], leg=record["leg"])
        for key in metrics:
            value = float(raw[key])
            require(math.isfinite(value) and value == record[key], "Changed CSV value " + key)
            row[key] = value
        member = record["document"]
        require(raw["document"] == (member or "") and
                raw["document_sha256"] == (record["document_sha256"] or ""),
                "Changed CSV provenance")
        if member is None:
            require(i == 0 and record.get("exact_model_identity") == "X=A"
                    and record["field"].get("analytic_undeformed_A")
                    and row["C_over_C0"] == 1 and all(row[k] == 0 for k in metrics[2:]),
                    "The analytic initial row is not natural A")
        else:
            point = signed_document(out, member, record["document_sha256"])
            require(point["field"] == record["field"] and
                    point["node_contract"] == record["node_contract"] and
                    point["source_stationarity_both"], "Changed actual parent-state record")
            require(point["size"] == source["size"] and point["h_mm"] == source["h_mm"],
                    "Different plotted shell")
            for key, observed in result_names.items():
                require(row[key] == point["G5"][observed], "Changed actual point value " + key)
        records.append(dict(index=i, degree=record["degree"], leg=record["leg"],
            document=member, document_sha256=record["document_sha256"],
            x_sha256=record["field"].get("x_sha256"), node_contract=record["node_contract"]))
        rows.append(row)
    complete = len(actual) == len(expected)
    require(complete == summary["full_control_history_complete"],
            "Incorrect completed-history flag")
    return source, summary, rows, records, nout


def signed_work(rows):
    return sum(.5 * (a["torque_Nm"] + b["torque_Nm"]) *
               math.radians(b["degree"] - a["degree"]) for a, b in zip(rows, rows[1:]))


def absolute_work(rows):
    return sum(.5 * (abs(a["torque_Nm"]) + abs(b["torque_Nm"])) *
               abs(math.radians(b["degree"] - a["degree"])) for a, b in zip(rows, rows[1:]))


def render(out):
    prepared = prepare(out)
    if prepared is None:
        return
    source, summary, rows, records, nout = prepared
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False})
    folder = out / "phase_history_figures"
    folder.mkdir(exist_ok=True)
    complete = summary["full_control_history_complete"]
    status = ("Complete source-equilibrium history" if complete else "Actual computed prefix")
    subtitle = f"{status}: {len(rows)}/{len(summary['expected_degrees'])} controls"
    title = f"{source['size']}, h = {source['h_mm']:g} mm; fixed material F5"
    footer = "Source equilibria only; phase-step, deformation-space and stability assessments remain separate."
    outward = rows[:min(len(rows), nout + 1)]
    returning = rows[nout:] if len(rows) > nout + 1 else []
    figures = {}

    def style(ax, ylabel):
        ax.set_xlim(0, 180)
        ax.set_xticks(range(0, 181, 30))
        ax.set_xlabel("Lobe orientation alpha (degrees)")
        ax.set_ylabel(ylabel)
        ax.grid(alpha=.22)

    def series(ax, key, color, label, factor=1):
        if outward:
            ax.plot([r["degree"] for r in outward], [factor*r[key] for r in outward],
                    color=color, lw=1.7, label=label + " / loading")
        if returning:
            ax.plot([r["degree"] for r in returning], [factor*r[key] for r in returning],
                    color=color, lw=1.7, ls="--", label=label + " / unloading")

    def save(fig, name):
        fig.suptitle(title + "\n" + subtitle, y=.98, fontsize=11)
        fig.text(.02, .015, footer, fontsize=7.2)
        fig.tight_layout(rect=(0, .04, 1, .91))
        target = folder / name
        fig.savefig(target, dpi=180, facecolor="white")
        plt.close(fig)
        require(target.stat().st_size < 5_000_000, "Figure exceeds the file-size limit")
        figures[str(target.relative_to(out))] = dict(bytes=target.stat().st_size, sha256=sha(target))

    fig, ax = plt.subplots(figsize=(8.4, 4.8))
    series(ax, "C_mm", "#1368aa", "C")
    ax.axhline(rows[0]["C_mm"], color=".55", lw=1, ls=":", label="Natural A amplitude")
    style(ax, "Material lobe amplitude C (mm)")
    ax.legend(fontsize=8.5)
    save(fig, "amplitude_vs_orientation.png")

    fig, ax = plt.subplots(figsize=(8.4, 5.0))
    series(ax, "total_J", "#292929", "Total")
    series(ax, "membrane_J", "#ba5c18", "Membrane")
    series(ax, "bending_J", "#1368aa", "Bending")
    style(ax, "Shell energy (J)")
    ax.ticklabel_format(axis="y", style="sci", scilimits=(-3, 3))
    ax.legend(fontsize=8.2, ncols=2 if returning else 1)
    save(fig, "energies_vs_orientation.png")

    fig, axes = plt.subplots(2, 1, figsize=(8.4, 7.8))
    series(axes[0], "torque_Nm", "#5540a0", "Torque")
    style(axes[0], "Generalized torque (N m)")
    series(axes[1], "membrane_peak_abs", "#666666", "Membrane peak", 100)
    series(axes[1], "exterior_peak_abs", "#ba5c18", "Exterior peak", 100)
    series(axes[1], "interior_peak_abs", "#1368aa", "Interior peak", 100)
    style(axes[1], "Absolute strain peak (%)")
    for ax in axes:
        ax.legend(fontsize=8, ncols=2 if returning else 1)
    save(fig, "torque_and_strains_vs_orientation.png")

    forward = {r["degree"]: r for r in outward}
    pairs = [(forward[r["degree"]], r) for r in rows[nout+1:]
             if r["degree"] in forward]
    differences = {key: max((abs(a[key]-b[key]) for a, b in pairs), default=None)
                   for key in ("C_mm", "total_J", "torque_Nm", "maximum_surface_abs")}
    cycle = None
    if complete:
        load_work, unload_work = signed_work(outward), signed_work(rows[nout:])
        load_absolute, unload_absolute = absolute_work(outward), absolute_work(rows[nout:])
        absolute_cycle = load_absolute + unload_absolute
        energy_change = rows[-1]["total_J"] - rows[0]["total_J"]
        cycle = dict(trapezoidal_loading_J=load_work, trapezoidal_unloading_J=unload_work,
            trapezoidal_net_J=load_work+unload_work,
            trapezoidal_loading_absolute_work_J=load_absolute,
            trapezoidal_unloading_absolute_work_J=unload_absolute,
            trapezoidal_absolute_cycle_work_J=absolute_cycle,
            net_work_relative_to_absolute_cycle_work=(load_work+unload_work)/absolute_cycle
                if absolute_cycle > 0 else None,
            final_minus_initial_shell_energy_J=energy_change,
            net_work_minus_endpoint_energy_change_J=load_work+unload_work-energy_change,
            closed_branch_or_hysteresis_classified=False,
            reason="Signed work is a sampled numerical integral; classification needs the independent adjacent-step and stability comparisons.")
    metadata = dict(schema="q151-actual-phase-history-figures-v1",
        source_commit=os.environ.get("GITHUB_SHA"), run_id=os.environ.get("GITHUB_RUN_ID"),
        attempt=os.environ.get("GITHUB_RUN_ATTEMPT"), case=os.environ.get("CASE"),
        contract=source["contract"], size=source["size"], h_mm=source["h_mm"],
        parameter_sha256=source["parameter_sha256"], script_sha256=sha(Path(__file__)),
        csv_sha256=sha(out/"phase_history.csv"), source_document_sha256=sha(out/"source.json"),
        summary_sha256=sha(out/"path_summary.json"), actual_controls=len(rows),
        requested_controls=len(summary["expected_degrees"]), last_actual_degree=rows[-1]["degree"],
        last_actual_leg=rows[-1]["leg"], full_control_history_complete=complete,
        source_stationarity_both_for_plotted_rows=True, no_uncomputed_tail_drawn=True,
        phase_step_convergence_complete=summary["phase_step_convergence_complete"],
        complete_deformed_stability_classification=summary["complete_deformed_stability_classification"],
        full_space_convergence_complete=summary["full_space_convergence_complete"],
        actual_return_pairs=len(pairs), maximum_same_angle_absolute_differences=differences,
        cycle_work=cycle, actual_documents=records, figures=figures)
    target = folder / "figures.json"
    target.write_text(json.dumps(metadata, indent=2, ensure_ascii=False)+"\n")
    require(target.stat().st_size < 100_000, "Figure metadata exceeds the small-receipt limit")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        render(args.out)
    except Exception as exc:
        args.out.mkdir(parents=True, exist_ok=True)
        (args.out/"phase_history_figure_error.json").write_text(json.dumps(
            dict(status="postprocessing_failed", exception=type(exc).__name__, reason=str(exc)),
            indent=2)+"\n")
        raise


if __name__ == "__main__":
    main()
