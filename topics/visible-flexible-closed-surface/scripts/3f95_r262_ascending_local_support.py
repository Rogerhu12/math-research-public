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
    if all(single[0]<v<single[1] for v in gram):
        return [single]
    options=[(Fraction(i,spans),Fraction(i+10,spans)) for i in range(1,spans-10)]
    protected=(Fraction(15,16),Fraction(1))
    # All new displacements vanish on the complete segment containing the
    # former 543a curvature failure, irrespective of observed point maxima.
    options=[(a,b) for a,b in options if b<=protected[0]]
    for count in range(2,len(gram)+1):
        best=None
        for windows in combinations(options,count):
            centers=[[float((a+b)/2) for a,b in windows if a<v<b] for v in gram]
            if not all(centers):continue
            score=(sum(any(a<v<b for a,b in windows) for v in curvature),
                   max(min(abs(v-center) for center in group) for v,group in zip(gram,centers)))
            if best is None or score<best[0]:best=(score,windows)
        if best is not None:return list(best[1])
    return []


def directions(fixed, curvature, models, jets, observations, raw, jac, x, tracked=False):
    radial, angular = models[0]["ops"]
    spans = radial[0].shape[1] + 1
    channels = angular[0].shape[-1]
    modes, remainder = divmod(channels - 2, 3)
    if remainder or x.size != (spans - 1) * channels:
        raise ValueError("Unexpected clamped physical crown degrees of freedom")
    if tracked=="cover":
        windows=covering_supports(spans,observations)
        if windows and any(b>Fraction(15,16) for a,b in windows):
            # A single window may have been chosen before the hard right guard.
            restricted=[(Fraction(i,spans),Fraction(i+10,spans)) for i in range(1,spans-10)
                        if Fraction(i+10,spans)<=Fraction(15,16)]
            hot=[o["gram_at"][0] for o in observations]
            valid=[w for w in restricted if all(w[0]<v<w[1] for v in hot)]
            windows=[min(valid,key=lambda w:max(abs(float(sum(w)/2)-v) for v in hot))] if valid else []
    else:
        windows=[tracked_support(spans,observations) if tracked else (LEFT,RIGHT)]
    if not windows:return [],dict(support_windows=[],reason="No guarded coverage of all four physical maxima")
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
    if not len(rows) or any(not any(a<o["gram_at"][0]<b for a,b in windows)
                            for o in observations):
        return [], receipt
    peak = max(o["gram"] for o in observations)
    factors=np.ones(len(raw))
    if tracked=="cover":
        lengths=[m["active_Gram_count"] for m in models]
        scales=[peak/o["gram"] for o in observations]
        if sum(lengths)!=len(raw):raise ArithmeticError("The four Gram-Jacobian packs have changed")
        factors=np.repeat(scales,lengths)
        receipt["observer_scales"]=scales
    scaled=raw*factors[:,None]
    out = []
    for limit in sorted({min(6, modes), modes}):
        count = 3 * limit + 2
        active = (channels * rows[:, None] + np.arange(count)).ravel()
        J = jac[:, :, active]*factors[:,None,None]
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
