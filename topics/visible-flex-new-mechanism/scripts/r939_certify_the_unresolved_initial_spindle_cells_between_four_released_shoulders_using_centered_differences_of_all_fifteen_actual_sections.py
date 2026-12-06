"""Certify the unresolved part of the height belt where all four released donors have stopped."""
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb, ctx
import r939_enclose_the_initial_spindle_focal_pencils_with_centered_angular_and_radial_exchanges_between_the_true_normalized_convex_sections as centered
import r939_enclose_the_full_spindle_support_polygon_and_the_signed_radial_curvature_pencils_on_the_remaining_initial_geometry as sharp

p, transform, I = centered.p, centered.transform, centered.I
phys = centered.phys
one = I(1)


def effective_weights(base, arms, left, right, release, end):
    """Split the first donor weight into five terms and retain the exact spline for their total."""
    if right <= release:
        tau = (one, I(0), I(0))
    elif left >= end:
        tau = (I(0), I(0), I(0))
    elif release <= left and right <= end:
        s, ds, dds = phys.switch(p.bound(left, right), release, end)
        tau = (one - s, -ds, -dds)
    else:
        raise ArithmeticError("A radial cell crosses a material release breakpoint")
    shared = phys.mul(base[0], tau)
    total = sum(arms, I(0))
    first = [v - total * dv for v, dv in zip(base[0], shared)]
    added = [[c * dv for dv in shared] for c in arms]
    return [first, base[1], *added, *base[2:]]


def section_margins(z, H, trig, radius2, tensor, left, right, budget, cut, radial_min, op, theta):
    state = transform.start_state(z, H, *trig[1])
    h, pz, _, hp, _, _ = H
    rr = h.sq() + hp.sq()
    rr = I(rr.l, np.minimum(rr.h, radius2.h))
    if np.any(rr.l > rr.h):
        raise ArithmeticError("Inconsistent support and radius enclosures")
    gauge = ((one-I(op["width"])) / (one+I(op["width"]))).sq() * (I(op["budget"]).sq()-z.sq()) - rr
    active = np.flatnonzero(gauge.l <= 0)
    size = len(h.l)
    gram = [I(np.ones(size)), I(np.zeros(size)), I(np.ones(size))]
    a = (one + pz.sq()).sqrt()
    R2 = rr + z.sq()
    dots = [hp, (h*pz+z)/a, (h-z*pz)/a]
    if len(active):
        S = transform.horizontal(phys.take(state, active), I(op["budget"]), I(op["width"]))
        state = phys.insert(state, active, S)
        def put(x, new):
            low, high = x.l.copy(), x.h.copy()
            low[active], high[active] = new.l, new.h
            return I(low, high)
        X, T, N, _ = S
        R2 = put(R2, sum((X[:,j].sq() for j in range(3)), I(0)))
        dots = [put(v, transform.dot(col, X)) for v, col in zip(dots, [*T,N])]
        gram = [put(v, transform.dot(T[i], T[j])) for v,(i,j) in zip(gram, ((0,0),(0,1),(1,1)))]
    if tensor.lo < right and left < tensor.hi:
        if not tensor.lo <= left <= right <= tensor.hi:
            raise ArithmeticError("An ambient spline breakpoint was not split")
        X = state[0]
        if np.any((X[:,0].sq()+X[:,1].sq()).sqrt().l <= radial_min):
            raise ArithmeticError("The ambient bearing meets its cutoff")
        C = tensor.read(X, left, right)
        state, gram, R2, dots = phys.bounded_displacement(state, C, budget, cut, gram, R2, dots)
    state, gram = phys.radial_frame(state, I(op["radial_identity"]), I(op["radial_width"]),
                                   I(op["outer_slope"]), gram=gram, square=R2, dots=dots)
    return phys.final_margins(state, gram, I(356055)/I(1000000), theta)


def main(cfg, src, out):
    ctx.prec = 120
    start = time.perf_counter()
    op = cfg["support_belt"]
    meta = json.loads((src/op["metadata"]).read_text())
    doc = json.loads((src/"rational-shared-hermite-spindle-input.json").read_text())
    lo, hi = map(p.q, (meta["domain_lo"], meta["domain_hi"]))
    rel = meta["released_options"]
    release, end = map(p.q, (rel["release"], rel["end"]))
    clocks = [(p.q(meta["normalized_d"]), p.q(meta["normalized_fade"]))]
    clocks += [(p.q(d),p.q(f)) for d,f in rel["clocks"]]
    lower = lo + max(2*d+f for d,f in clocks)
    prior = json.loads((src/"released-parent-summary.json").read_text())
    archive = json.loads((src/"all-lower-released-focal-cells.json").read_text())
    if (prior["boxes"],prior["passed"],prior["remaining"],prior["patch_applications"]) != (274944,64108,210836,0):
        raise ArithmeticError("Invalid released four-donor parent")
    if (list(map(Q,prior["height_domain"])) != [lower,Q(3,5)] or
        any(row["margins"] is None or row["patch_applications"] for row in archive)):
        raise ArithmeticError("The source did not certify absence of all 186 compact fields on every parent cell")
    mer = [p.Table.hermite(m) for m in doc["meridians"]]
    fr = [centered.TightFrozen(doc[f"angular_{i}"][0],op["frozen_subdivision"]) for i in (0,1)]
    with np.load(src/op["metadata"].replace(".json",".npz")) as inp:
        terms = p.profiles(inp,meta)
        w = p.controls(inp,lo,hi)
        arms = [p.bound(p.q(v)) for v in inp["release_weights"]]
        for i in range(4):
            key = f"released_arm_{i}_"
            grid = [p.q(v) for v in inp[key+"poly_grid"]]
            nodes = [[p.q(v) for v in row] for row in inp[key+"poly_nodes"]]
            fr.append(centered.TightFrozen(dict(knots=grid,jets=nodes+[nodes[0]]),op["frozen_subdivision"]))
    if (len(fr),len(terms),len(w),len(arms)) != (6,9,19,4):
        raise ArithmeticError("Expected six normalized donors, nine profiles and seven angular corrections")
    with np.load(src/"inner-physical-flow-0-quadratic.npz") as inp:
        theta = inp["theta"]
    with np.load(src/"bounded-reference-endpoint-0.npz") as inp:
        knots,n = inp["knots"],int(inp["angular"])
        controls = np.zeros((len(knots)-6,n,3))
        controls[3:-3] = inp["coeff"].reshape(-1,n,3)
        tensor = phys.Tensor(knots, controls, op["angular_basis_subdivision"])
        budget,cut,radial_min = I(float(inp["initial_radius"])),I(float(inp["initial_cut_width"])),float(inp["radial"][1])
    ka,kz = op["cartesian_angle_parts"],op["cartesian_height_parts"]
    sectors = prior["sectors"]*ka
    alltr = p.trigonometry(sectors)
    points = [arb.pi()*(2*j+1)/sectors for j in range(sectors)]
    mids = {m:(p.join([p.arf((m*t).cos()) for t in points]),p.join([p.arf((m*t).sin()) for t in points])) for m in alltr}
    du = p.arf(arb.pi()/sectors)
    du = I(-du.h,du.h)
    nr = op["support_normals"]
    rays = sharp.ray_grid(nr)
    ray_extra = p.angular_corrections(rays)
    cosine = p.arf((arb.pi()/nr).cos())
    rows, strips = [], []
    failures = np.zeros(5,dtype=int)
    wrong = np.zeros(5,dtype=int)
    small = np.full(5,np.inf)
    count = remaining = 0
    def record(l,u,failed,mins):
        rows.append(dict(z=[str(l),str(u)],failed=failed.tolist(),margins=mins,patch_applications=0))
        if not len(failed):
            if strips and strips[-1][1] == str(l):
                strips[-1][1] = str(u)
            else:
                strips.append([str(l),str(u)])
    for band,row in enumerate(archive):
        a,b = map(Q,row["z"])
        old = np.asarray(row["failed"], dtype=int)
        if not len(old):
            record(a,b,old,row["margins"])
            continue
        ids = (old[:,None]*ka+np.arange(ka)).ravel()
        tr = {m:(x[ids],y[ids]) for m,(x,y) in alltr.items()}
        mid = {m:(x[ids],y[ids]) for m,(x,y) in mids.items()}
        ex = p.angular_corrections(tr)
        for k in range(kz):
            l,u = a+(b-a)*k/kz,a+(b-a)*(k+1)/kz
            z = p.bound(l,u)
            zmid = (l+u)/2
            M = [v.span(l,u) for v in mer]
            M0 = [v.span(zmid,zmid) for v in mer]
            W = effective_weights([v.span(l,u) for v in w],arms,l,u,release,end)
            H = centered.centered_full(M,M0,fr,terms,tr,mid,W,ex,p.bound(-(u-l)/2,(u-l)/2),du)
            if min(H[0].l.min(),H[5].l.min()) <= 0:
                raise ArithmeticError("The narrower cells lost their certified common center or horizontal convexity")
            hr = p.full(M,fr,terms,rays,W,ray_extra)[0]
            radius2 = (I(float(hr.h.max()))/cosine).sq()
            mm = section_margins(z,H,tr,radius2,tensor,l,u,budget,cut,radial_min,op,theta)
            bad = ids[~np.logical_and.reduce([v.l>0 for v in mm])]
            mins = [float(v.l.min()) for v in mm]
            failures += [int(np.sum(v.l<=0)) for v in mm]
            wrong += [int(np.sum(v.h<0)) for v in mm]
            small = np.minimum(small,mins)
            count += len(ids)
            remaining += len(bad)
            record(l,u,bad,mins)
        if band%30 == 0:
            (out/"centered-released-remaining-boxes.json").write_text(json.dumps(rows,allow_nan=False))
            print("REGISTERED_RELEASED_FIFTEEN_PACKET",band,count,remaining,flush=True)
    if count != prior["remaining"]*ka*kz:
        raise ArithmeticError("Incorrect refinement coverage")
    (out/"centered-released-remaining-boxes.json").write_text(json.dumps(rows,allow_nan=False))
    report = dict(seconds=time.perf_counter()-start,height_domain=prior["height_domain"],sectors=sectors,
                  refined=count,passed=count-remaining,remaining=remaining,inherited=prior["passed"]*ka*kz,
                  failed_by_pencil=failures.tolist(),strictly_wrong=wrong.tolist(),smallest_lower=small.tolist(),
                  complete_circle_strips=strips,original_compact_fields=186,patch_applications=0)
    (out/"summary.json").write_text(json.dumps(report,allow_nan=False))
    print("REGISTERED_RELEASED_FIFTEEN",json.dumps(report),flush=True)


if __name__ == "__main__":
    import sys
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
