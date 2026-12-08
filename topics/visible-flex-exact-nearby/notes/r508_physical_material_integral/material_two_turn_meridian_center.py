"""Compute the R611 passive turn response of the unshifted P6 reference form."""
import argparse
import hashlib
import io
import json
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import solve
from scipy.linalg.lapack import dsysv

from material_terminal_envelope_inertia import Arrow
from material_terminal_load_budget import radial_file
from material_terminal_moments import Bank
from material_terminal_phase_row import digest, only
from material_true_turn_ports import NODE_SHA, UNIT, legendre, row

ROOTS = {
    "south": (1216, "4.67141821484553", "4.67141821484572"),
    "north": (3159, "6.23092033107631", "6.23092033107965"),
}
CLOCK_SHA = "f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d"
N = 355


def inputs(path):
    rd = radial_file(only(path, "penalties.bin"))
    nodes = np.r_[rd[:, 0], rd[-1, 1]]
    out = io.BytesIO()
    np.save(out, nodes, allow_pickle=False)
    if nodes.shape != (4120,) or hashlib.sha256(out.getvalue()).hexdigest() != NODE_SHA:
        raise ValueError("different P6 mesh")
    data = path / "banks"
    banks = sorted(data.rglob("rows.bin"))
    low = sorted(path.rglob("spline-low-border-*/border.bin"))
    high = sorted(path.rglob("spline-high-border-0-*/border.bin"))
    high.extend(sorted(p for p in path.rglob("spline-border-*/border.bin")
                       if not p.parent.name.startswith("spline-border-0-")))
    clock = data / "ritz-clock.json"
    if (len(banks), len(low), len(high)) != (24, 24, 24) or digest(clock) != CLOCK_SHA:
        raise ValueError("incomplete signed coefficient bank, clock or exterior column")
    return nodes, Bank(banks, clock, data / "directional-head.json", None, low, high)


def compute_half(path, side, out):
    nodes, bank = inputs(path)
    cells = len(nodes)-1
    form = Arrow(N-1, 6, 0, lambda l, r: np.zeros(4),
                 complete=(nodes, np.zeros((cells, 3)), None))
    anchor = bank.head["grid"][bank.head["anchor"]]
    match, = np.flatnonzero(nodes == anchor)
    cell, lo, hi = ROOTS[side]
    lo, hi = Fraction(lo), Fraction(hi)
    trace = row(nodes, (lo, hi), Fraction(0))
    if trace["cell"] != cell or not ROOTS["south"][0] < match <= ROOTS["north"][0]:
        raise ValueError("turn or amplitude gauge is on the wrong meridian cell")
    left, right = map(Fraction.from_float, map(float, nodes[cell:cell+2]))
    u = ((lo+hi)/2-left)/(right-left)
    p = legendre(2*u-1)
    shapes = [1-u, u]+[(p[k]-p[k-2])/(2*k-1) for k in range(2, 7)]
    # Each trace coordinate reads orthonormal cosines from unnormalized FE coefficients.
    eye = np.diag(np.sqrt(form.weight))
    loads = {(cell, i): float(x)*eye for i, x in enumerate(shapes)}
    south = side == "south"
    order = range(match) if south else range(cells-1, match-1, -1)
    graph = np.diag((.225620999 if south else .143429934)*3*np.arange(N)*form.weight)
    physical = np.zeros((N, 2))
    gauge = np.zeros((N, 2))
    gauge[0, 0] = 1 if south else -1
    root = None
    cross = np.zeros((N+2, 2) if south else (2, N+2))
    factors = out.parent/"bk"
    factors.mkdir(parents=True, exist_ok=True)
    tri = np.tril_indices(N)
    chunks = []
    for step, i in enumerate(order):
        slot = step % 256
        if slot == 0:
            count = min(256, len(order)-step)
            lp = factors/f"lower-{step:04}.npy"
            pp = factors/f"ipiv-{step:04}.npy"
            lower = np.lib.format.open_memmap(lp, "w+", "<f8", (count,len(tri[0])))
            ipiv = np.lib.format.open_memmap(pp, "w+", "<i4", (count,N))

        form.physical_source = SimpleNamespace(body=loads, cols=N, scale=1.) if i == cell else None
        ll, lr, rr, fl, fr, inner = form.element(bank, nodes[i], nodes[i+1])
        if not south:
            ll, lr, rr, fl, fr = rr, lr.T, ll, fr, fl
        physical += fl[:, :2]
        if i == cell:
            root = fl[:, 2:].copy()
            if south:
                cross[2:, :2] += inner[2:, :2]
        pivot = graph+ll
        bk, piv, work, info = dsysv(pivot, np.column_stack((lr, physical if south else gauge)),
                                    lower=1, lwork=64*N)
        if info:
            raise ArithmeticError(f"LAPACK DSYSV at element {i}: {info}")
        lower[slot], ipiv[slot] = bk[tri], piv
        if slot+1 == count:
            del lower, ipiv
            chunks.append(dict(first=int(order[step-slot]), last=int(i), count=count,
                               sha256={v.name:digest(v) for v in (lp,pp)}))
        transfer, small = work[:, :N], work[:, N:]
        cross[:2, :2] -= gauge.T@small if south else small.T@physical
        if root is not None:
            if south:
                cross[2:, :2] -= root.T@small
            else:
                cross[:2, 2:] -= small.T@root
            root = -transfer.T@root
            if i == cell:
                root += fr[:, 2:]
        physical = fr[:, :2]-transfer.T@physical
        gauge = -transfer.T@gauge
        graph = rr-lr.T@transfer
        graph = (graph+graph.T)*.5
        if step % 400 == 0:
            print(side, step, i, flush=True)
    if root is None or not all(np.isfinite(x).all() for x in (graph, physical, gauge, root, cross)):
        raise ArithmeticError("incomplete meridian reduction")
    out.mkdir(parents=True, exist_ok=True)
    manifest = dict(side=side, meet=int(match), mesh=NODE_SHA, n=N, chunks=chunks,
        storage="scipy LAPACK DSYSV lower=1, numpy.tril_indices row order, raw signed IPIV",
        include="node pivots after five local bubbles; local seven-shape condensation uses signed bank")
    (factors/"manifest.json").write_text(json.dumps(manifest)+"\n")
    np.savez(out/"half.npz", graph=graph, physical=physical, gauge=gauge, root=root, cross=cross,
             meet=match, anchor=anchor, trace=json.dumps(trace), side=side, scale=UNIT)
    print(side, match, trace, digest(out/"half.npz"), flush=True)


def join(a, b, out):
    s, n = np.load(a), np.load(b)
    if (str(s["side"]), str(n["side"])) != ("south", "north") or s["meet"] != n["meet"] or s["anchor"] != n["anchor"]:
        raise ValueError("incompatible halves")
    graph = s["graph"]+n["graph"]
    physical = s["physical"]+n["physical"]
    gauge = s["gauge"]+n["gauge"]
    j = np.arange(N)
    gauge[:, 1] += (1-.43**2)*j*.43**np.maximum(0, j-1)
    local = np.zeros((N+2, N+2))
    local[:, :2] += s["cross"]
    local[:2, :] += n["cross"]
    total = np.block([[graph, physical], [gauge.T, local[:2, :2]]])
    rhs = np.block([[n["root"], np.zeros((N, 2))], [local[:2, 2:], np.eye(2)]])
    read = np.block([[s["root"].T, local[2:, :2]], [np.zeros((2,N)), np.eye(2)]])
    offset = np.zeros((N+2,N+2))
    offset[:N,:N] = -local[2:,2:]
    y = solve(total, rhs)
    normal = read@y+offset
    adjoint = solve(total.T, read.T).T@rhs+offset
    rel = np.max(abs(normal-adjoint))/(1+np.max(abs(normal)))
    defect = np.linalg.norm(total@y-rhs, np.inf)/(1+np.linalg.norm(total,np.inf)*np.linalg.norm(y,np.inf)+np.linalg.norm(rhs,np.inf))
    if not np.isfinite(rel+defect) or rel > 2e-6 or defect > 1e-11:
        raise ArithmeticError(f"normal and transpose readouts disagree: {rel=} {defect=}")
    center = normal
    singular = np.linalg.svd(center, compute_uv=False)
    out.mkdir(parents=True, exist_ok=True)
    np.save(out/"center.npy", center, allow_pickle=False)
    np.savez(out/"meet.npz", matrix=total, rhs=rhs, read=read, offset=offset)
    report = dict(reference="R497 signed P6 variational form with its diagonal reference cuts",
        inputs=["orthonormal northern turning-height dual", "polar centering", "Mobius amplitude"],
        outputs=["orthonormal southern turning height", "16 delta eta", "delta kappa"],
        roots={side:json.loads(str(v["trace"])) for side,v in (("south",s),("north",n))},
        traceScale=UNIT, unresolved="true coefficients, complete caps, continuum bubble and numerical errors",
        meet=int(s["meet"]), anchor=float(s["anchor"]), mesh=NODE_SHA, halves=[digest(a),digest(b)],
        agreement=float(rel), backward=float(defect), sigmaMin=float(singular[-1]), sigmaMax=float(singular[0]),
        files={name:digest(out/name) for name in ("center.npy","meet.npz")})
    (out/"summary.json").write_text(json.dumps(report)+"\n")
    print(json.dumps(report), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    subs = p.add_subparsers(required=True, dest="command")
    half = subs.add_parser("half")
    half.add_argument("inputs", type=Path)
    half.add_argument("side", choices=ROOTS)
    half.add_argument("out", type=Path)
    final = subs.add_parser("join")
    for name in ("south", "north", "out"):
        final.add_argument(name, type=Path)
    args = p.parse_args()
    if args.command == "half":
        compute_half(args.inputs, args.side, args.out)
    else:
        join(args.south, args.north, args.out)
