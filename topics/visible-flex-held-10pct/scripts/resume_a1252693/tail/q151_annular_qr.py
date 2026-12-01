"""Stream every two-point tangent row of the undivided physical annulus."""
import numpy as np
from scipy.linalg import solve_triangular
from annulus_lobatto import physical, interpolated


def solve_physical(model, t, y, v, exterior_units):
    n, k = y.shape
    m = model.M
    dt = np.diff(t)
    ym, vm = interpolated(y, v, dt, .5)
    tm = (t[:-1] + t[1:]) / 2
    bl, br = model.bc_jac(y[0], y[-1])
    assert not np.any(bl[:m]) and not np.any(br[m:])
    sizes = dict(node=0.)
    def blocks():
        for start in range(0, n - 1, 8):
            stop = min(start + 8, n - 1)
            ix, jx = slice(start, stop + 1), slice(start, stop)
            _, _, fy, fv = physical(model, t[ix], y[ix], v[ix], True)
            dv = np.linalg.solve(fv, -fy)
            sizes['node'] = max(sizes['node'], float(np.max(abs(fv @ dv + fy))))
            _, _, fy, fv = physical(model, tm[jx], ym[jx], vm[jx], True)
            d = dt[jx, None, None]
            left = fy / 2 - 1.5 * fv / d + (d * fy / 8 - fv / 4) @ dv[:-1]
            right = fy / 2 + 1.5 * fv / d + (-d * fy / 8 - fv / 4) @ dv[1:]
            for j in range(stop-start):
                yield start+j, left[j], right[j]
            if stop == n - 1:
                sizes['outer'] = dv[-1]
    # Columns of Q parameterize every homogeneous interior function that
    # satisfies the actual native tangent condition at the first cut.
    Q = np.empty((n, k, m))
    back = np.empty((n-1, m, m))
    Q[0] = np.linalg.qr(bl[m:].T, mode='complete')[0][:,k-m:]
    for i, left, right in blocks():
        row = np.concatenate([left @ Q[i], right], axis=1)
        col, r = np.linalg.qr(row.T, mode='complete')
        z = col[:,k:]
        Q[i+1], u = np.linalg.qr(z[m:], mode='reduced')
        back[i] = solve_triangular(u.T, z[:m].T, lower=True, check_finite=False).T
    rhs = np.eye(m) / exterior_units
    c = np.linalg.solve(br[:m] @ Q[-1], rhs)
    x = np.empty_like(Q)
    x[-1] = Q[-1] @ c
    for i in range(n-2, -1, -1):
        c = back[i] @ c
        x[i] = Q[i] @ c
    zero = np.zeros((k,m))
    zero[:m] = rhs
    defect = float(np.max(abs(bl @ x[0] + br @ x[-1] - zero)))
    norm = float(np.max(np.sum(abs(bl)+abs(br),axis=1)))
    for i, left, right in blocks():
        defect = max(defect,float(np.max(abs(left @ x[i]+right @ x[i+1]))))
        norm = max(norm,float(np.max(np.sum(abs(left)+abs(right),axis=1))))
    bw = defect / (norm * np.max(abs(x)) + np.max(abs(rhs)))
    assert np.isfinite(x).all() and bw < 1e-11, (defect,bw)
    return x, sizes['outer'], sizes['node'], defect, float(bw)
