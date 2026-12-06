"""Refine only previously unresolved cells of the physical bridge using two exact Schur complements."""
import json,time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_certify_the_remaining_released_spindle_focal_determinant_by_transporting_its_two_rank_one_curvature_terms_through_the_actual_radial_maps as base
p,phys,centered,sharp,I,one=base.p,base.phys,base.centered,base.sharp,base.I,base.one
effective_weights=base.effective_weights
original=base.determinant_margins

def signed_determinants(state,gram,alpha,H,r,theta):
    out=original(state,gram,alpha,H,r,theta)
    _,p0,k,_,b,rho=H
    a=(one+p0.sq()).sqrt()
    D=a*rho
    a3=a*a.sq()
    direction=-b/a
    for i,sign in enumerate((-1,1)):
        E,F,G=[v+sign*r*s for v,s in zip(gram,state[3])]
        phi=sign*r*alpha
        t=phi/D
        z=-phi*k/a3
        lead=E+t
        det=out[2*i+1]
        # Expanding after clearing the two positive principal-radius denominators.
        e=E*D+phi
        h=G*a3-phi*k
        numerator=e*h+phi*a3*(direction.sq()*E-2*direction*F)-D*a3*F.sq()
        det=base.intersection(det,numerator/(D*a3))
        if E.l.min()>0 and lead.l.min()>0:
            # det = (E+t)(G+z-F^2/E) + t E (direction-F/E)^2.
            variance=(direction-F/E).sq()
            det=base.intersection(det,lead*(G+z-F.sq()/E)+t*E*variance)
            # Form the same expression as a signed rank-one stability test on the Schur complement.
            schur=G+z-F.sq()/E+(t*E/lead)*variance
            det=base.intersection(det,lead*schur)
        out[2*i+1]=det
    return out

base.determinant_margins=signed_determinants
section_margins=base.section_margins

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
    prior=json.loads((src/"rank-two-parent-summary.json").read_text())
    archive=json.loads((src/"two-rank-one-released-remaining-boxes.json").read_text())
    if (list(map(Q,prior["height_domain"]))!=[lower,Q(3,5)] or prior["remaining"]!=91292 or
        prior["failed_by_pencil"]!=[0,91292,0,0,0] or prior["patch_applications"]!=0 or prior["original_compact_fields"]!=186):
        raise ArithmeticError("Invalid remaining signed determinant coverage")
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
            bad = ids[mm[1].l<=0]
            # The other four components have already been certified on every parent cell.
            mins = [float(v.l.min()) for v in mm]
            failures += [int(np.sum(v.l<=0)) for v in mm]
            wrong += [int(np.sum(v.h<0)) for v in mm]
            small = np.minimum(small,mins)
            count += len(ids)
            remaining += len(bad)
            record(l,u,bad,mins)
        if band%30 == 0:
            (out/"completed-square-remaining-belt-cells.json").write_text(json.dumps(rows,allow_nan=False))
            print("REGISTERED_REMAINING_SCHUR_BELT_PACKET",band,count,remaining,flush=True)
    if count != prior["remaining"]*ka*kz:
        raise ArithmeticError("Incorrect refinement coverage")
    (out/"completed-square-remaining-belt-cells.json").write_text(json.dumps(rows,allow_nan=False))
    report = dict(seconds=time.perf_counter()-start,height_domain=prior["height_domain"],sectors=sectors,
                  refined=count,passed=count-remaining,remaining=remaining,inherited=(prior["passed"]+prior["inherited"])*ka*kz,
                  failed_by_pencil=failures.tolist(),strictly_wrong=wrong.tolist(),smallest_lower=small.tolist(),
                  complete_circle_strips=strips,original_compact_fields=186,patch_applications=0)
    (out/"summary.json").write_text(json.dumps(report,allow_nan=False))
    print("REGISTERED_REMAINING_SCHUR_BELT",json.dumps(report),flush=True)


if __name__ == "__main__":
    import sys
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
