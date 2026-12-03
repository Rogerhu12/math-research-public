"""Plot fixed-amplitude profiles and genuine native-predecessor angle samples from frozen scalar receipts."""
import argparse
import json
import os
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
from matplotlib.transforms import blended_transform_factory

from amplitude_collect import ROOT, compare, digest, emit_csv, load_runs, select_candidates
from amplitude_plots import ENERGY, STYLE, handle, save, trace


def checked(info):
    path = ROOT / info["path"]
    if path.suffix != ".json" or not path.resolve().is_relative_to(ROOT / "results"):
        raise ValueError("Input must be an engineering result JSON")
    if digest(path) != info["sha256"]:
        raise ValueError("Frozen source digest differs: " + path.name)
    return path


def serial_rows(info):
    path = checked(info)
    table = json.loads(path.read_text())
    if table["schema"] != "q151.serial-native-scalar-table.v1" or table["protocol"] != "native_predecessor":
        raise ValueError("Unsupported scalar trajectory")
    if "pieces" in table:
        raise ValueError("Freeze all physical interval receipts before plotting this dense trajectory")
    result = []
    previous = None
    for packed in table["rows"]:
        row = dict(zip(table["columns"], packed, strict=True))
        for key in list(row):
            if key.endswith("_i"):
                value = row.pop(key)
                row[key[:-2]] = table["hashes"][value] if value is not None else None
        if (row.get("accepted_step") is not True or row.get("readback_polish_state_hash_match") is not True or
                (previous is not None and row["parent_state_sha256"] != previous)):
            raise ValueError("Incomplete native state identity or broken predecessor")
        previous = row["state_sha256"]
        row.update(receipt_sha256=info["sha256"], case_id=table["case_id"], size=table["size"], h_mm=table["h_mm"],
                   level=table["level"], mesh_order=info["mesh_order"], frame=table["frame"],
                   family_order=table["family_order"], angle_step_deg=table["angle_step_deg"],
                   trajectory_fingerprint=table["trajectory_fingerprint"],
                   angular_step_check="unresolved", spatial_check="unresolved")
        result.append(row)
    return result


def level_labels(rows, key):
    return [(order, level, ("#315899", "#bb5f32", "#34856a")[i % 3], ("o", "s", "^")[i % 3])
            for i, (order, level) in enumerate(sorted({(r[key],r["level"]) for r in rows}))]


def mesh_name(level):
    return level.rsplit("-L", 1)[-1].replace("x", " × ")


def panels(case_count, title, caption, handles):
    height = case_count * 2.25 + 1.50
    fig, axes = plt.subplots(case_count, 3, figsize=(11.8, height), squeeze=False)
    fig.text(.075, 1-.11/height, title, fontsize=16, fontweight="bold", va="top")
    fig.text(.075, 1-.44/height, caption, fontsize=9.5, va="top")
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(.069, 1-.66/height),
               ncol=min(len(handles), 6), borderaxespad=0)
    fig.subplots_adjust(left=.132, right=.975, top=1-1.18/height, bottom=.53/height,
                        hspace=.54, wspace=.39)
    for first_column in axes[:, 0]:
        # Keep row labels in their own fixed gutter even when tick widths vary by thickness.
        first_column.yaxis.set_label_coords(
            .035, .5, transform=blended_transform_factory(fig.transFigure, first_column.transAxes))
    return fig, axes


def fixed_figure(rows, out):
    groups = sorted({(r["size"],r["h_mm"],r["alpha_deg"]) for r in rows})
    levels = level_labels(rows, "level_order")
    handles = [handle(c, mesh_name(l), marker=m, ls="--", filled=False) for _,l,c,m in levels]
    fig, axes = panels(len(groups), "Elastic energy along fixed-amplitude shell profiles",
                       "Each mesh shows one sampled solution per amplitude. Dashed segments have unresolved spatial checks.",
                       handles)
    for index, (size,h,alpha) in enumerate(groups):
        group = [r for r in rows if (r["size"],r["h_mm"],r["alpha_deg"]) == (size,h,alpha)]
        for j, key in enumerate(ENERGY):
            ax = axes[index,j]
            if index == 0:
                ax.set_title(ENERGY[key] + " energy (J)", fontsize=11.5)
            if j == 0:
                ax.set_ylabel(f"{size},  {h:g} mm\n" + rf"$\alpha={alpha:g}^\circ$")
            if index == len(groups)-1:
                ax.set_xlabel(r"$C/C_0$")
            ax.set_xlim(1.025,-.025)
            ax.set_xticks([1,.75,.5,.25,0])
            ax.yaxis.set_major_locator(MaxNLocator(4, min_n_ticks=3))
            for order, level, color, marker in levels:
                line = sorted((r for r in group if r["level_order"]==order), key=lambda r:-r["fraction"])
                if line:
                    trace(ax,line,"fraction",key,color,marker)
    return save(fig, out/"fixed_amplitude_energy_profiles.png")


def native_figure(rows, out):
    groups = sorted({(r["size"],r["h_mm"]) for r in rows})
    levels = level_labels(rows, "mesh_order")
    handles = [handle(c, mesh_name(l), marker=m, ls="--", filled=False) for _,l,c,m in levels]
    reverse = any(r["branch"]=="reverse" for r in rows)
    if reverse:
        handles.append(handle("#333333", "Return", marker="x", ls="--", filled=False))
    caption = ("Native states carried forward at each angle. Dashed segments have unresolved spatial or angle-step checks."
               if reverse else "Forward samples reached at each mesh. Dashed segments have unresolved spatial or angle-step checks.")
    fig, axes = panels(len(groups), "Orientation-controlled shell response", caption, handles)
    fields = (("C_mm","Lobe amplitude (mm)"),("U_J","Elastic energy (J)"),("torque_Nmm","Driving torque (N mm)"))
    for i, (size,h) in enumerate(groups):
        subset = [r for r in rows if (r["size"],r["h_mm"])==(size,h)]
        for j,(key,title) in enumerate(fields):
            ax = axes[i,j]
            if i == 0:
                ax.set_title(title, fontsize=11.5)
            if j == 0:
                ax.set_ylabel(f"{size},  {h:g} mm")
            if i == len(groups)-1:
                ax.set_xlabel(r"Material orientation $\alpha$ (degrees)")
            for order, _, color, marker in levels:
                for branch in ("forward", "reverse"):
                    line = [r for r in subset if r["mesh_order"]==order and r["branch"]==branch]
                    if line:
                        trace(ax,line,"alpha_deg",key,color,marker if branch=="forward" else "x")
            ax.yaxis.set_major_locator(MaxNLocator(5,min_n_ticks=3))
            ax.xaxis.set_major_locator(MaxNLocator(6,min_n_ticks=3))
    return save(fig, out/"native_orientation_response.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    cfg = json.loads(args.request.read_text())
    args.out.mkdir(parents=True, exist_ok=True)
    if any(args.out.iterdir()):
        raise ValueError("Output directory must be empty")
    files = [checked(item) for item in cfg["fixed_receipts"]]
    fixed, receipts = load_runs(files, selected_frame="polar_caps")
    engineering = ROOT / "results/engineering_summary.json"
    ref = json.loads(engineering.read_text())["fine"]["models"]["q151"]["bending_max_J"]
    adjacent = compare(fixed, ref)
    select_candidates(fixed)
    serial = [r for info in cfg["serial_receipts"] for r in serial_rows(info)]
    physical_keys = [(r["case_id"],r["mesh_order"],r["branch"],r["alpha_deg"]) for r in serial]
    if len(set(physical_keys)) != len(physical_keys):
        raise ValueError("Duplicate physical angle or mixed serial protocol")
    fixed_fields = ("receipt_id","run_id","size","h_mm","frame","family_order","level","level_order",
                    "direction","alpha_deg","fraction","C_mm","U_J","Um_J","Ub_J","dU_dC_N","torque_Nmm",
                    "mid_peak_pct","face_peak_pct","native_projected_gradient_dual_norm",
                    "native_polish_stationarity_pass","native_hessian_stable","state_sha256",
                    "native_quadrature_identity","native_peak_grid_identity","selected_for_plot","spatial_check")
    emit_csv(args.out, "fixed_profile_points", [{k:r.get(k) for k in fixed_fields} for r in fixed])
    emit_csv(args.out, "fixed_spatial_comparisons", adjacent)
    emit_csv(args.out, "serial_angle_points", serial)
    with plt.rc_context(STYLE):
        fixed_figure([r for r in fixed if r["selected_for_plot"]], args.out)
        native_figure(serial, args.out)
    outputs = {p.name:dict(bytes=p.stat().st_size,sha256=digest(p)) for p in sorted(args.out.iterdir())}
    if max(v["bytes"] for v in outputs.values()) > 5_000_000:
        raise ValueError("Output exceeds the 5 MB cap")
    manifest = dict(analysis_run=os.environ.get("GITHUB_RUN_ID","local"), source_ref=cfg["source_ref"],
                    data_ref=cfg["data_ref"], helper_sha256=digest(__file__), request_sha256=digest(args.request),
                    fixed_receipts=receipts, serial_receipts=cfg["serial_receipts"], fixed_rows=len(fixed),
                    serial_rows=len(serial), physical_solves=0, arrays_opened=0, files=outputs)
    (args.out/"figure_sources.json").write_text(json.dumps(manifest, indent=2, allow_nan=False)+"\n")


if __name__ == "__main__":
    main()
