"""Compare signed fixed-field quadratures with the finer value as denominator."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

ENERGIES = ("total_J", "membrane_J", "bending_J")
MEASURES = (*ENERGIES, "mid_abs", "exterior_abs", "interior_abs", "surface_abs")
FIELDS = ("saddle", "minimum")
NATIVE = (64, 128)
EDGES = (
    ("mixed_native", NATIVE, (96, 256)),
    ("mixed_independent", (96, 256), (192, 512)),
    ("radial_at_256", (96, 256), (192, 256)),
    ("angular_at_192", (192, 256), (192, 512)),
    ("radial_at_512", (192, 512), (384, 512)),
)
STEM = "free_shell_fold_K25_lower_pair_quadrature_v2_4f20805d"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def differences(coarse, fine):
    absolute = abs(fine - coarse)
    return {
        "absolute_difference": absolute,
        "relative_to_fine": absolute / abs(fine) if fine != 0 else None,
        "relative_symmetric_legacy": absolute / max(abs(coarse), abs(fine), 1e-30),
    }


def passes(change, tolerance):
    if change["relative_to_fine"] is None:
        return None
    return change["relative_to_fine"] <= tolerance


def all_pass(gates):
    gates = list(gates)
    if False in gates:
        return False
    if None in gates:
        return None
    return True


def load_receipts(config, base):
    reports = {}
    for name, source in config["summary_sources"].items():
        path = base / source["path"]
        if digest(path) != source["sha256"]:
            raise ValueError(f"SHA-256 mismatch for {name}")
        reports[name] = json.loads(path.read_bytes())
    first, radial, angular = (reports[key] for key in ("initial", "radial", "angular"))
    if not all(report["complete"] for report in reports.values()):
        raise ValueError("Incomplete quadrature receipt")
    for child, parent in (("angular", "radial"), ("radial", "initial")):
        if reports[child]["previous_complete_receipt_sha256"] != config["summary_sources"][parent]["sha256"]:
            raise ValueError("Receipt chain mismatch")
        if reports[child]["independent"][:-1] != reports[parent]["independent"]:
            raise ValueError("Prior grid values changed")
    for key in ("source_pair_sha256", "source_delta_manifest_sha256", "source_revision",
                "signed_roots", "native_sources", "material_inputs", "quadrature_reader_sha256",
                "native_grid", "h_mm", "native", "native_difference", "force_margin_N"):
        if not first[key] == radial[key] == angular[key]:
            raise ValueError(f"Physical identity or original data mismatch in {key}")
    if (angular["source_pair_sha256"] != config["pair_record"]["sha256"]
            or angular["source_delta_manifest_sha256"] != config["local_append_manifest"]["sha256"]
            or angular["source_revision"] != config["source_revision"]
            or [r["order"] for r in angular["signed_roots"]] != config["field_orders"]
            or angular["h_mm"] != config["h_stored_mm"]
            or angular["native_grid"] != config["native_grid"]):
        raise ValueError("Fixed-field parameters mismatch")
    if [s["grid"] for s in angular["independent"]] != [[96, 256], [192, 512], [384, 512], [192, 256]]:
        raise ValueError("Unexpected quadrature grid sequence")
    return angular


def summarize_grid(grid, fields, direct, margin, gates):
    if any(direct[k] != fields[0][k] - fields[1][k] for k in ENERGIES):
        raise ValueError(f"Mismatch in signed field differences at {grid}")
    obs = {}
    for name, raw in zip(FIELDS, fields, strict=True):
        values = dict(raw)
        if grid == NATIVE:
            for side in ("exterior", "interior"):
                values[f"{side}_abs"] = max(abs(values[f"{side}_min"]), abs(values[f"{side}_max"]))
        obs[name] = {k: values[k] for k in MEASURES}
        obs[name].update(projected_inf=values["projected_inf"], radial_N=values["radial_N"],
                         radial_force_over_margin=abs(values["radial_N"]) / margin)
        obs[name]["stationarity_pass"] = values["projected_inf"] <= gates["projected_gradient_in_original_fixed_preconditioner"]
        obs[name]["radial_force_pass"] = obs[name]["radial_force_over_margin"] < gates["absolute_radial_force_over_original_side_margin"]
    return dict(grid=list(grid), fields=obs, direct_difference=direct,
                cancellation_factor=(abs(direct["membrane_J"]) + abs(direct["bending_J"])) / abs(direct["total_J"])
                if direct["total_J"] != 0 else None,
                both_fields_residual_diagnostics_pass=all(v["stationarity_pass"] and v["radial_force_pass"]
                                                          for v in obs.values()))


def compare(edge, lo, hi, gates):
    direct = {k: differences(lo["direct_difference"][k], hi["direct_difference"][k]) for k in ENERGIES}
    absolute_fields = {field: {k: differences(lo["fields"][field][k], hi["fields"][field][k])
                               for k in MEASURES} for field in FIELDS}
    component_gate = gates["relative_adjacent_direct_delta_components"]
    return dict(name=edge, coarse_grid=lo["grid"], fine_grid=hi["grid"], direct=direct,
                absolute_field_measures=absolute_fields,
                total_2pct=passes(direct["total_J"], gates["relative_adjacent_direct_delta_total_energy"]),
                components_2pct=all_pass(passes(direct[k], component_gate) for k in ("membrane_J", "bending_J")),
                absolute_field_measures_2pct=all_pass(passes(v, component_gate)
                                                      for obs in absolute_fields.values() for v in obs.values()),
                both_endpoint_residual_diagnostics_pass=lo["both_fields_residual_diagnostics_pass"]
                                                       and hi["both_fields_residual_diagnostics_pass"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameters", type=Path, required=True)
    parser.add_argument("--base", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    config = json.loads(args.parameters.read_bytes())
    script_hash = digest(Path(__file__))
    if script_hash != config["summary_script"]["sha256"]:
        raise ValueError("Summary script SHA-256 mismatch")
    r = load_receipts(config, args.base)
    limits = config["acceptance"]
    margin = r["force_margin_N"]
    grids = {NATIVE: summarize_grid(NATIVE, r["native"], r["native_difference"], margin, limits)}
    for section in r["independent"]:
        grid = tuple(section["grid"])
        grids[grid] = summarize_grid(grid, section["values"], section["direct_difference"], margin, limits)
    comparisons = {name: compare(name, grids[coarse], grids[fine], limits) for name, coarse, fine in EDGES}
    axes = (comparisons["angular_at_192"], comparisons["radial_at_512"])
    output = dict(schema="q151-K25-pair-quadrature-summary-v2", summary_script_sha256=script_hash,
                  parameters_sha256=digest(args.parameters), sources=config["summary_sources"],
                  fine_relative_rule="abs(fine - coarse) / abs(fine), null if fine == 0",
                  h_mm=r["h_mm"], force_margin_N=margin, field_orders=config["field_orders"], limits=limits,
                  grids=list(grids.values()), comparisons=comparisons,
                  final_two_axis_direct_total_2pct=all_pass(c["total_2pct"] for c in axes),
                  final_two_axis_direct_components_2pct=all_pass(c["components_2pct"] for c in axes),
                  final_two_axis_each_field_measures_2pct=all_pass(c["absolute_field_measures_2pct"] for c in axes),
                  final_two_axis_endpoint_residual_diagnostics_pass=all(c["both_endpoint_residual_diagnostics_pass"] for c in axes),
                  reequilibrated_on_audit_grids=False, adjacent_displacement_space_converged=False,
                  critical_thickness_converged=False, scope=config["scope"])
    rows = []
    for name, coarse, fine in (("native", None, NATIVE), *EDGES):
        node = grids[fine]
        row = dict(comparison=name, coarse_nr=None if coarse is None else coarse[0],
                   coarse_nt=None if coarse is None else coarse[1], nr=fine[0], nt=fine[1], h_mm=r["h_mm"])
        for key in ENERGIES:
            row["delta_" + key] = node["direct_difference"][key]
            change = comparisons[name]["direct"][key] if coarse else {}
            for stat in ("relative_to_fine", "absolute_difference", "relative_symmetric_legacy"):
                row["delta_" + key + "_" + stat] = change.get(stat)
        for label in ("total_2pct", "components_2pct", "absolute_field_measures_2pct", "both_endpoint_residual_diagnostics_pass"):
            row[label] = comparisons[name][label] if coarse else None
        for field, measures in node["fields"].items():
            row.update({field + "_" + k: v for k, v in measures.items()})
        rows.append(row)
    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / (STEM + ".csv")).open("w", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    (args.out / (STEM + ".json")).write_text(json.dumps(output, indent=2, allow_nan=False) + "\n")
    print(json.dumps({k: v for k, v in output.items() if k.startswith("final_two_axis_")}))


if __name__ == "__main__":
    main()
