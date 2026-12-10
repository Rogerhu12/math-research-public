"""Use each actual parent in the quarter-reserve source and its two trace extensions."""
import argparse
import json
from pathlib import Path
import numpy as np
from r628_shared_gauge_response import (extension_ratio, member, SIGNED, WEIGHTS, RHO, UP, up,
    MASS, N, core_forms, elevate, diagonal)
from r633_quarter_reserve_on_the_original_source import read


def nominal(h, w, cells, data, rounding):
    # The seven weak moments use the original endpoint hats and integrated
    # Legendre bubbles. Disjoint angular slices are orthogonal in this weight.
    d = np.longdouble
    total = d(0)
    for start in range(0,355,12):
        sl = slice(start,min(start+12,355))
        mass = MASS[sl].astype(d)
        ground = h[:,None]*mass*(w[:,2,None]+w[:,1,None]*N[sl]**2)/56
        ground *= 1-2e-12
        base = np.zeros((len(h)+1,len(mass)),dtype=d)
        base[:-1] += ground
        base[1:] += ground
        stiffness = (1-2e-12)*w[:,0,None]*mass/h[:,None]
        f = np.zeros_like(base)
        radius = np.zeros_like(base)
        for k in range(2):
            fs = data[:,k,sl].astype(d)
            f[cells+k] += fs
            radius[cells+k] += rounding[:,k,sl] + d('4e-15')*abs(fs)
        b = base.copy()
        rhs = f.copy()
        for i in range(len(h)):
            alpha = stiffness[i]/(b[i]+stiffness[i])
            b[i+1] += alpha*b[i]
            rhs[i+1] += alpha*rhs[i]
        x = np.zeros_like(b)
        x[-1] = rhs[-1]/b[-1]
        for i in range(len(h)-1,-1,-1):
            x[i] = (rhs[i]+stiffness[i]*x[i+1])/(b[i]+stiffness[i])
        jump = x[:-1]-x[1:]
        flow = stiffness*jump
        ac = base*x
        err = abs(ac)+abs(f)+radius
        ac[:-1] += flow
        ac[1:] -= flow
        err[:-1] += abs(flow)
        err[1:] += abs(flow)
        defect = abs(f-ac)+radius+d('2e-14')*err+d('1e-145')
        nodal = (np.sqrt(np.sum(base*x*x)+np.sum(stiffness*jump*jump))
                 + np.sqrt(np.sum(defect**2/base)))*(1+2e-10)
        sub = min(nodal**2,np.sum((abs(f)+radius)**2/base))
        for k in range(2,7):
            g = abs(data[:,k,sl].astype(d))+rounding[:,k,sl]
            sub += np.sum(g*g*h[cells,None]*(2*k-1)/(4*mass*w[cells,0,None]))
        total += sub*UP
    return up(np.sqrt(total))


def body_price(root,src,nodes,principal,w):
    with np.load(src) as s:
        ids, centers, radii = [s[k] for k in ("cells","center","radius")]
        model, frame, frozen = s["model2"],s["stencil2"][:,0],s["frozen2"][:,:,0]
        if not np.array_equal(nodes,s["nodes"]) or not np.array_equal(s["reserve"],RHO):
            raise ValueError("different signed source")
    inside = np.isin(np.arange(4119),ids)
    if len(ids)!=512 or not np.array_equal(np.flatnonzero(inside),ids):
        raise ValueError("different signed windows")
    out = ~inside
    with np.load(member(root,"retained-cell-squares.npz",WEIGHTS)) as f:
        q, high, oldmodel = f["originalQ2"],f["high2"][:,0],f["model2"][:,0]
    ratio = UP*np.max((principal/34+RHO[0])*UP/w,axis=1)
    local,_,_,keep,_ = core_forms(root,nodes,ids)
    ef = (np.sqrt(model)+np.sqrt(frame)*keep[:,None,None]+np.sqrt(local[:,0].transpose(0,2,1)))*UP
    slots = np.stack([elevate(ef[:,k,:]) for k in range(3)],axis=2)
    fr = elevate(np.sqrt(frozen*ratio[ids,None])*UP)
    inc = np.sqrt(np.sum((np.sqrt((slots**2/w[ids,None,:]).sum(axis=2))*UP+fr)**2,axis=0))*UP
    ext = np.sqrt((elevate(np.sqrt(oldmodel[out]*ratio[out,None])*UP)**2).sum(axis=0))*UP
    h = np.diff(nodes)
    direct = q[out]/(MASS[:47]*(w[out,2,None]+N[:47]**2*w[out,1,None]))
    hi = up(np.sum(high[out]*ratio[out]))
    low = np.zeros_like(q)
    low[out] = q[out]
    harm = diagonal(low,h,np.arange(47),w)[0]
    hf = up(np.sqrt(hi+harm.sum()))
    lf = up(np.sqrt(hi+direct.sum()))
    signed = [nominal(h,w,ids,centers[...,b],radii[...,b]) for b in range(5)]
    total = up_array(np.minimum(hf+np.hypot(ext,inc),np.hypot(lf+ext,inc))+signed)
    return dict(inside=inc.tolist(),outsideModel=ext.tolist(),directForce=lf,
                harmonicForce=hf,nominal=signed,body=total.tolist())


def up_array(x):
    return np.nextafter(np.asarray(x)*UP+1e-136,np.inf)


def price(root, extra):
    src = member(root, "signed-seven-window-increment.npz", SIGNED)
    with np.load(member(root, "retained-cell-squares.npz", WEIGHTS)) as f:
        nodes, principal = f["nodes"], f["principal"]
    key = "%g:%g:%d:%g:%g" % (RHO[0], 2.1e-6, 9, .90, .065)
    d = read(extra, "extra-physical-principal-weights.npz", "1565cfd18968f640b66f16a3e8f6bfced380b670fb4d16260928bb5f0fa37bd3")
    if not np.array_equal(nodes, d["nodes"]):
        raise ValueError("unmatched physical mesh")
    surplus = d["extra"][d["key"].tolist().index(key)]
    w = principal/(2*(1+1/.82)) + RHO[0]
    w[:,:2] += surplus/16
    w *= .999999
    if np.min(w)<=0 or np.min(surplus)<0:
        raise ValueError("unexpected material weights")
    old = (principal/34 + RHO[0])*UP
    ratio = up(np.sqrt(np.max(old/w)))
    cap = min(ratio, up(np.sqrt(max(extension_ratio(nodes,old,w,0,2032,1),
                                   extension_ratio(nodes,old,w,4119,2032,-1)))))
    pulse = min(ratio, up(np.sqrt(max(extension_ratio(nodes,old,w,3142,0,-1),
                                     extension_ratio(nodes,old,w,3159,4119,1),
                                     np.max(old[3142:3159]/w[3142:3159])))))
    b = body_price(root, src, nodes, principal, w)
    minimum = float(w.min())*(1-2e-12)
    ordinary = up(.449667e-18/np.sqrt(minimum))
    regular = up(min(7.129300e-15*ratio, 8.51e-16*ratio + 3.694098e-8*1.699864e-7*pulse))
    polar = up(8.316670e-15*cap)
    collar = up(3.143477e-18*ratio)
    retained = up(max(b["body"]) + ordinary + regular + polar + collar)
    beta = 18*(1+1/.065)/.0998
    z = up(5.498117e-16+8.218105e-19)
    gamma = up(np.hypot(retained,np.sqrt(beta)*z))
    # The old compact residual includes a possible complementary part. Keeping
    # its previous root spends all of it even when the retained weight increases.
    corrected = up(gamma + 1.503783e-9*3.479143e-6)
    return dict(weightMinimum=minimum,wholeRatio=ratio,cutRatio=cap,compactRatio=pulse,
                body=b,ordinary=ordinary,regular=regular,polar=polar,collar=collar,
                retained=retained,zero=z,gamma=gamma,corrected=corrected,
                unheld=up(1e4*corrected+1.870001e-14),
                held=up(1e4*corrected+1.870001e-14+.0036*1.503783e-9))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("data", type=Path)
    parser.add_argument("extra", type=Path)
    args = parser.parse_args()
    print(json.dumps(price(args.data,args.extra), sort_keys=True, allow_nan=False))
