#!/usr/bin/env python3
"""Scale the specified B clamp path to nominal D150; this is not re-optimization."""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "results/runs/46732313601/reference-held-preload"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def cosine_coefficients(values):
    # DCT-I for alpha_j = j*pi/(2N), U = sum_k c_k cos(2*k*alpha).
    n = len(values) - 1
    out = []
    for k in range(n + 1):
        total = math.fsum(
            (0.5 if j in (0, n) else 1.0) * values[j] * math.cos(math.pi*k*j/n)
            for j in range(n + 1)
        )
        out.append((2.0/n) * (0.5 if k in (0, n) else 1.0) * total)
    return out

def derivative(coefficients, degrees):
    a = math.radians(degrees)
    return -math.fsum(2*k*c*math.sin(2*k*a) for k,c in enumerate(coefficients) if k)

def analyze(rows, membrane_factor):
    values = [membrane_factor*r["Um_J"] + r["Ub_J"] for r in rows]
    cs = cosine_coefficients(values)
    peak_index = max(range(9001), key=lambda i: abs(derivative(cs, i/100.0)))
    return {
        "membrane_factor": membrane_factor,
        "energy_J_at_0_45_90deg": [values[j] for j in (0,9,18)],
        "barrier_90_minus_0_J": values[-1]-values[0],
        "torque_45_Nm": derivative(cs,45),
        "torque_peak_sample_Nm": abs(derivative(cs,peak_index/100.0)),
        "torque_peak_sample_deg": peak_index/100.0,
        "peak_sampling_step_deg": 0.01,
        "energy_cosine_coefficients_J": cs,
        "all_19_energy_nodes_J": values,
    }

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,default=SOURCE)
    p.add_argument("--parameters",type=Path,default=ROOT/"parameters/baseline.json")
    p.add_argument("--geometry-audit",type=Path,default=ROOT/"results/geometry_audit.json")
    p.add_argument("--out",type=Path,default=ROOT/"results/reference_clamp_d150_scaling.json")
    a=p.parse_args()
    csv_path=a.source/"B_preload_phase.csv"
    receipt_path=a.source/"run.json"
    receipt=json.loads(receipt_path.read_text())
    actual=sha(csv_path)
    expected=receipt["hashes"][csv_path.name]
    if actual!=expected:
        raise ValueError(f"Source CSV hash mismatch: {actual} != {expected}")
    params=json.loads(a.parameters.read_text())
    geometry=json.loads(a.geometry_audit.read_text())
    d0=sum(params["D_model_interval"])/2.0
    source_scale=params["height_mm"]/geometry["H_model_pole_to_pole"]
    target_scale=params["diameter_alternative_mm"]/d0
    c=target_scale/source_scale
    with csv_path.open(newline="") as f:
        rows=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(f)]
    levels={}
    for order,angles in ((2,256),(4,512)):
        selected=sorted((r for r in rows if r["gauss"]==order and r["angles"]==angles),
                        key=lambda r:r["phase_deg"])
        if [r["phase_deg"] for r in selected] != list(range(0,91,5)):
            raise ValueError("Expected exactly nineteen 5-degree source nodes per level")
        h=analyze(selected,1.0)
        h["max_19_node_spectrum_minus_direct_torque_Nm"]=max(
            abs(derivative(h["energy_cosine_coefficients_J"],r["phase_deg"])-r["derivative_Nm"])
            for r in selected)
        levels[f"G{order}-{angles}"]={"H150":h,"D150":analyze(selected,c*c)}
    coarse,fine=levels["G2-256"],levels["G4-512"]
    comparisons={}
    for size in ("H150","D150"):
        comparisons[size]={
            "max_19_node_energy_difference_J": max(
                abs(x-y) for x,y in zip(coarse[size]["all_19_energy_nodes_J"],
                                       fine[size]["all_19_energy_nodes_J"])),
            "peak_sample_torque_difference_Nm":abs(
                coarse[size]["torque_peak_sample_Nm"]-fine[size]["torque_peak_sample_Nm"]),
        }
    out={
        "schema":"q151-specified-reference-clamp-scale-v1",
        "source_run":receipt["run_id"],
        "source_commit":receipt["source_sha"],
        "source_hashes":{"B_preload_phase.csv":actual,"run.json":sha(receipt_path),
                         "baseline.json":sha(a.parameters),"geometry_audit.json":sha(a.geometry_audit)},
        "script_sha256":sha(Path(__file__)),
        "scale_c":c,"membrane_factor_c_squared":c*c,
        "target_q151_height_mm":params["height_mm"]*c,
        "target_q151_nominal_diameter_mm":params["diameter_alternative_mm"],
        "target_q151_diameter_interval_mm":[target_scale*x for x in params["D_model_interval"]],
        "target_reference_B_height_mm":target_scale*geometry["H_revolution_model"],
        "thickness_mm":params["thickness_mm"],
        "E_MPa":params["E_MPa"],"nu":params["nu"],
        "constraint":"same prescribed C2 q151 polar-patch clamp path; transition width 0.05D",
        "formula":"U_D = c^2 U_m,H + U_b,H, with unchanged physical thickness",
        "scope":"Exact scaling of the specified path; no D150 equilibrium optimization. DCT-I derivative and its 0.01-degree peak sample are numerical estimates, not continuous extrema bounds.",
        "levels":levels,"coarse_fine":comparisons,
    }
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"out":str(a.out),"sha256":sha(a.out),"c":c,
                      "D150_fine":{k:v for k,v in fine["D150"].items()
                                   if not isinstance(v,list)},
                      "coarse_fine":comparisons},ensure_ascii=False))
if __name__=="__main__":
    main()
