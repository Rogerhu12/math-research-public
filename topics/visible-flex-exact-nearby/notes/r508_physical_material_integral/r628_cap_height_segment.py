"""Price the true Dirichlet-to-normal derivative along the R628 cap height segment."""
import argparse
import hashlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from material_terminal_common_meridian_traces import DOWN, traces


INCREMENT = "548171722c4f0ff40c43dd7da4da31d0024d9d539a557ed52a1c9e4aef89152f"
WEIGHTS = "8a0b2f8720f516bbce7645756ff11ee65be9b376f7a3947ed4c1a846f4c36d24"
RESERVES = (4.79154174e-10, 2.43e-10)


def unique(root, name):
    candidates = list(root.rglob(name))
    if len(candidates) != 1:
        raise ValueError((name, candidates))
    return candidates[0]


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def outward(value):
    return math.nextafter(float(value) * 1.00000002 + 1e-100, math.inf)


def model(side, witness):
    # Every numeric input from the Q128 witness is an upper endpoint.
    z = witness["best"]
    c = z["convolution"]
    if witness["side"] != side or (witness["J"], witness["K"]) != (12, 44):
        raise ValueError("wrong fixed Dirichlet witness")
    qv, qm = [Q(z[k]) for k in ("physicalAngularMisfit", "physicalMeanMisfit")]
    ed, dt = Q(z["completeScalarCenterError"]), Q(z["curvature"]["curvatureOutputError"])
    eh = Q(".029") * dt + Q(".003") * ed
    ep = Q(".375") * (Q(".335") * dt + Q("1.006") * ed)
    w = Q((".018316", ".009734")[side])
    rho = Q((".01828", ".00618")[side])
    Hlo = Q((".998", ".63449")[side])
    Hhi = Q((".998", ".63450")[side])
    alo, ahi = Hlo / Q("2.12")**2, Hhi / Q("2.09")**2
    # R487 full-history estimate on the whole broad R478 ball, without a
    # restriction to the original constant-shooting line. tau is outward.
    order = Q(".007")
    tdev, curvature = Q(".00005"), Q(".000022")
    cutD = Q(".0000012")
    c0 = Q(".9997")
    T = Hhi * (1 + curvature) / (1 - order)
    x = T * w / c0
    # cosh(x)-1 and sinh(x), upper power-series sums (x < .019).
    coshm = x*x / 2 / (1 - x*x/12)
    sinh = x / (1 - x*x/6)
    dhist = (cutD*(1+coshm) + (Q(".040044")+Q(".02")*Q(".00152"))*sinh
             + (1+1/(Q("2.09")*Hlo))*coshm)
    EA = (1+tdev+(curvature+order+order**2)/(1-order))/(1-dhist)**2 - 1
    pot = 2*Hhi*w**2/(Q("2.09")*(1-dhist)**3)
    yy = EA + pot/(4*c0*c0)
    # sqrt(2*c0) > 1.413, and c0 > 0.
    jy = EA + pot/(2*c0*Q("1.413"))
    jj = EA + pot/(2*c0)
    if x >= Q(".019") or dhist >= Q(".0011") or yy >= Q(".02") or Q("1.413")**2 >= 2*c0:
        raise ArithmeticError("broad cap environment")
    delta = ahi * (jj + jy*jy/(1-yy))
    axial = (1+tdev)*(1+Q(".003")*Q("1.013"))/(1-cutD)**2 - 1
    mixed = (1+tdev)*Q(".003")*Q("1.0315")/(1-cutD)**2
    # A_b is positive. Its norm does not require a lower endpoint.
    rmul = (Q(c["D0"]) + Q(c["Dvariation"])) / (alo*(1-axial))
    # Factor the scalar-constant part of A_b before H^{-1/2} multiplication.
    # It has its own (positive) value at each s even though the lower proof
    # only needs its upper bound. R - A_{b,0}/a_s has no large constant cost.
    rflat = Q(c["D0"]) / alo
    rpert = (Q(c["Dvariation"])/alo + rflat*axial)/(1-axial)
    rweak = rflat + 8*rpert
    if not (axial < Q(".00310") and rmul < Q("1.04") and rweak < Q("1.09")):
        raise ArithmeticError("positive cutoff multiplier")
    if not (Q(".210")**4 * 4 * 6**4 > 10 and Q(".354")**2 * 2 * 2**2 > 1):
        raise ArithmeticError("angular trace conversion")
    H = qm + Q(".210")*qv
    grad = Q(".354")*qv
    segment = rweak*delta*H + rmul*ahi*(axial+mixed)*grad
    geom = (Q(c["D0"])+Q(c["Dvariation"])) * (
        Q("2.12")*w * (eh + rho*ep) + Q(c["normalTail"]))
    total = segment + geom + Q(c["productArithmetic"])
    return {k: outward(v) for k,v in {
        "support": dhist, "natural": delta, "trueHeightH12": H, "trueHeightThetaL2": grad,
        "ratioLinf": rmul, "ratioHMinusHalf": rweak,
        "segmentHMinusHalf": segment, "finiteReconstruction": geom,
        "totalHMinusHalf": total}.items()}


def main(root, output):
    signed = unique(root, "free-polar-increment.npz")
    mask = unique(root, "retained-cell-squares.npz")
    report = json.loads(unique(root, "free-polar-increment.json").read_text())
    if sha(signed) != INCREMENT or report["actualIncrement"] != INCREMENT or sha(mask) != WEIGHTS:
        raise ValueError("different physical cut rows or cell weights")
    witnesses = [json.loads(unique(root, f"calibrated-cap-{i}.json").read_text()) for i in range(2)]
    bounds = [model(i, z) for i,z in enumerate(witnesses)]
    with np.load(mask) as m:
        step = np.diff(m["nodes"])
        principal = m["principal"]
    rows = []
    for rho, old in zip(RESERVES, report["physicalRows"], strict=True):
        if old["reserve"] != rho:
            raise ValueError("different R618 reserve")
        end = traces(step, (principal/34+rho)*DOWN)
        total = np.zeros(3)
        components = []
        for i in range(2):
            delta = outward(max(end[i])*bounds[i]["totalHMinusHalf"])
            prim = old["baseError"][i]["primitive"]
            remainder = (np.array(old["dyadicError"][i])+delta+prim
                         + np.array(old["linearTrueColumn"][i])+max(end[i])*1e-25)
            piece = np.array(old["center"][i]) + 1.000008*remainder*1.00000008
            total += piece
            components.append({"segmentAndReconstruction":delta,"controls":[outward(v) for v in piece]})
        rows.append({"reserve":rho,"caps":components,"complete":[outward(v) for v in total]})
    result = dict(signed=INCREMENT, weights=WEIGHTS, bounds=bounds, prices=rows)
    output.write_text(json.dumps(result, indent=2)+"\n")
    print("TRUE_CAP_HEIGHT_SEGMENTS", json.dumps(result), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    main(args.root, args.output)
