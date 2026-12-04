"""Receive the measured positive-amplitude tables, figures and seven sampled peaks."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path

CASE = "H150-h010-a60-seven-actual-material-peaks-and-two-thickness-E-C-tables"
FOLDER = Path("results/runs/47267791095") / ("extension-1-" + CASE)
MANIFEST = "b8b34f12e3f0772a540d0d057a1cf64b04fa4886f9fcdfe1f7d259b209e8820b"


def digest(content):
    return hashlib.sha256(content).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def close(a, b):
    return math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-15)


def receive(base):
    root = base / FOLDER
    data = (root / "run.json").read_bytes()
    require(digest(data) == MANIFEST, "Unexpected run manifest")
    run = json.loads(data)
    require(run["case"] == CASE and run["source_recovery"] == run["solver_step"] == "success", "Unexpected case status")

    def member(name):
        expected = run["outputs"][name]
        data = (root / "output" / name).read_bytes()
        require(len(data) == expected["bytes"] and digest(data) == expected["sha256"], "Member differs: " + name)
        return data

    stages = json.loads(member("stage_summary.json"))
    require(stages["peaks"]["passing_256_to_512"] == 7 and stages["curves"]["status"] == "complete", "Incomplete stages")
    tables = {}
    registered = {}
    for h in ("010", "020"):
        name = "H150_positive_240/H150_h" + h + "_L2_120_positive_fixed_amplitudes"
        csv_data = member(name + ".csv")
        summary_data = member(name + ".json")
        summary = json.loads(summary_data)
        fig = json.loads(member(name + "_figure_source.json"))
        png = member(name + ".png")
        require(fig["table_sha256"] == summary["csv_sha256"] == digest(csv_data)
                and fig["summary_sha256"] == digest(summary_data)
                and fig["figure_sha256"] == digest(png) and fig["figure_bytes"] == len(png)
                and png.startswith(b"\x89PNG\r\n\x1a\n"), "Figure provenance differs")
        require(summary["positive_amplitude_controls"] == fig["points"] == 120
                and summary["terminal_controls_measured"] == fig["terminal_controls_measured"] == 0
                and not fig["independent_branches_joined_by_plot"], "Different curve coverage")
        rows = list(csv.DictReader(io.StringIO(csv_data.decode("utf-8"))))
        require(len(rows) == 120, "Expected five branches of 24 controls")
        angles = {}
        for degree in (0, 30, 45, 60, 90):
            points = [r for r in rows if int(r["degree"]) == degree]
            require([int(r["i"]) for r in points] == list(range(24)), "Missing control")
            for i, row in enumerate(points):
                require(close(float(row["C_over_C0"]), 1 - i / 24)
                        and close(float(row["U_J"]), float(row["Um_J"]) + float(row["Ub_J"])), "Control or energy differs")
                require(row["previous_field_link"].lower() == ("true" if i else "false"), "Wrong parent flag")
                if i:
                    require(row["incoming_x_sha256"] == points[i-1]["x_sha256"], "Broken branch parent")
                registered[(h, degree, i)] = row["x_sha256"]
            values = [float(row["U_J"]) for row in points]
            forces = [float(row["radial_force_N"]) for row in points]
            info = summary["by_angle"][str(degree)]
            require(info["lowest_sample_index"] == values.index(min(values))
                    and info["highest_sample_index"] == values.index(max(values))
                    and close(info["lowest_sampled_energy_J"], min(values))
                    and close(info["highest_sampled_energy_J"], max(values))
                    and close(info["maximum_sampled_increase_above_full_J"], max(values)-values[0]), "Energy summary differs")
            brackets = [[i, i+1] for i in range(23) if forces[i] * forces[i+1] < 0]
            require([b["indices"] for b in info["sampled_reaction_sign_brackets"]] == brackets, "Force brackets differ")
            for item in info["sampled_reaction_sign_brackets"]:
                require(item["signed_radial_forces_N"] == [forces[i] for i in item["indices"]], "Wrong signed force")
            require(info["terminal_connected_to_reference_zero"] is None
                    and info["classified_interior_saddle_barrier_J"] is None, "Unregistered branch endpoint or saddle")
            angles[str(degree)] = {key: info[key] for key in ("highest_sample_index", "highest_sampled_energy_J",
                    "maximum_sampled_increase_above_full_J", "lowest_sample_index", "lowest_sampled_energy_J",
                    "internal_sampled_turns", "sampled_reaction_sign_brackets")}
        tables[h] = {"h_mm": summary["h_mm"], "CSV": str(FOLDER / "output" / (name + ".csv")),
                     "figure": str(FOLDER / "output" / (name + ".png")), "CSV_sha256": digest(csv_data),
                     "figure_sha256": digest(png), "space": summary["displacement_space"],
                     "material_grid": summary["original_material_grid"], "source_rule": summary["source_rule"],
                     "positive_controls": len(rows), "verified_parent_edges": len(rows)-len(angles),
                     "sampled_results": angles, "connected_zero_amplitude_endpoints_in_this_source": 0,
                     "separate_reference_zero_J": summary["separate_reference_zero_J"],
                     "separate_reference_zero_field": summary["separate_reference_zero_x_sha256"],
                     "separate_free_well_to_reference_zero_energy_difference_J": summary["free_30_low_well_to_separate_signed_zero_rise_J"]}
    peaks_name = "H150_h010_a60_seven_measured_midsurface_peaks/membrane_peak.json"
    peaks_data = member(peaks_name)
    peaks = json.loads(peaks_data)
    require(peaks["complete"] and len(peaks["points"]) == 7 and digest(peaks_data) == stages["peaks"]["file_sha256"]
            and peaks["old_full_domain_samples_reused"] == peaks["new_azimuths"] == 256, "Peak scope differs")
    sampled = {}
    for i in range(3, 10):
        p = peaks["points"][f"H150_h010-a60-i{i:02d}"]
        require(p["field"]["x_sha256"] == registered["010",60,i], "Peak from another field")
        for channel in ("source_G5_sampled_peak", "G5_plus_exact_traces"):
            sample = p[channel]
            require(sample["passes_2pct"] and sample["coarse"] == sample["fine"]
                    and sample["absolute_difference"] == 0., "Unconfirmed peak")
        sampled[str(i)] = {"x_sha256": p["field"]["x_sha256"],
                           "G5_meridian_peak_512": p["source_G5_sampled_peak"]["fine"],
                           "G5_plus_equator_and_control_ring_peak_512": p["G5_plus_exact_traces"]["fine"]}
    return {"source": str(FOLDER / "run.json"), "run_manifest_sha256": MANIFEST, "producer": run["source_sha"],
            "positive_curves": tables, "G5_sampled_midsurface_peaks_H010_a60": sampled,
            "scope": "Angles refer to fixed-amplitude control. Each plotted line ends at its last measured positive control. The public zero and low well are separate reference states. The table does not classify an intervening saddle."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    content = receive(args.base)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(content, indent=2, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
