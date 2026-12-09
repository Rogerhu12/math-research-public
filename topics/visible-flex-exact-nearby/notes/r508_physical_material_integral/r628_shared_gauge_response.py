"""Measure the R628 residual and both genuine gauges in one R633 comparison."""
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

from material_terminal_common_meridian_traces import traces
from material_terminal_joint_source import shape_dual
from material_terminal_weighted_force import diagonal
from r623_phase_trials_on_skew_reactions import EXTRA, member
from r623_parameter_and_field_skew import INPUTS, OUTPUTS, exact_matrix, get_json, sqrt_upper
from r628_complete_original_source_tests import MASS, N, RHO, digest, one, side_extension
from r628_stencil_field_response import SIGNED, core_forms, elevate
from r628_cap_height_segment import WEIGHTS

Q = Fraction
UP = 1.0000002
TINY = 1.e-136
MATRIX = "75b33a678791e50f21a09292166ef5e3dd74e0972ff73a8738af0f081f1b2236"


def up(x):
    return float(np.nextafter(float(x) * UP + TINY, np.inf))


def pure_gauges(root):
    d = get_json(root, "actual-parameter-and-field-skew-readers.json", MATRIX)
    if tuple(d["outputs"]) != OUTPUTS or tuple(d["inputs"]) != INPUTS:
        raise ValueError("incorrect physical orientation")
    forms = [exact_matrix(a) for a in d["exactRationalUpperForms"]]
    entries = []
    for a in forms:
        c, b, e = a[6][6], a[6][7], a[7][7]
        if a[7][6] != b or c < 0 or e < 0:
            raise ArithmeticError("normal gauge block")
        # Twice its largest eigenvalue, with an exact rational square-root upper bound.
        entries.append(c + e + sqrt_upper((c-e)**2 + 4*b*b))
    gain = up(sqrt_upper(max(entries)))
    reads = np.asarray(d["signedReads"], float)
    port = np.sqrt(np.sum(abs(reads[:2,2:4]).max(axis=2)**2,axis=1))*UP
    return gain, port, [str(x) for x in entries]


def extension_ratio(nodes, old, new, i, j, direction):
    lo, hi = sorted((i,j))
    if not (hi > lo and direction * (j-i) > 0):
        raise ValueError("trace orientation")
    # Only the new energy on this subinterval pays its near trace.
    t = traces(np.diff(nodes[lo:hi+1]),new[lo:hi])[int(direction < 0)]
    E = side_extension(nodes,old,i,direction)
    return up(np.max(E*t*t/(MASS*np.sqrt(1+N*N))))


def body_price(root, src, node, principal, W):
    with np.load(src) as s:
        ids, center, radius = (s[k] for k in ("cells","center","radius"))
        model, frame, frozen = s["model2"], s["stencil2"][:,0], s["frozen2"][:,:,0]
        if not np.array_equal(node,s["nodes"]) or not np.array_equal(s["reserve"],RHO):
            raise ValueError("unidentified source frame")
    inside = np.isin(np.arange(4119),ids)
    if len(ids) != 512 or not np.array_equal(np.flatnonzero(inside),ids):
        raise ValueError("measured parents")
    with np.load(member(root,"retained-cell-squares.npz",WEIGHTS)) as r:
        q, high, oldmodel = r["originalQ2"], r["high2"][:,0], r["model2"][:,0]
    old = (principal/34+RHO[0])*UP
    ratio = UP*np.max(old/W,axis=1)
    local, _, _, keep, _ = core_forms(root,node,ids)
    # All original permitted stencils, including the four unchanged pilots
    # and every unabsorbed fine interval meeting the boundary of the mask.
    ef = (np.sqrt(model)+np.sqrt(frame)*keep[:,None,None]+np.sqrt(local[:,0].transpose(0,2,1)))*UP
    slots = np.stack([elevate(ef[:,k,:]) for k in range(3)],axis=2)
    F = elevate(np.sqrt(frozen*ratio[ids,None])*UP)
    inc = np.sqrt(np.sum((np.sqrt((slots**2/W[ids,None,:]).sum(axis=2))*UP+F)**2,axis=0))*UP
    out = ~inside
    ext = np.sqrt((elevate(np.sqrt(oldmodel[out]*ratio[out,None])*UP)**2).sum(axis=0))*UP
    direct = q[out]/(MASS[:47]*(W[out,2,None]+N[:47]**2*W[out,1,None]))
    high_cost = up(np.sum(high[out]*ratio[out]))
    low = np.zeros_like(q); low[out] = q[out]
    harm = diagonal(low, np.diff(node),np.arange(47),W)[0]
    # The harmonic estimate uses the full interval.  The direct estimate
    # restricts every complement cost to its own, disjoint support.
    outside_force = up(np.sqrt(high_cost)+np.sqrt(harm.sum()))
    local_force = up(np.sqrt(high_cost+direct.sum()))
    # Harmonic low and all high are disjoint Fourier ranges in this metric.
    outside_force = min(outside_force,up(np.sqrt(high_cost+harm.sum())))
    trial=np.zeros((4119,7,355))
    err=np.zeros_like(trial)
    nominal=[]
    for b in range(5):
        trial[ids]=center[...,b]; err[ids]=radius[...,b]
        nominal.append(shape_dual(trial,err,np.diff(node),W))
    combined=(np.minimum(outside_force+np.hypot(ext,inc),np.hypot(local_force+ext,inc))+nominal)*UP
    return dict(inside=inc.tolist(),outsideModel=ext.tolist(),directForce=local_force,
        harmonicForce=outside_force,nominal=nominal,body=combined.tolist())


def run(root,out):
    src = member(root,"signed-seven-window-increment.npz",SIGNED)
    with np.load(member(root,"retained-cell-squares.npz",WEIGHTS)) as r:
        node,principal = r["nodes"],r["principal"]
    mu=RHO[0]
    with np.load(member(root,"extra-physical-principal-weights.npz",EXTRA)) as a:
        if not np.array_equal(node,a["nodes"]):
            raise ValueError("incompatible material surplus")
        label="%g:%g:%d:%g:%g"%(mu,2.1e-6,9,.90,.065)
        extra=a["extra"][a["key"].tolist().index(label)]
    if extra.shape!=(4119,2) or min(extra.min(),principal.min())<0:
        raise ValueError("unverified positive surplus")
    W=principal/(2*(1+1/.90))+mu
    W[:,:2]+=extra/4
    # No systematic comparison takes credit from rounding the reserve.
    W=np.maximum(mu*(1-1e-12),W*.999999)
    old=(principal/34+mu)*UP
    ratio=up(np.sqrt(np.max(old/W))); min_w=float(W.min())*(1-2e-12)
    body=body_price(root,src,node,principal,W)
    # Disjoint energy subintervals pay the two separate extensions at the
    # poles or, respectively, both ends of the original 17-cell source.
    cap_ratio=min(ratio,up(np.sqrt(max(extension_ratio(node,old,W,0,2032,1),
                          extension_ratio(node,old,W,4119,2032,-1)))))
    compact_ratio=min(ratio,up(np.sqrt(max(extension_ratio(node,old,W,3142,0,-1),
        extension_ratio(node,old,W,3159,4119,1),np.max(old[3142:3159]/W[3142:3159])))))
    regular=min(7.129300e-15*ratio,8.51e-16*ratio+3.694098e-8*1.699864e-7*compact_ratio)
    known=.449667e-18/np.sqrt(min_w)+regular+3.143477e-18*ratio+8.316670e-15*cap_ratio
    fielddual=up(known+max(body["body"]))
    beta=18*(1+1/.065)/.0998
    z=5.498117e-16+8.218105e-19
    gam=min(6.559012e-14,up(np.hypot(fielddual,np.sqrt(beta)*z)))
    gauge,parameterGauge,corners=pure_gauges(root)
    c=2.241e-20; cg=3.074358e-18; qk=1.012397e-7
    param=up(.02596661*gam/np.sqrt(2)+parameterGauge[1]*c)
    # The computed q already contains both true scalar gauge actions.
    numerator=up(4.420258e-21+600*(3.917e-17+4.059814e-18)+2.993548e-16+
        1.674027e-17+146.999206*(gam+gauge*c)+qk*param)
    pivot=.00547921447066
    xi=up(numerator/pivot)
    gr=up(gam+xi*2.983159e-6); cr=up(c+xi*cg)
    costs=up(np.sqrt(1/min_w+beta*1.533**2))
    tt=4.395e-17
    pcal=1.236115e-5+3.358096e-11*31.433103+1.002192e-11*95.329815
    field=up(tt+xi*pcal+costs*(gr+gauge*cr))
    held=up(field+.0036*xi)
    info=dict(gaugeGain=gauge,exactCornerEigenvalueUpper=corners,parameterGauge=parameterGauge.tolist(),
        negativeRay=label,minWeight=min_w,globalTransfer=ratio,capTransfer=cap_ratio,compactTransfer=compact_ratio,
        polar=up(8.316670e-15*cap_ratio),ordinary=up(.449667e-18/np.sqrt(min_w)),
        regular=up(regular),collar=up(3.143477e-18*ratio),measured=body,
        retained=fielddual,derivativeComplement=up(z),source=gam,phaseNumerator=numerator,
        curvatureResidualCoordinate=param,signedPivotMagnitude=pivot,control=xi,
        postControlSource=gr,postControlGauges=cr,rieszBound=costs,field=field,held=held)
    out.parent.mkdir(exist_ok=True,parents=True)
    out.write_text(json.dumps(info,indent=2,allow_nan=False)+"\n")
    print("R628_SHARED_GAUGES",json.dumps(info,allow_nan=False),flush=True)


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
