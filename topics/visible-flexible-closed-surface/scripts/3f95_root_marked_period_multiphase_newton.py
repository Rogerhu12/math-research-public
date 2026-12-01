"""Joint marked-period Newton directions with the full initial square-root adjoint.

Every potential is stationary for its own real phase and the SAME spatial Rule.
Time nodes define a finite positive objective, not a continuous-time enclosure.
A produced direction or trial has NOT passed the physical or metric guards.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile

import numpy as np


def module(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


BASIS = np.array([[[1., 0.], [0., 0.]],
                  [[0., 2.**-.5], [2.**-.5, 0.]],
                  [[0., 0.], [0., 1.]]])
CHECKPOINT = None


def checkpoint_file(adj, period, family, rule, h, shift, purpose):
    if CHECKPOINT is None:
        return None
    def controls(f):
        if hasattr(f, "controls"):
            return f.controls
        return controls(f.family)+f.amount*f.direction
    root = family
    while hasattr(root, "family"):
        root = root.family
    identity = dict(coefficients=adj.sha(controls(family)), physical=root.physical,
        rule=[rule.nr, rule.nu, rule.p, len(rule.terms)],
        phase=float(h).hex(), shift=float(shift).hex(), purpose=purpose,
        sources=[hashlib.sha256(Path(p).read_bytes()).hexdigest()
                 for p in (__file__, adj.__file__, period.__file__)])
    key = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()
    return CHECKPOINT/(purpose+"-"+key+".npz")


def atomic_checkpoint(path, **arrays):
    if path is None:
        return
    with path.with_suffix(".partial").open("wb") as stream:
        np.savez_compressed(stream, **arrays)
    path.with_suffix(".partial").replace(path)


def sqrt_data(A):
    values, vectors = np.linalg.eigh(A)
    if not np.all(values > 0):
        raise ArithmeticError("initial period matrix must be positive definite")
    roots = np.sqrt(values)
    W = (vectors*roots) @ vectors.T
    Q = (vectors/roots) @ vectors.T

    def sylvester(C):
        # No eigenvalue gap appears, so repeated eigenvalues are regular.
        local = vectors.T @ C @ vectors
        return vectors @ (local/(roots[:, None]+roots[None, :])) @ vectors.T
    return W, Q, sylvester


def residual_matrix_rows(adj, H0, H1, normalize=False):
    A0 = adj.normalize_period(H0) if normalize else adj.sym(H0)
    A1 = adj.normalize_period(H1) if normalize else adj.sym(H1)
    _, Q, sylvester = sqrt_data(A0)
    delta = A1-A0
    white = Q @ delta @ Q
    result = []
    for E in BASIS:
        C1 = Q @ E @ Q
        CQ = delta @ Q @ E + E @ Q @ delta
        CW = -Q @ CQ @ Q
        C0 = -C1+sylvester(CW)
        if normalize:
            C0 = adj.normalization_adjoint(H0, C0)
            C1 = adj.normalization_adjoint(H1, C1)
        result.append((float(np.sum(E*white)), adj.sym(C0), adj.sym(C1)))
    return result


def phase_data(adj, period, family, phases, shift_rate, rule):
    times = np.r_[0., phases]
    shifts = shift_rate*times
    z, H, residuals = [], [], []
    for h, shift in zip(times, shifts, strict=True):
        path = checkpoint_file(adj, period, family, rule, h, shift, "potential")
        cached = path is not None and path.exists()
        if cached:
            with np.load(path, allow_pickle=False) as archive:
                zz, HH, residual = archive["z"], archive["H"], float(archive["residual"])
            if zz.shape != (rule.size, 2) or HH.shape != (2, 2):
                raise ValueError("checkpoint shape differs from its exact Rule")
        else:
            zz, residual = period.solve(family, h, shift, rule)
            HH = period.energy(family, h, shift, rule, zz)
            atomic_checkpoint(path, z=zz, H=HH, residual=residual)
        z.append(zz); H.append(HH); residuals.append(residual)
        print(json.dumps(dict(stage="actual-period-potential", phase=float(h),
            cached=cached, sparse_residual=residual, H=HH.tolist())), flush=True)
    return times, shifts, z, H, residuals


def basis_adjoints(adj, period, family, h, shift, rule, z):
    """All three exact matrix-basis adjoints, sharing each actual six-jet call."""
    path = checkpoint_file(adj, period, family, rule, h, shift,
                           "adjoint-"+adj.sha(z))
    if path is not None and path.exists():
        with np.load(path, allow_pickle=False) as archive:
            result = archive["basis_adjoints"]
        if result.shape != (3, *family.controls.shape):
            raise ValueError("coefficient checkpoint shape differs")
        return result
    out = np.zeros((3, *family.controls.shape))
    angle = family.rate*float(h)
    cs, sn = np.cos(angle), np.sin(angle)
    rotation = np.array(((cs, -sn, 0.), (sn, cs, 0.), (0., 0., 1.)))
    time = family.space.time([float(h)])[0]
    for j, ids in enumerate(rule.ids):
        for x, u, weight, grad in rule.terms:
            actual_u = (u+shift) % (2*np.pi)
            Q, _, inverse, rho = adj.metric_data(family.six(j, x, actual_u, h))
            e = period.trial(z, ids, grad)
            stress = e[None] @ BASIS[:, None] @ np.swapaxes(e[None], -1, -2)
            T = adj.coenergy_metric_adjoint(inverse[None], rho[None], stress)
            dQ = 2*weight*(Q[None] @ T)
            shape = (3, len(x), len(u), 3)
            dx, du = (6*dQ[..., 0]).reshape(shape), (2*np.pi*dQ[..., 1]).reshape(shape)
            radial = family.space.factors(j, x)
            aa = family.basis.angular(actual_u-angle, family.space.modes, 0)
            au = family.basis.angular(actual_u-angle, family.space.modes, 1)
            spatial = np.einsum("xr,uk,bxuc->brkc", radial[1], aa,
                                dx @ rotation, optimize=True)
            spatial += np.einsum("xr,uk,bxuc->brkc", radial[0], au,
                                 du @ rotation, optimize=True)
            out += time[None, :, None, None, None]*spatial[:, None]
    atomic_checkpoint(path, basis_adjoints=out)
    print(json.dumps(dict(stage="actual-three-period-adjoints", phase=float(h),
        sha256=adj.sha(out), complete_position_unknowns=family.controls.size)), flush=True)
    return out


def residual_values(adj, Hs, weights, normalize):
    return np.array([np.sqrt(w)*r
        for w, H in zip(weights, Hs[1:], strict=True)
        for r, _, _ in residual_matrix_rows(adj, Hs[0], H, normalize)])


def residual_system(adj, period, family, phases, weights, shift_rate, rule, normalize):
    times, shifts, zs, Hs, solve_residuals = phase_data(
        adj, period, family, phases, shift_rate, rule)
    # Linearity in C permits reusing exactly three initial-phase adjoints.
    initial_basis = basis_adjoints(adj, period, family, times[0], shifts[0], rule, zs[0])
    rows, values = [], []
    for i, weight in enumerate(weights, start=1):
        future_basis = basis_adjoints(adj, period, family, times[i], shifts[i], rule, zs[i])
        for value, C0, Ci in residual_matrix_rows(adj, Hs[0], Hs[i], normalize):
            coordinates = np.einsum("aij,ij->a", BASIS, C0)
            initial = np.tensordot(coordinates, initial_basis, axes=(0, 0))
            future = np.tensordot(np.einsum("aij,ij->a", BASIS, Ci),
                                  future_basis, axes=(0, 0))
            rows.append(np.sqrt(weight)*(initial+future).ravel())
            values.append(np.sqrt(weight)*value)
    return np.array(values), np.array(rows), Hs, solve_residuals


def minimum_norm_step(D, r, relative_cutoff):
    U, singular, Vh = np.linalg.svd(D, full_matrices=False)
    if not len(singular) or not np.all(np.isfinite(singular)):
        raise ArithmeticError("invalid period residual differential")
    cutoff = max(np.finfo(float).eps, relative_cutoff)*singular[0]
    keep = singular > cutoff
    projection = U[:, keep] @ (U[:, keep].T @ r)
    if np.any(keep):
        direction = -(Vh[keep].T @ ((U[:, keep].T @ r)/singular[keep]))
    else:
        direction = np.zeros(D.shape[1])
    return direction, singular, keep, projection


def main():
    global CHECKPOINT
    p = argparse.ArgumentParser()
    p.add_argument("--factory", type=Path, required=True)
    p.add_argument("--inputs", nargs="+", type=Path, required=True)
    p.add_argument("--adjoint-module", type=Path, default=Path(__file__).with_name(
        "3f95_root_marked_period_shape_adjoint.py"))
    p.add_argument("--period-module", type=Path, default=Path(__file__).with_name(
        "3f95_r262_conformal_period_energies.py"))
    p.add_argument("--radial", type=int, default=8)
    p.add_argument("--angles", type=int, default=24)
    p.add_argument("--degree", type=int, default=3)
    p.add_argument("--quadrature", type=int, default=5)
    p.add_argument("--time-nodes", type=int, default=5)
    p.add_argument("--endpoint-weight", type=float, default=.2)
    p.add_argument("--phases", nargs="+", type=float)
    p.add_argument("--weights", nargs="+", type=float)
    p.add_argument("--shift-rate", type=float, default=1.)
    p.add_argument("--relative-cutoff", type=float, default=1e-10)
    p.add_argument("--normalize", action="store_true")
    p.add_argument("--directions", type=int, default=0)
    p.add_argument("--fd-step", type=float, default=1e-5)
    p.add_argument("--seed", type=int, default=1943)
    p.add_argument("--save", type=Path, required=True)
    p.add_argument("--coefficient-archive", type=Path)
    p.add_argument("--candidate-out", type=Path)
    p.add_argument("--candidate-scale", type=float, default=1.)
    p.add_argument("--checkpoint", type=Path)
    o = p.parse_args()
    if o.checkpoint:
        CHECKPOINT = o.checkpoint
        CHECKPOINT.mkdir(parents=True, exist_ok=True)
    if not 0 <= o.relative_cutoff < 1 or o.fd_step <= 0:
        raise ValueError("invalid numerical cutoff or finite-difference step")
    if o.candidate_out and not o.coefficient_archive:
        raise ValueError("literal archive required to write an actual trial")
    adj, period = module(o.adjoint_module), module(o.period_module)
    argv = sys.argv
    with tempfile.TemporaryDirectory(prefix="period-multiphase-") as temp:
        sys.argv = [*argv, "--out", temp]
        try:
            family = module(o.factory).load_family(*o.inputs)
        finally:
            sys.argv = argv
    for key in ("space", "controls", "basis", "rate"):
        if not hasattr(family, key):
            raise TypeError("actual physical family must expose "+key)
    endpoint = float(family.space.time_endpoint)
    if o.phases:
        phases = np.array(o.phases)
        weights = np.ones(len(phases)) if o.weights is None else np.array(o.weights)
    else:
        if o.weights or o.time_nodes < 1 or not 0 < o.endpoint_weight < 1:
            raise ValueError("invalid positive time quadrature")
        nodes, gauss = np.polynomial.legendre.leggauss(o.time_nodes)
        phases = np.r_[endpoint*(nodes+1)/2, endpoint]
        weights = np.r_[(1-o.endpoint_weight)*gauss/2, o.endpoint_weight]
    if (weights.shape != phases.shape or not np.all(np.isfinite(phases))
            or not np.all((phases > 0) & (phases <= endpoint))
            or not np.all(np.isfinite(weights)) or not np.all(weights > 0)):
        raise ValueError("time phases and positive weights must refer to the same interval")
    weights = weights/np.sum(weights)
    rule = period.Rule(o.radial, o.angles, o.degree, o.quadrature)
    r, D, Hs, solve_residuals = residual_system(
        adj, period, family, phases, weights, o.shift_rate, rule, o.normalize)
    direction, singular, keep, projection = minimum_norm_step(D, r, o.relative_cutoff)
    shape = family.controls.shape
    direction = direction.reshape(shape)
    gradient = (2*D.T @ r).reshape(shape)
    predicted = r+D @ direction.ravel()
    report = dict(stage="actual-multiphase-marked-period-Newton-direction",
        physical=family.physical, coefficients=adj.sha(family.controls),
        source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        adjoint_source=hashlib.sha256(o.adjoint_module.read_bytes()).hexdigest(),
        period_source=hashlib.sha256(o.period_module.read_bytes()).hexdigest(),
        phases=phases.tolist(), weights=weights.tolist(), endpoint=endpoint,
        radial=o.radial, angles=o.angles, degree=o.degree, quadrature=o.quadrature,
        same_stationary_quadrature=True, determinant_normalized=o.normalize,
        full_initial_square_root_derivative=True,
        potential_unknowns_per_period=rule.size-1,
        actual_position_unknowns=int(family.controls.size),
        residual_rows=len(r), period_objective=float(r @ r),
        singular_values=singular.tolist(), retained_rank=int(np.sum(keep)),
        relative_cutoff=o.relative_cutoff,
        predicted_residual_squared=float(predicted @ predicted),
        true_directional_derivative=float(np.vdot(gradient, direction)),
        retained_projection_identity=-2*float(projection @ projection),
        direction_norm=float(np.linalg.norm(direction)),
        direction_sha=adj.sha(direction), gradient_sha=adj.sha(gradient),
        sparse_residuals=solve_residuals, H=[H.tolist() for H in Hs],
        finite_difference=[], physical_acceptance=False, continuous_enclosure=False)
    rng = np.random.default_rng(o.seed)
    for i in range(o.directions):
        delta = rng.normal(size=shape)
        delta /= np.linalg.norm(delta)
        def actual_residual(amount):
            HH = phase_data(adj, period, adj.Variation(family, delta, amount),
                phases, o.shift_rate, rule)[3]
            return residual_values(adj, HH, weights, o.normalize)
        rp, rm = actual_residual(o.fd_step), actual_residual(-o.fd_step)
        fd = (rp-rm)/(2*o.fd_step)
        exact = D @ delta.ravel()
        report["finite_difference"].append(dict(index=i, step=o.fd_step,
            direction_sha=adj.sha(delta), maximum_error=float(np.max(abs(fd-exact))),
            maximum_derivative=float(np.max(abs(exact))),
            objective_derivative=float(2*r @ exact),
            objective_central=float((rp @ rp-rm @ rm)/(2*o.fd_step))))
    o.save.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(o.save, direction=direction, gradient=gradient,
        jacobian=D, residual=r, singular_values=singular, retained_singular=keep,
        phases=phases, weights=weights, H=np.array(Hs),
        base=adj.sha(family.controls), direction_sha=adj.sha(direction))
    if o.candidate_out:
        with np.load(o.coefficient_archive, allow_pickle=False) as z:
            original = {k:z[k].copy() for k in z.files}
        if not np.array_equal(original["c"], family.controls):
            raise ValueError("trial archive is not the literal family coefficient field")
        trial = family.controls+o.candidate_scale*direction
        trial_H = phase_data(adj, period,
            adj.Variation(family, direction, o.candidate_scale),
            phases, o.shift_rate, rule)[3]
        trial_r = residual_values(adj, trial_H, weights, o.normalize)
        o.candidate_out.parent.mkdir(parents=True, exist_ok=True)
        with o.candidate_out.with_suffix(".partial").open("wb") as stream:
            np.savez_compressed(stream, **{**original, "c":trial,
                "period_trial_parent":adj.sha(family.controls),
                "period_trial_direction":adj.sha(direction),
                "period_trial_fraction":o.candidate_scale,
                "period_trial_status":"unaccepted; complete physical checks required"})
        o.candidate_out.with_suffix(".partial").replace(o.candidate_out)
        report["trial"] = dict(field=adj.sha(trial), scale=o.candidate_scale,
            archive=hashlib.sha256(o.candidate_out.read_bytes()).hexdigest(),
            period_objective=float(trial_r @ trial_r),
            physical_acceptance=False)
    o.save.with_suffix(".json").write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
    print(json.dumps(report, allow_nan=False), flush=True)


if __name__ == "__main__":
    main()

