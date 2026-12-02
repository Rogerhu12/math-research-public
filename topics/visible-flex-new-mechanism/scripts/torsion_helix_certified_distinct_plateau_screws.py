"""Directed plateau and physical mark test using the returned true ribbon. No Frenet integration."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import time

import numpy as np
from flint import arb, ctx


EXPECTED = {
    "cloud": "2d41d7d918d4fde56076d3cf0e2777ba607b1da60c10bd403883f9b371706732",
    "spec": "2e45ef2cb0f618e8687ef64b8564db770aafea385fed7637030f722f5182aab8",
    "core": "58e42bef4b9727835b7eabe0c9f78967de39a24ecfcdd227b35b7e9a4a7b40ad",
    "support": "e7b1aaf2105f0bcdb2a03880d95921366310849f3ef70af6a398471a2d41628f",
    "material": "f889fb5365303c0ac4ab2c41ffde93ebabf4c39cd3ab6384dd8fe976ab78a06d",
}
Q = Fraction


def exact(q):
    q = Q(q)
    return arb(q.numerator) / arb(q.denominator)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(c, a):
    return tuple(c * x for x in a)


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def floor_abs(x):
    scale = 1 << 64
    return Q(int((x.abs_lower()*scale).lower().floor().fmpz()), scale)


def as_q(x):
    return Q.from_float(float(x))


def observe(o):
    for name, expected in EXPECTED.items():
        if sha256(Path(getattr(o, name)).read_bytes()).hexdigest() != expected:
            raise ValueError("Input identity differs: " + name)
    core, support, material = (json.loads(Path(getattr(o,k)).read_text()) for k in ("core","support","material"))
    if core["spec_NPZ_sha256"] != EXPECTED["spec"] or not core["true_band_embedding"]["embedded_ribbon_proved"]:
        raise ValueError("Missing the genuine closed embedded Frenet ribbon proof")
    if (not material["true_band_witness_passes"] or material["cloud_sha256"] != EXPECTED["cloud"]
            or material["support_return_sha256"] != EXPECTED["support"]):
        raise ValueError("Missing the addressed common true material phase")
    hshift = Q(material["best"]["negative"]["phase"])
    if hshift != Q(material["best"]["positive"]["phase"]) or hshift <= 0:
        raise ValueError("The two determinant signs do not share a positive physical shift")
    with np.load(o.spec, allow_pickle=False) as spec:
        val = spec["values"]
        der = spec["slopes"]
        h = as_q(spec["quarter_length"])
        n = int(spec["knots_denominator"])
        if (val.shape != (n+1,4) or der.shape != val.shape or h != Q(core["quarter_length"])
                or not np.isfinite(val).all() or not np.isfinite(der).all()):
            raise ValueError("Inconsistent addressed Hermite representation")
        if not np.all(val[0,1:] == 0):
            raise ValueError("The physical curvature correction columns are active at the proposed anchor")
        end = -1
        for j in range(n+1):
            if not np.all(val[j] == val[0]) or not np.all(der[j] == 0):
                break
            end = j
        k = as_q(val[0,0])
    if not 0 < end < n:
        raise ValueError("Two separated proper constant-curvature quarter-fold plateaus are unavailable")
    a, length = Q(end,n)*h, 4*h
    sweeproom = 2*a - hshift
    if sweeproom <= 0:
        return dict(certified=False, reason="the returned shift exhausts the true Hermite plateau", remaining=str(sweeproom))
    with np.load(o.cloud, allow_pickle=False) as z:
        if ({str(z[q]) for q in ("core_summary_sha256","core_spec_sha256","finite_input_sha256")}
                != set(support["source_sha256"].values()) or str(z["core_summary_sha256"]) != EXPECTED["core"]
                or str(z["core_spec_sha256"]) != EXPECTED["spec"] or as_q(z["quarter_length"]) != h):
            raise ValueError("The coordinate cloud does not describe the addressed core")
        ns, nu = int(z["ns"]), int(z["nu"])
        if ns != support["ns"] or nu != support["nu"] or ns % 2 or nu % 2 != 1 or nu < 3:
            raise ValueError("The stored grid omits a required physical center or edge")
        grid = int(z["grid_denominator"])
        den = int(z["error_denominator"])
        ec = Q(int(z["center_node_error_numerator"]),den)
        en = Q(int(z["normal_node_error_numerator"]),den)
        r = as_q(z["support_radius"])
        w = Q(*map(int,z["halfwidth_fraction"]))
        centers = z["centers_grid"].reshape(ns,nu,3)
        normals = z["normals_grid"].reshape(ns,nu,3)
    if min(grid,den,r,w) <= 0 or min(ec,en) < 0:
        raise ValueError("Invalid physical node enclosure")
    erro = arb("0 +/- 1")
    def enclosure(arr,rad):
        return tuple(exact(Q(int(v),grid)) + erro*exact(rad) for v in arr)
    def node(i):
        i %= ns
        def edge(j):
            return add(enclosure(centers[i,j],ec), mul(exact(r),enclosure(normals[i,j],en)))
        p = edge(nu//2)
        normal = enclosure(normals[i,nu//2],en)
        binormal = mul(exact(1/(2*w)),sub(edge(-1),edge(0)))
        return p, cross(normal,binormal), binormal
    def generator(i):
        p,t,b = node(i)
        om = add(t,mul(exact(k),b))
        return om, sub(t,cross(om,p))
    g1,g2 = generator(0),generator(ns//2)
    generator_gaps = [floor_abs(v) for left,right in zip(g1,g2) for v in sub(left,right)]
    omega = exact(1+k*k).sqrt()
    angle = exact(hshift)*omega
    sine, cosine = angle.sin(), angle.cos()
    qsin = sine/omega
    qcos = (1-cosine)/(omega**2)
    qlast = (exact(hshift)-qsin)/(omega**2)
    def motion(g,x):
        om,b = g
        w1, w2 = cross(om,x), cross(om,b)
        turn = add(x,add(mul(qsin,w1),mul(qcos,cross(om,w1))))
        tr = add(mul(exact(hshift),b),add(mul(qcos,w2),mul(qlast,cross(om,w2))))
        return add(turn,tr)
    def labels(center):
        mid = center - hshift/2
        # Keep a compact rectangle strictly within the allowable starting region.
        targets = [mid - sweeproom/6, mid + sweeproom/6]
        indices = [round(s*ns/length) for s in targets]
        physical = [Q(i,ns)*length for i in indices]
        slack = min(min(physical) - (center-a), (center+a) - (max(physical)+hshift))
        if indices[0] >= indices[1] or slack <= 0:
            raise ValueError("A rounded mark leaves the same swept analytic plateau")
        pts = []
        labs = []
        for i,s in zip(indices,physical):
            p,_,b = node(i)
            for u in (-w/2,w/2):
                pts.append(add(p,mul(exact(u),b)))
                labs.append(dict(s=str(s % length),lift_s=str(s),u=str(u),node=i%ns))
        return pts,labs,slack
    first,f1,sl1 = labels(Q(0))
    second,f2,sl2 = labels(2*h)
    d1,d2,d3 = (sub(p,first[0]) for p in first[1:])
    det = dot(d1,cross(d2,d3))
    det_lower = floor_abs(det)
    point_gaps = [max(floor_abs(x) for x in sub(motion(g1,p),motion(g2,p))) for p in second]
    best = max(range(4),key=point_gaps.__getitem__)
    angletest = 0 < hshift*hshift*(1+k*k) < 36
    return dict(certified=bool(det_lower>0 and point_gaps[best]>0 and max(generator_gaps)>0),
        phase=str(hshift),period=str(length),curvature=str(k),torsion=1,quarter_prefix=[end,n],
        curvature_correctors_identically_zero_on_prefix=True,plateau_half_length=str(a),
        exact_allowed_starting_interval_length=str(sweeproom),swept_gap_between_plateaus=str(2*h-2*a),
        starting_rectangles_swept_slacks=list(map(str,(sl1,sl2))),transverse_margin=str(w/2),
        generator_component_abs_lowers=list(map(str,generator_gaps)),angle_strictly_below_six=angletest,
        exact_phase_angle_ball=str(angle),first_four_labels=f1,affine_determinant_ball=str(det),
        first_affine_determinant_abs_lower=str(det_lower),second_candidates=f2,
        fifth_index=best,fifth_label=f2[best],two_motions_fifth_point_component_lower=str(point_gaps[best]),
        all_fifth_candidates_max_component_lowers=list(map(str,point_gaps)),
        material_lower_from_addressed_core=str(Q(material["actual_O3_lower"])),
        coordinate_node_center_error=str(ec),coordinate_node_normal_error=str(en),
        scope="Five recognized marks can separate two endpoint images once an actual globally registered moving carrier with these two rigid collars and strict all-time margins exists. The test supplies the two local motions and mark locations only.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for k in EXPECTED:
        ap.add_argument("--"+k,required=True)
    ap.add_argument("--output",required=True)
    o = ap.parse_args()
    started = time.perf_counter_ns()
    ctx.prec = 192
    result = observe(o)
    result.update(addresses=EXPECTED,science_ns=time.perf_counter_ns()-started)
    dest = Path(o.output)
    dest.mkdir(parents=True,exist_ok=True)
    (dest/"return.json").write_text(json.dumps(result,sort_keys=True,separators=(",",":"))+"\n")
    print("DISTINCT_PLATEAU_SCREWS_RETURN "+json.dumps(result,sort_keys=True),flush=True)


if __name__ == "__main__":
    main()
