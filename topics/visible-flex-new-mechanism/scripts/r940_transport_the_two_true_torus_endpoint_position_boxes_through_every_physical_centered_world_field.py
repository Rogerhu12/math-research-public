"""Enclose the two authentic material marks after the registered spline changes and all twelve supported fields."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from flint import arb

def read_named(name):
    hits=list(Path(".").glob("*/"+name))
    if len(hits)!=1:
        raise ValueError(("source is absent or ambiguous",name,hits))
    return hits[0]

def enclose(api,graph):
    Q=Fraction
    exact=api.bank.exact
    source=json.loads(read_named("two-actual-material-updates-directed-endpoint-motion.json").read_text())
    if not source["both_proved"]:
        raise ValueError("two original continuous mark enclosures required")
    labels=[[exact.exact(v) for v in row] for row in source["material_labels"]]
    if len(labels)!=2 or any(len(row)!=2 for row in labels):
        raise ValueError("two material coordinate pairs required")
    pre=[]
    for name in ("post-interval-contact-torus-continuation.npz","complete-121-phase-geometry-and-distributed-metric-continuation.npz"):
        with np.load(read_named(name)) as f:
            pre.extend(f["extra_world_layers"])
    with np.load(read_named("initial-affine-shape-and-local-material-update-on-the-true-121-phase-torus.npz")) as f:
        aff=[f["physical_material_coefficients"]]
    with np.load(api.one("joined-field-input",".npz")) as f:
        aff.extend(f["physical_layers"])
        if not np.array_equal(f["material"][:2],source["material_labels"]):
            raise ValueError("actual source uses different material landmarks")
        # TwoAnchors constructs its exact pivot matrix and checks W @ M == 0.
        chart=api.shears.TwoAnchors(f["material"][:2])
        lower=chart.positive(f["material_shear_coefficients"])
        if min(lower)<=0:raise ArithmeticError("global marker chart is not positive")
    with np.load(api.one("released-joined-field",".npz")) as f:
        aff.append(f["physical_material_coefficients"])
    receipt=api.metadata("actually-returned-full-world")
    if receipt["best"] is not None:
        with np.load(api.one("actually-returned-full-world",".npz")) as f:
            aff.append(f["physical_material_coefficients"])
    cases=[];chords=[];errors=[];all_centers=[]
    def interval(v):return api.bank.interval(v)
    def norm(v):
        return api.nonnegative_root(sum(x*x for x in v))
    for phase,knot in enumerate((0,-1)):
        # Rational cardinal evaluation is exact on the dyadic registered labels.
        c=api.bank.transfer.sum_controls(pre,knot)
        shifts=exact.value(c,labels,15,9)
        moved,_=exact.move_endpoint(source["registered_world_boxes"][phase],shifts)
        coordinates=[[api.Jet.lift(api.A(v)) for v in row] for row in labels]
        points=[]
        for (box,error),uv in zip(moved,coordinates,strict=True):
            v=[api.Jet.lift(api.A(lo).union(api.A(hi))+arb(0,api.A(error).upper())) for lo,hi in box]
            for controls in aff:v=api.affine(v,uv,controls[knot])
            points.append(v)
        powers=[norm([x.a[0]-y.a[0] for x,y in zip(*points,strict=True)])]
        history=[];bumps=[]
        layers,stored=api.collect_layers(knot)
        if not np.array_equal(stored,source["material_labels"]):raise ArithmeticError("support field mark identities changed")
        for ico,(q,coef,scale,marked) in enumerate(layers):
            anchors=q[6];offset=None
            if anchors is not None:
                offset=[interval(norm([v.a[0]-api.B(a) for v,a in zip(point,anchor,strict=True)]))
                    for point,anchor in zip(points,anchors,strict=True)]
            # The two evaluations use the same physical centers. A coefficient
            # scale of -1 exactly zeros the identity part of this map.
            dv=[api.physical_layer(point,q,coef,-1.,marked) for point in points]
            difference=norm([a.a[0]-b.a[0] for a,b in zip(*dv,strict=True)])
            bumps.append(Q(interval(difference)[1]))
            points=[[a*(1+api.B(scale))+e for a,e in zip(pt,step,strict=True)] for pt,step in zip(points,dv,strict=True)]
            powers.append(norm([x.a[0]-y.a[0] for x,y in zip(*points,strict=True)]))
            history.append(dict(index=ico,scale=str(api.rat(scale)),genuine_distance_to_binary_center=offset,
                maximum_bump_chord_change=str(bumps[-1]),marked_chord=interval(powers[-1])))
        errors.append(bumps);chords.append(powers)
        all_centers.append(history)
        cases.append([[interval(v.a[0]) for v in pt] for pt in points])
    best=receipt["best"]["directed_endpoints"]
    original=Q(best["global_material_motion_lower"])
    original_D=Q(best["global_D0_upper"])
    ell0,ell1=chords[0][0],chords[1][0]
    # Assign the orientation of the registered difference from a directed
    # certificate, independent of the binary marker coordinates.
    start_long=bool(ell0>ell1);end_long=bool(ell1>ell0)
    if not (start_long or end_long):
        raise ArithmeticError("true marked-chord orientation is not certified")
    signed0=ell0-ell1 if start_long else ell1-ell0
    d=Q(interval(signed0/2)[0])
    returns=[]
    for idx,row in enumerate(graph["layers"]):
        s0=Q(all_centers[0][idx]["scale"]);s1=Q(all_centers[1][idx]["scale"])
        nextD=Q(row["initial_upper"])
        if start_long and s1>=0:
            # True end chord <= true initial chord - 2*d <= original_D - 2*d.
            upper=max(Q(0),original_D-2*d)
            d-= (abs(s0)*original_D+s1*upper+errors[0][idx]+errors[1][idx])/2
        elif end_long and s1>=0:
            d-= (abs(s0)*original_D+errors[0][idx]+errors[1][idx])/2
        else:
            end_upper=Q(interval(chords[1][idx])[1])
            d-= (abs(s0)*original_D+abs(s1)*end_upper+errors[0][idx]+errors[1][idx])/2
        signed=(chords[0][idx+1]-chords[1][idx+1]) if start_long else (chords[1][idx+1]-chords[0][idx+1])
        direct=Q(interval(signed/2)[0])
        d=max(d,direct)
        if d<=0:raise ArithmeticError("signed difference of the true mark chords lost positivity")
        original_D=nextD
        returns.append(dict(layer=idx+1,direct=str(direct),motion_lower=str(d),
            initial_D_upper=str(nextD),margin=str(d-Q(3,10)*nextD)))
    if len(returns)!=12:raise ArithmeticError("incorrect physical layer count")
    return dict(complete=True,original_affine_lower=str(original),true_shears_positive=[str(x) for x in lower],
        true_marked_chord_orientation="initial longer" if start_long else "terminal longer",
        endpoint_intervals=cases,endpoint_chord_intervals=[interval(row[-1]) for row in chords],
        initial_and_terminal_layers=all_centers,directed_chord_bounds=returns,
        material_lower=str(d),diameter_upper=str(original_D),threshold_margin=str(d-3*original_D/10),
        image_lower=graph["image_motion_lower"],both_proved=bool(d>=3*original_D/10 and Q(graph["image_motion_lower"])>0),
        display=[float(d),float(original_D),float(d-3*original_D/10),float(Q(graph["image_motion_lower"]))])
