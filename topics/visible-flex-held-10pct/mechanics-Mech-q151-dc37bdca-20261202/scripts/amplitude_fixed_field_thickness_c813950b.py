"""Reintegrate the Koiter law at five thicknesses on one verified saved state."""
import argparse
import json
import math
import os
from pathlib import Path
import subprocess

import numpy as np

from amplitude_saved_field_c813950b import SavedField
from koiter import energy, forms
from run_amplitude import sha, write

THICKNESSES = (.1,.2,.4,.6,.8)


def energies_at_thicknesses(a,b,a0,b0,area,thicknesses):
    # Each call uses the physical thickness in the original constitutive law.
    return np.asarray([energy(a,b,a0,b0,area,E=1300.,nu=.38,h=h) for h in thicknesses])


def reintegrate(field, x, plan, thicknesses):
    pieces = []
    for side in (1,-1):
        for chart in ("shoulder","cap"):
            qs,wq,u,wu = plan.integration(chart,side)
            for first in range(0,len(qs),4):
                q = qs[first:first+4]
                jets,maps = field.evaluation_design(chart,side,q,u)
                natural = jets.reshape(-1,6,3)
                current = natural + np.stack([(m@x).reshape(-1,3) for m in maps],axis=1)
                # Both charts use the same local normal convention in the
                # reference and deformed forms. The quadratic energy is invariant
                # under simultaneous reversal of both second fundamental forms.
                a0,b0,jac,_ = forms(natural.transpose(1,0,2),orientation=1.)
                a,b,_,_ = forms(current.transpose(1,0,2),orientation=1.)
                area = np.multiply.outer(wq[first:first+len(q)],wu).ravel()*jac
                pieces.append(energies_at_thicknesses(a,b,a0,b0,area,thicknesses))
    terms = np.stack(pieces)
    # koiter.energy returns N mm. The field, integration rule and geometry
    # are identical in every column, including at the receipt thickness.
    return np.array([[math.fsum(terms[:,i,j])/1000. for j in (0,1)]
                     for i in range(len(thicknesses))])


def comparisons(values, thicknesses, h0):
    h = np.array(thicknesses)
    normed = values/np.column_stack((h,h**3))
    i0=thicknesses.index(h0)
    baseline=normed[i0]
    total = sum(values[i0])
    scales = np.array([total/h0,total/h0**3])
    floors = 64*np.finfo(float).eps*scales
    rows = []
    for i,v in enumerate(h):
        abs_error = np.abs(normed[i]-baseline)
        row=dict(h_mm=float(v),Um_J=float(values[i,0]),Ub_J=float(values[i,1]),
                 U_J=float(sum(values[i])),Um_over_h_J_per_mm=float(normed[i,0]),
                 Ub_over_h3_J_per_mm3=float(normed[i,1]))
        for j,label in enumerate(("Um_over_h","Ub_over_h3")):
            row[label+"_abs_diff_from_h0"]=float(abs_error[j])
            row[label+"_near_zero_floor"]=float(floors[j])
            row[label+"_rel_diff_from_h0"]=(float(abs_error[j]/abs(baseline[j])) if
                    abs(baseline[j])>floors[j] else None)
        rows.append(row)
    return rows


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("cache","receipt","states","out"):
        parser.add_argument("--"+name,type=Path,required=True)
    parser.add_argument("--index",type=int,required=True)
    args=parser.parse_args()
    doc=json.loads(args.receipt.read_text())
    if not 0<=args.index<len(doc["records"]):
        raise ValueError("Invalid saved field index")
    model=SavedField.from_receipt(args.cache,doc)
    plan=model.quadrature(doc)
    meta=plan.metadata()
    r=doc["records"][args.index]
    x=model.coefficients(r,args.states,meta["integration_sha256"])
    native,audit=r.get("native_readback") or {},r.get("native_polish") or {}
    if (not native or not audit or native.get("U_J",0.)<=0 or not np.any(x) or
            not audit.get("native_stationarity_pass") or not audit.get("stable_computed_tangent") or
            not r.get("converged") or audit.get("hessian_quadrature_identity")!=meta["integration_sha256"]):
        raise ValueError("Select a nonzero state with matching native stationarity and tangent evidence")
    inertia=audit.get("critical_tangent_inertia") or {}
    if inertia.get("negative")!=0 or inertia.get("near_zero")!=0:
        raise ValueError("Selected native critical tangent is unresolved")
    h0=float(doc["h_mm"])
    tested=sorted(set(THICKNESSES)|{h0})
    values=reintegrate(model,x,plan,tested)
    rows=comparisons(values,tested,h0)
    baseline=rows[tested.index(h0)]
    script=Path(__file__).resolve()
    source=os.environ.get("GITHUB_SHA") or subprocess.check_output(["git","-C",str(script.parent),"rev-parse","HEAD"],text=True).strip()
    files=(script.name,"amplitude_saved_field_c813950b.py","amplitude_free_spline.py","amplitude_native_quadrature.py",
           "q151_geometry.py","q151_ritz.py","koiter.py","run_amplitude.py")
    write(args.out,dict(schema="q151-fixed-shape-thickness-v1",reader_source_commit=source,
        reader_run_id=os.environ.get("GITHUB_RUN_ID","local"),reader_script_sha256={k:sha(script.parent/k) for k in files},
        source_run=doc["run_id"],source_commit=doc["source_commit"],source_receipt=args.receipt.name,
        source_receipt_sha256=sha(args.receipt),source_script_sha256=doc["script_sha256"],
        parameters_sha256=doc["parameter_sha256"],input_sha256=doc["input_sha256"],state=r["state"],source_index=args.index,
        size=doc["size"],mesh=doc["mesh"],alpha_deg=r["alpha_deg"],C_mm=r["C_mm"],source_h_mm=h0,
        branch=doc["branch"],continuation_direction=doc.get("continuation_direction"),source_step_accepted=r.get("accepted_step"),
        source_native_converged=r["converged"],source_native_stationarity_pass=audit["native_stationarity_pass"],
        source_native_projected_dual=native["projected_gradient_dual_norm"],
        source_orientation_kkt_pass=native.get("orientation_kkt_pass"),source_critical_tangent_inertia=inertia,
        source_mesh_converged=r.get("mesh_converged"),source_convergence_status=r.get("convergence_status"),
        source_h_replay_minus_archived_J={k:baseline[k]-native[k] for k in ("Um_J","Ub_J","U_J")},
        quadrature=meta,records=rows,scope="Independent constitutive re-evaluation at fixed coefficients; path, mesh and angular gates inherit their recorded status."))


if __name__=="__main__":
    main()
