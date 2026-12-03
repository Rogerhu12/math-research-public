"""Change the whole cap height inside a proved diameter/reach budget.

The three original Green solutions are read from their receipt and never
repeated. Every new height is a different physical whole closed carrier.
The noncircular parallel ring must still change before an exact circle can
be obtained; this experiment chooses a less distorted full geometric seed.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np

import r938_build_the_finite_spectrum_thick_whole_carrier_and_read_its_true_Green_metric as whole

green=whole.green


def bounds(parameters):
    get=lambda k:float(Fraction(parameters[k]))
    r0=get("waist_radius");R=get("parallel_radius");ell=(1-r0)*np.pi/2
    z=get("belt_half_height")+get("ring_height")
    scale=1+get("flat_step_width")/2
    tf=get("core_half_height")/(1-get("round_core_offset"))
    cap=R+max(np.hypot(scale*(r0+ell-R),z),z+scale*tf)
    ring=np.hypot(r0+ell+get("ring_bulge"),z)
    D=2*max(cap,ring)
    # The exact rational chord lower bound is proved in the separate result.
    chord=float(Fraction(93332480,100138500))
    return dict(analytic_diameter_bound_display=float(D),
                exact_geometric_reach_lower=get("parallel_radius"),
                analytic_material_chord_lower_display=chord,
                ratio_reach_lower_display=float(R/D),ratio_chord_lower_display=float(chord/D),
                all_three_geometry_bounds_are_from_the_separate_exact_proof=True)


def row_short(row):
    q=row.get("Green",{}).get("projected_area_gradient_readings_at_sampled_levels",{}).get("full_resolved_band")
    f=row.get("Green",{}).get("piecewise_flat_FE_level_sweep",{}).get("full_resolved_band")
    return dict(height=row["parameters"]["core_half_height"],status=row["status"],
                geometry=row.get("geometry"),analytic=row.get("analytic"),full_recovered=q,full_piecewise_flat=f,
                position=row.get("position"),Green_field=row.get("Green",{}).get("fields"))


def main():
    p=argparse.ArgumentParser()
    for key in ("config","parent","out"):
        p.add_argument("--"+key,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True,parents=True)
    tic=time.perf_counter_ns()
    doc=dict(status="entered",new_designs=[],held=None,old_Green_solves=0,old_PDE_steps=0,old_fits=0,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        config_sha256=hashlib.sha256(a.config.read_bytes()).hexdigest(),
        exact_common_metric_or_full_circle_constructed=False)
    def save():
        doc["contained_ns"]=time.perf_counter_ns()-tic
        green.save_json(out/"summary.json",doc)
    save()
    try:
        par=cfg["parent"]
        if green.meta(a.parent/"summary.json")!=par["summary"]:
            raise ValueError("Different actual finite-spectrum baseline")
        old=json.loads((a.parent/"summary.json").read_bytes())
        if len(old["levels"])!=3 or any(x["status"]!="complete" for x in old["levels"]):
            raise ValueError("The original whole object did not finish its three readings")
        if old["parameters"]!=cfg["baseline_parameters"]:
            raise ValueError("A different true core or waist was substituted")
        doc["original_baseline"]=old["levels"][1]["Green"]["projected_area_gradient_readings_at_sampled_levels"]["full_resolved_band"]
        doc["original_receipt"]=par
        save()
        def measure(parameters,setting,index):
            row=dict(parameters=parameters,settings=setting,status="entered")
            if index<len(cfg["new_core_half_heights"]):
                doc["new_designs"].append(row)
            else:
                doc["held"]=row
            row["analytic"]=bounds(parameters)
            if row["analytic"]["ratio_reach_lower_display"]<=.1 or row["analytic"]["ratio_chord_lower_display"]<=.3:
                raise ArithmeticError("A proposed whole shape leaves the proved geometric range")
            save()
            carrier=whole.Carrier(parameters,setting["quadrature"])
            mesh=carrier.mesh(setting)
            row["geometry"]=mesh["geometry"]
            row["position"]=green.save_npz(out/f"new-high-whole-cap-position-{index}.npz",
                points=mesh["points"],faces=mesh["faces"],normals=mesh["normals"],
                theta=mesh["theta"],ring_kind=mesh["kind"],
                rho_coefficients=carrier.rho,support_coefficients=carrier.h,
                exact_integer_kernel_coefficients=carrier.integer_autocorrelation,
                exact_kernel_denominator=np.array(carrier.denominator),parameters_json=np.array(json.dumps(parameters)))
            save()
            row["Green"]=whole.reading(mesh,out,index,cfg)
            row["status"]="complete";save()
            print("NEW_ACTUAL_HIGH_CAP",index,json.dumps(row_short(row),allow_nan=False),flush=True)
            return row
        for i,height in enumerate(cfg["new_core_half_heights"]):
            if height==cfg["baseline_parameters"]["core_half_height"]:
                raise ValueError("Repeating the already returned original sphere")
            parameters=dict(cfg["baseline_parameters"]);parameters["core_half_height"]=height
            measure(parameters,cfg["design_layout"],i)
        peak=lambda row:row["Green"]["projected_area_gradient_readings_at_sampled_levels"]["full_resolved_band"]["log_oscillation"]
        best=min(range(len(doc["new_designs"])),key=lambda i:peak(doc["new_designs"][i]))
        chosen=doc["new_designs"][best]
        doc["selected_design_index"]=best;doc["selected_parameters"]=chosen["parameters"]
        green.save_json(out/"selected-whole-height.json",dict(parameters=chosen["parameters"],
            initial_criterion="minimum whole recovered Green oscillation on the common design layout",
            parent_receipt=par["summary"],selected_design_index=best))
        doc["frozen_design"]=green.meta(out/"selected-whole-height.json");save()
        held=measure(chosen["parameters"],cfg["held_layout"],len(cfg["new_core_half_heights"]))
        doc["status"]="three genuinely new whole heights and one frozen selected refinement completed";save()
    except Exception as exc:
        doc.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":
    main()
