"""Additional finite coorientation contacts for the actual complete family.

The complete metric grids are unchanged. KG_SEARCH_MIN only chooses where
this EXTRA numerical search guard is imposed; it is not a proof of the sign
of the exact reference curvature or of a continuous positive-curvature branch.
The normal convention is the same -cross(X_v, X_u) used by the actual sparse
curvature differential.
"""
import gc
import numpy as np

KG_SEARCH_MIN = 1e-10
DEBT_TOLERANCE = 1e-10


def components(V, U, A, M, D):
    cross = np.cross(V, U)
    area = np.linalg.norm(cross, axis=-1)
    normal = -cross / area[..., None]
    E = np.sum(V*V, axis=-1)
    F = np.sum(V*U, axis=-1)
    p = 1/np.sqrt(E)
    q = -F*p/area
    r = 1/(area*p)
    L = np.sum(normal*A, axis=-1)
    N = np.sum(normal*D, axis=-1)
    mixed = np.sum(normal*M, axis=-1)
    aa = p*p*L
    bb = p*(q*L+r*mixed)
    dd = q*q*L+2*q*r*mixed+r*r*N
    return aa+dd, np.hypot(aa-dd, 2*bb)


def install(C, sliced):
    R = C.R
    original_geometry = R.geometry_ok
    original_contacts = C.Contacts
    original_linprog = C.linprog

    def strict_linprog(*args, **kwargs):
        options = dict(kwargs.pop('options', {}))
        options.update(threads=1, primal_feasibility_tolerance=1e-9,
                       dual_feasibility_tolerance=1e-9)
        return original_linprog(*args, options=options, **kwargs)

    C.linprog = strict_linprog

    class Grid(sliced.Grid):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            frame = self.base[0]
            trace, gap = components(*[frame[..., k, :] for k in (1, 2, 3, 4, 5)])
            self.cone_sign = np.where(trace >= 0., 1., -1.)
            self.cone_mask = np.asarray(self.kg > KG_SEARCH_MIN)
            baseline = .5*(self.cone_sign*trace-gap)
            self.cone_floor = np.maximum(0., .25*np.minimum(
                baseline, np.maximum(self.kg, 0.)/self.s.curvature_search))
            self.cone_floor[~self.cone_mask] = 0.
            R.emit('actual-extra-coorientation-search-domain',
                   grid=self.label, gaussian_search_minimum=KG_SEARCH_MIN,
                   positive_material_points=int(np.count_nonzero(self.cone_mask)),
                   all_material_points=int(np.prod(self.point_shape[1:])),
                   all_original_metric_points_retained=True,
                   exact_reference_sign_certified=False,
                   whole_continuous_proof=False)
            sliced.discard(self.base)

        def cone_debts(self, c, details=False):
            storage = np.full(self.point_shape, -np.inf) if details else None
            count = int(np.count_nonzero(self.cone_mask))
            worst, smallest, location = -np.inf, np.inf, None
            times = self.h.copy()
            if count:
                for ih, phase in enumerate(times):
                    with self.slice(ih):
                        frame = self.base[0]
                        six = [frame[..., k, :]+self.apply(c, k)[0]
                               for k in (1, 2, 3, 4, 5)]
                        trace, gap = components(*six)
                        lower = .5*(self.cone_sign*trace-gap)
                        debt = self.cone_floor-lower
                    finite = np.isfinite(lower)
                    debt = np.where(finite, debt, np.inf)
                    score = np.where(self.cone_mask, debt, -np.inf)
                    if details:
                        storage[ih] = score
                    selected = lower[self.cone_mask]
                    smallest = min(smallest, float(np.min(
                        np.where(np.isfinite(selected), selected, -np.inf))))
                    ix, iu = np.unravel_index(int(np.argmax(score)), score.shape)
                    value = float(score[ix, iu])
                    if value > worst:
                        worst = value
                        chart, x = self.labels[ix]
                        location = dict(chart=int(chart), x=float(x),
                            u=float(self.u[iu]), h=float(phase),
                            target_gaussian=float(self.kg[ix, iu]),
                            sign=float(self.cone_sign[ix, iu]),
                            floor=float(self.cone_floor[ix, iu]),
                            signed_minimum=float(lower[ix, iu]))
                    sliced.discard(self.base)
            result = dict(coorientation_max_debt=max(0., worst) if count else 0.,
                coorientation_signed_minimum=smallest if count else None,
                coorientation_worst=location,
                coorientation_positive_material_points=count,
                coorientation_time_slices=len(times),
                gaussian_search_minimum=KG_SEARCH_MIN,
                exact_reference_sign_certified=False,
                whole_continuous_proof=False)
            return (result, storage) if details else result

        def evaluate(self, c, details=False):
            value = super().evaluate(c, details)
            if details:
                value[0].update(self.cone_debts(c))
            else:
                value.update(self.cone_debts(c))
            return value

    class Contacts(original_contacts):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.cone_fixture_done = False

        def add(self, candidate):
            super().add(candidate)
            count_before = len(self.walls)
            checks = []
            summaries = []
            for ig, grid in enumerate(self.gs):
                observation, debt = grid.cone_debts(candidate, True)
                summaries.append(observation)
                for at in C.sites(grid, debt, -.003, per_chart=3):
                    _, ix, iu = at
                    sign = float(grid.cone_sign[ix, iu])
                    floor = float(grid.cone_floor[ix, iu])
                    current = C.actual_six(grid, self.c, at)
                    trial = C.actual_six(grid, candidate, at)
                    values, directions = C.principal(trial)
                    signed = sign*values
                    for index in np.flatnonzero(signed <= np.min(signed)+1e-10):
                        covectors, value, pq = C.curvature_covectors(
                            current, directions[:, index], -sign)
                        row = C.coefficient_row(grid, at, covectors)
                        key = ('positive-K-cone', ig, *at, sign,
                               *np.round(np.outer(pq, pq).ravel(), 10))
                        self.walls[key] = (row, value+floor)
                        if not self.cone_fixture_done and len(checks) < 6:
                            checks.append(self.check(grid, at, row,
                                lambda six, p=pq, sg=-sign:
                                C.curvature_functional(six, p, sg)))
                del debt
                gc.collect()
            if checks:
                self.cone_fixture_done = True
                R.emit('actual-extra-coorientation-contact-differentials',
                       errors=checks, whole_continuous_proof=False)
            R.emit('actual-extra-coorientation-contact-set',
                   added_walls=len(self.walls)-count_before,
                   gaussian_search_minimum=KG_SEARCH_MIN,
                   observations=summaries,
                   all_original_metric_points_retained=True,
                   whole_continuous_proof=False)

    def geometry_ok(space, rows, material):
        return (original_geometry(space, rows, material) and
                all(np.isfinite(row['coorientation_max_debt']) and
                    row['coorientation_max_debt'] <= DEBT_TOLERANCE
                    for row in rows))

    C.Contacts = Contacts
    R.B.Grid = Grid
    R.geometry_ok = geometry_ok
    return Grid
