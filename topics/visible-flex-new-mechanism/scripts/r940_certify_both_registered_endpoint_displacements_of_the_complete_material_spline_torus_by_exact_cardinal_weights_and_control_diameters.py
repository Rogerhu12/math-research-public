"""Directed endpoint motion of both registered points after a true material spline deformation."""
import json
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt
from pathlib import Path

import numpy as np


def unique(name):
    matches = list(Path(".").rglob(name))
    if len(matches) != 1:
        raise ValueError((name, len(matches)))
    return matches[0]


def exact(x):
    return Q(*float(x).as_integer_ratio())


def sqrt_enclosure(x):
    if x < 0:
        raise ArithmeticError("square root requires a nonnegative rational")
    scale = 2**80
    k = isqrt((x.numerator * scale**2) // x.denominator)
    lo = Q(k, scale)
    return lo, lo if lo**2 == x else Q(k + 1, scale)


def cardinal(t):
    if t <= 0 or t >= 6:
        return Q(0)
    return sum((-1)**k * comb(6,k) * max(Q(0), t-k)**5 for k in range(7)) / 120


def one_dimension(z, n):
    t = (z % 1) * n
    first = t.numerator // t.denominator - 2
    items = [(j % n, cardinal(t-j+3)) for j in range(first, first+6)]
    if min(w for _,w in items) < 0 or sum(w for _,w in items) != 1:
        raise ArithmeticError("the complete cardinal basis lost its partition of unity")
    return items


def value(C, labels, n, m):
    result = []
    for x,y in labels:
        weights = [(i*m+j, a*b) for (i,a),(j,b) in
                   product(one_dimension(x,n), one_dimension(y,m))]
        result.append([sum(w*C[k][j] for k,w in weights) for j in range(3)])
    return result


def control_diameter(C):
    best = Q(0)
    for i,x in enumerate(C):
        for y in C[:i]:
            best = max(best, sum((a-b)**2 for a,b in zip(x,y)))
    return sqrt_enclosure(best)[1]


def norm_box(v):
    low,high = Q(0),Q(0)
    for a,b in v:
        if a>b:
            raise ArithmeticError("unordered position coordinates")
        low += 0 if a<=0<=b else min(a*a,b*b)
        high += max(a*a,b*b)
    return sqrt_enclosure(low)[0],sqrt_enclosure(high)[1]


def move_endpoint(items, shift):
    out = []
    for item,delta in zip(items,shift):
        box = [(Q(a)+d,Q(b)+d) for (a,b),d in zip(item["center_box"],delta)]
        out.append((box,Q(item["euclidean_error"])))
    (a,ea),(b,eb) = out
    lo,hi = norm_box([(u-y,v-x) for (x,y),(u,v) in zip(a,b)])
    return out, (max(Q(0),lo-ea-eb),hi+ea+eb)


def main():
    old = json.loads(unique("current-centered-materials-and-affine-image-motion.json").read_text())
    science = json.loads(unique("full-matrix-normal-equation-material-coordinate-torus-step.json").read_text())
    data = np.load(unique("true-c4-material-coordinate-world-motion-and-common-tensor-controls.npz"))
    n,m = 15,9
    mask = "physical_material_coefficients" in data
    if mask != bool(science["accepted"]):
        raise ValueError("physical decision disagrees with the saved state")
    samples = data["material"][:2]
    labels = [[exact(v) for v in p] for p in old["registered_marks"]]
    if labels != [[exact(v) for v in p] for p in samples]:
        raise ArithmeticError("the two material labels do not match the directed parents")
    if len(labels)!=2 or (mask and data["physical_material_coefficients"].shape != (13,n*m,3)):
        raise ValueError("unexpected control tensor or marked pair")
    shifts, diameters, bounds, world = [],[],[],[]
    for j in (0,1):
        if mask:
            C = [list(map(exact,x)) for x in data["physical_material_coefficients"][-1 if j else 0]]
        else:
            C = [[Q(0)]*3 for _ in range(n*m)]
        d = value(C, labels, n, m)
        points, chord = move_endpoint(old["true_mark_centers_and_ball_errors"][j], d)
        shifts.append([[str(v) for v in x] for x in d])
        world.append([dict(center_box=[[str(a),str(b)] for a,b in box],
                           euclidean_error=str(e)) for box,e in points])
        diameters.append(control_diameter(C))
        bounds.append(chord)
    initial = Q(old["D0_upper"]) + diameters[0]
    terminal = max(Q(0),Q(old["end_diameter_lower"])-diameters[1],bounds[1][0])
    d_material = max(Q(0),bounds[1][0]-bounds[0][1],bounds[0][0]-bounds[1][1])/2
    d_image = max(Q(0),(terminal-initial)/2)
    margin = d_material-3*initial/10
    record = dict(reconstructed_physical_update=mask,centered_parent_stage=old["stage"],
                  maximum_saved_world_coefficient=(float(np.max(np.abs(data["physical_material_coefficients"]))) if mask else 0.),
                  registered_marks=old["registered_marks"],exact_material_spline_shifts=shifts,
                  true_mark_centers_and_ball_errors=world,control_diameter_upper=list(map(str,diameters)),
                  chord_bounds=[list(map(str,x)) for x in bounds],D0_upper=str(initial),
                  end_diameter_lower=str(terminal),delta_mat_lower=str(d_material),
                  delta_E_lower=str(d_image),headroom_to_required_macro=str(margin),
                  both_proved=bool(margin>=0 and d_image>0),
                  bounds_for_display=list(map(float,[initial,terminal,d_material,d_image,margin])))
    Path("registered-material-spline-endpoint-motion.json").write_text(json.dumps(record,indent=2))
    print("RESULT "+json.dumps({k:record[k] for k in ("reconstructed_physical_update","both_proved","bounds_for_display")}),flush=True)


if __name__=="__main__":
    main()
