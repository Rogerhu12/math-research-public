"""Joint material and physical corrections against the actual frozen first surface metric."""
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.optimize import linprog

from affine_conformal_rows import Periods
from actual_integrable_bent_cylinder_torus_step import points, unique_rows, sample_disks, distances, period_record, report
from finite_cylindrical_world_cones import shape, spectrum
from protect_tensor_peaks_and_move_actual_marked_periods import DEN, install, jets, curve, contraction, harmonic, signed_rows, terminal_budget
from true_fixed_tensor_on_compact_contact_material_charts import d2, required_marks

R = 3 / 16
CENTERS = points((8, 8), .5)


def gram(T):
    return T @ T.swapaxes(-1, -2)


def initial_metric(B, q):
    return gram(B.jets(0., q)[:, 1:3])


def marked_mask(marks):
    return np.array([any(d2(tuple(Fraction(float(x)) for x in c), m) <= Fraction(3, 16)**2
                         for m in marks) for c in CENTERS])


def contact_rows(Y, target, basis, normals, count):
    defect, L, U, V = spectrum(Y[:, 1:3], target)
    top = np.argsort(defect.ravel())[-count:]
    p, sign = np.unravel_index(top, defect.shape)
    v = V[p, :, sign]
    u = np.einsum('ni,nij->nj', v, L[p])
    z = np.einsum('ni,nia->na', v, U[p])
    hess = Y[p][:, [3, 4, 4, 5]].reshape(-1, 2, 2, 3)
    sigma = (2 * (2*sign-1))[:, None]
    dp = np.einsum('ni,nij->nj', u, basis[p, 1:3])
    world = sigma * (z @ normals.T) * dp
    directional_velocity = np.einsum('na,nia->ni', z, Y[p, 1:3])
    derivative_velocity = np.einsum('na,nj,njia->ni', z, u, hess)
    material = sigma[:, :, None] * (dp[:, :, None]*directional_velocity[:, None, :]
                                    + basis[p, 0, :, None]*derivative_velocity[:, None, :])
    return defect.ravel()[top], np.hstack((world, material.reshape(len(p), -1))), p, sign, u


def material_tangents(B, t, q, basis, world, chart):
    moved = (q + basis[:, 0] @ chart) % 1
    jac = np.eye(2)[None] + basis[:, 1:3] @ chart
    T = B.jets(t, moved)[:, 1:3] + jets(moved, CENTERS, R)[:, 1:3] @ world
    return jac @ T


def jacobian_audit(B, q, basis, H):
    t = .431
    Y = B.jets(t, q)
    W = B.jets(t, CENTERS)
    n = np.cross(W[:, 1], W[:, 2])
    n /= np.linalg.norm(n, axis=1)[:, None]
    _, J, p, sign, u = contact_rows(Y, H, basis, n, 50)
    vec = np.cos(np.arange(J.shape[1])*.619)
    vec /= np.linalg.norm(vec)
    w = n*vec[:len(n), None]
    m = vec[len(n):].reshape(-1, 2)
    e = 2e-7
    vals = []
    for h in (e, -e):
        T = material_tangents(B, t, q[p], basis[p], h*w, h*m)
        Z = np.einsum('ni,nia->na', u, T)
        vals.append((2*sign-1)*np.sum(Z*Z, axis=1))
    return float(np.max(abs((vals[0]-vals[1])/(2*e) - J @ vec)))


def field_at_knot(B, t, q, b, H, hq, hb, hgrid, center, gq, gb, blocked):
    m = len(CENTERS)
    if t == 0:
        return np.zeros((m, 3)), np.zeros((m, 2)), [0., 0., 0., 0.]
    W = B.jets(t, CENTERS)
    normal = np.cross(W[:, 1], W[:, 2])
    normal /= np.linalg.norm(normal, axis=1)[:, None]
    Y = B.jets(t, q)
    defects, rows, _, _, _ = contact_rows(Y, H, b, normal, 260)
    peak = defects.max()
    P, area, J = harmonic(B.jets(t, hq), hb, normal, hgrid)
    goal = np.r_[contraction(P, center[0]), np.log(center[1]/area)]
    geometry, G = signed_rows(B.jets(t, gq), gb, normal, B.g['fun'], float(B.cap)/10, 90)
    scales = np.r_[np.full(m, .008), np.full(2*m, 1/512)]
    if t == 1:
        scales[:m][blocked] = 0.
        scales[m:][np.repeat(blocked, 2)] = 0.
    d = len(scales)
    # The optimization has signed controls, one common progress variable, and absolute-value auxiliaries.
    Prows = rows * scales
    Grow = np.hstack((G, np.zeros((len(G), 2*m)))) * scales
    gram_drop = min(.04, .18*peak)
    track = np.vstack((np.column_stack((Prows, np.full(len(rows), gram_drop))),
                       np.column_stack((Grow, np.zeros(len(G))))))
    bounds = np.r_[peak-defects+2e-8, np.maximum(.9991, geometry+2e-8)-geometry]
    A = np.vstack((np.column_stack((track, np.zeros((len(track), d)))),
                   np.column_stack((np.eye(d), np.zeros(d), -np.eye(d))),
                   np.column_stack((-np.eye(d), np.zeros(d), -np.eye(d)))))
    E = np.zeros((3, 2*d+1)); E[:, :m] = J*scales[:m]; E[:, d] = -goal
    lp = linprog(np.r_[np.zeros(d), -1., np.full(d, .00005/d)],
                 A_ub=A, b_ub=np.r_[bounds, np.zeros(2*d)], A_eq=E, b_eq=np.zeros(3),
                 bounds=[(-1., 1.)]*d + [(0., 1.)] + [(0., 1.)]*d, method='highs')
    if not lp.success or lp.x[d] < 2e-8:
        return np.zeros((m, 3)), np.zeros((m, 2)), [peak, 0., float(np.linalg.norm(goal)), float(lp.status)]
    x = scales*lp.x[:d]
    return normal*x[:m, None], x[m:].reshape(m, 2), [peak, lp.x[d], float(np.linalg.norm(goal)), float(np.max(abs(E@lp.x)))]


def geometry_cap(fields):
    # Degree one material charts. Each coordinate interval of length 2R meets at most
    # four sites of spacing 1/8. The exact supremum of the scalar bump gradient is <2/R.
    largest = max(sum(int(a)**2 for a in row) for row in fields.reshape(-1, 2))
    lip2 = Fraction(16**2*4*largest, DEN**2) / Fraction(3, 16)**2
    if lip2 >= 1:
        raise ArithmeticError(('material chart derivative', lip2))
    return [lip2.numerator, lip2.denominator]


def price(B, times, q, wt, mt, clock, gains):
    basis = jets(q, CENTERS, R)
    H = initial_metric(B, q); old = B.oldref.at(q)
    errors = np.zeros((len(gains), 2)); previous = np.zeros_like(errors)
    at = np.zeros((len(gains), 2, 3))
    for t in times:
        W = curve(wt, t, clock); M = curve(mt, t, clock)
        base = B.jets(t, q)[:, 1:3]
        for i, h in enumerate(gains):
            T = material_tangents(B, t, q, basis, h*W, h*M) if h else base
            f = spectrum(T, H)[0]
            previous[i] = np.maximum(previous[i], spectrum(T, old)[0].max(0))
            for a in range(2):
                j = int(f[:, a].argmax())
                if f[j, a] > errors[i, a]:
                    errors[i, a] = f[j, a]
                    at[i, a] = [t, *q[j]]
    return errors, previous, at


def main():
    ctx.prec = 170
    out = Path('world'); out.mkdir(exist_ok=True)
    B, parent, saved, prior, cache_error = install(Path('previous'))
    blocked = marked_mask(required_marks(B))
    gq = unique_rows(np.vstack((points((39, 45), .641), B.g['q'][::3], sample_disks(B.patches, 23))))
    q = unique_rows(np.vstack((points((41, 47), .313), saved['material_sites'][::5])))
    hgrid = (35, 39); hq = points(hgrid)
    b, hb, gb = [jets(x, CENTERS, R) for x in (q, hq, gq)]
    H = initial_metric(B, q)
    h0 = Periods(B.jets(0., hq)[:, 1:3].reshape(*hgrid, 2, 3))
    center = (h0.H, h0.density.mean())
    fd = jacobian_audit(B, q, b, H)
    if fd > 2e-5:
        raise ArithmeticError(('coupled world/material tensor derivative', fd))
    clock = np.unique(np.r_[B.ts[::8], B.ts[[0,1,2,3,23,77,139,140,144,164,168,191,192,193,194,195,291,327,-1]], (np.arange(33)+.413)/33])
    wi, mi, stats = [], [], []
    for t in clock:
        w, m, s = field_at_knot(B, t, q, b, H, hq, hb, hgrid, center, gq, gb, blocked)
        wi.append(np.rint(DEN*w).astype(np.int64)); mi.append(np.rint(DEN*m).astype(np.int64)); stats.append(s)
    wi, mi = np.array(wi), np.array(mi)
    if wi[0].any() or mi[0].any() or wi[-1, blocked].any() or mi[-1, blocked].any():
        raise ArithmeticError('initial surface or fixed endpoint labels')
    lip2 = geometry_cap(mi)
    np.savez_compressed(out/'joint_normal_and_positive_material_chart_against_the_true_initial_gram.npz',
                        clock=clock, centers=CENTERS, radius=R, world=wi, material=mi, denominator=DEN, broad_parent=prior['physically_selected'])
    gains = [0., 1., .5, .25, .125, .0625]
    ts = np.unique(np.r_[clock, (np.arange(77)+.397)/77, B.ts[::4]])
    small, small_old, where = price(B, ts, q, wi, mi, clock, gains)
    subset = [0]+[i for i in range(1, len(gains)) if small[i].max()<small[0].max()-1e-8]
    # Physical marked harmonics are invariant under the proven identity-isotopic material map.
    ht = np.unique(np.r_[saved['period_times'], clock, (np.arange(43)+.471)/43])
    grid = (47, 53); hq = points(grid); hb = jets(hq, CENTERS, R)
    h0 = Periods(B.jets(0., hq)[:, 1:3].reshape(*grid, 2, 3)); A0 = h0.density.mean()
    prevH = B.oldref.period(grid); hc, area = [], []
    for t in ht:
        T = B.jets(t, hq)[:, 1:3]; dT = hb[:, 1:3]@curve(wi, t, clock)
        states = [Periods((T+g*dT).reshape(*grid, 2, 3)) for g in gains]
        hc.append([p.H for p in states]); area.append([p.density.mean() for p in states])
    hc = np.asarray(hc); area = np.asarray(area)
    periods = [[float(distances(hc[:, i], h0.H).max()), *period_record(hc[:, i], ht, B.ts),
                float(np.abs(np.log(area[:, i]/A0)).max()), float(distances(hc[:, i], prevH).max())] for i in range(len(gains))]
    subset = [i for i in subset if periods[i][0]<=periods[0][0]+2e-8]
    held = np.unique(np.r_[saved['reference_times'], clock, (np.arange(83)+.719)/83])
    sites = unique_rows(np.vstack((saved['material_sites'], q, points((57, 67), .431))))
    res, old, active = price(B, held, sites, wi, mi, clock, [gains[i] for i in subset])
    eligible = [i for j, i in enumerate(subset) if i and res[j].max()<res[0].max()-1e-8]
    ge = unique_rows(np.vstack((gq, points((55, 61), .259), sample_disks(B.patches, 41))))
    gete = np.unique(np.r_[ht, B.ts, (np.arange(73)+.427)/73]); basis = jets(ge, CENTERS, R)
    costs = {i: np.zeros(4) for i in [0,*eligible]}; failed = {}
    if eligible:
        for t in gete:
            W = B.jets(t, ge); change = basis@curve(wi, t, clock)
            for i in costs:
                if i in failed: continue
                try: z = shape(W+gains[i]*change, B.g['fun'], float(B.cap)/10)[0].max(0)
                except (ArithmeticError, np.linalg.LinAlgError) as exc:
                    if not i: raise
                    failed[i] = [float(t), str(exc)]; continue
                if not np.isfinite(z).all(): raise ArithmeticError('nonfinite physical geometry')
                costs[i] = np.maximum(costs[i], z)
                if i and costs[i].max() >= 1: failed[i] = [float(t), float(costs[i].max())]
    terminal = terminal_budget(wi[-1], CENTERS, R)
    image = [str((arb(B.endpoint['image'])-g*terminal).lower()) for g in gains]
    ok = [i for i in eligible if i not in failed and costs[i].max()<1 and arb(image[i])>0]
    selected = min(ok, key=lambda i: res[subset.index(i)].max()) if ok else 0
    rec = dict(physical_parent=prior['physically_selected'], incoming_endpoint=B.endpoint, fixed_metric='initial raw physical Gram after the incoming world selection and before all new increments', old_product=B.oldref.sha,
               initial_Dcap=str(B.cap), sampled_initial_period_distance_to_old_product=float(distances(h0.H[None], prevH).max()), chart_lip_squared_upper=lip2,
               period_rows='max marked H distance to actual H0, period_record, max absolute log(A/A0), max distance to old Href', chart_derivative_fd=fd, cached_six_jet_error=cache_error,
               knots=[len(clock),len(q)], knot_progress=[float(v) for v in np.quantile(np.asarray(stats)[:,1],[0,.25,.5,.75,1])], gains=gains,
               working=[len(ts),len(q)], working_peak=small.tolist(), working_old_product=small_old.tolist(), period_times=len(ht), periods=periods, independent=[len(held),len(sites)],
               subset=subset, peak=res.tolist(), old_product_peak=old.tolist(), active=active.tolist(), geometry_grid=[len(gete),len(ge)] if eligible else [0,0],
               geometry={str(i):v.tolist() for i,v in costs.items()} if eligible else {}, failed=failed, terminal_image=image, unchanged_signed=B.endpoint['signed'],
               eligible=eligible, selected=selected)
    report(out,'whole_physical_and_true_material_step_toward_the_single_frozen_first_surface_metric.json',rec)
    print('whole coupled frozen first metric verdict',rec,flush=True)


if __name__ == '__main__':
    main()
