"""Bound the R180 Cartesian disks on the exact R179 roots and original material coordinates."""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path

from height_defect_redistribution import ROOTS, audit, fup

CONTINUOUS = [
    "b263a3d96df2dd64618ddeee9e79ceaa834aa79d16605f20e7ab84e2b5f8f85f",
    "c743227bb22ae921b7fb0f4af7d4ed3c87ba1625b79e550a2645d59a149a299a",
]


def original_report(directory, fingerprint):
    data = (directory / "continuous.json").read_bytes()
    assert hashlib.sha256(data).hexdigest() == fingerprint
    return json.loads(data)


def disk_geometry(report, change):
    def bound(key):
        return Fraction(report["maxima"][key]["dyadic_upper"])

    radius = Fraction(report["outer_common_frame"]["ri_upper"])
    background_slope = Fraction(report["background_abs_w"])
    background_hessian = Fraction(report["background_dwr"])
    horizontal_hessian = bound("horizontal_hessian_change")
    vertical_correction_hessian = bound("vertical_hessian_change")
    assert report["positive_horizontal_projection"] and bound("horizontal_gradient_change") < 1

    old_slope = background_slope + radius * vertical_correction_hessian
    new_extra_slope = radius * Fraction(change["gradient_over_r"])
    additional_metric = (2 * old_slope + new_extra_slope) * new_extra_slope
    total_metric = bound("metric") + additional_metric
    euclidean_second = (horizontal_hessian + background_hessian +
                        vertical_correction_hessian + Fraction(change["hessian"]))
    curvature = euclidean_second / (1 - total_metric)
    assert additional_metric < Fraction("5.0e-77")
    assert total_metric < Fraction("2.063e-73") and curvature < Fraction("3.01551")
    return {
        "change_in_first_form_upper": fup(additional_metric),
        "full_relative_metric_upper": fup(total_metric),
        "absolute_principal_curvatures_upper": fup(curvature),
        "horizontal_embedding_preserved": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rk64", type=Path)
    parser.add_argument("rk128", type=Path)
    args = parser.parse_args()
    dirs = [args.rk64, args.rk128]
    reports = [original_report(p, fingerprint)
               for p, fingerprint in zip(dirs, CONTINUOUS, strict=True)]
    comparison = audit(*dirs)
    for report, root in zip(reports, ROOTS, strict=True):
        assert report["source_state"] == root
        assert report["field"] == comparison["field"] and report["metric"] == comparison["metric"]
        assert report["frame_gauge"] == reports[0]["frame_gauge"]
        assert report["fixed_cuff_bounds"] == reports[0]["fixed_cuff_bounds"]
    geometry = [disk_geometry(report, change) for report, change in
                zip(reports, comparison["individual_height_field_change_bounds_rk64_then_rk128"], strict=True)]
    pair = Fraction(comparison["new_global_bound_exact"]) + sum(
        Fraction(report["maxima"]["horizontal_hessian_change"]["dyadic_upper"])
        for report in reports)
    assert pair < Fraction("2.431e-15")
    result = {
        "field": comparison["field"], "metric": comparison["metric"],
        "original_continuous_reports": CONTINUOUS, "geometry_rk64_then_rk128": geometry,
        "cartesian_layer_difference_upper": {
            "hessian": fup(pair), "gradient_over_r": fup(pair), "value_over_r2": fup(pair / 2),
        },
        "both_complete_endpoint_cartesian_2jets_preserved": True,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
