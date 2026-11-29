"""Project the finite slow-ramp Cartesian Cauchy field in the original warped BVP basis."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from scipy.integrate import _bvp

HERE = Path(__file__).resolve().parent
PROFILE = HERE / "geometry_f9f458c8_cap_slow36_profile.json"
GENERATOR = HERE / "geometry_f9f458c8_cartesian_ramp_seed.mjs"


def make_candidate(model, x, y, p, pscale, *, start_fade=.02, end_fade=.04, material_nodes=2048):
    if not 0 < start_fade < end_fade:
        raise ValueError("Increasing physical fade endpoints are required")
    original = json.loads(PROFILE.read_text())
    if any(model.cfg[k] != v for k, v in original.items() if k != "delta"):
        raise ValueError("The Cauchy profile differs from the actual complete model")
    if model.fixed or model.q != .012 or model.warp_q != .012 or not np.array_equal(pscale, model.pscale):
        raise ValueError("Expected the original plain-design units and angle reference")
    inlet = model.initial(p).copy()
    core = model._core.summary()
    if core["core_kind"] != "plain_planar_support_in_odd_sum_gauge" or core["gauge_design"] != .1422:
        raise ValueError("The actual core is outside this B-branch comparison")
    delta = float(model.cfg["delta"] + p[0])
    s = np.asarray(model.chart(x, p[0])[0], dtype=float)
    if s[0] != 0 or np.any(np.diff(s) <= 0):
        raise ValueError("A monotone radial map from the actual zero inlet is required")
    changed = int(np.searchsorted(s, end_fade, side="left"))
    if changed < 2 or changed >= len(s):
        raise ValueError("The first physical ramp does not cover the requested transition")
    stations = s[:changed]
    if stations[-1] > (25 / 114) * delta / .06:
        raise ValueError("The physical replacement left the first positive-acceleration ramp")
    angular = max(2048, 128 * model.M)
    flow = model.flow(p[0])
    basis = flow.basis(angular)[0]
    with tempfile.TemporaryDirectory(prefix="plain-gauge-cartesian-") as folder:
        tmp = Path(folder)
        angles = np.empty((changed, angular), dtype="<f8")
        baseline = np.empty((changed, angular, 3), dtype=float)
        for i, station in enumerate(stations):
            g = flow.geo(np.array([station]), angular)
            angles[i] = g["theta"][0]
            baseline[i] = g["pos"][0]
        theta = tmp / "material-angle.bin"
        angles.tofile(theta)
        req, positions = tmp / "request.json", tmp / "physical-position.bin"
        req.write_text(json.dumps(dict(material_nodes=material_nodes, up_velocity_scale=.8,
            physical_delta=delta, stations=stations.tolist(), physical_coefficients=core["coefficients"],
            queries_per_station=angular, theta_le_f64=str(theta)), allow_nan=False))
        call = subprocess.run(["node", str(GENERATOR), str(req), str(positions)], check=True,
                              stdout=subprocess.PIPE, text=True)
        diagnostics = json.loads(call.stdout)
        cart = np.fromfile(positions, dtype="<f8").reshape(changed, angular, 3)
        # The original basis contains no vertical mean; the separate physical
        # mean is recovered by the original flow. Pass the full physical vectors.
        correction = flow.project(cart - baseline, basis) / model.q
    if correction.shape != (model.n, changed) or not np.isfinite(correction).all():
        raise ValueError("The complete original physical basis projection failed")
    before_adjustment = float(np.max(np.abs(correction[:, 0] - inlet)))
    correction[:, 0] = inlet
    t = np.clip((stations - start_fade) / (end_fade - start_fade), 0., 1.)
    weight = 1. - t**3 * (10. - 15.*t + 6.*t**2)
    result = y.copy()
    result[:, :changed] = (1. - weight) * y[:, :changed] + weight * correction
    result[:, 0] = inlet
    if not np.array_equal(result[:, changed:], y[:, changed:]):
        raise ValueError("A source node outside the physical fade changed")
    return result, dict(actual_delta=delta, actual_core=core, material_nodes=material_nodes,
        original_projection_angular_nodes=angular, changed_radial_nodes=changed,
        original_inlet_units=model.q, inlet_projection_difference_before_native_inlet=before_adjustment,
        start_fade_physical=start_fade, end_fade_physical=end_fade, cartesian=diagnostics)


def native_metrics(model, x, y, p, cells):
    rms, integral, locations = [], [], []
    for i in range(0, cells, 4):
        j = min(i+4, cells)
        t, state = x[i:j+1], y[:, i:j+1]
        h = np.diff(t)
        coll, _, f, fmid = _bvp.collocation_fun(model.fun, state, p, t, h)
        spline = _bvp.create_spline(state, f, t, h)
        err = _bvp.estimate_rms_residuals(model.fun, spline, t, h, p, 1.5*coll/h, fmid)
        if not np.isfinite(err).all() or not np.isfinite(coll).all():
            raise FloatingPointError("Nonfinite original native collocation or RMS")
        rms.extend(map(float, err))
        integral.extend(map(float, np.max(abs(coll), axis=0)))
        locations.extend(range(i,j))
    bc = model.bc(y[:,0],y[:,-1],p)
    if not np.isfinite(bc).all():
        raise FloatingPointError("Nonfinite original full boundary residual")
    return dict(cells=cells, rms_max=max(rms), worst_cell=locations[int(np.argmax(rms))],
                collocation_max=max(integral), inlet_inf=float(abs(bc[:model.n]).max()),
                weighted_terminal_inf=float(abs(bc[model.n:]).max()),
                physical_terminal_inf=float(abs(bc[model.n:]*model.bcweights).max()))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("options", "source", "outdir"):
        parser.add_argument(name,type=Path)
    parser.add_argument("--material-nodes",type=int,default=2048)
    parser.add_argument("--start-fade",type=float,default=.02)
    parser.add_argument("--end-fade",type=float,default=.04)
    args=parser.parse_args()
    from resume_f9f458c8_newton import make_model
    request=json.loads(args.options.read_text())
    model=make_model(request["options"])
    with np.load(args.source,allow_pickle=False) as src:
        x,y,p,scale=[src[k].copy() for k in ("x","y","p","pscale")]
    proposal,record=make_candidate(model,x,y,p,scale,start_fade=args.start_fade,
        end_fade=args.end_fade,material_nodes=args.material_nodes)
    args.outdir.mkdir(parents=True,exist_ok=False)
    out=args.outdir/"unaccepted-cartesian-first-ramp.npz"
    np.savez_compressed(out,x=x,y=proposal,p=p,pscale=scale)
    record.update(accepted_original_bvp=False,
        source_sha256=hashlib.sha256(args.source.read_bytes()).hexdigest(),
        candidate_sha256=hashlib.sha256(out.read_bytes()).hexdigest())
    for key,state in (("original",y),("candidate",proposal)):
        try:
            record[key]=native_metrics(model,x,state,p,record["changed_radial_nodes"])
        except (ArithmeticError,ValueError) as err:
            record[key]=dict(evaluated=False,error=repr(err))
    dest=args.outdir/"cartesian-original-radial-comparison.json"
    dest.write_text(json.dumps(record,indent=2,allow_nan=False)+"\n")
    print(json.dumps({k:record[k] for k in ("original","candidate","candidate_sha256")},allow_nan=False))


if __name__ == "__main__":
    main()
