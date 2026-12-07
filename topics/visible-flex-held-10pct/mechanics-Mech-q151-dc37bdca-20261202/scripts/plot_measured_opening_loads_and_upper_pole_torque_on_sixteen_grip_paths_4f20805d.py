"""Plot the accepted natural-A grip paths from the full inventory and its signed updates."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

from matplotlib import get_data_path
from PIL import Image, ImageDraw, ImageFont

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
    image = Image.new("RGB", (1192, 577), "white")
    draw = ImageDraw.Draw(image)
    fontdir = Path(get_data_path()) / "fonts" / "ttf"
    def font(size, bold=False):
        return ImageFont.truetype(str(fontdir / ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")), size)
    ink, soft = "#132d43", "#405669"
    def put(x, y, value, face, color=ink, anchor="lm"):
        draw.text((x, y), value, fill=color, font=face, anchor=anchor)
    title, small, body, heading, value = font(27, True), font(14), font(16), font(18, True), font(17, True)
    put(30, 38, "Grip loads along the first rotation and return", title)
    put(30, 75, f"{count} accepted controls   |   {nfull} complete sampled paths   |   {len(rows)-nfull} path prefixes", body, soft)
    maxima = (max(max(r["plus_open_N_absolute_load"], r["minus_open_N_absolute_load"]) for r in rows),
              max(r["upper_torque_Nm_absolute_load"] for r in rows))
    for panel, left in enumerate((30, 617)):
        put(left, 125, ("Opening force per finger (N)", "Upper-pole torque magnitude (N·m)")[panel], heading)
        put(left, 153, ("Top: plus finger     Bottom: minus finger", "Second line: equivalent tangential force per finger (N)")[panel], small, soft)
        put(left, 198, "mm", small)
        for col, label in enumerate(LABELS):
            put(left + 52 + 125 * col + 61, 198, label, small, anchor="mm")
        for i, row in enumerate(rows):
            ri, ci = divmod(i, 4)
            x, y = left + 52 + 125 * ci, 221 + 65 * ri
            if ci == 0:
                put(left, y + 30, f"{row['thickness_mm']:.1f}", body)
            fplus, fminus = (row[k + "_absolute_load"] for k in LOADS[:2])
            torque = row["upper_torque_Nm_absolute_load"]
            mag = (max(fplus, fminus), torque)[panel]
            frac = mag / maxima[panel] if maxima[panel] else 0
            color = ((57, 120, 166), (53, 131, 126))[panel]
            # Each panel uses its own scale from zero to its measured maximum.
            fill = tuple(round(250 - (250 - c) * (0.12 + .50 * frac)) for c in color)
            draw.rectangle((x, y, x + 121, y + 60), fill=fill)
            if row["complete_first_return"]:
                draw.rectangle((x, y, x + 121, y + 60), outline=ink, width=3)
            a, b = ((f"{fplus:.5g}", f"{fminus:.5g}") if panel == 0 else
                    (f"{torque:.5g}", f"{row['upper_tangential_per_finger_N']:.4g} N"))
            put(x + 61, y + 18, a, value, anchor="mm")
            put(x + 61, y + 42, b, body, anchor="mm")
    put(30, 509, "Outlined cells: complete 0° → 360° → 0° sampled path. Other cells: largest accepted values through the last recorded control.", small, soft)
    put(30, 538, f"Tangential force assumes equal sharing by two fingers at {1000*radius:g} mm radius: |upper torque| / {2*radius:g} m.", small, soft)
    best = None
    for colors in (64, 32, 16):
        buffer = io.BytesIO()
        image.quantize(colors, dither=Image.Dither.NONE).save(buffer, format="PNG", optimize=True)
        data = buffer.getvalue()
        if best is None or len(data) < len(best):
            best = data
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
