#!/usr/bin/env python3
"""Screen a geometrically similar q151 natural-phase family from baseline sweep extrema.

Input units: principal strain fraction (0.01 = 1%), MPa, N m, J. Torque and energy
inputs must be bending-only. The strain band accounts only for the membrane term
on the sampled source field, and does not certify quadrature/geometry accuracy.
"""
import argparse
import csv
import json
import math
import sys
from pathlib import Path


PARAMS = Path(__file__).resolve().parents[1] / "parameters" / "material_sources.json"


def nonnegative(text):
    number = float(text)
    if not math.isfinite(number) or number < 0:
        raise argparse.ArgumentTypeError("expected a finite nonnegative number")
    return number


def interval(estimate, error):
    return max(estimate-error, 0), estimate+error


def screening(args, data):
    ref = data["baseline"]
    E, nu = ref["E_MPa"], ref["nu"]
    delta = ref["r153_target_metric_op_bound"]
    mem = delta/(1-delta) if args.membrane_bound is None else args.membrane_bound
    # Peak of the plane-stress von Mises norm on the four corners of [-mem,mem]^2.
    mem_vm = E * mem * max(1/(1-nu), math.sqrt(3)/(1+nu))
    size_wall = []
    for height in ref["height_grid_mm"]:
        for wall in ref["wall_grid_mm"]:
            r = wall/ref["wall_mm"]
            length = height/ref["height_mm"]
            p = r/length
            strain_lo, strain_hi = interval(p*args.peak_strain, abs(1-p)*mem)
            vm_lo, vm_hi = interval(p*args.peak_vm, abs(1-p)*mem_vm)
            threshold = ref["one_percent_screen"]
            if strain_hi <= threshold:
                screen = "meets"
            elif strain_lo > threshold:
                screen = "exceeds"
            else:
                screen = "borderline"
            scale_mm = height/ref["q151_pole_height_model_used"]
            curvature_limit = ref["r152_global_curvature_per_model_bound"]
            model_strain_bound = delta/(1-delta) + wall*curvature_limit/(scale_mm*(1-delta))
            size_wall.append(dict(height_mm=height, thickness_mm=wall,
                exact_source_koiter_global_bound_percent=100*model_strain_bound,
                one_percent_guaranteed_by_global_bound=model_strain_bound <= threshold,
                max_abs_surface_strain_central_percent=100*p*args.peak_strain,
                max_abs_surface_strain_low_percent=100*strain_lo,
                max_abs_surface_strain_high_percent=100*strain_hi,
                one_percent_on_evaluated_field=screen, max_vm_low_MPa=vm_lo,
                max_vm_high_MPa=vm_hi, max_bending_torque_Nm=r**3*args.peak_torque,
                max_bending_energy_J=r**3*args.energy_max, membrane_energy_multiplier=r*length**2))
    coupons = data["tensile_specimens"]
    orientation_comparison = []
    for name, y, modulus in zip(coupons["orientation"], coupons["yield_0p2pct_offset_MPa"], coupons["E_MPa"]):
        orientation_comparison.append(dict(orientation=name, coupon_offset_yield_MPa=y,
            baseline_VM_over_coupon_offset_yield=args.peak_vm/y,
            coupon_uniaxial_offset_intersection_percent=.2 + 100*y/modulus))
    modulus_sensitivity = []
    for modulus in ref["E_sensitivity_MPa"]:
        factor = modulus/E
        modulus_sensitivity.append(dict(E_MPa=modulus, peak_vm_MPa=factor*args.peak_vm,
            peak_bending_torque_Nm=factor*args.peak_torque, peak_bending_energy_J=factor*args.energy_max,
            max_abs_surface_strain_percent=100*args.peak_strain))
    wall_sensitivity = []
    for dh in (.02,.05,.10):
        d = dh/ref["wall_mm"]
        wall_sensitivity.append(dict(deviation_mm=dh, bending_min_factor=(1-d)**3, bending_max_factor=(1+d)**3))
    wrinkles = []
    for wave in (2.,5.,10.,20.,40.):
        strain = 2*math.pi**2*ref["wall_mm"]*.1/wave**2
        wrinkles.append(dict(wavelength_mm=wave, amplitude_mm=.1, pull_flat_bending_strain_percent=100*strain))
    return dict(scope="Prescribed path on same evaluated material/phase grid. Scaling bands cover membrane contribution only.",
        baseline_max_abs_surface_strain=args.peak_strain, baseline_peak_vm_MPa=args.peak_vm,
        baseline_peak_bending_energy_J=args.energy_max, baseline_peak_bending_torque_Nm=args.peak_torque,
        membrane_strain_bound_used=mem,
        membrane_bound_source="R153 full field" if args.membrane_bound is None else "caller-supplied bound",
        size_wall=size_wall, orientation_comparison=orientation_comparison, modulus_sensitivity=modulus_sensitivity,
        uniform_wall_sensitivity=wall_sensitivity, flattened_wrinkle_sensitivity=wrinkles)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--peak-strain", type=nonnegative, required=True, help="absolute principal strain fraction")
    parser.add_argument("--peak-vm", type=nonnegative, required=True, help="trial von Mises stress, MPa")
    parser.add_argument("--peak-torque", type=nonnegative, required=True, help="peak absolute bending-only torque, N m")
    parser.add_argument("--energy-max", type=nonnegative, required=True, help="peak bending-only energy, J")
    parser.add_argument("--membrane-bound", type=nonnegative, help="absolute principal membrane strain bound, default R153")
    parser.add_argument("--format", choices=("json","csv"), default="json", help="CSV prints the size/wall grid")
    args = parser.parse_args()
    result = screening(args, json.loads(PARAMS.read_text()))
    if args.format == "csv":
        rows = result["size_wall"]
        writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()
