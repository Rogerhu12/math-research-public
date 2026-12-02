"""Reuse accepted phase data to tabulate thickness and geometric scaling.

No equilibrium, geometry integral or accepted case is rerun. The RMS column is
a model energy comparison bound for a global phase-only minimum with the full
prescribed family admissible, not a measured peak or a metastable-branch bound.
"""
import argparse
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def relative(a, b):
    return abs(a-b)/max(abs(a), abs(b))


def tables(task):
    summary_path = task/"results/engineering_summary.json"
    phase_path = task/"results/runs/46709564962/phase-fine/phase_summary_n512_g4.json"
    parameters = task/"parameters/amplitude_batch_c813950b.json"
    summary = json.loads(summary_path.read_text())
    reference = json.loads(phase_path.read_text())
    expected = summary["input_sha256"]["phase-fine/phase_summary_n512_g4.json"]
    if sha(phase_path) != expected:
        raise ValueError("The accepted phase receipt bytes changed")
    q = reference["models"]["q151"]
    coarse = summary["coarse"]["models"]["q151"]
    size = summary["size_conventions"]
    diameter = sum(size["R154_D_model_interval"])/2
    c = size["q151_pole_height_model"]/diameter
    area = reference["area_mm2"]["q151"]
    material = {"E_MPa":1300., "nu":.38, "reference_h_mm":.6}
    cases = json.loads(parameters.read_text())["cases"]
    rows = []
    for case in cases:
        h = case["h_mm"]
        length_ratio = 1. if case["size"] == "H150" else c
        area_here = area*length_ratio**2
        bending = q["bending_max_J"]*(h/.6)**3
        # Keep the finite-source membrane residue explicit. It is not an
        # analytically nonzero membrane energy of an exact isometric orbit.
        residue = q["membrane_max_J"]*(h/.6)*length_ratio**2
        total_ceiling = bending+residue
        rms = math.sqrt(2*(1+material["nu"])*1000*total_ceiling/
                        (material["E_MPa"]*h*area_here))
        rows.append(dict(case=case["id"],size=case["size"],h_mm=h,
            D150_over_H150_length_ratio=c,reference_area_mm2=area_here,
            equivalent_H150_thickness_mm=h/length_ratio,
            prescribed_bending_barrier_J=bending,
            reused_finite_source_membrane_ceiling_J=residue,
            global_phase_minimum_energy_ceiling_J=total_ceiling,
            conditional_area_rms_membrane_frobenius_ceiling_pct=100*rms,
            accepted_phase_barrier_adjacent_relative_difference=relative(
                coarse["bending_max_J"]*(h/.6)**3,bending),
            accepted_phase_area_adjacent_relative_difference=relative(
                summary["coarse"]["areas_mm2"]["q151"]*length_ratio**2,area_here)))
    refs = {str(p.relative_to(task)):sha(p) for p in
            (summary_path,phase_path,parameters,task/"scripts/koiter.py")}
    return dict(schema="q151-algebraic-scaling-c813950b-v1",material=material,
        source_run="46709564962",source_sha256=refs,
        status="Algebraic postprocessing of accepted phase data; no new equilibrium acceptance",
        formulas={
            "fixed_field_membrane":"Um(h2)=Um(h1)*(h2/h1)",
            "fixed_field_bending":"Ub(h2)=Ub(h1)*(h2/h1)^3",
            "homothety":"U_(cL,h)[cX]=c^3*U_(L,h/c)[X]",
            "critical_h_if_matching_continuous_branches":"hc(cL,alpha)=c*hc(L,alpha)",
            "rms_comparison_bound":"sqrt(<tr(e^2)>_A) <= sqrt(2*(1+nu)*U_iso/(E*h*A))",
            "relaxed_branch_envelope_derivative":"dU*/dh=(Um+3*Ub)/h on a smooth stationary branch with h-independent affine controls"},
        qualifications=[
            "The RMS comparison assumes the full F_alpha is admissible and the state is a global minimum, or its energy is separately verified below that comparison energy.",
            "The displayed ceiling uses the maximum over prescribed phase and is conservative; it is not a maximum local membrane or face strain.",
            "Spatially truncated trial spaces may not contain the full analytic F_alpha. Check their family representation before using the energy bound as a discrete solver gate.",
            "Fixed-field reweighting is an identity of the specified Koiter model, not an independent numerical re-integration or a power-law fit of relaxed states.",
            "A positive barrier coefficient that stays bounded away from zero has not been established by these algebraic identities.",
            "D150 at .6 mm corresponds to H150 at .6/c mm, not to the relaxed H150 state at .6 mm.",
            "Tiny finite-source membrane residuals are retained; the exact-isometry O(h) statement concerns zero reference membrane energy."],records=rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--task",type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument("--out",type=Path,required=True)
    args = p.parse_args()
    d = tables(args.task)
    d["postprocessing_script_sha256"] = sha(Path(__file__).resolve())
    d["input_checkout_commit"] = os.environ.get("GITHUB_SHA") or subprocess.check_output(
        ["git","-C",str(args.task),"rev-parse","HEAD"],text=True).strip()
    args.out.mkdir(parents=True,exist_ok=True)
    (args.out/"thickness_scaling_reference_c813950b.json").write_text(
        json.dumps(d,indent=2,allow_nan=False)+"\n")
    with (args.out/"thickness_scaling_reference_c813950b.csv").open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(d["records"][0]))
        writer.writeheader();writer.writerows(d["records"])
    print(json.dumps(d["records"],indent=2))


if __name__ == "__main__":
    main()
