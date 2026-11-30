"""Search genuine compactly supported displacement columns on the ascending crown."""
from fractions import Fraction
from itertools import combinations
from types import SimpleNamespace

import numpy as np


LEFT = Fraction(5, 8)
RIGHT = Fraction(15, 16)


def support_rows(fixed, spans, left=LEFT, right=RIGHT):
    knots = fixed.nested.knot_vector(spans)
    # Controls 0, 1, 2 and the last three are fixed at zero. Free row i is
    # global control i+3; its degree-five support is [knot[i+3],knot[i+9]].
    return np.asarray([i for i in range(spans - 1)
                       if left <= knots[i + 3] and knots[i + 9] <= right],
                      dtype=int)


def check_radial_zeros(model, rows, left, right, extra=()):
    radial = model["ops"][0]
    outside = np.ones(len(model["t"]),dtype=bool)
    for start,stop in ((left,right),*extra):
        outside &= (model["t"] <= float(start)) | (model["t"] >= float(stop))
    for derivative in radial:
        if np.any(derivative[outside][:, rows] != 0):
            raise ArithmeticError("The selected displacement has an active exterior jet")
    return int(outside.sum())


def tracked_support(spans, observations):
    if spans != 32:
        raise ValueError("The tracked physical windows use exactly ten of the 32 knot spans")
    gram = [o["gram_at"][0] for o in observations]
    curvature = [o["K_at"][0] for o in observations]
    def rank(pair):
        left, right = pair
        return (-sum(left < t < right for t in gram),
                -sum(not left < t < right for t in curvature),
                max(abs(float((left+right)/2)-t) for t in gram))
    return min(((Fraction(i,spans),Fraction(i+10,spans)) for i in range(1,spans-10)),
               key=rank)


def covering_supports(spans,observations):
    """Cover every current material observer maximum with the smallest useful window union."""
    single=tracked_support(spans,observations)
    gram=[o["gram_at"][0] for o in observations]
    curvature=[o["K_at"][0] for o in observations]
    if single[1]<=Fraction(15,16) and all(single[0]<v<single[1] for v in gram):
        return [single]
    options=[(Fraction(i,spans),Fraction(i+10,spans)) for i in range(1,spans-10)]
    protected=Fraction(15,16)
    # All new displacements vanish on the complete segment containing the
    # former 543a curvature failure, irrespective of observed point maxima.
    options=[(a,b) for a,b in options if b<=protected]
    for count in range(1,len(gram)+1):
        best=None
        for windows in combinations(options,count):
            centers=[[float((a+b)/2) for a,b in windows if a<v<b] for v in gram]
            if not all(centers):continue
            score=(sum(any(a<v<b for a,b in windows) for v in curvature),
                   max(min(abs(v-center) for center in group) for v,group in zip(gram,centers)))
            if best is None or score<best[0]:best=(score,windows)
        if best is not None:return list(best[1])
    return []



def interior_supports(fixed,models,jets,observations,spans,end=RIGHT):
    """Cover every near-maximal radial sample by several genuine quintic controls."""
    if end not in (RIGHT,Fraction(1)):raise ValueError("Unknown outer support in the physical position space")
    if spans not in (32,64):raise ValueError("Expected uniform 32- or 64-span controls")
    width=10 if spans==32 else 12
    sites=[]
    protected_near=[]
    for index,(model,field,observed) in enumerate(zip(models,jets,observations,strict=True)):
        by_radius=fixed.op(fixed.forms(model,field)).max(axis=1)
        if abs(by_radius.max()-observed["gram"])>2e-13:
            raise ArithmeticError("The material observer and support selector disagree")
        R=model["ops"][0][0]
        for j in np.flatnonzero(by_radius>=.997*by_radius.max()):
            t=model["t"][j]
            if t>=float(end):
                protected_near.append((index,float(t),float(by_radius[j])))
                continue
            sites.append((index,float(t),R[j]))
    meta=dict(actual_support_end=str(end),near_peak_fraction=.997,near_peak_rows=len(sites),
              protected_near_peaks=protected_near,criterion="three basis values >=1/32 and total basis mass >=0.75")
    if not sites or any(q["gram_at"][0]>=float(end) for q in observations):
        return [],dict(meta,reason="An observer maximum is fixed outside the active radial support")
    positions=np.array([t for _,t,_ in sites])
    basis=np.asarray([v for _,_,v in sites])
    opened=end==1
    available=basis!=0
    if opened:
        meta["criterion"]="all available clamped physical control values at each movable near-peak radius"
        immobile=[float(t) for t,row in zip(positions,available,strict=True) if not np.any(row)]
        if immobile:return [],dict(meta,unmovable_clamped_radii=immobile)
    options=[]
    for start in range(int(spans*end)-width+1):
        left,right=Fraction(start,spans),Fraction(start+width,spans)
        rows=support_rows(fixed,spans,left,right)
        controls=basis[:,rows]
        substantial=(controls>=1/32).sum(axis=1)
        mass=controls.sum(axis=1)
        if opened:
            included=np.zeros(basis.shape[1],dtype=bool)
            included[rows]=True
            good=~np.any(available[:,~included],axis=1)
        else:
            good=(substantial>=3)&(mass>=.75)
        if not good.any():continue
        mask=sum(1<<int(j) for j in np.flatnonzero(good))
        options.append((left,right,mask))
    required=(1<<len(sites))-1
    eligible=0
    for _,_,mask in options:eligible|=mask
    if eligible!=required:
        meta["uncovered_t"]=[float(t) for j,t in enumerate(positions) if not eligible>>j&1]
        return [],meta
    curv=[o["K_at"][0] for o in observations]
    if spans==64:
        # The closed cover is checked below. Prefer the largest number of yet
        # uncovered real samples, then keep the resulting interior positions central.
        remaining=required
        chosen=[]
        while remaining:
            def rank_window(item):
                a,b,mask=item
                active=remaining&mask
                indices=[j for j in range(len(sites)) if (active>>j)&1]
                dist=max((abs(positions[j]-float((a+b)/2)) for j in indices),default=2.)
                return (-active.bit_count(),dist,a)
            pick=min(options,key=rank_window)
            chosen.append(pick);remaining&=~pick[2]
        for item in reversed(chosen.copy()):
            union=0
            for other in chosen:
                if item!=other:union|=other[2]
            if union==required:chosen.remove(item)
        windows=[(a,b) for a,b,_ in chosen]
    else:
        best=None
        for count in range(1,len(options)+1):
            for bundle in combinations(options,count):
                covered=0
                for _,_,mask in bundle:covered|=mask
                if covered!=required:continue
                centers=np.asarray([float((a+b)/2) for a,b,_ in bundle])
                distance=np.min(np.abs(positions[:,None]-centers[None,:]),axis=1)
                score=(max(distance),sum(distance),sum(any(a<v<b for a,b,_ in bundle) for v in curv))
                if best is None or score<best[0]:best=(score,bundle)
            if best is not None:break
        windows=[(a,b) for a,b,_ in best[1]]
    rows=np.unique(np.concatenate([support_rows(fixed,spans,a,b) for a,b in windows]))
    controls=basis[:,rows]
    counts=(controls>=1/32).sum(axis=1)
    total=controls.sum(axis=1)
    if opened:
        missing=np.ones(basis.shape[1],dtype=bool)
        missing[rows]=False
        inadequate=bool(np.any(available[:,missing]))
        meta["minimum_available_controls"]=int(np.min(available.sum(axis=1)))
    else:
        inadequate=min(counts)<3 or min(total)<.75
    if inadequate or max(b for _,b in windows)>end:
        raise ArithmeticError("A selected window does not preserve the required physical leverage")
    meta.update(min_substantial_controls=int(min(counts)),minimum_retained_mass=float(min(total)),
                near_peak_range=[float(min(positions)),float(max(positions))],
                distinct_near_peak_radii=len(np.unique(positions)))
    return windows,meta

def directions(fixed, curvature, models, jets, observations, raw, jac, x, tracked=False):
    radial, angular = models[0]["ops"]
    spans = radial[0].shape[1] + 1
    channels = angular[0].shape[-1]
    modes, remainder = divmod(channels - 2, 3)
    if remainder or x.size != (spans - 1) * channels:
        raise ValueError("Unexpected clamped physical crown degrees of freedom")
    interior={}
    if tracked=="interior":
        windows,interior=interior_supports(fixed,models,jets,observations,spans)
    elif tracked=="cover":
        windows=covering_supports(spans,observations)
    else:
        windows=[tracked_support(spans,observations) if tracked else (LEFT,RIGHT)]
    if not windows:return [],dict(support_windows=[],**interior)
    left,right=windows[0]
    rows=np.unique(np.concatenate([support_rows(fixed,spans,a,b) for a,b in windows]))
    exterior_samples=[check_radial_zeros(model,rows,left,right,windows[1:]) for model in models]
    receipt = dict(support=[str(left),str(right)],support_windows=[[str(a),str(b)] for a,b in windows],
                   full_physical_columns=len(rows)*channels, radial_rows=rows.tolist(),
                   exterior_radial_samples=exterior_samples,
                   Gram_hot_t=[o["gram_at"][0] for o in observations],
                   K_hot_t=[o["K_at"][0] for o in observations],
                   K_hotspots_outside=sum(not any(a<o["K_at"][0]<b for a,b in windows)
                                          for o in observations))
    receipt.update(interior)
    if not len(rows) or any(not any(a<o["gram_at"][0]<b for a,b in windows)
                            for o in observations):
        return [], receipt
    peak = max(o["gram"] for o in observations)
    factors=None
    if tracked in ("cover","interior"):
        lengths=[m["active_Gram_count"] for m in models]
        scales=[peak/o["gram"] for o in observations]
        if sum(lengths)!=len(raw):raise ArithmeticError("The four Gram-Jacobian packs have changed")
        factors=np.repeat(scales,lengths)
        receipt["observer_scales"]=scales
    scaled=raw if factors is None else raw*factors[:,None]
    out = []
    for limit in sorted({min(6, modes), modes}):
        count = 3 * limit + 2
        active = (channels * rows[:, None] + np.arange(count)).ravel()
        J = jac[:, :, active]
        if factors is not None:J=J*factors[:,None,None]
        local = []
        for m, original in zip(models, jets):
            R, A = m["ops"]
            local.append(dict(m, ops=([r[:, rows] for r in R], [a[:, :, :count] for a in A]),
                              original_jets=original))
        # All nonlinear baseline jets are evaluated from the parent with every
        # mode; only the tangent columns use the smaller control array.
        parent = SimpleNamespace(physical=lambda m, _: m["original_jets"])
        candidates, _ = curvature.directions(parent, local, np.zeros(len(active)),
                                              observations, scaled, J, True)
        candidates.append(("spectral", fixed.exchange(scaled, J, peak)))
        candidates.append(("rms22", fixed.propose(scaled, J, peak, 22)))
        for name, small in candidates:
            if small is None:
                continue
            full = np.zeros_like(x)
            full[active] = small
            out.append((f"support-{spans}-{limit}-{name}", full))
    return out, receipt
