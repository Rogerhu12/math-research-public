"""New norm marginals of the already complete complex material table."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, EPS

ROOTS = (4.671418214845624, 6.230920331077978)
ROOT_ERROR = 3.011e-12
COEFF_SHA = "8eff30c0f8f71a7a37424a6f9888e450f0ad4340ca2bb6a7efb0f6d71c939854"
CLOCK_SHA = "c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599"


def one(root, name, expected):
    paths = list(root.rglob(name))
    if not paths:
        raise ValueError("missing " + name)
    for p in paths:
        if hashlib.sha256(p.read_bytes()).hexdigest() != expected:
            raise ValueError("different input " + str(p))
    return paths[0]


def up(x):
    return float(np.nextafter(x.c+x.r, np.inf))


def magnitude(x):
    return float(np.nextafter(x.mag(), np.inf))


def main(root, out):
    cp = one(root, "complete-complex-r607-coefficients.npz", COEFF_SHA)
    mp = one(root, "r607-wave-clock.json", CLOCK_SHA)
    metrics = json.loads(mp.read_text())
    with np.load(cp) as f:
        rows = f["rows"].copy()
    if rows.shape != (13364, 13) or len(metrics) != 3483:
        raise ValueError("wrong complete physical table")
    if not np.array_equal(np.unique(rows[:, 0]).astype(int), np.arange(3483)):
        raise ValueError("missing original material index")
    reports = []
    for h in (.00015, .0003, .0008):
        for side in (0, 1):
            core = np.zeros(5)
            qjets = np.zeros(3)
            prices = [Ball(0.) for _ in range(3)]
            core_weighted = [Ball(0.) for _ in range(5)]
            width = Ball(0.)
            used = 0
            for row in rows[rows[:, 3] == side]:
                idx, a, b = int(row[0]), float(row[1]), float(row[2])
                m = metrics[idx]
                if m["side"] != side or not m["l"] <= a < b <= m["r"]:
                    raise ValueError("different original material partition")
                distances = [Ball(a)-ROOTS[side], Ball(b)-ROOTS[side]]
                d0 = max(0., min(max(0., abs(v.c)-v.r) for v in distances)-ROOT_ERROR)
                d0 = max(0., d0*(1-16*EPS)-1e-120)
                d1 = (max(magnitude(v) for v in distances)+ROOT_ERROR)*(1+16*EPS)+1e-120
                qt, qpp, q3 = [Ball.endpoints(*m[k]) for k in ("qt", "q2", "q3")]
                if d0 <= h:
                    core = np.maximum(core, row[6:11])
                    qjets = np.maximum(qjets, [magnitude(x) for x in (qt, qpp, q3)])
                    hi = min(h, d1)
                    if hi > d0:
                        hi_sqrt = np.sqrt(hi)*(1+16*EPS)+1e-120
                        lo_sqrt = max(0., np.sqrt(d0)*(1-16*EPS)-1e-120)
                        weight = 2*((hi_sqrt-lo_sqrt)+(hi_sqrt+lo_sqrt)*16*EPS)+1e-119
                        for j in range(5):
                            core_weighted[j] += Ball(weight, weight*16*EPS)*float(row[6+j])
                # An upper measure of this row outside the genuine h-core.
                length = min(up(Ball(b)-a), max(0., up(Ball(d1)-h)))*(1+16*EPS)+1e-120
                if length <= 1e-110:
                    continue
                # q is radial and real. The old full .0008 root slope and
                # exterior q^{-1}<625 give this independent real lower bound.
                floor = min((20.35 if side == 0 else 2.1964)*h, 1/625)
                lo = max(float(row[4]), floor*(1-16*EPS))
                hi = float(row[5])
                if not 0 < lo <= hi:
                    raise ValueError("radial q floor or clock mismatch")
                q = Ball.endpoints(lo, hi)
                dt = Ball(length, abs(length)*16*EPS+1e-120)
                scale = dt/q.sqrt()
                radial = -qpp/(4*q)+5*qt*qt/(16*q*q)
                terms = (float(row[6]), float(row[7])*magnitude(qt/(4*q)), magnitude(radial))
                for j, v in enumerate(terms):
                    prices[j] += scale*Ball(v, abs(v)*16*EPS+1e-120)
                width += dt
                used += 1
            reports.append(dict(coreDepth=h, side=side, core=dict(zip(("B", "H", "DH", "Btheta", "Htheta"), core.tolist())),
                                coreTMinusHalf=dict(zip(("B", "H", "DH", "Btheta", "Htheta"), [up(x) for x in core_weighted])),
                                coreMetricAbsQtQ2Q3=qjets.tolist(), exteriorRows=used,
                                exteriorWidth=up(width),
                                exteriorQMinusHalf=dict(zip(("B", "HqtOver4q", "signedRadial"),
                                                             [up(x) for x in prices])),
                                exteriorSum=up(sum(prices, Ball(0.)))))
    result = dict(coefficientSHA256=COEFF_SHA, clockSHA256=CLOCK_SHA, rows=13364,
                  physicalThetaWidth=.00114, reports=reports,
                  scope="New scalar marginals only; no characteristic or parent norm is asserted.")
    out.mkdir(parents=True, exist_ok=True)
    target = out/"complex-material-marginals.json"
    target.write_text(json.dumps(result, sort_keys=True)+"\n")
    print("R627_COMPLEX_MARGINALS", json.dumps(result, sort_keys=True), flush=True)
    print("R627_MARGINALS_JSON_SHA256", hashlib.sha256(target.read_bytes()).hexdigest(), flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
