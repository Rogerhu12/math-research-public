"""Bound the complete common comparison energy at both physical cuts and on the measured forcing."""
import argparse
import json
from pathlib import Path

import numpy as np

from material_terminal_joint_source import ORDERS, RESERVE, read_measurements
from material_terminal_refined_source import one, sha
from material_terminal_weighted_force import diagonal

UP = 1.00000001
DOWN = 1 - 2.e-12
TABLES = (
    ("new.ndjson", "e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848"),
    ("posterior.ndjson", "fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff"),
)
BANK = "68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868"
LOW = "b1c7861d2b64cb99dd494f644f249a59fdf0b586add2b5468befeebb0fc18d90"


def installed(root, nodes):
    found = []
    for path in root.rglob("*"):
        if path.is_file() and path.stat().st_size == 8 + 4119 * 12 * 8:
            if sha(path) == BANK:
                found.append(path)
    if len(found) != 1:
        raise ValueError("the immutable complete bank-radius tape is missing")
    with found[0].open("rb") as f:
        if f.read(8) != b"MEREN001":
            raise ValueError("invalid physical energy tape")
        rows = np.fromfile(f, "<f8").reshape(-1,12)
    if not np.array_equal(rows[:,0],nodes[:-1]) or not np.array_equal(rows[:,1],nodes[1:]):
        raise ValueError("physical intervals differ")
    weights = []
    maxima = []
    for filename, checksum in TABLES:
        path = one(root,filename)
        if sha(path) != checksum:
            raise ValueError("different comparison operator")
        physical = np.array([json.loads(t) for t in path.read_text().splitlines()])
        local = np.stack([physical[(physical[:,0]<r) & (physical[:,1]>l),2:6].max(axis=0)
                          for l,r in zip(nodes[:-1],nodes[1:])])
        d,m,g,v = (rows[:,8:] + local).T
        if min(d.min(), g.min(),v.min()) < 1.e-90 or m.min() < 0:
            raise ValueError("uncovered diagonal weight")
        # Same K as the original load-budget sources(), before positive roundoff allowances.
        quotient = np.sqrt(d/g)
        raw = np.stack((d+m*quotient,g+m/quotient,v),axis=1)
        principal = .05*raw + [1.e-10,1.e-10,1.e-9]
        maxima.append((principal.max(axis=0)*UP).tolist())
        weights.append(principal*(1-1.e-8))
    return np.minimum(*weights),maxima


def traces(width, weight):
    # Mode mass cancels between its H^1/2 endpoint norm and its interval energy.
    h = width[:,None]
    t = weight[:,0,None]
    potential = weight[:,2,None] + 9*ORDERS**2 * weight[:,1,None]
    x2 = h*h*potential/t
    x = np.sqrt(x2)*(1+2.e-12) + 1.e-140
    spring = DOWN*t/h*np.maximum(0, 1-x2*(1+2.e-12)/6-2.e-12)
    ground = DOWN*h*potential/(2+x)
    out = []
    for sweep in (range(len(width)-1,-1,-1),range(len(width))):
        downstream = np.zeros(len(ORDERS))
        for i in sweep:
            other = (ground[i]+downstream)*DOWN
            # Lower effective stiffness with the far trace and all intervening traces free.
            downstream = (ground[i]+spring[i]*other/(spring[i]+other))*DOWN
        out.append(np.sqrt(np.sqrt(1+9*ORDERS**2)/downstream)*UP)
    return np.stack(out)


def phase_errors(root, nodes):
    from material_terminal_complete_field_phase_cost import HASHES
    result = np.zeros((len(nodes)-1,3))
    begin = 1216
    files = {sha(path):path for path in root.rglob("actual-field-phase.npz")}
    if set(files) != set(HASHES):
        raise ValueError("different physical phase coefficient enclosures")
    for wanted in HASHES:
        path = files[wanted]
        with np.load(path,allow_pickle=False) as data:
            lo,hi = int(data["first"]),int(data["end"])
            if lo != begin or not np.array_equal(data["nodes"],nodes[lo:hi+1]):
                raise ValueError("phase trace clocks differ")
            result[lo:hi] = data["coefficientL2Squared"]
            begin = hi
    if begin != 3160 or result.min() < 0:
        raise ValueError("phase row does not cover the two physical roots")
    return result


def run(root,out):
    if sha(one(root,"signed-q-integrals-low.npz")) != LOW:
        raise ValueError("unrefined reference source")
    nodes, q2 = read_measurements(root)
    principal, maxima = installed(root,nodes)
    phase = phase_errors(root,nodes)
    span = []
    pos = []
    for rho in (RESERVE,2.43e-10):
        weight = (principal/34+rho)*DOWN
        cut = traces(np.diff(nodes),weight)
        squares = diagonal(q2,np.diff(nodes),ORDERS,weight)[0]
        pos.append(float(np.sqrt(squares.sum())*UP))
        phase_price = float(np.sqrt(np.sum(phase/weight))*UP)
        span.append(dict(rho=rho,actualPhaseModel=phase_price,cutMaximum=cut.max(axis=1).tolist(),
                         cutWorstOrder=cut.argmax(axis=1).tolist(),
                         mean=cut[:,0].tolist(),nonmean=cut[:,1:].max(axis=1).tolist(),
                         above46=cut[:,47:].max(axis=1).tolist(),
                         referenceAngularGroups=[float(np.sqrt(squares[a:b].sum())*UP)
                                  for a,b in ((0,25),(25,47),(47,129),(129,257),(257,355))]))
    result=dict(sideWeightUpper=maxima,refinedForce=pos,physicalComparisons=span,bank=BANK)
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"installed-weights.npz",nodes=nodes,principal=principal,
                        reserve=RESERVE,comparisonFactor=34.,actualPhaseSquared=phase)
    (out/"common-physical-traces.json").write_text(json.dumps(result)+"\n")
    print("COMMON_PHYSICAL_MERIDIAN_TRACES",json.dumps(result),flush=True)


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("root",type=Path)
    p.add_argument("out",type=Path)
    a=p.parse_args()
    run(a.root,a.out)
