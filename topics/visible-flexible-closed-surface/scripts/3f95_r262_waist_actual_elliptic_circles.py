"""Interval test for positive intrinsic curvature and opposite endpoint bending on the R395 flat annuli.

The physical and reference coefficient archives are independent. The phase action
is the original R395 travelling registration. This program reports selected
rational material circles. It does not extrapolate those tests to other radii.
"""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

source = Path(__file__).with_name("3f95_short_waist_correlated_radial.py")
spec = importlib.util.spec_from_file_location("waist_radial", source)
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
T, S, I = C.T, C.S, C.I


def identity(path, arc):
    if path is None:
        return None, {"coeff": "R395-zero", "archive": None}
    field = T.Coeff(path, arc)
    C.exact_at(field.arc)
    alpha = np.load(path)
    coef = alpha["c"].reshape(field.n + field.mult - 2, 2 * len(field.ks) + 1, 3)
    m = len(field.ks)
    if np.any(coef[:, :m + 1, 1]) or np.any(coef[:, m + 1:, :][:, :, [0, 2]]):
        raise ValueError("the reference or field does not have the registered reflection parity")
    return field, {"coeff": field.sha, "archive": hashlib.sha256(path.read_bytes()).hexdigest()}


def shape(parameters, phi, field, table, sites, upper):
    r, rv, rvv, _, zv, zvv, b, bv, bvv, h, hv, hvv = parameters
    c, s = phi
    ep = S.rat(S.eps)
    e = r + 0 * c
    p = (
        (rv - 3 * ep * bv * c, ep * bv * s, zv + ep * hv * c),
        (8 * ep * b * s, e, -3 * ep * h * s),
        (rvv - 3 * ep * bvv * c, ep * bvv * s, zvv + ep * hvv * c),
        (8 * ep * bv * s, rv + 0 * c, -3 * ep * hv * s),
        (24 * ep * b * c - r, 8 * ep * b * s, -9 * ep * h * c),
    )
    if field is None:
        return p
    ds = T.jets(field.params(sites, parameters, upper, True), table)[1:]
    return [tuple(x + y for x, y in zip(a, d, strict=True)) for a, d in zip(p, ds, strict=True)]


def gauss(jets):
    v, u, a, b, c = jets
    dot = lambda p, q: C.mean(S.dot(p, q))
    e, g, f = dot(v, v), dot(u, u), dot(v, u)
    det = e * g - f.square()
    if np.any(det.l <= 0):
        raise ValueError("reference rank enclosure")
    def normal(p, q):
        pv, pu, qv, qu = dot(p, v), dot(p, u), dot(q, v), dot(q, u)
        return dot(p, q) - (g * pv * qv - f * (pv * qu + pu * qv) + e * pu * qu) / det
    return (normal(a, c) - normal(b, b)) / det


def proof(field_path=None, reference_path=None, samples=256, angles=384, arc=32768):
    actual, aid = identity(field_path, arc)
    ref, rid = identity(reference_path, arc)
    max_k = max([4] + [int(np.max(a.ks)) for a in (actual, ref) if a is not None])
    if angles % 6 or angles <= 2 * (max_k + 2) or samples < 1:
        raise ValueError("use a sixfold angular count above twice the complete Fourier degree")
    tab = lambda a: C.table(angles, a.ks) if a is not None else None
    ta, tr = tab(actual), tab(ref)
    phi = C.trig(angles, 3, True), C.trig(angles, 3, False)
    coords = sorted({Q(i, samples) for i in range(1, samples)} | {Q(31, 100)})
    best = None
    passed = 0
    peak = -float("inf")
    for upper in (True, False):
        for i in range(0, len(coords), 8):
            sites = [(v, v) for v in coords[i:i + 8]]
            # The flat branch of the original chart is explicit and does not call the shooting enclosure.
            part = C.parts(None, sites, upper, True, False)
            ref_jets = shape(part, phi, ref, tr, sites, upper)
            curvature = gauss(ref_jets)
            jets = ref_jets if aid == rid else shape(part, phi, actual, ta, sites, upper)
            v, u, a, _, _ = jets
            n = S.cross(v, u)
            len2 = S.norm2(n)
            if np.any(len2.l <= 0):
                raise ValueError("actual rank enclosure")
            ii = S.dot(a, n) / len2.sqrt()
            # Compare with v=v same material at terminal time, whose spatial jet is a proper
            # rotation of the original angular jet at u-pi/3.
            left = np.roll(ii.l, angles // 6, axis=1)
            right = np.roll(ii.h, angles // 6, axis=1)
            margin = np.maximum(np.minimum(ii.l, -right), np.minimum(-ii.h, left))
            peak = max(peak, float(np.max(curvature.l)))
            for j, (x, _) in enumerate(sites):
                score = np.minimum(float(curvature.l[j, 0]), margin[j])
                k = int(np.argmax(score))
                if score[k] <= 0:
                    continue
                passed += 1
                if best is None or float(score[k]) > best["score"]:
                    best = dict(score=float(score[k]), upper=upper, flat_v=str(x), angle_index=k,
                                K=[float(curvature.l[j, 0]), float(curvature.h[j, 0])],
                                initial_IIvv=[float(ii.l[j,k]),float(ii.h[j,k])],
                                final_IIvv=[float(left[j,k]),float(right[j,k])])
    if field_path is None and reference_path is None and (best is None or peak < .00283):
        raise ArithmeticError("R395 rational fixture failed")
    return {"reference": rid, "actual": aid, "radii_per_annulus": len(coords), "angle_count": angles,
            "radial_orientation": "v=(r-1.02)/.10", "elliptic_opposite_circles": passed,
            "maximum_directed_K_lower": peak, "witness": best,
            "source": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--field", type=Path)
    parser.add_argument("--reference", type=Path)
    parser.add_argument("--angles", type=int, default=384)
    parser.add_argument("--radii", type=int, default=256)
    parser.add_argument("--arc", type=int, default=32768)
    args = parser.parse_args()
    print(json.dumps(proof(args.field, args.reference, args.radii, args.angles, args.arc)), flush=True)
