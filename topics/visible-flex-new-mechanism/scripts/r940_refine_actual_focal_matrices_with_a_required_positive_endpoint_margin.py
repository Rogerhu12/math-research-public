"""Selective directed focal-matrix checks on exact binary candidate jets.

The finite-focal normal/second-form identities are already proved elsewhere.
This module adds no continuous material or time enclosure. It only sharpens
a scalar lower bound at undecided actual stored stations, without changing
any geometric tolerance or accepting an unqualified solver vector.
"""
from pathlib import Path
import json
import math
import time
import numpy as np
from flint import arb,ctx


def exact_binary(value):
    value=float(value)
    if not math.isfinite(value):
        raise ValueError("A nonfinite actual candidate or frame entry")
    numerator,denominator=value.as_integer_ratio()
    return arb(numerator)/arb(denominator)


def certified_float_below(value):
    if not (value>0):
        return None
    # The float is merely a candidate. The final Arb comparison proves it
    # lies strictly below the interval; no cast is trusted as directed.
    candidate=math.nextafter(float(value.lower()),-math.inf)
    for _ in range(12):
        if candidate>0 and exact_binary(candidate)<value:
            return candidate
        candidate*=.5
    return None


def _dot(a,b):
    return sum((x*y for x,y in zip(a,b)),arb(0))


def _cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def certify_one_actual_station(candidate,frame,radius,delta_radius):
    # Transform the ACTUAL new jets by the stored nonsingular real frame.
    # We do not replace its Gram by the identity or normalize a float cross.
    a,b,c,d=(exact_binary(frame[i,j]) for i,j in ((0,0),(0,1),(1,0),(1,1)))
    determinant=a*d-b*c
    if not (determinant>0 or -determinant>0):
        return None,dict(reason="The stored real frame is not proved nonsingular")
    F=[[exact_binary(x) for x in row] for row in np.asarray(candidate)[1:]]
    first=[[a*x+b*y for x,y in zip(F[0],F[1])],
           [c*x+d*y for x,y in zip(F[0],F[1])]]
    second=[[a*a*x+2*a*b*y+b*b*z for x,y,z in zip(F[2],F[3],F[4])],
            [a*c*x+(a*d+b*c)*y+b*d*z for x,y,z in zip(F[2],F[3],F[4])],
            [c*c*x+2*c*d*y+d*d*z for x,y,z in zip(F[2],F[3],F[4])]]
    normal=_cross(first[0],first[1]);square=_dot(normal,normal)
    if not square>0:
        return None,dict(reason="The actual differential is not proved nondegenerate")
    length=square.sqrt();normal=[x/length for x in normal]
    gram=[_dot(first[0],first[0]),_dot(first[0],first[1]),_dot(first[1],first[1])]
    form=[_dot(x,normal) for x in second]
    rr=exact_binary(radius)+exact_binary(delta_radius)
    if not rr>0:
        return None,dict(reason="The actual radius is not proved positive")
    lower=[]
    for sign in (-1,1):
        aa,bb,cc=[g+sign*rr*h for g,h in zip(gram,form)]
        det=aa*cc-bb*bb;trace=aa+cc
        if not (aa>0 and cc>0 and det>0 and trace>0):
            return None,dict(reason="An actual two-sign focal matrix is not proved positive",
                sign=sign)
        # For a positive 2x2 matrix, det/trace <= lambda_min.
        # Every operation here encloses the exact matrix of the binary jets.
        bound=certified_float_below(det/trace)
        if bound is None:
            return None,dict(reason="No positive floating output was verified below the rational lower bound",
                sign=sign)
        lower.append(bound)
    return min(lower),dict(two_sign_lower_bounds=lower,
        two_positive_diagonals_and_determinants_proved=True,
        lower_output_checked_against_arb=True)


def refine_undecided_actual_focal_sites(focal,actual_candidate,delta_radius,
                                      scalar_report,scalar_inner,cfg,path,minimum_required=0.):
    began=time.perf_counter()
    candidate=np.asarray(actual_candidate,float)
    if not np.array_equal(candidate,np.asarray(actual_candidate)):
        raise ArithmeticError("The actual finite jets would be rounded before directed checking")
    if candidate.shape!=(focal.n,6,3):
        raise ValueError("The actual complete finite candidate jets are required")
    minimum=np.linalg.eigvalsh(scalar_inner)[...,0].min(axis=1)
    original_min=float(minimum.min())
    report=dict(scalar_report)
    threshold=float(minimum_required)-float(cfg["actual_geometry_tolerance"])
    undecided=np.flatnonzero(minimum<threshold)
    summary=dict(requested_stations=len(undecided),attempted_stations=0,proved_stations=0,
        original_scalar_minimum=original_min,refined_minimum=original_min,
        only_actual_binary_candidate_jets_and_stored_frame_enclosed=True,
        original_physical_tolerance=float(cfg["actual_geometry_tolerance"]),
        original_required_matrix_lower=float(minimum_required),
        old_scalar_certificate_retained_for_every_unproved_station=True,
        continuous_surface_or_time_certificate_claimed=False)
    if len(undecided) and scalar_report["trust_or_radius_failures"]==0:
        old_precision=ctx.prec;ctx.prec=max(old_precision,int(cfg["endpoint_interval_precision_bits"]))
        records=[];proved=[]
        dr=np.broadcast_to(np.asarray(delta_radius,float),(focal.n,))
        order=undecided[np.argsort(minimum[undecided])]
        try:
            for site in order:
                if (summary["attempted_stations"]>=cfg["endpoint_interval_maximum_sites"] or
                    time.perf_counter()-began>=cfg["endpoint_interval_seconds"]):
                    summary["stop"]="Directed endpoint work budget; unproved sites keep their original lower bound"
                    break
                site=int(site);summary["attempted_stations"]+=1
                lower,detail=certify_one_actual_station(candidate[site],focal.L[site],
                    focal.r[site],dr[site])
                item=dict(material_flat_id=site,original_scalar_lower=float(minimum[site]),**detail)
                if lower is not None:
                    minimum[site]=max(minimum[site],float(lower))
                    summary["proved_stations"]+=1;proved.append(float(lower))
                    item["proved_actual_matrix_lower"]=float(lower)
                records.append(item)
        finally:
            ctx.prec=old_precision
        summary["minimum_new_interval_lower"]=min(proved) if proved else None
        summary["all_requested_stations_proved"]=(summary["proved_stations"]==len(undecided))
        summary["precision_bits"]=int(cfg["endpoint_interval_precision_bits"])
        summary["seconds"]=time.perf_counter()-began
        summary["refined_minimum"]=float(minimum.min())
        Path(path).write_text(json.dumps(dict(summary=summary,stations=records),
            indent=2,allow_nan=False)+"\n")
    else:
        summary.update(seconds=time.perf_counter()-began,
            all_requested_stations_proved=(len(undecided)==0),
            skipped_for_failed_original_tangent_or_radius_guard=bool(scalar_report["trust_or_radius_failures"]))
    report["original_exact_normal_scalar_minimum_inner_focal_eigenvalue"]=original_min
    report["minimum_inner_focal_eigenvalue"]=float(minimum.min())
    report["selective_directed_actual_focal_matrices"]=summary
    report["finite_increment_lower_bound"]=(
        "original exact-normal scalar lower, sharpened only where directed actual endpoint matrices prove positivity")
    report["old_scalar_matrix_difference_audit_kept_separately"]=True
    return report,minimum

