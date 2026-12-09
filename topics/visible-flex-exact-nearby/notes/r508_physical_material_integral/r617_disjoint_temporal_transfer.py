"""Disjoint turning cores and one stored off-temporal comparison on the real R607 lock."""
import argparse
import json
from pathlib import Path

import numpy as np

import r617_material_temporal_normal_form as old


REPORT = "f6139a6d59ce533d948e5f432c8dac3986ca5ad656e5ce29c6be6f889ca09fc3"
RADIUS = .0008
SHIFT = 3.011e-12
MU = (20.35, 2.1964)
POWER = ((7.129497, 21.209019), (23.448799, .728640))
RESTORED = .000012005
OMEGA_LOW, OMEGA_HIGH = 4.57, 4.59
MASS = 2761.377+49.906141+.000012005


def prices(L, rate):
    w = 6*L
    h = rate/(OMEGA_LOW*(1+3*L/OMEGA_HIGH))
    la = old.up(np.minimum(old.L0, 1.153*(1+.157*h)))
    lb = old.up(rate*np.minimum(old.L1, 1.153*.339*h))
    dev = np.minimum(1.487, .157*h)
    return old.up(2*la*la/w), old.up(4*la*lb/(w*w)), old.up(dev*(2+dev)/.754)


def core_prices(L, base):
    # y=sqrt(t/RADIUS) makes the two proved positive envelopes
    # p*dy and q*d(y^3). Take the multiplier at the lower bin face.
    y = np.arange(1025,dtype=float)/1024
    t = RADIUS*y[:-1]**2
    a, excess, plane = [], [], []
    for mu, (p,q) in zip(MU,POWER):
        s = (2/3)*old.M*np.sqrt(mu)*t**1.5*(1-1e-10)
        rate = np.full(len(t), np.inf)
        rate[1:] = np.pi/(2*s[1:])*(1+1e-10)
        c, _, delta = prices(L,rate)
        measure = p*np.diff(y)+q*np.diff(y**3)
        a.append(float(old.up(c@measure)))
        excess.append(float(old.up(np.maximum(0,c-base)@measure)))
        plane.append(float(old.up(delta@measure)))
    c, _, delta = prices(L, np.inf)
    return (sum(a)+c*RESTORED, sum(excess)+max(0,c-base)*RESTORED,
            plane, float(old.up(delta*RESTORED)))


def exterior(d):
    r, z = d["rows"], d["z"]
    dt = r[:,1]-r[:,0]
    # Compute original actions before clipping the quadrature. Start both
    # clocks with the signed distance that is certainly contained in a true core.
    a = min(RADIUS, r[0,0]-old.ROOT[0]-SHIFT)
    b = min(RADIUS, old.ROOT[1]-r[-1,1]-SHIFT)
    if min(a,b)<=0:
        raise ValueError("interior gap at original table boundary")
    left = 2/3*np.sqrt(MU[0])*a**1.5 + np.r_[0.,np.cumsum((z*dt)[:-1])]
    right = 2/3*np.sqrt(MU[1])*b**1.5 + np.r_[np.cumsum((z*dt)[:0:-1])[::-1],0.]
    gap = old.M*np.minimum(left,right)*(1-1e-9)
    amp = old.up(np.minimum(d["amp"],np.pi/(2*gap)))
    lo = np.maximum(r[:,0], old.ROOT[0]+RADIUS-SHIFT-2e-14)
    hi = np.minimum(r[:,1], old.ROOT[1]-RADIUS+SHIFT+2e-14)
    dt = np.maximum(0,hi-lo)
    return dt, amp


def one_model(d, p, report, dt, amp):
    p = p.astype(float)
    if np.any(p[dt < d["dt"]-2e-15]):
        raise ValueError("comparison at an analytically removed face")
    prev, nxt = np.roll(p,1,axis=1), np.roll(p,-1,axis=1)
    c1,c2 = (prev+p)/2,(nxt+p)/2
    lo,hi = old.outward(np.minimum.reduce([p,c1,c2]),np.maximum.reduce([p,c1,c2]))
    height = np.max(d["eh"]*np.maximum(abs(lo),abs(hi)),axis=1)
    deriv = np.maximum(abs(p-prev),abs(nxt-p))*(256/(2*np.pi))
    rate = np.max(d["drift"]*deriv,axis=1)
    v = np.max(np.maximum(-lo,hi),axis=1)
    jump = np.max(abs(np.diff(p,axis=0)),axis=1)
    tlo,thi = old.outward(np.minimum(d["el"]*lo,d["eh"]*lo),
                           np.maximum(d["el"]*hi,d["eh"]*hi))
    initial = d["eh"]*np.maximum(d["hi"]-lo,hi-d["lo"])
    gap = np.maximum(d["caphi"]-tlo,thi-d["caplo"])
    gap += 2e-12*(np.maximum(-d["caplo"],d["caphi"])+np.maximum(-tlo,thi))+1e-78
    e = np.max(np.minimum(old.up(initial),old.up(gap)),axis=1)
    density = d["density"]
    stress = dt*np.max(d["el"]*(d["hi"]-d["lo"])/2,axis=1)
    worst = np.argsort(stress)[-12:][::-1]
    dist = d["distance"]
    bandEdges = np.array([0,.003,.012,.05,.15,.35,2])
    bands = {}
    for L in old.CUTOFFS:
        w = 6*L
        c, ampPair, delta = prices(L,amp)
        base = 2*1.153**2/w
        k0,kplus,parts,restored = core_prices(L,base)
        def bound(values,mass):
            direct = k0+np.sum(dt*c*values)
            with_mass = kplus+base*mass+np.sum(dt*np.maximum(0,c-base)*values)
            return float(old.up(min(direct,with_mass)))
        direct = bound(density,MASS)
        residual = bound(e,MASS+old.up(dt@height))
        h = float(old.up(np.max(c*v)/w))
        variation = (np.sum(dt*c*rate)+jump@np.maximum(c[1:],c[:-1])+
                     c[0]*v[0]+c[-1]*v[-1])/w
        envel = np.sum(dt*ampPair*height)
        inter = 3*np.sum(dt*c*c*density*v)/w
        normal = float(old.up((residual+variation+envel+inter)/(1-h))) if h<1 else None
        h4 = next(v for j,v in reversed([(355,3.712515e-8),(1024,1.907735e-8),
            (8192,8.410907e-9),(80000,6.365267e-9),(170000,6.132470e-9)]) if j<=L)
        choices = [("direct",float(old.up(direct+h4)))]
        if normal is not None:
            choices.append(("normal-form",float(old.up(normal+h4*(1+h)/(1-h)))))
        first = [(r["bands"][str(L)]["direct"],"direct",r["cut"],r["slack"])
                 for r in report["cases"]]
        first += [(r["bands"][str(L)]["normalForm"],"normal-form",r["cut"],r["slack"])
                  for r in report["cases"] if r["bands"][str(L)]["normalForm"] is not None]
        sections = []
        for a,b in zip(bandEdges[:-1],bandEdges[1:]):
            use = (dist>=a)&(dist<b)
            sections.append(float(old.up(np.sum(dt[use]*density[use]*delta[use]))))
        bands[L] = dict(regularDirect=direct,primitive=h,residual=residual,
            variation=float(old.up(variation)),envelope=float(old.up(envel)),
            interaction=float(old.up(inter)),normalForm=normal,originalBest=min(first),
            bestWithPure=min(choices,key=lambda x:x[1]),planeCore=parts,
            planeCoreRestored=restored,planeOuter=sections,
            planeComplete=float(old.up(sum(parts)+restored+sum(sections))))
    def finite(row):
        return [float(x) if np.isfinite(x) else None for x in row]
    return dict(bands=bands,diagnosticWidth=float(old.up(np.sum(stress))),
        worst=[dict(row=finite(d["diagnostics"][i]),clippedCost=float(stress[i]),
                    retainedWidth=float(dt[i])) for i in worst],shells=bandEdges.tolist())


def main(data, aligned, saved, dest):
    proof=old.one(saved,"temporal-normal-form.json")
    if old.sha(proof)!=REPORT:
        raise ValueError("different signed-model receipt")
    report=json.loads(proof.read_text())
    trial=old.one(saved,"material-normal-form-center.npz")
    if old.sha(trial)!=report["centerSHA256"]:
        raise ValueError("different signed model")
    d=old.inputs(data,aligned)
    with np.load(trial) as f:
        if not np.array_equal(f["rows"],d["rows"]):
            raise ValueError("different material cells")
        p=f["controls"]
    dt,amp=exterior(d)
    result=one_model(d,p,report,dt,amp)
    result.update(selected=report["selected8192"],centerSHA256=old.sha(trial),
        removedRows=int(np.count_nonzero(dt==0)),clippedRows=int(np.count_nonzero(
        (dt>0)&(dt<d["dt"]-2e-15))),retainedRows=int(np.count_nonzero(dt)))
    dest.mkdir(exist_ok=True,parents=True)
    target=dest/"disjoint-turning-and-body.json"
    target.write_text(json.dumps(result,indent=2)+"\n")
    print("DISJOINT_SUMMARY",json.dumps(dict(selected=result["selected"],
        removed=result["removedRows"],clipped=result["clippedRows"],center=result["centerSHA256"],
        width=result["diagnosticWidth"],worst=result["worst"][0],
        count=result["retainedRows"],sha256=old.sha(target))),flush=True)
    for L,b in result["bands"].items():
        print("DISJOINT_BAND",L,json.dumps(b),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    for name in ("data","aligned","saved","dest"):
        ap.add_argument(name,type=Path)
    a=ap.parse_args()
    main(a.data,a.aligned,a.saved,a.dest)
