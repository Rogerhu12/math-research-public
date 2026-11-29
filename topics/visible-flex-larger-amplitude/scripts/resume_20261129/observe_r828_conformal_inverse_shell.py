"""Publish the original R828 conformal inverse design, frozen shell and continuous cap conclusions."""
import argparse
from fractions import Fraction
from functools import lru_cache
from math import isqrt
from pathlib import Path

import observe_r821_full_second_form_shell as full


def finite_fields(record, names):
    return {key: record[key] for key in names if full.finite(record.get(key))}


@lru_cache(maxsize=64)
def inverse_return(name, identity):
    data = full.shells.selected_fields(Path(name), {"final_inverse"})
    facts = data.get("final_inverse", {})
    kept = finite_fields(facts, ("rho_end", "rho_min", "eta_min", "angular_rim",
        "even_angle", "odd_angle", "tilt", "flat_log_budget", "picard"))
    pair = facts.get("two_spokes")
    if isinstance(pair, list) and len(pair) == 2 and all(map(full.finite, pair)):
        kept["two_spokes"] = pair
    windows = facts.get("consistency")
    if isinstance(windows, list):
        kept["two_all_mode_windows"] = [finite_fields(w, ("A", "C", "scalar_consistency",
            "implicit_denominator", "all_rim_error")) for w in windows[:2] if isinstance(w, dict)]
    return kept


F = Fraction
SCALE = 10**12


def upper_sqrt(value):
    # Integer square-root bounds the rational radicand on a fixed decimal grid.
    q = value * SCALE**2
    k = isqrt(q.numerator // q.denominator)
    return F(k if k*k*q.denominator == q.numerator else k+1, SCALE)


def directed(value, upper=False):
    # Returning decimal strings keeps the claimed direction after JSON encoding.
    value *= SCALE
    n = -(-value.numerator // value.denominator) if upper else value.numerator // value.denominator
    sign = "-" if n < 0 else ""
    n = abs(n)
    return f"{sign}{n // SCALE}.{n % SCALE:012d}"


def support_and_diameter(cert, refinement):
    levels = refinement.get("evaluation_levels", [])
    words = cert.get("whole_ieee_input", {})
    if not levels or not words or "annulus_z_interval" not in cert:
        return {}
    finest = levels[-1]
    if (not full.finite(finest.get("theta")) or
            finest.get("world_coefficients_sha256") != words.get("coefficients_c128_le_sha256") or
            finest.get("world_knots_sha256") != words.get("radial_knots_f64_le_sha256")):
        return {}
    angle = abs(F(finest["theta"]))
    if angle >= 1:
        return {"scope": "Absolute angle outside this support bound."}
    sin_low = angle - angle**3/6
    sin_high = sin_low + angle**5/120
    cos_low = 1-angle**2/2
    ring = (upper_sqrt(F(cert["annulus_horizontal_radius_squared_upper"])),
            *map(F, cert["annulus_z_interval"]))
    grip = (F(cert["true_grip_horizontal_radius_upper"]), *map(F, cert["true_grip_z_interval"]))
    radius = max(ring[0], grip[0])
    low = min(ring[1], grip[1])
    cone = F(".29")*cos_low - F(".845")*sin_high
    mollifier_clearance = F(".00499")*cone - F(".00001")*upper_sqrt(F(".845")**2+F(".29")**2)
    height = F(".335")+low
    weak = F(".04499") + height*(cos_low if height >= 0 else 1) - (F(".56")+radius)*sin_high
    diameters = {"outer_cap": max(F(".570"), upper_sqrt(F(".845")**2+F(".29")**2))+F(".09002")}
    pieces = (("annulus", ring), ("grip", grip))
    for i, (name, (a, l, u)) in enumerate(pieces):
        for other, (b, v, w) in pieces[i:]:
            dz = max(abs(l-w), abs(v-u))
            diameters[name+"_"+other] = upper_sqrt((a+b)**2+dz**2)
        mixed = []
        for c, e in ((F(".285"), F(".045")), (F(".56"), F(".335"))):
            mixed.append(upper_sqrt((c+a)**2+max(abs(l+e), abs(u+e))**2))
        diameters["cap_"+name] = F(".04501")+max(mixed)
    D = max(diameters.values())
    result = {"outer_cap_normal_cone_margin_lower": directed(cone),
              "mollifier_clearance_lower": directed(mollifier_clearance),
              "entire_motion_support_clearance_lower": directed(weak),
              "component_pair_diameter_uppers": {k: directed(v, True) for k,v in diameters.items()},
              "initial_whole_diameter_upper": directed(D, True),
              "open_fixed_grip_diameter_over_D_lower": directed(F(".201")/D),
              "enclosure_and_finest_world_identity_match": True}
    if weak > 0 and mollifier_clearance > 0:
        h = F("1.12") * sin_low
        result.update(whole_held_hausdorff_lower=directed(h),
                      whole_held_hausdorff_over_D_lower=directed(h/D))
    return result


def documents(value, note):
    records, docs = full.documents(value, note)
    root = Path(value["command"][-1])
    for name, row in records.get("finite_stage_conclusions", {}).items():
        facts = inverse_return(str(root/name), row["original_report_sha256"])
        if facts:
            row["inverse_metric_and_endpoint_windows"] = facts
    for name, row in records.get("frozen_field_independent_refinement", {}).items():
        item = full.shells.selected_fields(root/name, {"fixed_inverse_metric", "fixed_inverse_shape"})
        row.update({k: v for k, v in item.items() if isinstance(v, str) and len(v) == 64})
    for name, cert in records.get("continuous_shape_registration", {}).items():
        path = Path(name).with_name("fixed-field-refinement.json").as_posix()
        refinement = records.get("frozen_field_independent_refinement", {}).get(path, {})
        bounds = support_and_diameter(cert, refinement)
        if bounds:
            cert["whole_R680_held_and_diameter_from_this_enclosure"] = bounds
    return records, docs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--setup-conclusion", required=True)
    args = parser.parse_args()
    full.runner.scientific_documents = documents
    full.runner.publish = full.identities.publish
    raise SystemExit(full.runner.supervise(args.request, args.setup_conclusion))
