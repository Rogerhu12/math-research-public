"""Price the same R607 signed potential by common-foot time moments."""
import argparse
import importlib.util
import json
from pathlib import Path
ORIGINAL_SHA = "b31c229f847536e165e086c9ee8fc38e9624b6702e652101b443ded4120924e9"
import numpy as np

def load_original(path):
    spec = importlib.util.spec_from_file_location("original_action", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if module.digest(path) != ORIGINAL_SHA:
        raise ValueError("original interval arithmetic")
    globals().update({name: getattr(module, name) for name in
        ("D", "Box", "box", "span", "sq", "digest", "positive_bounds", "ROOT", "shape_ratio")})
    return module

def symmetric(bound):
    return Box(-bound.mag(), bound.mag())

def power(u, p2):
    v = box(1)
    for _ in range(p2 // 2):
        v = v * u
    if p2 % 2:
        v = v * u.sqrt()
    return positive_bounds(v)

def weighted_average(history, name, entry, r):
    if name not in history:
        history[name] = entry
        return entry
    prior = history[name]
    def affine(u, v, t):
        return box(v) + (box(u)-box(v))*box(t)
    low = min(affine(prior.lo, entry.lo, t).lo for t in (r.lo, r.hi))
    high = max(affine(prior.hi, entry.hi, t).hi for t in (r.lo, r.hi))
    after = Box(low, high)
    history[name] = after
    return span(prior, after)

def exact_inputs(path, refinement):
    old = load_original(path.parent/"r607_signed_action_mass.py")
    receipt = json.loads((path/"receipt.json").read_text())
    sides = old.read(path, receipt)
    cpath = path/"complete-complex-r607-coefficients.npz"
    if digest(cpath) != "8eff30c0f8f71a7a37424a6f9888e450f0ad4340ca2bb6a7efb0f6d71c939854":
        raise ValueError("complex table")
    if digest(refinement) not in {
        "c5273ee674988d4fa22fe04a6099c348659f0e8359ffbc573f64a72277d30a78",
        "0f67a02e731d5c6d2349e36fd15a47498255f10ffe8315c89022b573adcbb616"}:
        raise ValueError("metric refinement")
    rows = np.load(cpath)["rows"]
    ref = {}
    for e in json.loads(refinement.read_text())["rows"]:
        ref.setdefault(e["index"], []).append(e)
    starts = {}
    out = [[], []]
    for index, row in enumerate(rows):
        starts[float(row[1])] = row
    for side, series in enumerate(sides):
        for w, f in series:
            l, r = map(float, w[:2])
            c = starts[l]
            if (c[2], c[3]) != (r, side):
                raise ValueError("clock alignment")
            idx = int(c[0])
            for sub in ref.get(idx, [f]):
                a, b = max(l, sub['l']), min(r, sub['r'])
                if a >= b:
                    continue
                out[side].append((a, b, w, c, sub))
        out[side].sort(key=lambda item: item[0], reverse=bool(side))
        depth = sorted((a,b) for a,b,*_ in out[side])
        assert all(x[1]==y[0] for x,y in zip(depth, depth[1:]))
    return out

def integrate_side(side, rows, far, report):
    sign = (1, -1)[side]
    root = box(ROOT[side])
    params = [("20.35","20.539","1.00700424143398","1.00700424391063",".653927","1.233977","21.352","22228"),
              ("2.1964","2.274",".91952739486138",".91952739743839",".877642","1.109188","4.591","8506")]
    mulo, muhi, q0, q1, m, M, B1, C1 = map(box, params[side])
    qb = Box(q0.lo, q1.hi)
    assigned = [box(0),box(0)]
    negpos = [box(0),box(0)]
    diag = []
    T = {}
    integral_H = box(0)
    log_k = box(0)
    A = box(0)
    Z = box(0)
    Tq = box(0)
    ratio_global = sq(M/m)
    cshape = 9*(2*M*C1/3+sq(B1))/(sq(qb)*sq(m))
    for a, b, w, geom, f in rows:
        left, right = (box(a)-root, box(b)-root) if side==0 else (root-box(b), root-box(a))
        theta = Box("-3.011e-12","3.011e-12")
        ta = positive_bounds(left + theta)
        tb = positive_bounds(right + theta)
        dt = box(b)-box(a)
        if ta.lo == 0:
            dt = Box(min(dt.lo,tb.lo),min(dt.hi,tb.hi))
        t = span(ta,tb)
        r = (ta/tb).cut(Box(0,1)) if tb.lo>0 else Box(0,1)
        pows = {n:power(r,n).cut(Box(0,1)) for n in (2,3,4,5,6,7)}
        def av(key,n,x):
            return weighted_average(T,key,x,pows[n])
        q = positive_bounds(Box(w[3],w[4]).cut(Box(*f["q"])))
        q1 = sign*Box(*f["qt"])
        q2 = Box(*f["q2"])
        q3 = sign*Box(*f["q3"])
        mu = av("mu",2,q1)
        mup = av("mup",4,q2)/2
        if tb.hi < D(".0008"):
            mu = mu.cut(Box(mulo.lo,muhi.hi))
            mupp = av("mupp",6,q3)/3
        else:
            if ta.lo<=0: raise ValueError("root interval")
            mupp = (q2-2*mup)/t
        if ta.lo>0:
            mu = mu.cut(q/t)
            mup = mup.cut((q1-mu)/t)
            mupp = mupp.cut((q2-2*mup)/t)
        z = positive_bounds(q.cut(positive_bounds(t*mu)).sqrt())
        l = mup/(2*mu)
        lp = mupp/(2*mu)-2*sq(l)
        H = (sign*Box(w[5],w[6])).cut(symmetric(box(geom[7])))
        Bhat = Box(w[9],w[10]).cut(symmetric(box(geom[6])))
        newlog = (log_k - H*dt).cut(Box("-.259",".259"))
        k = span(log_k,newlog).exp()
        integral_H += dt*H.mag()
        bfield = k*mu.sqrt()
        c = l-H
        dH = symmetric(box(geom[8]))
        cp = lp-dH
        bmean = av("b",3,bfield)
        # Q=-wC/sqrt(W); the tape's final channel is an upper endpoint of Re C.
        iq = (box("7.278").sqrt()/(box(f.get("w",[.898])[0])*abs(box(geom[12]).hi))
              if geom[12]<0 and f.get("w",[.898])[0]>0 else box(1)/box(".0805"))
        iq = box(min((box(1)/box(".0805")).hi,iq.hi))
        delta_t = 2*z*box(min(D(".518"),integral_H.hi)).exp()*av("hth",2,iq*box(geom[10]))
        de = symmetric(delta_t)*t
        ur = -2*av("bc",5,bfield*(c+de))/(5*bfield)
        uv = 4*av("bc2",7,bfield*(sq(c)+c*de+cp))/(35*bfield) - 2*av("bdt",7,bfield*symmetric(delta_t))/(7*bfield)
        one = (bmean/bfield).cut(1+t*ur)
        drmean = av("de",4,delta_t)/2
        drm = box(min(D(".518"),(sq(t)*drmean).hi)).exp()*drmean
        N = 5*uv/8 - 5*(1+2*one)*sq(ur)/(16*sq(one)) - 5*symmetric(drm)/(16*sq(one)) + sq(l)/4-lp/2-H*l/2+Bhat
        dz = dt*z
        if tb.hi < D(".0008"):
            dz = dz.cut(2*mu.sqrt()*positive_bounds(tb*tb.sqrt()-ta*ta.sqrt())/3)
        An = A+dz
        Ar = span(A, An)
        Zn = Z+dz*k
        Zr = span(Z, Zn)
        newTq = Tq + dt*Ar*q2
        Tr = span(Tq,newTq)
        half = 3*Zr/qb
        psi = shape_ratio(m,M,B1,C1,half)
        label = symmetric(cshape)
        if Zr.lo>0:
            label = label.cut((1-psi)/sq(Zr))
        out = N+q*5*sq(k)*label/36
        # Joint pole subtraction signed in original physical B/P convention.
        if Ar.lo>0 and q.lo>0 and Zr.lo>0 and (w[7],w[8])!=(0,0):
            coeff = box(5)/(36*sq(Ar))
            xq = (3*Tr/(2*q*z)).cut(3*Ar*q1/(2*q*z)-1)
            p0 = (coeff*(2*xq+sq(xq))-q2/(4*sq(q))-H*q1/(4*sq(q))+Bhat/q).cut(Box(w[7],w[8])-coeff)
            upr = sq(k*Ar/Zr)*psi
            out = out.cut(q*(p0+coeff*(1-upr)))
        rav = (qb/(k*Box(m.lo,M.hi))).cut(Box(".8139352","1.370091"))
        fmax = box(5)*sq(box("4.59"))/36
        if (Ar/box(".59")).hi >= D(".342"):
            fmax = box(max(fmax.hi,(box(5)*sq(box("3.142")/(2*far))/36).hi))
        avg = (out*rav-q*Box(0,(box("1.230")*fmax).hi))
        # Integrate q^{-1/2} and q^{-3/4} on the actual material cell, including a true turn.
        width = []
        for e in (2,4):
            aroot = ta.sqrt() if e==2 else ta.sqrt().sqrt()
            broot = tb.sqrt() if e==2 else tb.sqrt().sqrt()
            diff = positive_bounds(broot-aroot)
            muroot = mu.sqrt() if e==2 else mu.sqrt().sqrt()
            fac = e*diff/power(muroot,2*(e-1))
            if q.lo>0:
                qroot=q.sqrt() if e==2 else q.sqrt().sqrt()
                fac=fac.cut(dt/power(qroot,2*(e-1)))
            width.append(fac)
        for j in range(2):
            assigned[j] += width[j]*avg.mag()
        negpos[0] += width[0]*max(D(0),avg.hi)
        negpos[1] += width[0]*max(D(0),-avg.lo)
        if report:
            diag.append([a,b,float((width[1]*avg.mag()).hi),float(N.mag()),float(label.mag()),float((width[0]*avg.mag()).hi)])
        log_k,A,Z,Tq = newlog,An,Zn,newTq
    return [str(x.hi) for x in assigned], [str(x.hi) for x in negpos], sorted(diag,key=lambda row:row[2],reverse=True)

def main():
    arg=argparse.ArgumentParser()
    arg.add_argument("input", type=Path)
    arg.add_argument("metric", type=Path)
    arg.add_argument("output", type=Path)
    ns=arg.parse_args()
    sides=exact_inputs(ns.input,ns.metric)
    far=[]
    for rows in sides:
        y = box(0)
        for a,b,w,*_ in rows[1:-1]:
            if w[3]>0: y += (box(b)-box(a))*box(w[3]).sqrt()
        far.append(box(y.lo)/box("1.370091"))
    results=[integrate_side(e,rows,far[1-e],True) for e,rows in enumerate(sides)]
    def summed(i, kind):
        base=sum((box(r[0][i]) for r in results),box(0)) if kind=="whole" else box(results[kind][0][i])
        # R617's complete designated U3; restore it once on the whole
        # interval. Allow all the same mass on either half when used alone.
        # Separate U3. The arithmetic-mean denominator is bounded by
        # the reciprocal geometric mean used in the 1943 paired physical sections.
        imp = (box("2.147170e-7")+box("2.626104e-6"))
        width = box(".00002")
        zlo = (box("20.35"),box("2.1964"))
        if i == 0:
            core = box("1.11e-6")*2*width.sqrt()*sum((box(1)/u.sqrt() for u in zlo),box(0))
            pure = box(".561284")+box("3.663752")*(152*imp+core)
            seam = box(".000012005")
        else:
            core = box("1.11e-6")*4*width.sqrt().sqrt()*sum(
                (box(1)/(u.sqrt()*u.sqrt().sqrt()) for u in zlo),box(0))
            pure = box(".561284")*box(29).sqrt()+box("3.663752")*(152*box(152).sqrt()*imp+core)
            seam = box(".000012005")*box(29).sqrt()
        if kind=="whole" and i==0:
            # The existing R617 north whole regular estimate, without U3.
            n = box("1336.516952")+box("23.448799")+box(".728640")
            base=box(min(base.hi, (box(results[0][0][0])+n).hi))
        return str((base+pure+seam).hi)
    whole=[summed(j,"whole") for j in range(2)]
    south=[summed(j,0) for j in range(2)]
    print("COMPLETE_MASS_WITH_U3", whole, south,flush=True)
    print("R634_NEW_SIGNED_MASSES",[[r[0],r[1],r[2][:2]] for r in results],flush=True)
    ns.output.write_text(json.dumps({"whole":whole,"south":south,"mass":[r[0] for r in results],"parts":[r[1] for r in results],"largest":[r[2][:50] for r in results]})+"\n")
if __name__ == "__main__":
    main()
