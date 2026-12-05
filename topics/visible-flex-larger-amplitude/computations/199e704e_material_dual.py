"""Small-memory, two-coordinate material refinement of the fixed R1324 seed.

Every added coordinate has zero two-jet at native t=0 and t=.99, and is zero
to the right. The R1324 physical and metric changes start beyond its support.
This program solves that interior problem using the authenticated 0280/3675
parents, and never substitutes old polar data for a whole-shoulder certificate.
Only finite-grid improvement and sampled chart orientation are claimed here.
"""
import argparse
import gc
import hashlib
import importlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor, cho_solve
from scipy.ndimage import maximum_filter

from c9e73f4a_native_cartesian import restored
from c9e73f4a_postcompose import (
    BANDS_ALL, M, JointFixed, StreamFrame, frames, profiles,
    MAP, AXES, XYZ, PHYSICAL, SHOULDER, CAP, original_grid,
)

DESIGN = "8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a"
END = .99
VB = 1993 / 2000
CUTS = np.array([0., 2.**-22, .0003, .0008, .002, .004, .008, .015,
                 .026, .04, .06, .085, .115, .15, .19, .235, .285, .34,
                 .405, .475, .55, .63, .705, .775, .835, .885, .925,
                 .95, .97, .982, END])
FILES = dict(source="step3.json", warm="shape4.json", collar="collar.json",
             state="wide-final.json", anchor="refined-final.json",
             frozen="frozen-reference.json", guide="mixed-guide.json",
             harmonic="guide.json", carrier="material-transport.json",
             metadata="state-model.json", axial="axial-local.npz",
             physical="axial-cartesian.npz", xyz="state-2.npz",
             xyzphysical="physics-2.npz", cap="cap-frozen.json")


def emit(stage, **kw):
    print(json.dumps(dict(stage=stage, **kw), allow_nan=False), flush=True)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Space:
    def __init__(self, modes):
        self.m = modes
        knots = np.r_[np.repeat(CUTS[0], 3), CUTS, np.repeat(CUTS[-1], 3)]
        self.bs = BSpline(knots, np.eye(len(knots) - 4)[:, 3:-3], 3)
        self.n = self.bs.c.shape[1]
        width = knots[7:-3] - knots[3:-7]
        self.scales = [
            width[:, None] / np.sqrt(1 + (width[:, None] *
                2 * (np.arange(modes) + a) / .65) ** 2)
            for a in (0, 1)
        ]
        self.size = 2 * self.n * modes

    def tables(self, t, u):
        r = [self.bs(t, k) for k in (0, 1)]
        trig = []
        for a in (0, 1):
            k = 2 * (np.arange(self.m) + a)
            fn = np.cos if a == 0 else np.sin
            trig.append([fn(u[:, None] * k + d * np.pi / 2) * k ** d
                         for d in (0, 1)])
        return r, trig

    def fields(self, c, tables):
        r, trig = tables
        a, b = [x * scale for x, scale in
                zip(c.reshape(2, self.n, self.m), self.scales)]
        return np.stack([r[0] @ a @ trig[0][0].T,
                         r[1] @ a @ trig[0][0].T,
                         r[0] @ a @ trig[0][1].T,
                         r[1] @ b @ trig[1][0].T,
                         r[0] @ b @ trig[1][1].T])

    def scalar_jacobian(self, tables, i, j, weights):
        r, trig = tables
        m = len(i)
        a = sum((r[d][i, :, None] * trig[0][q][j, None, :]).reshape(m, -1)
                * weights[:, k, None]
                for k, (d, q) in enumerate(((0, 0), (1, 0), (0, 1))))
        b = sum((r[d][i, :, None] * trig[1][q][j, None, :]).reshape(m, -1)
                * weights[:, k + 3, None]
                for k, (d, q) in enumerate(((1, 0), (0, 1))))
        return np.column_stack((a * self.scales[0].ravel(),
                                b * self.scales[1].ravel()))


class Seed:
    def __init__(self, directory, physical_seed=None, physical_state=None):
        args = SimpleNamespace(**{k: directory / v for k, v in FILES.items()})
        for p, expected in ((args.axial, MAP), (args.physical, AXES),
                            (args.xyz, XYZ), (args.xyzphysical, PHYSICAL),
                            (args.frozen, SHOULDER), (args.cap, CAP)):
            if sha(p) != expected:
                raise ValueError(("wrong parent", str(p)))
        self.g, self.ch, _ = restored(args)
        with np.load(args.axial, allow_pickle=False) as q:
            self.f = JointFixed(self.g, self.ch, q["coordinates"], q)
        with np.load(args.xyz, allow_pickle=False) as q:
            if (str(q["material_map"]) != MAP or str(q["metric"]) != SHOULDER
                    or not np.array_equal(q["bands"], np.asarray(BANDS_ALL))
                    or int(q["modes"]) != M):
                raise ValueError("wrong complete Cartesian parent")
            self.z = q["coefficients"].copy()
        self.world = None
        self.physical_identity = XYZ
        if physical_seed is not None or physical_state is not None:
            if physical_seed is None or physical_state is None:
                raise ValueError("both complete spatial states are required")
            self.world = importlib.import_module('199e704e_normal_early_world').EarlyWorld(
                directory, physical_seed, physical_state)
            self.physical_identity = "R1328:" + sha(physical_seed) + ":" + sha(physical_state)

    def rows(self, t, u):
        x, w, p = frames(self.f, t, u)
        physical = (StreamFrame(t, u, x, w, BANDS_ALL, M).full(self.z)
                    if self.world is None else self.world.physical(t, u)[0])
        # Material derivatives must come from the original 3675 frame, even
        # when the physical candidate uses a different target whitening.
        return physical, w, p


class Sample:
    def __init__(self, seed, space, t, u):
        self.seed, self.space, self.t, self.u = seed, space, t, u
        self.tables = space.tables(t, u)
        xx, ww, pp = [], [], []
        for k in range(0, len(t), 8):
            x, w, p = seed.rows(t[k:k + 8], u)
            xx.append(x[1:3]); ww.append(w); pp.append(p)
        d = np.concatenate(xx, axis=1).transpose(1, 2, 3, 0)
        self.I = d.swapaxes(-1, -2) @ d
        w, p = np.concatenate(ww), np.concatenate(pp)
        m = np.linalg.inv(w)
        self.v = p[..., 0]
        self.dp = np.stack((m[..., 0, 0] / p[..., 2],
                            m[..., 0, 1] / p[..., 2],
                            m[..., 1, 0] / p[..., 3],
                            m[..., 1, 1] / p[..., 3]))

    def evaluate(self, c, derivative=False):
        a, at, au, bt, bu = self.space.fields(c, self.tables)
        v = self.v + a
        if v.min() < -1e-13 or v.max() >= VB:
            raise ArithmeticError("trial left the common unchanged metric region")
        a0, r0, av, rv = profiles(self.seed.f, v.ravel(), True)
        a0, r0, av, rv = [x.reshape(v.shape) for x in (a0, r0, av, rv)]
        vt, vu, qt, qu = self.dp + np.stack((at, au, bt, bu))
        jac = vt * qu - vu * qt
        if jac.min() <= 0:
            raise ArithmeticError("trial lost sampled chart orientation")
        coframe = np.stack((a0 * vt, a0 * vu, r0 * qt, r0 * qu),
                           axis=-1).reshape((*v.shape, 2, 2))
        w = np.linalg.inv(coframe)
        h = w.swapaxes(-1, -2) @ self.I @ w
        e = h - np.eye(2)
        if not derivative:
            return e, float(jac.min())
        zero = np.zeros_like(a0)
        z = np.stack((np.stack((av * vt, av * vu, rv * qt, rv * qu), -1),
                      np.stack((a0, zero, zero, zero), -1),
                      np.stack((zero, a0, zero, zero), -1),
                      np.stack((zero, zero, r0, zero), -1),
                      np.stack((zero, zero, zero, r0), -1)), -2)
        z = z.reshape((*v.shape, 5, 2, 2))
        l = z @ w[..., None, :, :]
        dh = -l.swapaxes(-1, -2) @ h[..., None, :, :] - h[..., None, :, :] @ l
        return e, dh, float(jac.min())

    def score(self, c):
        e, j = self.evaluate(c)
        eigen = np.linalg.eigvalsh(e)
        i, k, branch = np.unravel_index(abs(eigen).argmax(), eigen.shape)
        return dict(peak=float(abs(eigen[i, k, branch])),
                    rms=float(np.mean(e * e) ** .5), min_jacobian=j,
                    native=[float(self.t[i]), float(self.u[k])])


def selected(field, maximum=90):
    peak = np.flatnonzero(field >= maximum_filter(field, size=5, mode="nearest"))
    peak = peak[np.argsort(field.ravel()[peak])[-maximum:]]
    cells = []
    for ia in np.array_split(np.arange(field.shape[0]), 18):
        for ja in np.array_split(np.arange(field.shape[1]), 7):
            i, j = np.unravel_index(field[np.ix_(ia, ja)].argmax(),
                                   (len(ia), len(ja)))
            cells.append(ia[i] * field.shape[1] + ja[j])
    return np.unique(np.r_[peak, cells])


def simplex(x):
    ordered = np.sort(x)[::-1]
    sums = np.cumsum(ordered) - 1
    active = ordered > sums / np.arange(1, len(x) + 1)
    k = np.nonzero(active)[0][-1]
    return np.maximum(x - sums[k] / (k + 1), 0)


def field_quadratic(sample, e, sensitivity, mu, strength):
    """Penalize the actual linearized strain over a spread-out set of cells.

    This is an optimization regularizer, never a continuum certificate.
    All material columns survive; its dense matrix is only 756 by 756.
    """
    n = sample.space.size
    emit("field_quadratic_start", columns=n, strength=strength)
    hessian = mu * np.eye(n)
    load = np.zeros(n)
    if strength <= 0:
        return cho_factor(hessian, lower=True), load
    radial = np.unique(np.r_[np.arange(0, len(sample.t), 4),
        np.searchsorted(sample.t, CUTS), len(sample.t) - 1])
    angular = np.unique(np.r_[np.arange(0, len(sample.u), 4), len(sample.u) - 1])
    ii, jj = np.meshgrid(radial, angular, indexing="ij")
    ii, jj = ii.ravel(), jj.ravel()
    factor = strength / len(ii)
    for start in range(0, len(ii), 192):
        i, j = ii[start:start + 192], jj[start:start + 192]
        for a, b, scale in ((0, 0, 1.), (0, 1, np.sqrt(2.)), (1, 1, 1.)):
            rows = sample.space.scalar_jacobian(
                sample.tables, i, j, scale * sensitivity[i, j, :, a, b])
            target = scale * e[i, j, a, b]
            hessian += factor * (rows.T @ rows)
            load += factor * (rows.T @ target)
    emit("full_field_quadratic", sites=len(ii), columns=n,
         strength=strength, ridge=mu,
         diagonal_range=[float(hessian.diagonal().min()),
                         float(hessian.diagonal().max())])
    return cho_factor(hessian, lower=True), load


def solve_dual(g, h, mu, quadratic=None):
    # Minimize the simplex dual of max_i(h_i+G_i d)+d'Hd/2+p'd.
    # A field penalty prices strain at sites beyond the current cone contacts.
    if quadratic is None:
        inverse_rows = g.T / mu
        center = np.zeros(g.shape[1])
    else:
        factor, load = quadratic
        inverse_rows = cho_solve(factor, g.T)
        center = -cho_solve(factor, load)
    a = g @ inverse_rows
    offsets = h + g @ center
    n = len(h)
    x = np.full(n, 1 / n); y = x.copy(); theta = 1.
    power = np.full(n, 1 / np.sqrt(n))
    for _ in range(30):
        ap = a @ power
        power = ap / max(np.linalg.norm(ap), 1e-30)
    lip = max(float(power @ a @ power), 1e-12)
    gap = float("inf")
    for iteration in range(12000):
        grad = a @ y - offsets
        value = .5 * y @ a @ y - offsets @ y
        while True:
            new = simplex(y - grad / lip)
            diff = new - y
            next_value = .5 * new @ a @ new - offsets @ new
            if next_value <= value + grad @ diff + .500001 * lip * (diff @ diff):
                break
            lip *= 2
        next_theta = (1 + np.sqrt(1 + 4 * theta * theta)) / 2
        y = new + (theta - 1) / next_theta * (new - x)
        x, theta = new, next_theta
        if iteration % 100 == 0 or iteration == 11999:
            d = center - inverse_rows @ x
            linear = float(np.max(h + g @ d))
            gap = float(linear - x @ (h + g @ d))
            if gap < 2e-8:
                break
    return d, linear, gap, iteration + 1


def direction(sample, c, mu, trust, waves, field_penalty=0.):
    e, sensitivity, _ = sample.evaluate(c, True)
    quadratic = field_quadratic(sample, e, sensitivity, mu, field_penalty)
    linear = e.copy()
    rows, offsets = [], []
    seen = set()
    for wave in range(waves):
        ev, vec = np.linalg.eigh(linear)
        field = np.max(abs(ev), axis=-1)
        ids = selected(field)
        if wave:
            ids = ids[field.ravel()[ids] > model + 2e-7]
            ids = ids[np.argsort(field.ravel()[ids])[-70:]]
        if not len(ids):
            break
        ii, jj = np.unravel_index(ids, field.shape)
        branch = abs(ev[ii, jj]).argmax(axis=-1)
        vector = vec[ii, jj, :, branch]
        sign = np.sign(ev[ii, jj, branch])
        keep = []
        for k, (i, j) in enumerate(zip(ii, jj)):
            key = (int(i), int(j), int(branch[k]), round(float(vector[k, 0] ** 2), 5))
            if key not in seen:
                keep.append(k); seen.add(key)
        if not keep:
            break
        ii, jj, vector, sign = ii[keep], jj[keep], vector[keep], sign[keep]
        h = sign * np.einsum("ni,nij,nj->n", vector, e[ii, jj], vector)
        weights = sign[:, None] * np.einsum(
            "ni,nkij,nj->nk", vector, sensitivity[ii, jj], vector)
        rows.append(sample.space.scalar_jacobian(sample.tables, ii, jj, weights))
        offsets.append(h)
        g, h = np.vstack(rows), np.concatenate(offsets)
        d, _, gap, iterations = solve_dual(g, h, mu, quadratic)
        scale = min(1., trust / max(float(abs(d).max()), 1e-30))
        d *= scale
        change = np.einsum("ijkab,kij->ijab", sensitivity,
                           sample.space.fields(d, sample.tables), optimize=True)
        linear = e + change
        model = float(np.max(h + g @ d))
        emit("material_dual_exchange", wave=wave, rows=len(h), columns=len(d),
             linear_model=model,
             whole_work_grid=float(abs(np.linalg.eigvalsh(linear)).max()),
             gap=gap, dual_iterations=iterations, trust_fraction=scale)
    return d


def independent(seed, space, c, t, u):
    out = dict(peak=0., min_jacobian=float("inf"), native=None)
    for k in range(0, len(t), 12):
        sample = Sample(seed, space, t[k:k + 12], u)
        q = sample.score(c)
        if q["peak"] > out["peak"]:
            out["peak"], out["native"] = q["peak"], q["native"]
        out["min_jacobian"] = min(out["min_jacobian"], q["min_jacobian"])
    return out


def transfer_warm(path, space):
    """Carry the actual prior polynomial map into the compact support space."""
    with np.load(path, allow_pickle=False) as q:
        if str(q["metric"]) != DESIGN or str(q["underlying_material"]) != MAP:
            raise ValueError("foreign material continuation state")
        knots = q["knots"].copy()
        actual = q["coefficients"].copy()
    if actual.shape[2] > space.m:
        raise ValueError("warm transfer would discard angular modes")
    old = BSpline(knots, np.pad(actual.transpose(1, 0, 2),
                               ((3, 3), (0, 0), (0, 0))), 3)
    breaks = np.unique(np.r_[knots[(knots >= 0) & (knots <= END)], CUTS])
    stations = np.unique(np.r_[breaks, breaks[:-1] + .25 * np.diff(breaks),
                               breaks[:-1] + .5 * np.diff(breaks),
                               breaks[:-1] + .75 * np.diff(breaks)])
    values = old(stations)
    fitted = np.linalg.lstsq(space.bs(stations),
                            values.reshape(len(stations), -1), rcond=1e-13)[0]
    fitted = fitted.reshape(space.n, 2, actual.shape[2]).transpose(1, 0, 2)
    # Identical local knot supports represent identical exact cubic functions.
    matched = 0
    for i in range(space.n):
        for j in range(actual.shape[1]):
            if np.array_equal(space.bs.t[i + 3:i + 8], knots[j + 3:j + 8]):
                fitted[:, i] = actual[:, j]
                matched += 1
                break
    out = np.zeros((2, space.n, space.m))
    out[:, :, :actual.shape[2]] = fitted
    emit("warm_coordinate_transfer", source_sha256=sha(path),
         identical_radial_columns=matched, total_radial_columns=space.n,
         changed_end_support=END, angular_modes_retained=actual.shape[2])
    return np.stack([c / scale for c, scale in zip(out, space.scales)]).ravel()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--modes", type=int, default=14)
    parser.add_argument("--rounds", type=int, default=8)
    parser.add_argument("--mu", type=float, default=.4)
    parser.add_argument("--field-penalty", type=float, default=100.)
    parser.add_argument("--trust", type=float, default=.004)
    parser.add_argument("--waves", type=int, default=7)
    parser.add_argument("--resume", type=Path)
    parser.add_argument("--warm", type=Path)
    parser.add_argument("--physical-seed", type=Path)
    parser.add_argument("--physical-state", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    seed = Seed(args.directory, args.physical_seed, args.physical_state)
    space = Space(args.modes)
    t = np.unique(np.r_[np.linspace(0, END, 261), CUTS,
                        (CUTS[1:] + CUTS[:-1]) / 2,
                        seed.g.base.ends[seed.g.base.ends <= END],
                        .11464285714285716, .182957672])
    u = np.unique(np.r_[np.linspace(0, np.pi / 2, 161),
                        .027240391996316563, .1324])
    work = Sample(seed, space, t, u)
    gt = np.unique(np.r_[np.linspace(0, END, 367),
                         t[:-1] + .37 * np.diff(t)])
    gu = np.unique(np.r_[np.linspace(0, np.pi / 2, 229),
                         u[:-1] + .31 * np.diff(u)])
    guard = Sample(seed, space, gt, gu)
    c = np.zeros(space.size)
    if args.warm:
        warm = transfer_warm(args.warm, space)
        base, held = work.score(c), guard.score(c)
        choices = []
        for fraction in (1., .5, .25, .1):
            candidate = fraction * warm
            try:
                a, b = work.score(candidate), guard.score(candidate)
            except ArithmeticError:
                continue
            emit("warm_transfer_audit", fraction=fraction, work=a, guard=b)
            if a["peak"] < base["peak"] and b["peak"] < held["peak"]:
                choices.append((max(a["peak"], b["peak"]), candidate, fraction))
        if choices:
            _, c, fraction = min(choices, key=lambda x: x[0])
            emit("accepted_warm_transfer", fraction=fraction,
                 source_sha256=sha(args.warm))
        else:
            emit("rejected_warm_transfer", reason="no improvement on both denser grids",
                 source_sha256=sha(args.warm))
    if args.resume:
        with np.load(args.resume, allow_pickle=False) as q:
            assert str(q["design"]) == DESIGN and str(q["original_map"]) == MAP
            assert np.array_equal(q["knots"], space.bs.t)
            assert q["coefficients"].shape == (2, space.n, space.m)
            c = q["coefficients"].ravel().copy()
    e, s, _ = work.evaluate(c, True)
    rng = np.random.default_rng(1327)
    test = rng.normal(size=space.size); test /= np.linalg.norm(test)
    dc = np.einsum("ijkab,kij->ijab", s, space.fields(test, work.tables))
    eps = 2e-7
    actual = (work.evaluate(c + eps * test)[0] -
              work.evaluate(c - eps * test)[0]) / (2 * eps)
    error = float(abs(actual - dc).max())
    if error > 1e-7:
        raise ArithmeticError(("true material differential", error))
    emit("fixed_design_start", design=DESIGN, physical_parent=seed.physical_identity,
         original_map=MAP, common_native_support=[0., END],
         work_grid=[len(t), len(u)], guard_grid=[len(gt), len(gu)],
         work=work.score(c), guard=guard.score(c), derivative_error=error)
    del e, s, dc, actual, test
    gc.collect()
    for iteration in range(args.rounds):
        before, held = work.score(c), guard.score(c)
        d = direction(work, c, args.mu, args.trust, args.waves, args.field_penalty)
        accepted = None
        for alpha in (1., .5, .25, .1, .04, .012, .004):
            trial = c + alpha * d
            try:
                a, b = work.score(trial), guard.score(trial)
            except ArithmeticError:
                continue
            if a["peak"] < before["peak"] - 1e-9 and b["peak"] < held["peak"] - 1e-9:
                accepted = trial, a, b, alpha
                break
        if accepted is None:
            emit("no_true_step", iteration=iteration, work=before, guard=held)
            break
        c, a, b, alpha = accepted
        path = args.output / ("material-%02d.npz" % (iteration + 1))
        temporary = path.with_suffix(".tmp.npz")
        np.savez_compressed(temporary, coefficients=c.reshape(2, space.n, space.m),
                            knots=space.bs.t, design=DESIGN, original_map=MAP,
                            unchanged_interior_physical_parent=seed.physical_identity,
                            fixed_interior_metric=SHOULDER, support_end=END,
                            parameter_modes=space.m,
                            definition="P_new=P_3675+(a,b), zero two-jets at 0,.99")
        temporary.replace(path)
        emit("saved_true_material_step", iteration=iteration, fraction=alpha,
             state=path.name, state_sha256=sha(path), work=a, guard=b,
             physical_image_changed=False, global_chart_certificate=False)
    old_t, old_u = original_grid(seed.g, seed.ch)
    old_t = old_t[old_t <= END]
    second_t = np.unique(np.r_[gt, gt[:-1] + .23 * np.diff(gt)])
    second_u = np.unique(np.r_[gu, gu[:-1] + .23 * np.diff(gu)])
    for label, tt, uu in (("original_offset", old_t, old_u),
                          ("independent_refined", second_t, second_u)):
        before = independent(seed, space, np.zeros_like(c), tt, uu)
        after = independent(seed, space, c, tt, uu)
        receipt = dict(grid=label, sites=[len(tt), len(uu)],
                       scope="native 0<=t<=.99 only; new metric and physical seed agree here",
                       before=before, after=after, design=DESIGN)
        (args.output / (label + ".json")).write_text(json.dumps(receipt) + "\n")
        emit("independent_interior_audit", **receipt)


if __name__ == "__main__":
    main()

