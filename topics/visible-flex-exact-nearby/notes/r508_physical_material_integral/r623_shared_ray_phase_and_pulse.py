"""Reprice two original linear observations on the literal shared material rays."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

D = np.longdouble
UP = D("1.0000003")
TINY = D("1e-100")
RAYS = np.array([[33/64, 1], [1, -5/8]], dtype=D)
SIX = "d1b74b5f3b54f02961a04e9ba0fe1b6c9f9c6f4ebc0877b27946795b1150d7d6"
NATIVE = "c9ccb179ce57cba118b7f2d6366263566b3d8eeb2db3abb4979daab6f42978bb"


def unique(root, name):
    result, = root.rglob(name)
    return result


def digest(path):
    return hashlib.file_digest(path.open("rb"), "sha256").hexdigest()


def checked(root, name, wanted):
    path = unique(root, name)
    if digest(path) != wanted:
        raise ValueError(("different input", name))
    return path


def outward(center, error):
    return [np.nextafter(float(center-error), -np.inf),
            np.nextafter(float(center+error), np.inf)]


def intersect(a, b):
    lo, hi = max(a[0], b[0]), min(a[1], b[1])
    if not lo <= hi:
        raise ValueError(("inconsistent original actions", a, b))
    return [lo, hi]


def cards(root, name):
    parts = {}
    for path in root.rglob(name):
        with np.load(path, allow_pickle=False) as z:
            a, b = int(z["first"]), int(z["end"])
            w = z["coefficientL2Squared"]
            n = z["nodes"]
            if n.shape == (4120,):
                n = n[a:b+1]
            if a in parts or n.shape != (b-a+1,) or w.shape != (b-a, 3) or not np.all(w>=0):
                raise ValueError(("invalid physical phase card", a, b))
            parts[a] = b, n, w.astype(D), digest(path)
    return parts


def run(root, out):
    result = json.loads(checked(root, "six-original-observations-on-the-shared-rays.json", SIX).read_text())
    if not np.array_equal(RAYS, result["rays"]):
        raise ValueError("different unnormalized directions")
    receipt = json.loads(checked(root, "native-reference-and-pressure-defects.json", NATIVE).read_text())
    with np.load(checked(root, "native-reference-defect-squares.npz", receipt["memberSHA"])) as z:
        e = z["fieldComponentSquared"].astype(D)
        n = z["nodes"]
        if (e.shape != (4119,3,4) or n.shape != (4120,) or not np.all(np.diff(n)>0)
                or not np.all(np.isfinite(e)) or not np.all(e>=0)):
            raise ValueError("invalid P6 energy table")
    # Native order (value, radial, angular), unnormalized normal rays first.
    e = e[:, [1,2,0], :2]
    x = json.loads(checked(root, "original-compact-control-on-eight.json", result["input"][3]).read_text())
    if x["slotOrder"] != ["radial","angular","value"]:
        raise ValueError("unexpected compact-control slot")
    fees = np.array(x["feeGroups"], dtype=D)
    if fees.shape != (4,3,8) or not np.all(fees>=0):
        raise ValueError("invalid compact-control ledger")
    xi_center = RAYS @ np.array(x["center"][:2], dtype=D)
    xi_kept = abs(RAYS) @ (fees[[0,2,3],:,:2].sum(axis=(0,1))
                            + D("3e-12")*abs(np.array(x["center"][:2], dtype=D)))
    xi_slots = np.sqrt(e[3142:3159].sum(axis=0))
    delta = np.array(["1.54279e-11","1.16370e-11","2.47259e-11"], dtype=D)
    # Original R608: three physical differences against the eight signed R497
    # centers, plus the genuine weak N multiplier. The two root bubbles are
    # identically zero on this compact support. Its weak price below uses
    # the global H1 of the P6 part, with no localization assumption.
    xi_weak = D("1.47e-14")*np.sqrt(e.sum(axis=(0,1)))
    xi_fee = (xi_kept+delta@xi_slots+xi_weak)*UP+TINY
    oa = cards(root, "actual-field-phase.npz")
    ra = cards(root, "recentered-phase-squares.npz")
    if len(oa) != 4 or oa.keys() != ra.keys():
        raise ValueError("four physical label cards required")
    arc = []; start = 1216
    phase_geo = np.zeros((3,2), dtype=D)
    for a in sorted(oa):
        b, original_nodes, old, sha = oa[a]
        c, fine_nodes, refined, fine_sha = ra[a]
        if not (a == start and b == c and np.array_equal(original_nodes,n[a:b+1])
                and np.array_equal(fine_nodes,original_nodes)):
            raise ValueError(("different actual label support", a, b))
        phase_geo += np.sqrt(np.minimum(old,refined)[:,:,None]*e[a:b]).sum(axis=0)
        arc.append([a,b,sha,fine_sha]); start=b
    if start != 3160:
        raise ValueError("incomplete field phase")
    phase_center = np.zeros(2,dtype=D); phase_keep = np.zeros(2,dtype=D)
    for side in ("south","north"):
        file = side+"-eight-scalar-phase"
        meta = json.loads(unique(root,file+".json").read_text())
        with np.load(checked(root,file+".npz",meta["output"])) as z:
            p = z["center"][:2].astype(D)
            phase_center += RAYS@p
            phase_keep += abs(RAYS)@(z["positiveArithmetic"][:2].astype(D)
                +D("5e-10")*z["assemblyMagnitude"][:2].astype(D)+D("3e-12")*abs(p))
    rootfee = np.array(result["rootPhaseAdditional"],dtype=D).sum(axis=0)
    phase_fee=(phase_keep+phase_geo.sum(axis=0)+rootfee)*UP+TINY
    original_high = np.array(result["physicalPriors"],dtype=D)
    for i, (center, fee, slot) in enumerate([(xi_center,xi_fee,4),(phase_center,phase_fee,5)]):
        hr = (abs(RAYS)@original_high[slot])*UP+TINY
        for j in range(2):
            u=intersect(result["U"][j][slot],outward(center[j],fee[j]))
            result["U"][j][slot]=u
            diff=[np.nextafter(float(-hr[j]-u[1]),-np.inf),np.nextafter(float(hr[j]-u[0]),np.inf)]
            result["highMinusU"][j][slot]=intersect(result["highMinusU"][j][slot],diff)
    def price(x):
        return np.nextafter(np.asarray(x,dtype=float),np.inf).tolist()
    result["reprice"]=dict(native=receipt["memberSHA"], originalSix=SIX, phaseArcs=arc,
        compactRetained=price(xi_kept),compactNorm=price(xi_slots),
        compactMaterial=price(delta@xi_slots),compactWeak=price(xi_weak),compactSum=price(xi_fee),
        phaseArithmetic=price(phase_keep),phasePhysical=price(phase_geo),
        phaseRoots=price(rootfee),phaseSum=price(phase_fee))
    out.mkdir(parents=True,exist_ok=True)
    p=out/"six-original-observations-on-the-shared-rays.json"
    p.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+"\n")
    print("SHARED_RAY_PHASE_AND_PULSE",json.dumps(result,sort_keys=True),"sha256",digest(p),flush=True)


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
