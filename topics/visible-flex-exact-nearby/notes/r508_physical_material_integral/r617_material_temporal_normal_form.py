"""Temporal-sign normal form for the actual R607 regular potential on material leaves."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

TABLE = "86a8c9ac77b53188241f4352894b5ff45b8eb77baab462220e4c2877e7374fff"
ROOT = (4.671418214845624, 6.230920331077978)
LENGTH = .685845643201599
FAR = (4.67218, 6.23017)
L0, L1, M = 3.025, 1.86, .7369748
CORE = 28.338516 + 24.177439 + .000012005
CUTOFFS = (355, 1024, 4096, 8192, 16384, 32768, 65536, 80000, 170000)


def one(folder, name):
    files = list(folder.rglob(name))
    if len(files) != 1:
        raise ValueError((name, files))
    return files[0]


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        while block := stream.read(4 << 20):
            h.update(block)
    return h.hexdigest()


def up(x):
    return np.nextafter(x * (1 + 1e-8) + 1e-72, np.inf)


def outward(x, y):
    slack = 2e-11 * np.maximum(abs(x), abs(y)) + 1e-80
    return x - slack, y + slack


def inputs(folder, aligned):
    table = one(aligned, "correlated-common-regular.npz")
    if sha(table) != TABLE:
        raise ValueError("different correlated potential")
    with np.load(table) as archive:
        old = archive["correlatedMaterialRows"]
    joins = [p for p in folder.rglob("summary.json") if "tapes" in json.loads(p.read_text())]
    if len(joins) != 1:
        raise ValueError("missing material receipt")
    report = json.loads(joins[0].read_text())
    if len(report["tapes"]) != 16 or report["cells"] != 18545:
        raise ValueError("incomplete material tape")
    data = {key: [] for key in ("rows", "lo", "hi", "el", "eh", "density", "caplo", "caphi", "drift", "z", "gap")}
    diagnostics = []
    for k, key in enumerate(report["tapes"]):
        path = one(folder, f"r607-signed-material-{k:02d}.npz")
        if sha(path) != key:
            raise ValueError("changed sector tape")
        with np.load(path) as f:
            r, h, q = f["rows"], f["physical"].astype(float), f["clock"][:, 0].astype(float)
        if np.any(q[:, 0] <= 0) or np.any(h[:, 10:12, :, 0] <= 0):
            raise ValueError("nonpositive lapse")
        cap = h[:, 12].copy()
        inherited = np.full((len(r), 2), np.nan)
        for n, (l, b, side, _) in enumerate(r):
            # Select every overlapping old closed interval. Incomplete coverage
            # leaves the independent signed sector intact.
            a = np.searchsorted(old[:, 1], l, "right")
            d = np.searchsorted(old[:, 0], b, "left")
            cover = old[a:d]
            if (len(cover) and cover[0, 0] <= l and b <= cover[-1, 1]
                    and np.all(cover[:, 2] == side) and np.all(cover[:-1, 1] == cover[1:, 0])):
                inherited[n] = [np.min(cover[:, 3]), np.max(cover[:, 4])]
                cap[n, :, 0] = np.maximum(cap[n, :, 0], inherited[n, 0])
                cap[n, :, 1] = np.minimum(cap[n, :, 1], np.max(cover[:, 4]))
        if np.any(cap[..., 0] > cap[..., 1]):
            raise ValueError("disjoint signed densities")
        rp, rm = h[:, 10], h[:, 11]
        el, eh = outward(2*np.sqrt(q[:, 0, None])/(1/rp[:, :, 0]+1/rm[:, :, 0]),
                          2*np.sqrt(q[:, 1, None])/(1/rp[:, :, 1]+1/rm[:, :, 1]))
        if np.min(el) <= 0:
            raise ValueError("lapse lost")
        lo, hi = outward(np.minimum(cap[:, :, 0]/el, cap[:, :, 0]/eh),
                         np.maximum(cap[:, :, 1]/el, cap[:, :, 1]/eh))
        # Physical X velocity at fixed flat x is 3d; y is the R497 Mobius
        # angle with dy/dX <= (1+.43)/(1-.43). Each y-sector is closed.
        drift = 7.527 * np.max(abs(h[:, 6:8]), axis=(1, 3))
        sslo = np.min((h[:, 8, :, 0]-h[:, 9, :, 1])/6, axis=1)-2e-13
        sshi = np.max((h[:, 8, :, 1]-h[:, 9, :, 0])/6, axis=1)+2e-13
        width = el*(hi-lo)/2
        y = np.argmax(width,axis=1)
        i = np.arange(len(r))
        selected = np.column_stack([r[:, :3], y, width[i,y]*(r[:,1]-r[:,0]),
            h[i,12,y],inherited,cap[i,y],rp[i,y],rm[i,y],q,el[i,y],eh[i,y],
            h[i,0,y],h[i,1,y],h[i,2,y],lo[i,y],hi[i,y]])
        diagnostics.append(selected)
        vals = (r[:, :3], lo, hi, el, eh, np.max(abs(cap), axis=(1, 2)), cap[:,:,0],cap[:,:,1],drift,
                np.sqrt(q[:, 0])*(1-2e-12), np.minimum(sslo, LENGTH-sshi-2e-12))
        for name, val in zip(data, vals):
            data[name].append(val)
    data = {k: np.concatenate(v) for k, v in data.items()}
    r = data["rows"]
    if (len(r) != 18545 or r[0, 0] != FAR[0] or r[-1, 1] != FAR[1]
            or np.any(r[:-1, 1] != r[1:, 0])):
        raise ValueError("material gap")
    dt = r[:, 1]-r[:, 0]
    # Both sums omit each endpoint core and the current cell, retaining
    # rigorous positive lower action bounds even across the chart seam.
    dz = dt*data["z"]
    left = np.r_[0., np.cumsum(dz[:-1])]*M*(1-1e-9)
    right = np.r_[np.cumsum(dz[:0:-1])[::-1], 0.]*M*(1-1e-9)
    gap = np.maximum(np.minimum(left, right), data["gap"])
    dist = np.minimum(r[:, 0]-ROOT[0], ROOT[1]-r[:, 1])-3.011e-12
    gap = np.maximum(gap, (2/3)*M*np.sqrt(2.1964)*np.minimum(dist,.0007)**1.5*(1-1e-9))
    if np.any(gap <= 0):
        raise ValueError("positive interior optical separation")
    data.update(dt=dt, distance=dist, amp=up(np.pi/(2*gap)),diagnostics=np.vstack(diagnostics))
    return data


def model(d, cut, slack):
    active = d["distance"] >= cut
    lo, hi = d["lo"], d["hi"]
    mid = lo/2 + hi/2
    off = (hi-lo)*(slack/2)
    nodes = np.zeros(mid.shape, dtype=np.float32)
    last = np.zeros(256)
    # This selection defines an exact binary32 comparison. Acting inside
    # the permitted bin reduces time variation without altering the true box.
    for i in range(len(mid)):
        last = np.clip(last, mid[i]-off[i], mid[i]+off[i]) if active[i] else np.zeros(256)
        nodes[i] = last
        last = nodes[i]
    return nodes


def measure(d, coef):
    p = coef.astype(float)
    prev, nxt = np.roll(p, 1, axis=1), np.roll(p, -1, axis=1)
    # The linear spline on each centered material y cell has three extrema
    # candidates. It is continuous through every angular edge.
    c1, c2 = (p+prev)/2, (p+nxt)/2
    plo, phi = outward(np.minimum.reduce([p,c1,c2]), np.maximum.reduce([p,c1,c2]))
    mag = np.maximum(-plo,phi)
    deriv = np.maximum(abs(p-prev),abs(nxt-p))*(256/(2*np.pi))
    err = np.maximum(d["hi"]-plo,phi-d["lo"])
    # Two bounds for the same signed remainder.
    a = d["density"]
    tlo = np.minimum(d["el"]*plo,d["eh"]*plo)
    thi = np.maximum(d["el"]*phi,d["eh"]*phi)
    pmin,pmax = outward(tlo,thi)
    signed = np.maximum(d["caphi"]-pmin,pmax-d["caplo"])
    # If two nearly equal signed densities cancel, round relative to their
    # original magnitudes before taking the smaller independent remainder.
    signed += 2e-12*(np.maximum(abs(d["caplo"]),abs(d["caphi"]))+np.maximum(-pmin,pmax))+1e-78
    e = np.max(np.minimum(up(d["eh"]*err),up(signed)),axis=1)
    dt = d["dt"]
    v = np.max(mag,axis=1)
    jumps = np.sum(np.max(abs(np.diff(p,axis=0)),axis=1))+np.max(abs(p[0]))+np.max(abs(p[-1]))
    stats = dict(A=float(up(CORE+np.sum(dt*a))),
                E=float(up(CORE+np.sum(dt*e))),
                sup=float(up(np.max(v))),
                variation=float(up(jumps+np.sum(dt*np.max(d["drift"]*deriv,axis=1)))),
                envelope=float(up(np.sum(dt*d["amp"]*np.max(d["eh"]*mag,axis=1)))),
                interaction=float(up(np.sum(dt*a*v))))
    # Euler Beta(kappa+1/6,5/6): sup_{j>=L} CDF_j=CDF_L and its
    # integral over [0,1] is (5/6)/(1+3L/Omega). The Abel integral for
    # A_j-1 and for its amplitude derivative therefore uses one projected
    # L2 contraction, followed by the true inverse coordinate Jacobian.
    prices = {}
    height = np.max(d["eh"]*mag,axis=1)
    rate = np.max(d["drift"]*deriv,axis=1)
    jump = np.max(abs(np.diff(p,axis=0)),axis=1)
    mass = 2761.377+49.906141+.000012005
    for L in CUTOFFS:
        w = 6*L
        cdf = d["amp"]/(4.57*(1+3*L/4.59))
        l0 = up(np.minimum(L0,1.153*(1+.157*cdf)))
        l1 = up(d["amp"]*np.minimum(L1,1.153*.339*cdf))
        c = up(2*l0*l0/w)
        base,full = 2*1.153**2/w,up(2*L0**2/w)
        def combined(v,whole):
            plain = full*CORE+np.sum(dt*c*v)
            split = base*whole+(full-base)*CORE+np.sum(dt*np.maximum(0,c-base)*v)
            return up(min(plain,split))
        direct = combined(a,mass)
        err = combined(e,mass+up(np.sum(dt*height)))
        primitive = up(np.max(c*v)/w)
        variation = (np.sum(dt*c*rate)+np.sum(jump*np.maximum(c[1:],c[:-1]))+
                     c[0]*v[0]+c[-1]*v[-1])/w
        envelope = np.sum(4*dt*l0*l1*height)/(w*w)
        interaction = 3*np.sum(dt*c*c*a*v)/w
        normal = up((err+variation+envelope+interaction)/(1-primitive)) if primitive<1 else None
        prices[str(L)] = dict(direct=float(direct),primitive=float(primitive),E=float(err),
          variation=float(up(variation)),envelope=float(up(envelope)),interaction=float(up(interaction)),
          normalForm=None if normal is None else float(normal))
    return stats,prices


def gates(v):
    # Each temporal sign has two spatial signs, including the zero convention
    # of the full normalization. Here H begins at a positive exterior L.
    result = {}
    actual = min(v["A"], 2761.377+49.906141+.000012005)
    for L in CUTOFFS:
        w = 6*L
        c = 2*L0**2/w
        primitive = up(c*v["sup"]/w)
        direct = up(c*actual)
        if primitive < 1:
            residual = c*(v["E"]+(v["variation"]+2*L1*v["envelope"]/L0)/w)
            comm = 3*c*c*v["interaction"]/w
            effective = up((residual+comm)/(1-primitive))
        else:
            effective = None
        shear = (3.712515e-8 if L < 1024 else 1.907735e-8 if L < 8192 else
                 8.410907e-9 if L < 80000 else 6.365267e-9 if L < 170000 else 6.132470e-9)
        total = up(direct+shear)
        if effective is not None:
            total = min(total,up(effective+(1+primitive)/(1-primitive)*shear))
        result[str(L)] = dict(direct=float(direct),primitive=float(primitive),regularAndShear=float(total),
                               normalForm=None if effective is None else float(effective))
    return result


def main(folder,aligned,out):
    d = inputs(folder,aligned)
    out.mkdir(exist_ok=True,parents=True)
    reports = []
    floor = up(np.sum(d["dt"]*np.max(d["el"]*(d["hi"]-d["lo"])/2,axis=1)))
    best, picked = None, None
    for cut in (.0008,.003,.012,.05):
        for slack in (0.,.5,1.):
            p = model(d,cut,slack)
            v, g = measure(d,p)
            old = gates(v)
            for L in CUTOFFS:
                k = str(L)
                g[k]["constantAmplitudeComparison"] = old[k]
                shear = next(v for j,v in reversed([(355,3.712515e-8),(1024,1.907735e-8),
                        (8192,8.410907e-9),(80000,6.365267e-9),(170000,6.132470e-9)]) if j<=L)
                q = g[k]["primitive"]
                choices = [g[k]["direct"]+shear, old[k]["regularAndShear"]]
                if q<1: choices.append(g[k]["normalForm"]+(1+q)*shear/(1-q))
                g[k]["regularAndShear"] = float(up(min(choices)))
            reports.append(dict(cut=cut,slack=slack,components=v,bands=g))
            score = g["8192"]["normalForm"]
            rank = (score is None, v["E"] if score is None else score)
            if best is None or rank < best:
                best, picked = rank, (cut,slack)
                np.savez_compressed(out/"material-normal-form-center.npz",rows=d["rows"],controls=p)
    diag = d["diagnostics"]
    worst = np.argsort(diag[:,4])[-20:][::-1]
    # The worst-sector weight is an interval-width diagnostic, with no
    # assertion of a lower bound on the actual action.
    def numbers(row):
        return [float(v) if np.isfinite(v) else None for v in row]
    data = dict(scope="Regular compressed high propagation versus its true temporal-diagonal unitary",
                diagnosticColumns="l r side yIndex halfwidthDt originalDensity[2] correlatedDensity[2] intersection[2] rPlus[2] rMinus[2] q[2] ell[2] Q[2] QH[2] QBregular[2] U[2]",
                worst=[numbers(diag[n]) for n in worst],selected8192=picked,
                centerSHA256=sha(out/"material-normal-form-center.npz"),
                core=CORE,uncertaintyDiagnostic=float(floor),cases=reports)
    target = out/"temporal-normal-form.json"
    target.write_text(json.dumps(data,indent=2)+"\n")
    print("TEMPORAL_NORMAL_FORM",json.dumps(dict(cases=len(reports),uncertainty=float(floor),
          best={str(L):min([r["bands"][str(L)]["direct"] for r in reports]+
                    [r["bands"][str(L)]["normalForm"] for r in reports
                     if r["bands"][str(L)]["normalForm"] is not None]) for L in CUTOFFS},
          worst=numbers(diag[worst[0]]),reportSHA=sha(target))),flush=True)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    for name in ("data","aligned","out"):
        parser.add_argument(name,type=Path)
    a=parser.parse_args()
    main(a.data,a.aligned,a.out)
