"""Joint Fourier kernels of causal opposite-foot insertions on the measured R607 body."""
import argparse
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np
from numba import njit
import r617_material_temporal_normal_form as tm


# Exact binary s faces, strictly inside every original material ray.
START = 1 / 16
STOP = 5 / 8
NS, NU, NPART = 144, 128, 8
BANDS = ((0, 74999), (75000, None))
READ = ((0, 0), (355, 355), (355, 75000), (75000, 355),
        (75000, 75000), (75001, 75000))
OMEGA_MAX = 4.59
TWO_PI = 2 * math.pi


def upper(value):
    return np.nextafter(np.asarray(value) * (1 + 5e-10) + 1e-80, np.inf)


@njit
def raster(lower, higher, up, um, offset, nrows, lows, highs):
    du = TWO_PI / NU
    ds = (STOP - START) / NS
    for i in range(up.shape[0]):
        group = min(NPART - 1, ((i + offset) * NPART) // nrows)
        for j in range(up.shape[1]):
            p, m = up[i, j], um[i, j]
            eps = 2e-10 * (1 + max(abs(p[0]), abs(p[1]), abs(m[0]), abs(m[1])))
            a = (p[0] - m[1]) / 6 - eps
            b = (p[1] - m[0]) / 6 + eps
            if b < START or a > STOP:
                continue
            li = max(0, int(math.floor((a - START) / ds - 1e-10)))
            ri = min(NS - 1, int(math.floor((b - START) / ds + 1e-10)))
            for foot in range(2):
                q = p if foot == 0 else m
                x0 = int(math.floor((q[0] - eps) / du - 1e-10))
                x1 = int(math.floor((q[1] + eps) / du + 1e-10))
                if x1 - x0 >= NU:
                    x0, x1 = 0, NU - 1
                for ia in range(x0, x1 + 1):
                    z = ia % NU
                    for it in range(li, ri + 1):
                        lows[group, foot, it, z] = min(
                            lows[group, foot, it, z], lower[i, j])
                        highs[group, foot, it, z] = max(
                            highs[group, foot, it, z], higher[i, j])


def cumulative(lo, hi):
    present = np.isfinite(lo)
    if not np.all(np.any(present, axis=0)):
        raise ValueError("uncovered joint optical rectangle")
    centers, radii, bridge_radius, bridge_magnitude = [], [], [], []
    for k in range(1, NPART + 1):
        l = lo[:k].min(axis=0)
        h = hi[:k].max(axis=0)
        late = present[k:].any(axis=0)
        l = np.where(late, np.minimum(l, 0.), l)
        h = np.where(late, np.maximum(h, 0.), h)
        if not np.all(np.isfinite(l) & np.isfinite(h) & (l <= h)):
            raise ValueError("invalid causal interval")
        mid = .5*l + .5*h
        previous = centers[-1] if centers else np.zeros_like(mid)
        possible_zero = present[k-1:].any(axis=0)
        bridge_lo = np.where(possible_zero, np.minimum(l, 0.), l)
        bridge_hi = np.where(possible_zero, np.maximum(h, 0.), h)
        magnitude = np.maximum(abs(previous), abs(mid))
        bound = np.maximum(bridge_hi-np.minimum(previous,mid), np.maximum(previous,mid)-bridge_lo)
        bridge_radius.append(upper(bound+1e-14*(magnitude+np.maximum(abs(bridge_lo),abs(bridge_hi)))))
        bridge_magnitude.append(magnitude)
        centers.append(mid)
        radii.append(upper(np.maximum(h-mid, mid-l) + 1e-14*np.maximum(abs(l),abs(h))))
    return tuple(np.asarray(a) for a in (centers,radii,bridge_radius,bridge_magnitude))


def amp(j, a, b):
    # sin(Omega*s) >= 2 Omega min(s,S-s)/pi, S>.685, Omega>4.5.
    k = 2 * 4.5 * min(a, .685-b) / 3.14160
    if k <= 0:
        raise ValueError("Jost test not separated from both roots")
    denominator = 1 + 3*j/OMEGA_MAX
    variation = .34*OMEGA_MAX*(b-a)/(denominator*k*k)
    return 1 + (5/36)/denominator + variation, .157/(denominator*k) + variation


def hs(rows, step):
    # Normalized torus, ds, and the exact 6 Jacobian. Using pi < 3.14160.
    return float(upper(math.sqrt(3.14160/3 * step * np.sum(rows**2) / NU)))


def center_norm(c, a, b):
    """Bound the represented plane-center matrix on the entire two bands."""
    ds=(STOP-START)/NS
    full=hs(c,ds)
    jumps=np.vstack([c[:1],np.diff(c,axis=0),-c[-1:]])
    tv_time=float(upper(np.sum(np.sqrt(np.sum(jumps*jumps,axis=1)/NU))))
    if b[0]>=2:
        full=min(full, float(upper((tv_time/6)*math.sqrt(2/(b[0]-1)))))
    if b[1] is not None and a[0]>b[1]:
        indices=np.arange(b[1]+1,dtype=float)
        dist=a[0]-indices
        tv_angle=float(upper(np.sum(abs(c-np.roll(c,1,axis=1)))))
        mins=np.full_like(indices,ds)
        mins[1:]=np.minimum(ds,1/(3*indices[1:]))
        v=tv_angle*mins/6.28318
        # All signed m in the output band, and both signs of each nonzero n.
        sq=2*v*v*(1/(dist*dist)+1/dist)
        full=min(full,float(upper(math.sqrt(sq[0]+2*np.sum(sq[1:])))))
    return full


def certificate(c, r, m, n):
    step = (STOP-START)/NS
    best = (float("inf"), 0)
    for parts in (1, 2, 4, 8, 16):
        total = 0.
        for p in range(parts):
            l, h = NS*p//parts, NS*(p+1)//parts
            am, em = amp(m,START+l*step,START+h*step)
            an, en = amp(n,START+l*step,START+h*step)
            # Two ways to telescope A_m* C A_n - C.
            e = min(em*an + en, en*am + em)
            total += am*an*hs(r[l:h],step) + e*hs(c[l:h],step)
        best = min(best,(float(upper(total)),parts))
    return {"rawHS":best[0],"pieces":best[1]}


def enclosure(z):
    # Outward enclose real/imag endpoints of the interval elementary operations on the axes.
    middle = []
    size = 0.
    for q in (z.real, z.imag):
        a, b = np.nextafter(float(q.a), -np.inf), np.nextafter(float(q.b), np.inf)
        h = a/2 + b/2
        middle.append(h)
        size += max(b-h,h-a)
    return complex(*middle), float(upper(size))


def axis(faces, frequency, angular):
    iv = mp.iv
    physical = [iv.mpf(v) for v in faces]
    if angular:
        physical = [iv.pi*v for v in physical]
    vals, errs = [], []
    for a,b in zip(physical,physical[1:]):
        val = (iv.exp(iv.j*frequency*b)-iv.exp(iv.j*frequency*a))/(iv.j*frequency) if frequency else b-a
        if angular:
            val /= 2*iv.pi
        x, e = enclosure(val)
        vals.append(x);errs.append(e)
    return np.array(vals),np.asarray(errs)


def samples(centers, radii):
    mp.iv.dps = 40
    ds=(STOP-START)/NS
    us=[2*i/NU for i in range(NU+1)]
    ss=[START+ds*i for i in range(NS+1)]
    out=[]
    for m,n in READ:
        u, eu=axis(us,n-m,True)
        for g in range(2):
            # v=u-6s on foot zero; v=u+6s on foot one.
            s, es=axis(ss,(-6 if g==0 else 6)*n,False)
            for k in range(NPART):
                c,r=centers[k,g],radii[k,g]
                z=(s@c)@u
                # Dot products are in binary64; the positive absolute products
                # dominate real/complex BLAS terms with at most NS+NU summands.
                nominal = (abs(s)@abs(c))@abs(u)
                rnd = 2e-10*(nominal + (es@abs(c))@(abs(u)+eu)
                             + (abs(s)@abs(c))@eu)+1e-75
                rnd += (es@abs(c))@(abs(u)+eu) + (abs(s)@abs(c))@eu
                # Uniform per-cell radius is integrated absolutely. No
                # cancellation across one cell is asserted for its unknown error.
                phys=float(upper(ds*r.sum()/NU))
                # For this scalar element the pointwise amplitude difference needs
                # no derivative. Use the smaller global uniform bound.
                ksin=2*4.5*min(START,.685-STOP)/3.14160
                da=.157/((1+3*abs(m)/OMEGA_MAX)*ksin)
                db=.157/((1+3*abs(n)/OMEGA_MAX)*ksin)
                ba=1+(5/36)/(1+3*abs(m)/OMEGA_MAX)
                bb=1+(5/36)/(1+3*abs(n)/OMEGA_MAX)
                body=float(upper(ba*bb*phys+min(da*bb+db,db*ba+da)*ds*np.sum(abs(c))/NU))
                out.append({"foot":g,"prefix":k+1,"m":m,"n":n,"plane":[z.real,z.imag],
                            "arithmetic":float(upper(rnd)),"physicalJostRadius":body})
    return out


def main(data, aligned, output):
    d=tm.inputs(data,aligned)
    rows=d["rows"]
    if len(rows)!=18545 or np.any(rows[:-1,1]!=rows[1:,0]):
        raise ValueError("different material domain")
    shape=(NPART,2,NS,NU)
    lo = np.full(shape,np.inf)
    hi = np.full(shape,-np.inf)
    offset=0
    for part in range(16):
        with np.load(tm.one(data,f"r607-signed-material-{part:02d}.npz")) as f:
            labels=f["physical"][:,8:10].astype(float)
            seg=slice(offset,offset+len(labels))
            if not np.array_equal(f["rows"][:,:3],rows[seg]):
                raise ValueError("label order not aligned with potential")
            raster(d["lo"][seg], d["hi"][seg], labels[:,0], labels[:,1],
                   offset,len(rows),lo,hi)
        offset += len(labels)
    if offset!=len(rows):
        raise ValueError("some material rows were skipped")
    c,r,br,bm=cumulative(lo,hi)
    output.mkdir(parents=True,exist_ok=True)
    path=output/"two-foot-cumulative-body-kernels.npz"
    # The angular bins are in u_foot and the radial bins in the actual optical s.
    cuts=[rows[(k*len(rows)+NPART-1)//NPART-1,1] for k in range(1,NPART+1)]
    np.savez_compressed(path,centers=c,radius=r,bridgeRadius=br,materialEnds=cuts,
                        opticalFaces=np.linspace(START,STOP,NS+1))
    pairs=[]
    for g in range(2):
        for k in range(NPART):
            for a in BANDS:
                for b in BANDS:
                    p=certificate(c[k,g],r[k,g],a[0],b[0])
                    bridge=certificate(bm[k,g],br[k,g],a[0],b[0])
                    pairs.append({"foot":g,"prefix":k+1,"outBand":a,"inBand":b,
                                  "allMaterialTimesInCell":bridge,"planeCenterNorm":center_norm(c[k,g],a,b),**p})
    result={"scope":"opposite-foot regular first insertion on 1/16 <= s <= 5/8; true material prefixes, plane center, unweighted W factors removed","member":tm.sha(path),"signedRows":samples(c,r),
            "counts":{"rows":len(rows),"sectors":256,"prefixes":NPART,"oppositeFootModels":2},
            "prefixTimes":cuts,"bands":pairs,"joinedTimeAndAngleJacobian":"pi/3"}
    report=output/"two-foot-cumulative-body-report.json"
    report.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print("R634_CAUSAL_BODY_RESULT", json.dumps({"npz":tm.sha(path),"json":tm.sha(report),
          "fourFinalPerFoot":[x for x in pairs if x["prefix"]==NPART],
          "finalRows":[x for x in result["signedRows"] if x["prefix"]==NPART]},allow_nan=False), flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    for key in ("data","aligned","output"):
        parser.add_argument(key,type=Path)
    args=parser.parse_args()
    main(args.data,args.aligned,args.output)
