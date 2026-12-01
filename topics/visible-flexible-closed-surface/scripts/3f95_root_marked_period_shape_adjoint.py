"""Actual two-endpoint marked-period shape adjoints on six-chart positions.

The harmonic potentials must be stationary for the SAME quadrature rule used
by the adjoint.  This is a numerical Galerkin derivative, not an enclosure.
The initial position is differentiated as well as the positive-time position.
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
    path = Path(path)
    spec = importlib.util.spec_from_file_location(path.stem, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def sym(a):
    return (a + np.swapaxes(a, -1, -2)) / 2


def metric_data(six):
    # Material coordinates q=(j+x)/6 and a=(u-shift)/(2*pi).
    Q = np.stack((6*six[1], 2*np.pi*six[2]), axis=-1).reshape(-1, 3, 2)
    g = np.swapaxes(Q, 1, 2) @ Q
    determinant = np.linalg.det(g)
    if not np.all(determinant > 0):
        raise ArithmeticError("nonpositive physical metric")
    rho = np.sqrt(determinant)
    inverse = np.linalg.inv(g)
    return Q, g, inverse, rho


def coenergy_metric_adjoint(inverse, rho, stress):
    """Return T with stress:d(sqrt(det(g))*g^-1) = T:dg."""
    stress = sym(stress)
    trace = np.einsum("...ij,...ji->...", inverse, stress)
    return rho[..., None, None] * (
        .5*trace[..., None, None]*inverse - inverse @ stress @ inverse)


def normalize_period(H):
    H = sym(np.asarray(H, dtype=float))
    d = float(np.linalg.det(H))
    if d <= 0:
        raise ArithmeticError("period matrix not positive")
    return H / np.sqrt(d)


def normalization_adjoint(H, C):
    d = float(np.linalg.det(H))
    return sym(C - .5*np.trace(C @ H)*np.linalg.inv(H)) / np.sqrt(d)


def discrepancy(H0, H1, normalize=False):
    """Stable positive quadratic and BOTH exact matrix derivatives.

    J=tr(B Delta B Delta), B=H0^-1, Delta=H1-H0.  Positive because
    B^1/2 Delta B^1/2 is symmetric.  No trace-minus-two cancellation.
    """
    A0 = normalize_period(H0) if normalize else sym(H0)
    A1 = normalize_period(H1) if normalize else sym(H1)
    B = np.linalg.inv(A0)
    delta = A1-A0
    C1 = 2 * B @ delta @ B
    C0 = -C1 - 2 * B @ delta @ B @ delta @ B
    val = float(np.trace(B @ delta @ B @ delta))
    if normalize:
        C0 = normalization_adjoint(H0, C0)
        C1 = normalization_adjoint(H1, C1)
    return val, sym(C0), sym(C1)


def local_position_adjoints(period, family, h, shift, rule, z, C):
    """Yield weighted derivatives with respect to the real chart X_x, X_u."""
    for j, ids in enumerate(rule.ids):
        for x, u, weight, grad in rule.terms:
            actual_u = (u+shift) % (2*np.pi)
            six = family.six(j, x, actual_u, h)
            Q, g, inverse, rho = metric_data(six)
            e = period.trial(z, ids, grad)
            stress = e @ C @ np.swapaxes(e, 1, 2)
            T = coenergy_metric_adjoint(inverse, rho, stress)
            dQ = 2*weight*(Q @ T)
            shape = (len(x), len(u), 3)
            yield j, x, actual_u, 6*dQ[:, :, 0].reshape(shape), (
                2*np.pi*dQ[:, :, 1].reshape(shape))


def physical_direction(family, direction, j, x, u, h):
    """True Cartesian displacement jets, INCLUDING h=0; no frozen shortcut."""
    space, basis = family.space, family.basis
    time = space.time([float(h)])[0]
    field = np.tensordot(time, direction, axes=(0, 0))
    radial = space.factors(j, x)
    angle = family.rate*float(h)
    cs, sn = np.cos(angle), np.sin(angle)
    rotation = np.array(((cs, -sn, 0.), (sn, cs, 0.), (0., 0., 1.)))
    angular = [basis.angular(np.asarray(u)-angle, space.modes, b) for b in range(3)]
    return np.array([np.einsum("xr,uk,rkc->xuc", radial[a], angular[b],
                              field, optimize=True) @ rotation.T
                     for a, b in basis.JET])


def coefficients_adjoint(period, family, h, shift, rule, z, C):
    """Adjoint into every actual original time/radial/angle/XYZ coefficient."""
    out = np.zeros_like(family.controls)
    angle = family.rate*float(h)
    cs, sn = np.cos(angle), np.sin(angle)
    rotation = np.array(((cs, -sn, 0.), (sn, cs, 0.), (0., 0., 1.)))
    time = family.space.time([float(h)])[0]
    for j, x, u, dx, du in local_position_adjoints(
            period, family, h, shift, rule, z, C):
        radial = family.space.factors(j, x)
        aa = family.basis.angular(u-angle, family.space.modes, 0)
        au = family.basis.angular(u-angle, family.space.modes, 1)
        spatial = np.einsum("xr,uk,xuc->rkc", radial[1], aa, dx @ rotation,
                            optimize=True)
        spatial += np.einsum("xr,uk,xuc->rkc", radial[0], au, du @ rotation,
                             optimize=True)
        out += time[:, None, None, None]*spatial[None, :, :, :]
    return out


class Variation:
    def __init__(self, family, direction, amount):
        self.family, self.direction, self.amount = family, direction, amount

    def six(self, j, x, u, h):
        return self.family.six(j, x, u, h) + self.amount*physical_direction(
            self.family, self.direction, j, x, u, h)


def solve_pair(period, family, times, shifts, rule):
    pairs = [period.solve(family, h, s, rule) for h, s in zip(times, shifts)]
    zs = [p[0] for p in pairs]
    Hs = [period.energy(family, h, s, rule, z)
          for h, s, z in zip(times, shifts, zs)]
    return zs, Hs, [p[1] for p in pairs]


def sha(a):
    return hashlib.sha256(np.ascontiguousarray(a, dtype="<f8").tobytes()).hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--factory", type=Path, required=True)
    p.add_argument("--inputs", nargs="+", type=Path, required=True)
    p.add_argument("--period-module", type=Path, default=Path(__file__).with_name(
        "3f95_r262_conformal_period_energies.py"))
    p.add_argument("--radial", type=int, default=4)
    p.add_argument("--angles", type=int, default=12)
    p.add_argument("--degree", type=int, default=2)
    p.add_argument("--quadrature", type=int, default=4)
    p.add_argument("--phases", nargs=2, type=float, default=(0., np.pi/3))
    p.add_argument("--shift-rate", type=float, default=1.)
    p.add_argument("--directions", type=int, default=2)
    p.add_argument("--fd-steps", nargs="+", type=float, default=(1e-3, 3e-4))
    p.add_argument("--seed", type=int, default=1827)
    p.add_argument("--normalize", action="store_true")
    p.add_argument("--save", type=Path)
    a = p.parse_args()
    period = module(a.period_module)
    old_args = sys.argv
    with tempfile.TemporaryDirectory(prefix="period-adjoint-") as temp:
        sys.argv = [*old_args, "--out", temp]
        try:
            family = module(a.factory).load_family(*a.inputs)
        finally:
            sys.argv = old_args
    if not all(hasattr(family, k) for k in ("space", "controls", "basis", "rate")):
        raise TypeError("coefficient adjoint needs the actual discovery-family basis")
    rule = period.Rule(a.radial, a.angles, a.degree, a.quadrature)
    times = tuple(a.phases)
    shifts = tuple(a.shift_rate*h for h in times)
    zs, Hs, residuals = solve_pair(period, family, times, shifts, rule)
    value, C0, C1 = discrepancy(*Hs, normalize=a.normalize)
    ends = [coefficients_adjoint(period, family, h, s, rule, z, C)
            for h, s, z, C in zip(times, shifts, zs, (C0, C1))]
    gradient = ends[0]+ends[1]
    # A separate linear scalarization checks that a small J is not hiding a
    # missed derivative at either end.
    Cs = (np.array(((.3, .7), (.7, -.4))),
          np.array(((-.2, .5), (.5, .8))))
    scalar_ends = [coefficients_adjoint(period, family, h, s, rule, z, C)
                   for h, s, z, C in zip(times, shifts, zs, Cs)]
    checks = []
    rng = np.random.default_rng(a.seed)
    for i in range(a.directions):
        direction = rng.normal(size=family.controls.shape)
        direction /= np.linalg.norm(direction)
        exact = float(np.vdot(gradient, direction))
        separated = [float(np.vdot(g, direction)) for g in ends]
        exact_linear = float(np.vdot(scalar_ends[0]+scalar_ends[1], direction))
        for step in a.fd_steps:
            Hp = solve_pair(period, Variation(family, direction, step),
                            times, shifts, rule)[1]
            Hm = solve_pair(period, Variation(family, direction, -step),
                            times, shifts, rule)[1]
            vp = discrepancy(*Hp, normalize=a.normalize)[0]
            vm = discrepancy(*Hm, normalize=a.normalize)[0]
            fd = (vp-vm)/(2*step)
            fl = sum(np.sum(C*(hp-hm)) for C, hp, hm in zip(Cs, Hp, Hm))/(2*step)
            checks.append(dict(direction=i, step=step, actual_direction_sha=sha(direction),
                derivative=exact, endpoint_derivatives=separated, central=fd,
                absolute_error=abs(fd-exact), relative_error=abs(fd-exact)/max(
                    abs(exact), abs(fd), 1e-30),
                linear_derivative=exact_linear, linear_central=float(fl),
                linear_absolute_error=float(abs(fl-exact_linear))))
    result = dict(stage="actual-two-endpoint-marked-period-shape-adjoint",
        physical=family.physical, coefficients=sha(family.controls),
        source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        period_source=hashlib.sha256(a.period_module.read_bytes()).hexdigest(),
        phases=list(times), shifts=list(shifts), radial=a.radial, angles=a.angles,
        degree=a.degree, quadrature=a.quadrature, same_stationary_quadrature=True,
        potential_unknowns_per_period=rule.size-1,
        actual_position_unknowns=int(family.controls.size),
        H=[H.tolist() for H in Hs], period_discrepancy=value,
        determinant_normalized=a.normalize, sparse_residuals=residuals,
        endpoint_gradient_norms=[float(np.linalg.norm(g)) for g in ends],
        gradient_sha=sha(gradient), gradient_norm=float(np.linalg.norm(gradient)),
        finite_difference=checks, continuous_enclosure=False,
        no_fixed_metric_convergence_claim=True)
    if a.save:
        a.save.parent.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(a.save, gradient=gradient, initial_gradient=ends[0],
            final_gradient=ends[1], z0=zs[0], z1=zs[1], H0=Hs[0], H1=Hs[1],
            coefficients=sha(family.controls), physical=family.physical)
    print(json.dumps(result, allow_nan=False), flush=True)


if __name__ == "__main__":
    main()
