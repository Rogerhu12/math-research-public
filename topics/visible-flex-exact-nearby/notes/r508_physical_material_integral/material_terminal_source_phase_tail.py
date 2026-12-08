"""Whole radial H1 norm of the R607 phase row on material orders j >= J."""
import argparse
import hashlib
import json
from decimal import Decimal as D, getcontext
from pathlib import Path

import numpy as np

getcontext().prec = 65
UP = D(1) + D("1e-48")
DOWN = D(1) - D("1e-48")
CUTS = (34816, 65536, 98304, 114688, 131072, 163840, 204800, 229376, 245760, 262144)
SOUTH = D("4.67141821484553")
NORTH = D("6.23092033107965")
R = D(".000135")
CHART = D("7.058") * D("1.138") * D("1.042496") * D("1.001") * D("1.029766") * UP


def upper(x):
    return UP * x.next_plus()


def energy(row, label_derivative):
    # R539 slots are real metric coefficients. All angular bounds below
    # hold on the physical strip .002352 in theta, hence on each contour.
    iw = row[8] + D("1e-8")
    w = row[7] + D("1e-8")
    u = row[9] + D("1e-8")
    curvature = row[15] + D("3e-7")
    t = upper((curvature * D("7.011")).sqrt()) * iw
    c = (D("1.145") + t) / D(".457")
    p = D("3.425") * w
    mass = label_derivative**2 * D(3) / D("3.14159265358979323846264338327950288")
    P = mass * (c*u+t*p/D(".647")) * iw**2 / D(".457")
    A = mass * (u*D("8.155")/D(".457")+t*c*p/D(".647")) * iw**2 / D(".457")
    V = mass * t / (D(".647")*D(".457"))
    return upper(2*(P**2+A**2+V**2))


def main(directory, receipt):
    source = receipt.read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(source)).encode() + b"\0" + source).hexdigest()
    if blob != "b26531692607236a487af00c8df8553f5d5b4a28":
        raise ValueError("different 96 physical metric windows")
    old = json.loads(source, parse_float=D, parse_int=D)
    knots, prices = old["groups"], old["upper"]
    tube_path, = directory.rglob("tube-0.03.npy")
    clock_path, = directory.rglob("metric.json")
    tube = np.load(tube_path, allow_pickle=False)
    physical = json.loads(clock_path.read_text(), parse_float=D, parse_int=D)
    if tube.shape != (len(physical), 7) or not np.isfinite(tube).all():
        raise ValueError("different complex tube")
    domains = [(q["l"], q["r"]) for q in physical]
    if any(a >= b for a,b in domains) or any(b != c for (_, b), (c, _) in zip(domains, domains[1:])):
        raise ValueError("unordered physical tube grid")
    if domains[0][0] > SOUTH + D("1e-8") or domains[-1][1] < NORTH - D("1e-8"):
        raise ValueError("turn missing from the original grid")
    # Enlarge the aligned time cost and the total endpoint discrepancy.
    # Max(0, sign*H) permits overcounting positive pieces at both true roots.
    dt = [(b-a)*D("1.00001")+D("2e-14") for a,b in domains]
    lower = [D.from_float(float(v)) - D(".00171") for v in tube[:,1]]
    upperH = [D.from_float(float(v)) + D(".00171") for v in tube[:,2]]
    out = []
    neg = D("1e-6")
    for i, h in enumerate(dt):
        neg = upper(neg+h*max(D(0),-lower[i]))
        out.append(D("1.00700424143398")/upper(neg.exp())*DOWN)
    pos = D("1e-6")
    for i in reversed(range(len(dt))):
        pos = upper(pos+dt[i]*max(D(0), upperH[i]))
        out[i] = max(out[i],D(".91952739486138")/upper(pos.exp())*DOWN)
    costs = [D(0) for _ in CUTS]
    baseline = D(0)
    radii = []
    fixed = [energy(v, CHART) for v in prices]
    node_pad = D("2e-9")
    first, last = domains[0][0], domains[-1][1]
    # On any uncovered endpoint sliver use only the direct analytic chart.
    for i, (a,b) in enumerate(zip(knots,knots[1:])):
        length = max(D(0), min(NORTH,b)-max(SOUTH,a))
        baseline += fixed[i]*length
        missing = max(D(0),min(first,b,NORTH)-max(a,SOUTH))
        missing += max(D(0),min(b,NORTH)-max(last,a,SOUTH))
        for k,J in enumerate(CUTS):
            costs[k] += missing*fixed[i]*upper((-2*J*R).exp())
    group = 0
    for i,(a,b) in enumerate(domains):
        while group+1 < len(prices) and knots[group+1] < a-node_pad:
            group += 1
        candidates=[]
        j=group
        while j < len(prices) and knots[j] < b+node_pad:
            candidates.append(j)
            j += 1
        if not candidates: raise ValueError("time slice outside metric bounds")
        q = (D.from_float(float(tube[i,4])) + D(".00013")) / out[i] * UP
        strip = min(D(".0004749")/q*DOWN, D(".006"))
        Jder = D("1.3066") * q / D(".81020") * UP
        radii.append(strip)
        alt = max(energy(prices[j],Jder) for j in candidates)
        prev = max(fixed[j] for j in candidates)
        for k,J in enumerate(CUTS):
            costs[k] += dt[i]*min(alt*upper((-2*J*strip).exp()),prev*upper((-2*J*R).exp()))
    root=upper(baseline.sqrt())
    if root > D("13030"): raise ValueError("the direct strip budget failed")
    result={str(j):str(upper(min((root*upper((-j*R).exp())),q.sqrt()))) for j,q in zip(CUTS,costs)}
    print("MATERIAL_PHASE_HIGH",json.dumps(dict(
        cutoffBounds=result,directConstant=str(root),directStrip=str(R),calibratedMinStrip=str(min(radii)),
        maxDensityRatioUpper=str(upper(D(".0004749")/min(radii))),
        tube=hashlib.sha256(tube_path.read_bytes()).hexdigest(),rows=len(tube),mesh=hashlib.sha256(clock_path.read_bytes()).hexdigest()
    )),flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("data",type=Path)
    parser.add_argument("receipt",type=Path)
    args=parser.parse_args()
    main(args.data,args.receipt)
