"""Integrated time variation of the signed P6/quintic perturbation at R607."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from r508_material_scalar import Ball
from r602_c2_meridian_frames import (bernstein, coefficients, derivative, digest,
                                     endpoint_jets, field_parts, original_power)
from r607_negative_gauss_time import one

S0, S1 = map(F, ("4.67141821484553", "4.67141821484572"))
N0, N1 = map(F, ("6.23092033107631", "6.23092033107965"))
# Bernstein control factors of the positive parameter envelope, not angular coordinates.
RADII = (0., .0027, .0054)
SLEEVES = {"band":(S0,N1)}
for side in ("south","north"):
    for width in (".00015",".0008",".006",".0625"):
        SLEEVES[side+width] = (S0,S1+F(width)) if side=="south" else (N0-F(width),N1)
GUARD = 1.00000002


def root_integral(l, r, lo, hi):
    """Maximal positive-side integral of (t-root)^-1/2 and its pointwise supremum."""
    w = min(hi,max(lo,l))
    if r <= w:
        return 0., 0.
    h = r-max(l,w)
    price = 2*float(h)/(np.sqrt(float(r-w))+np.sqrt(float(max(l-w,0))))
    mx = 1/np.sqrt(float(l-hi)) if l>hi else np.inf
    return GUARD*price, GUARD*mx


def add(total, t0, t1, variation, rate, support=None):
    # rate is per unit material time. variation is on the complete mother piece.
    a,b = support if support is not None else (t0,t1)
    for key,(lo,hi) in SLEEVES.items():
        l,r = max(lo,a),min(hi,b)
        if l>=r:
            continue
        h = float(r-l)*GUARD
        out = [np.minimum(variation,rate*h)]
        for pieces in ((l,r,S0,S1),(-r,-l,-N1,-N0)):
            integ,mx = root_integral(*pieces)
            v = rate*integ
            if np.isfinite(mx):
                v = np.minimum(v,variation*mx)
            out.append(v)
        total[key] += np.stack(out)*GUARD + 1e-145


def envelopes(q, h, weight):
    """q[:] are Bernstein coefficients of the second radial derivative."""
    differences = (q.at(slice(1,None))-q.at(slice(None,-1))).mag()
    # Each temporal difference is an actual signed modal Fourier sum, bounded at
    # the three control vertices of the common parameter interval.
    dif = np.einsum("kjc,rpj->krpc",differences,weight,optimize=True)*GUARD
    cost = np.max(dif.sum(axis=0),axis=-1)*GUARD
    rate = np.max(dif,axis=(0,3))*len(dif)/float(h)*GUARD
    size = np.max(np.einsum("kjc,rpj->krpc",q.mag(),weight,optimize=True),axis=(0,3))*GUARD
    # sup|partial_theta^p q| integrated along time, retained for material drift.
    return np.stack((cost,size*float(h)))*GUARD,np.stack((rate,size))*GUARD


def measure(root):
    sc=one(root,"short-collars.json")
    nr=json.loads(sc.read_text())
    trial=one(root/"target","selected-first.npy").parent
    info=json.loads((trial/"summary.json").read_text())
    def checked(path,sha):
        if digest(path)!=sha:
            raise ValueError(f"input changed: {path}")
        return np.load(path,mmap_mode="r",allow_pickle=False)
    n=checked(one(root/"trial","nodes.npy"),"83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff")
    v=checked(one(root/"trial","values.npy"),nr["referenceTrace"])
    pt,at=[checked(trial/f,info["files"][f]) for f in ("selected-first.npy","selected-second.npy")]
    power=checked(sc.parent/"collar-powers.npy",nr["files"]["collar-powers.npy"])
    nn=3*np.arange(355)
    # These dyadic-enlarged positive ratios exceed exp(.0027), exp(.0054).
    spectral=np.array([1.,1.00271,1.00542])[:,None]**(nn[None,:]/3)
    weight=spectral[:,None,:]*np.stack((0*nn+1,nn,nn**2))[None,:,:]*GUARD
    def empty():
        # time kernel, radial variation or absolute mass, strip, theta order
        return {key:np.zeros((3,2,3,3)) for key in SLEEVES}
    sums={name:empty() for name in ("regular-P6","short-Hermite","low-quintic")}
    bags=field_parts(root/"interiors")
    if [[a,t["end"],t["interiorSha256"]] for a,_,t in bags]!=info["interiors"] or nr["referenceTrace"]!=info["traceSHA"]:
        raise ValueError("different P6 solution")
    for first,folder,meta in bags:
        raw=checked(folder/"interiors.npy",meta["interiorSha256"])
        for i in range(first,meta["end"]):
            l,r=map(F.from_float,map(float,n[i:i+2]))
            if r<S0 or l>N1:
                continue
            h=r-l; hh=Ball(float(n[i+1]))-float(n[i])
            z=Ball(coefficients(v,i,raw,first))
            q=bernstein(derivative(derivative(original_power(z))))/(hh*hh)
            add(sums["regular-P6"],l,r,*envelopes(q,h,weight))
            pl,pr,al,ar=endpoint_jets(z,hh)
            for j,(p,a) in enumerate(((pl,al),(pr,ar))):
                exp=int(power[i,j]);dl=h/2**exp
                scale=hh/2**exp
                first_gap=(Ball(pt[i+j])-p)/scale * (1 if j==0 else -1)
                second_gap=Ball(at[i+j])-a
                ca=[0,1,0,-6,8,-3]; cb=[0,0,.5,-1.5,1.5,-.5]
                # In inward unit distance, second derivative is A'' dp/dl+B'' da.
                poly=[first_gap*ca[k]+second_gap*cb[k] for k in range(2,6)]
                q=bernstein([c*((k+1)*(k+2)) for k,c in enumerate(poly)])
                a0,b0=(l,l+dl) if j==0 else (r-dl,r)
                add(sums["short-Hermite"],a0,b0,*envelopes(q,dl,weight))
    f=one(root,"explicit-control-jet-rows.npz")
    if digest(f)!="a3989245b769e7c4d2fa537f6a2fcfb6c28526f39583490d576ff8c647e89ecd":
        raise ValueError("different quintic field")
    with np.load(f) as low:
        g=low["grid"]; table=low["upper"][:,:,:,1]
        assert np.array_equal(low["widths"],[0.,.0009,.00225,.005])
        assert tuple(low["orders"][7])==(2,0)
    for i in np.flatnonzero((g[:-1]<float(N1)+1e-12)&(g[1:]>float(S0)-1e-12)):
        l,r=map(F.from_float,map(float,g[i:i+2]));h=float(r-l)
        # The stored values are angular Wiener majorants. A further angular
        # derivative costs at most 138. On the cell q is cubic. Markov gives
        # 18||q||/h while integrating the Bernstein derivative inequality gives
        # pi*3||q||, including arbitrary angular evaluation at each time.
        size=table[i,[0,1,2],7,None]*np.array([1.,138.,138.**2])[None,:]*GUARD
        add(sums["low-quintic"],l,r,np.stack((9.425*size,h*size))*GUARD,
            np.stack((18*size/h,size))*GUARD)
    results={k:{label:(data*GUARD+1e-130).tolist() for label,data in val.items()} for k,val in sums.items()}
    path=root/"physical-acceleration-TV.json"
    path.write_text(json.dumps(dict(axis=["time weight (1,S,N)","variation or mass",
        "angular X strip (0,.0027,.0054)","physical theta order (0,1,2)"],data=results))+"\n")
    print("R607_RADIAL_TV",json.dumps({k:v["band"] for k,v in results.items()}),digest(path),flush=True)


if __name__=="__main__":
    measure(Path(sys.argv[1]))
