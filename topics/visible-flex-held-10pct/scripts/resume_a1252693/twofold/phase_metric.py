"""Read the complete Cartesian shoulder operator error, including the exact center.

Time samples hold the material labels fixed. Translating a uniform physical
angle by a time sample generally changes every computational Fourier angle.
"""
import argparse
from functools import partial
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import numpy as np

SCRIPTS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(SCRIPTS / "geometry_605683e0_cone/soft_turns"))
from audit import read_field
from cartesian_tensor_prefix import CartesianTensor, chart_jets
from smallcut_c2_representative import SharedJetQuintic
from smallcut_center_lift import CenterLift
from solve import digest, write
from physical_port import install


def restore(source, packet, path):
    if json.loads((packet / "summary.json").read_text())["modes"] > 24:
        install(packet.parent / "regular-port-48.json")
    meta, obj, flow, sol = read_field(source, packet)
    obj.initial(sol.p)
    binding = path.parent / "tensor-binding.json"
    receipt = json.loads((binding if binding.is_file() else path.parent / "representation.json").read_text())
    assert (receipt["tensor_sha256"], receipt["source_raw_sha256"]) == (digest(path), meta["raw_sha256"])
    assert receipt["source_physical_sha256"] == meta["quintic_sha256"]
    tensor = CartesianTensor.__new__(CartesianTensor)
    with np.load(path) as data:
        assert np.array_equal(obj._core.coefficients, data["core_coefficients"])
        tensor.rep = SharedJetQuintic(data["knots"], data["jets"])
        tensor.odd, tensor.even = data["odd"], data["even"]
        tensor.E0, tensor.Epp, tensor.width = (float(data[k]) for k in ("chart_E0", "chart_Epp", "lift_width"))
    tensor.nodd = len(tensor.odd)
    tensor.iz = 2 * tensor.nodd
    tensor.n = tensor.iz + 1 + len(tensor.even)
    tensor.core = obj._core
    tensor.old = SimpleNamespace(weights=partial(CenterLift.weights, tensor))
    return meta, tensor, flow


def basis(tensor, psi, center):
    b0 = tensor.basis(psi, 0)
    b1 = tensor.basis(psi, 1)
    correction = tensor.delta(psi)[:2] if center else None
    return b0, b1, correction


def sample(tensor, flow, s, psi, precomputed):
    b0, b1, center = precomputed
    xs = tensor.values(tensor.rep(s, 1), b0)
    xp = tensor.values(tensor.rep(s), b1)
    if np.any(s <= tensor.width):
        for values, (radial, angular) in ((xs, (1, 0)), (xp, (0, 1))):
            w = tensor.old.weights(s, radial)
            values += np.einsum("sj,juk->suk", w, center[angular])
    e, ep, _ = chart_jets(flow, s)
    p = 1 - e[:, None] * np.cos(2 * psi)
    us = -ep[:, None] * np.sin(2 * psi) / 2
    fs = xs - (us / p)[:, :, None] * xp
    ft = xp / (p * flow.profile(s)[0][:, None])[:, :, None]
    inner = lambda a, b: np.einsum("ijk,ijk->ij", a, b)
    E, F, G = inner(fs, fs) - 1, inner(fs, ft), inner(ft, ft) - 1
    op = (np.abs(E + G) + np.hypot(E - G, 2 * F)) / 2
    i, j = np.unravel_index(np.argmax(op), op.shape)
    return dict(max_op=float(op[i, j]), s=float(s[i]), psi=float(psi[j]),
                entries=[float(v[i, j]) for v in (E, F, G)])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("source", "packet", "tensor", "out"):
        p.add_argument("--" + key, type=Path, required=True)
    p.add_argument("--angles", type=int, required=True)
    p.add_argument("--subspans", type=int, required=True)
    p.add_argument("--times", type=int, required=True)
    p.add_argument("--reuse-spatial", type=Path)
    args = p.parse_args()
    meta, tensor, flow = restore(args.source, args.packet, args.tensor)
    x = tensor.rep.x
    ss = np.unique(np.r_[x, (x[:-1, None] + np.diff(x)[:, None] *
                      np.arange(1, args.subspans)[None, :] / args.subspans).ravel()])
    if args.reuse_spatial:
        previous = json.loads(args.reuse_spatial.read_text())
        assert (previous["raw"], previous["tensor"]) == (meta["raw_sha256"], digest(args.tensor))
        assert (previous["radial"], previous["angular"]) == (len(ss), args.angles)
        worst = previous["static"]
    else:
        psi = 2 * np.pi * np.arange(args.angles) / args.angles
        B = basis(tensor, psi, True)
        results = [sample(tensor, flow, ss[i:i + 12], psi, B) for i in range(0, len(ss), 12)]
        worst = max(results, key=lambda r: r["max_op"])
    stations = np.unique(np.r_[np.linspace(0, x[-1], 9), tensor.width / 2, worst["s"]])
    # Odd count avoids aliasing pi/2 fractions on successively refined time grids.
    u = 2 * np.pi * np.arange(255) / 255
    by_time = []
    for t in np.linspace(0, 1, args.times):
        material = u - np.pi * t / 2
        peak = 0.
        for s0 in stations:
            s = np.array([s0])
            e = chart_jets(flow, s)[0][0]
            at = material.copy()
            for _ in range(8):
                at -= (at - e * np.sin(2 * at) / 2 - material) / (1 - e * np.cos(2 * at))
            assert np.max(abs(at - e * np.sin(2 * at) / 2 - material)) < 4e-15
            peak = max(peak, sample(tensor, flow, s, at, basis(tensor, at, s0 <= tensor.width))["max_op"])
        by_time.append([float(t), peak])
    result = dict(raw=meta["raw_sha256"], tensor=digest(args.tensor), M=meta["modes"],
                  tolerance=meta["tolerance"], rms=meta["rms"], radial=len(ss), angular=args.angles,
                  time_stations=stations.tolist(), time_material_points=len(u), times=by_time,
                  static=worst, scope="Sampled relative metric operator of the complete shared-jet shoulder including the central lift. The attached planar disks and caps have separate continuous bounds.")
    write(args.out, result)
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
