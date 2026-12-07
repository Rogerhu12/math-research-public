"""Plot the accepted natural-A grip paths from the full inventory and its signed updates."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle
from PIL import Image

from plot_measured_fold_spaces_and_grip_prefix_bounds_4f20805d import load_source


THICKNESSES = (0.2, 0.4, 0.6, 0.8)
GRIPS = (("fixed", "free_yaw"), ("fixed", "synchronous"),
         ("compliant", "free_yaw"), ("compliant", "synchronous"))
LOADS = ("plus_open_N", "minus_open_N", "upper_torque_Nm", "lower_torque_Nm", "total_torque_Nm")
LABELS = ("Fixed / free", "Fixed / sync", "Soft / free", "Soft / sync")


def case_key(row):
    return f"{row['thickness_mm']}/{row['waist']}/{row['lower_pole']}"


def inventory(base, receipts):
    first, *updates = receipts
    doc = load_source(base, first)
    cases = {case_key(row): row for row in doc["cases"]}
    expected = {f"{h}/{w}/{l}" for h in THICKNESSES for w, l in GRIPS}
    count = sum(row["accepted_controls"] for row in cases.values())
    if set(cases) != expected or len(doc["cases"]) != 16 or count != doc["accepted_case_control_pairs"]:
        raise ValueError("Full inventory case set or accepted count changed")
    parent = first["path"]
    for entry in updates:
        doc = load_source(base, entry)
        row = doc["updated_case"]
        key = case_key(row)
        if doc["previous_receipt"] != parent or doc["previous_accepted_case_control_pairs"] != count:
            raise ValueError("Discontinuous receipt chain at " + entry["path"])
        extra = row["accepted_controls"] - cases[key]["accepted_controls"]
        if extra <= 0 or count + extra != doc["accepted_case_control_pairs"]:
            raise ValueError("Different case or increment at " + entry["path"])
        cases[key] = row
        count += extra
        parent = entry["path"]
    complete = {k for k, c in cases.items() if c.get("last_leg") == "return" and c.get("last_control_deg") == 0}
    if len(complete) != doc["complete_first_return_paths"]:
        raise ValueError("Returned path count differs from published count")
    if "coverage" in doc and set(doc["coverage"]["complete_first_return_cases"]) != complete:
        raise ValueError("Returned path identities differ from the receipt")
    return cases, complete, count, doc["observed_maxima_across_cases"]


def measured_rows(cases, complete, radius):
    rows = []
    for h in THICKNESSES:
        for waist, lower in GRIPS:
            key = f"{h}/{waist}/{lower}"
            c = cases[key]
            row = dict(thickness_mm=h, waist=waist, lower_pole=lower, accepted_controls=c["accepted_controls"],
                       complete_first_return=key in complete, through_outgoing_deg=c["through_outgoing_deg"],
                       last_leg=c.get("last_leg", "outgoing"), last_control_deg=c.get("last_control_deg", c["through_outgoing_deg"]),
                       last_endpoint=c["current_endpoint"])
            for name in LOADS:
                data = c["absolute_load_bounds"][name]
                if abs(data["signed_first_value"]) != data["absolute_load"]:
                    raise ValueError("Inconsistent signed peak for " + key + "/" + name)
                if name in ("plus_open_N", "minus_open_N") and data["signed_first_value"] < 0:
                    raise ValueError("Signed opening magnitude requires separate positive maximum for " + key)
                for field in ("absolute_load", "signed_first_value", "first_angle_deg", "first_index", "sampled_ties", "first_endpoint"):
                    row[name + "_" + field] = data[field]
                # In the recorded 5-degree sequence the outward 360-degree turn is node 72.
                row[name + "_first_leg"] = "return" if data["first_index"] > 72 else "outgoing"
            row["upper_tangential_per_finger_N"] = row["upper_torque_Nm_absolute_load"] / (2 * radius)
            rows.append(row)
    return rows


def figure(rows, count, nfull, radius, target):
    dpi = 100
    ink, secondary = "#172f41", "#415969"
    panels = (
        ("Opening force per finger (N)", "First line: plus finger     Second: minus finger", "#86b5d2"),
        ("Upper-pole torque magnitude (N·m)", "Second line: tangential force per finger (N)", "#84bcb5"),
    )
    raw = io.BytesIO()
    with plt.rc_context({"font.family": "DejaVu Sans", "font.size": 10,
                         "figure.facecolor": "white", "savefig.facecolor": "white"}):
        fig, axs = plt.subplots(1, 2, figsize=(11.92, 5.77), dpi=dpi)
        fig.subplots_adjust(left=.075, right=.982, bottom=.211, top=.678, wspace=.19)
        fig.text(.033, .955, "Grip loads along the first natural-A rotation and return",
                 size=19, weight="bold", color=ink, va="top")
        fig.text(.033, .864, f"{count} accepted controls    ·    {nfull} complete sampled paths    ·    "
                 f"{len(rows)-nfull} path prefixes", size=11, color=secondary)
        for panel, (ax, (title, note, endcolor)) in enumerate(zip(axs, panels)):
            if panel == 0:
                values = [max(r["plus_open_N_absolute_load"], r["minus_open_N_absolute_load"]) for r in rows]
            else:
                values = [r["upper_torque_Nm_absolute_load"] for r in rows]
            grid = [values[i:i + 4] for i in range(0, len(rows), 4)]
            cmap = LinearSegmentedColormap.from_list("measured", ["#f1f5f6", endcolor])
            ax.imshow(grid, cmap=cmap, vmin=0, vmax=max(values) or 1, interpolation="nearest", aspect="auto")
            ax.text(0, 1.214, title, transform=ax.transAxes, size=13, weight="bold", color=ink)
            ax.text(0, 1.125, note, transform=ax.transAxes, size=9, color=secondary)
            ax.set_xticks(range(4), labels=LABELS)
            ax.set_yticks(range(4), labels=[f"{h:.1f}" for h in THICKNESSES])
            ax.xaxis.tick_top()
            ax.tick_params(axis="both", length=0, labelsize=9, colors=ink, pad=5)
            ax.set_ylabel("Thickness (mm)", color=ink)
            for spine in ax.spines.values():
                spine.set_visible(False)
            for j in range(5):
                ax.axhline(j - .5, color="white", linewidth=2)
                ax.axvline(j - .5, color="white", linewidth=2)
            for i, row in enumerate(rows):
                y, x = divmod(i, 4)
                if row["complete_first_return"]:
                    ax.add_patch(Rectangle((x - .475, y - .475), .95, .95,
                                           facecolor="none", edgecolor=ink, linewidth=1.5))
                if panel == 0:
                    top = f"{row['plus_open_N_absolute_load']:.5g}"
                    bottom = f"{row['minus_open_N_absolute_load']:.5g}"
                else:
                    top = f"{row['upper_torque_Nm_absolute_load']:.5g}"
                    bottom = f"{row['upper_tangential_per_finger_N']:.4g} N"
                ax.text(x, y - .16, top, ha="center", va="center", size=11, weight="bold", color=ink)
                ax.text(x, y + .18, bottom, ha="center", va="center", size=10, color=ink)
        fig.text(.033, .130, "Outlined cells cover a sampled 0° → 360° → 0° cycle. For an unfinished path, "
                 "its sampled peak bounds the maximum over that same numerical path from below.", size=8.7, color=secondary)
        fig.text(.033, .077, f"Tangential force assumes equal sharing by two fingers at {1000*radius:g} mm radius: "
                 f"|upper-pole torque| / {2*radius:g} m.", size=9, color=secondary)
        fig.savefig(raw, format="png", dpi=dpi)
        plt.close(fig)

    # Keep the scientific drawing at full pixel dimensions during palette compression.
    raw.seek(0)
    with Image.open(raw) as source:
        rgb = source.convert("RGB")
    best = raw.getvalue()
    for colors in (64, 32, 16):
        encoded = io.BytesIO()
        rgb.quantize(colors, dither=Image.Dither.NONE).save(encoded, format="PNG", optimize=True)
        if encoded.tell() < len(best):
            best = encoded.getvalue()
        if len(best) <= 50000:
            break
    if len(best) >= 5000000:
        raise ValueError("PNG exceeds the project size limit")
    target.write_bytes(best)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--registration", required=True)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    raw = (args.base / args.registration).read_bytes()
    if hashlib.sha256(raw).hexdigest() != args.sha256:
        raise ValueError("Changed figure registration")
    config = json.loads(raw)
    radius = config["finger_radius_m"]
    if radius != .01:
        raise ValueError("Expected 10 mm fingertip radius")
    cases, complete, count, maxima = inventory(args.base, config["receipts"])
    rows = measured_rows(cases, complete, radius)
    args.out.mkdir(parents=True, exist_ok=True)
    stem = f"sixteen_grip_paths_opening_and_upper_torque_{count}_controls"
    with (args.out / (stem + ".csv")).open("w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    summary = dict(accepted_controls=count, complete_paths=sorted(complete), incomplete_paths=16-len(complete),
                   scope="Sampled extrema on the first natural-A path. Prefix extrema give lower bounds on whole-cycle maxima.",
                   receipts=config["receipts"], finger_radius_m=radius,
                   equal_share_tangential_force="abs(upper_torque_Nm)/(2*finger_radius_m)",
                   observed_maxima_across_cases=maxima, csv=stem + ".csv")
    (args.out / (stem + ".json")).write_text(json.dumps(summary, separators=(",", ":")) + "\n", encoding="utf-8")
    figure(rows, count, len(complete), radius, args.out / (stem + ".png"))


if __name__ == "__main__":
    main()
