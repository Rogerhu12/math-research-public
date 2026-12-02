"""Bound the rotational discriminant and elliptic belts of the literal R434 metric."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib
import json
from pathlib import Path

import numpy as np

J = importlib.import_module("2026-12-02-2f975-fixed-r436-curved-circle-proof")
R, T, C, S = J.R, J.T, J.C, J.S
REFERENCES = {
    "53d": ("53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d",
            "275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5"),
    "e72": ("e72fdcf59f8ea586e27b8cbed8cbf57cc0aea26836d5ce28712d2248724f1dd6",
            "1bcb5c105dd2bca8376c30afb22f0f194cb9bd9685f2298555cfe05f7fd7a554"),
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--arc", type=int, default=8192)
    parser.add_argument("--angles", type=int, default=192)
    parser.add_argument("--cells", type=int, default=128)
    parser.add_argument("--depth", type=int, default=15)
    parser.add_argument("--target", choices=REFERENCES, default="53d")
    args = parser.parse_args()
    metric, archive = REFERENCES[args.target]
    if sha(args.reference) != archive:
        raise ValueError("foreign reference archive")
    arc = T.Arc(args.arc)
    C.exact_at(arc)
    ref = J.Local(args.reference, arc)
    if ref.sha != metric:
        raise ValueError("foreign coefficient tensor")
    n = args.angles
    if n % 6 or n <= 2 * max(4, len(ref.ks) + 1):
        raise ValueError("aliased invariant scalar average")
    table = R.table(n, ref.ks)
    cn, sn = R.trig(n, 3, True), R.trig(n, 3, False)
    root = S.F.Bound()
    lo, cut, hi = Q(1, 10), Q(101, 125), Q(1)
    edges = {lo + (hi - lo) * i / args.cells for i in range(args.cells + 1)}
    edges.update(q for a,b,_,_ in root.pieces for q in (a,b) if lo < q < hi)
    edges.add(cut)
    if lo < S.d < hi:
        edges.add(S.d)
    edges = sorted(edges)
    report = []
    for upper in (True, False):
        pending = [(l, r, 0) for l, r in zip(edges, edges[1:])]
        paid = elliptic = Q(0)
        visited = deepest = 0
        Wmin = Kmin = Emin = Gmin = float("inf")
        while pending:
            l, r, depth = pending.pop()
            sub = [(l, r)]
            visited += 1
            deepest = max(deepest, depth)
            ph = C.parts(root, sub, upper, False, r <= S.d)
            refjets = T.jets(ref.params(sub, ph, upper, False), table)
            V, U, A, M, H = J.jets(ph, refjets, cn, sn)
            mean = R.even_mean
            E, G = mean(S.norm2(V)), mean(S.norm2(U))
            Ev, Gv = 2 * mean(S.dot(V, A)), 2 * mean(S.dot(U, M))
            el, gl = float(np.min(E.l)), float(np.min(G.l))
            wmin = kmin = -float("inf")
            if min(el, gl) > 0:
                W = 1 - Gv.square() / (4 * E * G)
                wmin = float(np.min(W.l))
                if r <= cut:
                    Gvv = 2 * mean(S.norm2(M) - S.dot(A, H))
                    K = (Ev * Gv / E + Gv.square() / G - 2 * Gvv) / (4 * E * G)
                    kmin = float(np.min(K.l))
            if wmin > 0 and (r > cut or kmin > 0):
                paid += r - l
                Wmin, Emin, Gmin = min(Wmin, wmin), min(Emin, el), min(Gmin, gl)
                if r <= cut:
                    elliptic += r - l
                    Kmin = min(Kmin, kmin)
                continue
            if depth == args.depth:
                raise ArithmeticError(("unpaid", upper, str(l), str(r), wmin, kmin))
            mid = (l + r) / 2
            pending.extend(((l, mid, depth + 1), (mid, r, depth + 1)))
        if paid != Q(9, 10) or elliptic != Q(177, 250):
            raise ArithmeticError(("incomplete rational cover", paid, elliptic))
        row = dict(chart=0 if upper else 5, paid_W=str(paid), paid_K=str(elliptic),
                   E_lower=Emin, G_lower=Gmin, W_lower=Wmin, K_outer_lower=Kmin,
                   visited=visited, deepest=deepest)
        seam = [(hi, hi)]
        ph = C.parts(root, seam, upper, False, False)
        raw = T.jets(ref.params(seam, ph, upper, False), table)
        V, U, A, M, H = J.jets(ph, raw, cn, sn)
        E, G = R.even_mean(S.norm2(V)), R.even_mean(S.norm2(U))
        Ev, Gv = 2*R.even_mean(S.dot(V,A)), 2*R.even_mean(S.dot(U,M))
        Gvv = 2*R.even_mean(S.norm2(M)-S.dot(A,H))
        K = (Ev*Gv/E+Gv.square()/G-2*Gvv)/(4*E*G)
        fs = -Gv/(2*(E*G).sqrt())  # outward p=1-v
        box = lambda value: [float(np.min(value.l)), float(np.max(value.h))]
        row["equator"] = dict(f=box(G.sqrt()),fs_outward=box(fs),K=box(K))
        report.append(row)
        print(json.dumps(row), flush=True)
    result = dict(target=args.target, metric=ref.sha, reference_archive=sha(args.reference), source=sha(Path(__file__)),
                  arc=args.arc, angles=n, initial_cells=args.cells, full_v=[str(lo), str(hi)],
                  outer_v=[str(lo), str(cut)], charts=report)
    tmp = args.out.with_suffix(".tmp")
    tmp.write_text(json.dumps(result, allow_nan=False) + "\n")
    tmp.replace(args.out)


if __name__ == "__main__":
    main()
