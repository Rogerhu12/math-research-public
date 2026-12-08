"""Bilinear bounds by actual paired R607 sleeve lengths and local curvature."""
import json
import math
import sys
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from r508_material_scalar import Ball
from r602_c2_meridian_frames import (bernstein, coefficients, digest, endpoint_jets,
                                     field_parts)
from r607_acceleration_variation import GUARD, N0, S1
from r607_negative_gauss_time import one


def rows(root):
    desc = json.loads(one(root, "short-collars.json").read_text())
    selected = one(root/"target", "selected-first.npy").parent
    meta = json.loads((selected/"summary.json").read_text())

    def read(path, sha):
        if digest(path) != sha:
            raise ValueError(f"changed input {path}")
        return np.load(path, mmap_mode="r", allow_pickle=False)

    nodes = read(one(root/"trial", "nodes.npy"), "83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff")
    v = read(one(root/"trial", "values.npy"), desc["referenceTrace"])
    power = read(one(root, "collar-powers.npy"), desc["files"]["collar-powers.npy"])
    pt, at = [read(selected/name, meta["files"][name]) for name in ("selected-first.npy", "selected-second.npy")]
    clock = one(root, "middle-metric-speed-jets.json")
    if digest(clock) != "f23de2979cc2e5197a1639d0911675f3f029b787574d32703c0b2d809b4fe7ac":
        raise ValueError("different wide metric rectangle")
    metric = json.loads(clock.read_text())
    intervals = [(F.from_float(r["time"][0]), F.from_float(r["time"][1]), r["kLower"]) for r in metric]
    intervals.sort(key=lambda row: row[0])
    x = 3*np.arange(355)
    ang = np.array([np.ones(355), x])
    bags = field_parts(root/"interiors")
    if [[i,m["end"],m["interiorSha256"]] for i,_,m in bags] != meta["interiors"] or desc["referenceTrace"] != meta["traceSHA"]:
        raise ValueError("incompatible physical response")
    coeffs = defaultdict(list)
    for first, folder, info in bags:
        raw = read(folder/"interiors.npy", info["interiorSha256"])
        for i in range(first, info["end"]):
            l, r = map(F.from_float, map(float, nodes[i:i+2]))
            if r <= S1 or l >= N0:
                continue
            h = r-l
            hr = Ball(float(nodes[i+1]))-float(nodes[i])
            z = Ball(coefficients(v, i, raw, first))
            pl, pr, al, ar = endpoint_jets(z, hr)
            for k, (p, a) in enumerate(((pl, al), (pr, ar))):
                e = int(power[i,k])
                dl = h/2**e
                lo, hi = (l, l+dl) if k == 0 else (r-dl, r)
                if hi < S1 or lo > N0:
                    continue
                if lo <= S1+F(".000145") or hi >= N0-F(".000145"):
                    raise ValueError("unexpected sleeve at a turning singularity")
                upper, cursor = 0., lo
                for a0, b0, kmin in intervals:
                    if b0 < cursor:
                        continue
                    if a0 > hi:
                        break
                    if a0 > cursor or kmin <= 0:
                        upper = 29.
                    else:
                        upper = max(upper, (1+1e-12)/math.sqrt(kmin))
                    cursor = max(cursor, b0)
                    if cursor >= hi:
                        break
                invz = 29. if cursor < hi else min(29., upper)
                gap_p = (Ball(pt[i+k])-p)/(hr/2**e) * (1 if k==0 else -1)
                gap_a = Ball(at[i+k])-a
                # The four normalized Bernstein controls of the acceleration.
                ap = (0,-36,96,-60)
                bp = (1,-9,18,-10)
                q = bernstein([ca*gap_p+cb*gap_a for ca,cb in zip(ap,bp)])
                dq = q.at(slice(1,None))-q.at(slice(None,-1))
                ddq = dq.at(slice(1,None))-dq.at(slice(None,-1))
                def sums(b):
                    return np.einsum("pj,njc->npc", ang, b.mag(), optimize=True)*GUARD
                mass = float(np.max(sums(q)[:,0,:]))*float(dl)*GUARD
                tv = np.max(sums(dq).sum(axis=0),axis=1)*GUARD
                # Total variation of q' includes the jumps to zero on both sides.
                next_tv = (np.max(sums(ddq).sum(axis=0)[0,:])+
                           np.max(sums(dq.at([0,-1])).sum(axis=0)[0,:]))*3/float(dl)*GUARD
                coeffs[i+k].append((invz,mass,*tv,next_tv,float(dl)))
    if not coeffs or any(len(c)!=2 for c in coeffs.values()):
        raise ValueError("missing partner for signed seam cancellation")
    return coeffs


def run(root):
    groups=rows(root)
    summaries=[]
    for p in range(14,64):
        J=2**p
        for mult in (1,2,4,16):
            sums=np.zeros(4)
            for pair in groups.values():
                a=b=c=0.
                for v,m,t,ta,n,dl in pair:
                    a += 3.663752*v*t
                    # Two bands: at least one >=J, both end magnitudes <=mult*J.
                    b += m*(2.9e6+6*4.28*3.663752*v*mult*J)
                    # T=p/(q W w^2 r+ r-). Bound both physical temporal slopes
                    # of the coefficient along either foot before folding.
                    coef=1.370091**2*1.112**2/.630
                    rate=coef*v*v*(45+2.65*(30*v*v+121/.630+2.006+50+400000/v))
                    c += math.sqrt(1.685)/(6*J)*(rate*t+3.663752*1.370091*v*v*(n+10*ta))
                sums += [a,b,c,min(a,b,c)]
            # The time primitive endpoint charges for a selected subset of pairs
            # are all bounded by the total regular acceleration jump budget.
            summaries.append(dict(J=J,bandUpper=mult*J,absolute=GUARD*sums[0],
                  low=GUARD*sums[1]+.000199,high=GUARD*sums[2],paired=GUARD*sums[3]+.000199))
    path=root/"signed-sleeve-frequency.json"
    path.write_text(json.dumps(dict(seams=len(groups),bands=summaries),separators=(",",":"))+"\n")
    print("R607_SLEEVE_BANDS",json.dumps(summaries[::4]),digest(path),flush=True)


if __name__=="__main__":
    run(Path(sys.argv[1]))
