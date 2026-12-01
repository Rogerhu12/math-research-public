"""Rebuild all stored Cartesian tensor data from the accepted solution and verify equality."""
import argparse
import json
from pathlib import Path

import numpy as np

from refine_q151 import verified, digest, write
from prepare_stage import install, prepare
from bounded_development import mean


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("source", "packet", "tensor"):
        p.add_argument("--" + key, required=True, type=Path)
    p.add_argument("--angular", type=int, required=True)
    p.add_argument("--splits", type=int, required=True)
    p.add_argument("--spectrum", type=int, help="Create a new tensor at this odd frequency before read-back.")
    args = p.parse_args()
    assert args.splits >= 1
    meta = verified(args.packet)
    if meta["modes"] > 24:
        install(args.packet.parent / "regular-port-48.json")
    _, obj, flow, sol = prepare.read_field(args.source.resolve(), args.packet)
    obj.initial(sol.p)
    assert np.array_equal(obj._core.coefficients, meta["central_support"])
    sol.sol = prepare.SharedJetQuintic.from_ppoly(sol.sol)
    x = sol.x.copy()
    if args.splits > 1:
        extras = np.r_[flow.breaks, flow.spline.x*flow.end, .75*flow.end, .04]
        for s in np.unique(extras):
            if x[0] < s < x[-1] and np.min(abs(x-s)) >= 1e-10:
                x = np.sort(np.r_[x, s])
        mid = x[:-1, None] + np.diff(x)[:, None]*np.arange(1, args.splits)[None, :]/args.splits
        sol.x = np.sort(np.r_[x, mid.ravel()])
    sol.y = sol.sol(sol.x)
    sol.mean_spline = mean(flow, sol, args.angular, 8)
    lifted = prepare.CenterLift(obj, flow, sol, .04)
    if args.spectrum is None:
        with np.load(args.tensor, allow_pickle=False) as saved:
            spectrum = int(saved["odd"][-1])
    else:
        spectrum = args.spectrum
    tensor = prepare.CartesianTensor(lifted, prepare.SharedJetQuintic, spectrum)
    rebuilt = dict(knots=tensor.rep.x, jets=tensor.rep.jets, odd=tensor.odd, even=tensor.even,
                   core_frequencies=tensor.core.frequencies, core_coefficients=tensor.core.coefficients,
                   chart_E0=tensor.E0, chart_Epp=tensor.Epp, lift_width=tensor.width,
                   primary_q=meta["actual_primary"], radius_jets=np.asarray(flow.profile(tensor.rep.x))[:, None],
                   chart_warp=flow.warp_e, physical_end=flow.end, physical_peak=meta["peak"],
                   turn_caps=np.asarray(meta["turn_caps"], dtype=float))
    if args.spectrum is not None:
        args.tensor.parent.mkdir(parents=True, exist_ok=True)
        with args.tensor.open("xb") as dest:
            np.savez_compressed(dest, **rebuilt)
    with np.load(args.tensor, allow_pickle=False) as saved:
        assert set(rebuilt) == set(saved.files)
        for k, v in rebuilt.items():
            if not np.array_equal(saved[k], v):
                raise ArithmeticError("Reconstruction differs in " + k)
    receipt = dict(tensor_sha256=digest(args.tensor), source_raw_sha256=meta["raw_sha256"],
                   source_physical_sha256=meta["quintic_sha256"], equal_fields=sorted(rebuilt),
                   verified_knots=len(tensor.rep.x), verified_shape=list(tensor.rep.jets.shape),
                   quadrature_angles=args.angular, radial_splits=args.splits)
    provenance = dict(raw_sha256=meta["raw_sha256"], physical_sha256=meta["quintic_sha256"],
                      physical_cut=obj.port["cut"], frozen_peak=meta["peak"], turn_caps=meta["turn_caps"],
                      physical_end=flow.end, physical_source_meta=meta)
    write(args.tensor.parent / "tensor-binding.json", receipt)
    write(args.tensor.parent / "bound-provenance.json", prepare.native_json(provenance))
    print(json.dumps(receipt), flush=True)


if __name__ == "__main__":
    main()
