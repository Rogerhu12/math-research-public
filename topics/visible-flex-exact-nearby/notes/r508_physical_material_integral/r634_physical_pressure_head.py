"""Resolve the signed first five free pressures and their complete exterior residuals."""
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

import r634_critical_cap_residuals as critical
import r634_joint_cap_pairing as joint

UP = 1.00001
PAD = 1e-70
# Column six is the physical datum e4 plus a fixed dyadic combination of e2,e3.
TRANSFORM = (np.column_stack((np.eye(5), [0, 0, 7/32, -33/32, 1])),
             np.column_stack((np.eye(5), [0, 0, 3/8, -17/32, 1])))
ORIGINAL = "1ff8579b5b34036a6beb3b412727f6f0f3fc24c43297a090424658361ea78bf6"


def cap_prices(work, data, meta):
    sealed = critical.read_sealed_banks(work/"original")
    switch = critical.price(sealed)
    cap_file = joint.unique(work/"free", "cap-bilinear-test.json")
    assert joint.digest(cap_file) == "f597e2049518f2e3000fe0798ba681a78ace43865f22b280bc4ae02751a67313"
    cap = json.loads(cap_file.read_text())
    weak, trans, _ = critical.prepare(switch, cap, cap_file.parent)
    high_tent = [[critical.tent(e, j) for j in critical.ENDS[5:]] for e in range(2)]
    bars, head, lin_center, lin_radius, weak_inward = [], [], [], [], []
    old_double = np.asarray(data["midCapCap"])
    old_weak = np.asarray(meta["weakMiddle"],dtype=float)
    tiny = Q("1e-15")
    F = Q.from_float
    for e, side in enumerate(critical.SIDES):
        L, Lopp = TRANSFORM[e], TRANSFORM[1-e]
        q = joint.unique(work/"free", side+"-cap-trial-and-all-primitive.npz")
        assert joint.digest(q) == joint.CAP_PRIMITIVE[side]
        with np.load(q, allow_pickle=False) as p:
            pres = p["rootModelFreePressure"][:5]
        f = np.asarray(cap[side]["form"])
        err = np.asarray(cap[side]["entryRadius"])
        # The literal comparison has precisely the first 129 coefficients of P.
        hcent = (f-pres)@L
        herr = (err+1e-12*(abs(f)+abs(pres)+1))@abs(L)
        abshead = UP*(abs(hcent)+herr)+PAD
        opposite = ("north", "south")[e]
        oq = joint.unique(work/"incidents", opposite+"-cap-physical-data.npz")
        assert joint.digest(oq) == data["incidentSHA256"][1-e]
        with np.load(oq, allow_pickle=False) as p:
            pre = p["opposite"][:,:,0]
        h = pre@Lopp
        hr = 1e-13*(abs(pre)@abs(Lopp))+PAD
        ha = UP*(abs(h)+hr)+PAD
        # First-order free-pressure insertion has minus sign at both ends.
        c = -hcent.T@h[:5]
        er = herr.T@ha[:5] + abs(hcent).T@hr[:5] + 1e-11*abshead.T@ha[:5]
        kt = np.array([float(critical.tent(e,i)) for i in range(5,len(h))])
        eng = UP*np.sqrt(kt@(ha[5:]**2))+PAD
        l2 = UP*np.linalg.norm(ha[5:],axis=0)+PAD
        r = np.array(critical.E[e],dtype=float)@abs(L)
        b = (np.array(critical.B[e],dtype=float)+float(critical.EPS[e])+2.2e-11)@abs(L)
        er += np.outer(r,eng)+np.outer(b,l2)
        lin_center.append(c.T if e==0 else c)
        lin_radius.append(UP*(er.T if e==0 else er)+PAD)
        groups = []
        endpoint_weak = []
        for j in range(6):
            sizes = [F(float(a)) for a in abshead[:,j]]
            rr = critical.upper(F(float(r[j]))*Q("1.000001"))
            bb = critical.upper(F(float(b[j]))*Q("1.000001"))
            opts = []
            for eta in map(Q, ("0.1","0.25","0.5","1","2","4","10","24")):
                scale = [critical.root((1+eta)*rr**2*k+(1+1/eta)*bb**2) for k in high_tent[e]]
                opts.append(scale)
            groups.append(opts)
            tail = tiny*F(float(sum(abs(L[:,j]))))
            tailweak = min(critical.root(sum((x*y)**2 for x,y in zip(opt,weak[e][5:]))) for opt in opts)
            direct = sum(x*y for x,y in zip(sizes,weak[e][:5]))+tailweak+tail*weak[e][-1]
            endpoint_weak.append(min(float(direct)*UP,UP*(old_weak[e]@abs(L[:,j]))))
        bars.append(groups)
        head.append(abshead)
        weak_inward.append(endpoint_weak)
    T = np.array(trans,dtype=float)
    full = np.empty((6,6))
    for n in range(6):
        for s in range(6):
            rs = head[0][:,s]
            rn = head[1][:,n]
            xy = (rs@T[:5,:5])@rn
            best = math.inf
            for sopt in bars[0][s]:
                a = np.asarray(sopt,dtype=float)
                for nopt in bars[1][n]:
                    b = np.asarray(nopt,dtype=float)
                    # l-infinity box on each of five known low coefficients,
                    # and one independent, complete high ellipsoid at each end.
                    M = a[:,None]*T[5:,5:]*b[None,:]
                    x = np.ones(len(b))
                    for _ in range(7):
                        x = M.T@(M@x); x /= x.max()
                    schur = math.sqrt(np.max((M.T@(M@x))/x))
                    z = (xy+np.linalg.norm((rs@T[:5,5:])*b)
                         +np.linalg.norm((T[5:,:5]@rn)*a)+schur)
                    # Global impulse transfer at the two discarded far tails.
                    es = float(tiny)*sum(abs(TRANSFORM[0][:,s]))
                    en = float(tiny)*sum(abs(TRANSFORM[1][:,n]))
                    z += 3089.379*(es*(max(b)+np.linalg.norm(rn))+en*(max(a)+np.linalg.norm(rs))+es*en)
                    best = min(best,z)
            # Every contraction above is nonnegative, at most 30 entries per sum.
            # Collatz accepts the actual computed positive vector without a residual assumption.
            full[n,s] = UP*min(best,abs(TRANSFORM[1][:,n])@old_double@abs(TRANSFORM[0][:,s]))+PAD
    return (sum(lin_center),UP*sum(lin_radius)+PAD,np.array(weak_inward)*UP+PAD,full,
            {"lowPressure": [x.tolist() for x in head],"switches":switch})
