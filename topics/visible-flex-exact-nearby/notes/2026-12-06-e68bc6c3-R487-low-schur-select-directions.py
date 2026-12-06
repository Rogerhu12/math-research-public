"""Select only the undetermined finite physical directions for a later interval residual.

The predecessor's directed full-form inertia is reused. This diagnostic does
not bound a new continuum singular value. All design field vectors are local
runner files; the committed receipt contains scalar prices and hashes only.
"""
import hashlib
import json
import os
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import LinearOperator, splu, spsolve_triangular, svds


def panel_matrix(raw, power, channel, m, sine=False):
    modes = np.arange(m+1)
    i, j = modes[:, None], modes[None, :]
    moments = raw[:, power, channel, :]
    if sine:
        return -1.5*j*(moments[:, i+j] + np.sign(j-i)*moments[:, np.abs(i-j)])
    return .5*(moments[:, np.abs(i-j)] + moments[:, i+j])


def system(header, raw, m):
    grid = np.array(header["grid"])
    h = np.diff(grid)
    e = m+1
    ne, n = h.size, grid.size*e
    j = np.arange(e)
    ij = 9*j[:, None]*j[None, :]
    plus, dif = j[:, None]+j[None, :], abs(j[:, None]-j[None, :])
    D = panel_matrix(raw, 0, 0, m)
    btot, bright = (panel_matrix(raw, k, 1, m, True) for k in (0, 1))
    bleft = btot-bright
    pot = []
    for k in range(3):
        angular = raw[:, k, 2]
        pot.append(panel_matrix(raw, k, 3, m)+.5*ij*(angular[:, dif]-angular[:, plus]))
    dt = h[:, None, None]
    kinetic = D/dt
    ll = -kinetic+bleft+bleft.transpose(0, 2, 1)-dt*(pot[0]-2*pot[1]+pot[2])
    rr = -kinetic-bright-bright.transpose(0, 2, 1)-dt*pot[2]
    lr = kinetic+bright-bleft.transpose(0, 2, 1)-dt*(pot[1]-pot[2])
    diagonal = np.zeros((ne+1, e, e))
    diagonal[:-1] += ll
    diagonal[1:] += rr
    sources = np.zeros((3, ne+1, e))
    for k, (gi, fi) in enumerate([(4, 5), (-1, 6), (7, 8)]):
        gs = raw[:, 0, gi, :e] if gi >= 0 else 0.
        sources[k, :-1] += h[:, None]*(raw[:, 0, fi, :e]-raw[:, 1, fi, :e])-gs
        sources[k, 1:] += h[:, None]*raw[:, 1, fi, :e]+gs
    for side, p in enumerate(header["ports"]):
        v, normal, jac = (np.asarray(p[s]) for s in ("v", "p", "J"))
        q = np.arange(v.size)
        di = j[:, None]
        diff = abs(di-q[None, :])
        summ = di+q[None, :]
        d = .5*(np.asarray(p["radial"])[diff]+np.asarray(p["radial"])[summ])
        bs = -1.5*q[None, :]*(np.asarray(p["mixed"])[summ]+np.sign(q[None, :]-di)*np.asarray(p["mixed"])[diff])
        ix = -1 if side else 0
        # scalarPolarPort returns p and J in increasing bridge time at BOTH mouths.
        # Integration by parts contributes +flux at the north and -flux at the south.
        orientation = 1 if side else -1
        cap = orientation*(d@jac[:, :e] + bs[:, :e])
        reference = .143429934 if side else .225620999
        rates = np.diag(cap)[1:]/(1.5*j[1:])
        if np.max(np.abs(rates-reference)) > .002:
            raise ValueError("polar principal sign or normalization mismatch "+str((side,rates,reference)))
        diagonal[ix] += cap
        sources[0, ix] += orientation*(d@(2*p["mass"]*(normal-jac@v)))
    indices = np.empty(3*ne+1, dtype=np.int32)
    blocks = np.empty((3*ne+1, e, e))
    pointers = [0]
    k = 0
    for t in range(ne+1):
        if t:
            indices[k], blocks[k] = t-1, lr[t-1].T
            k += 1
        indices[k], blocks[k] = t, diagonal[t]
        k += 1
        if t<ne:
            indices[k], blocks[k] = t+1, lr[t]
            k += 1
        pointers.append(k)
    a = sparse.bsr_matrix((blocks, indices, pointers), shape=(n, n)).tocsc()
    gauges = np.zeros((2, n))
    gauges[0, [0, n-e]] = [1, -1]
    ga = header["anchor"]*e
    gauges[1, ga+1:ga+e] = (1-.43**2)*j[1:]*.43**(j[1:]-1)
    columns = sources.reshape(3, n)
    J = sparse.bmat([[a, sparse.csc_matrix(columns[:2].T*np.array([1/16, 1.]))],
                     [sparse.csc_matrix(gauges), sparse.csc_matrix((2, 2))]], format="csc")
    norms = np.where(j, .5, 1.)
    main = np.zeros((ne+1, e))
    mo = h[:, None]*(1+9*j*j)*norms[None, :]
    kk = norms[None, :]/h[:, None]
    main[:-1] = kk+mo/3
    main[1:] += kk+mo/3
    off = -kk+mo/6
    diagL, subL = np.empty_like(main), np.empty_like(off)
    diagL[0] = np.sqrt(main[0])
    for t in range(ne):
        subL[t] = off[t]/diagL[t]
        diagL[t+1] = np.sqrt(main[t+1]-subL[t]**2)
    L = sparse.diags([diagL.ravel(), subL.ravel()], [0, -e], shape=(n, n), format="csr")
    L = sparse.block_diag([L, sparse.eye(2)], format="csr")
    return J, L, gauges, columns, sources, grid


def direction_receipt(header, raw, m, destination):
    jac, l, gauge, columns, sources, grid = system(header, raw, m)
    length = jac.shape[0]
    # Eliminate the sparse meridional core; the two gauges form the dense last rows.
    lu = splu(jac, permc_spec="COLAMD")
    def inverse(x, transpose=False):
        return l.T @ lu.solve(l @ x, trans="T" if transpose else "N")
    def vinv(x):
        return inverse(x, True)
    op = LinearOperator(jac.shape, matvec=inverse, rmatvec=vinv, dtype=np.float64)
    u, s, vt = svds(op, k=4, which="LM", v0=np.linspace(-.85, 1., length), tol=2.e-10, ncv=24)
    order = np.argsort(s)[::-1]
    u, s, v = u[:, order], s[order], vt[order].T
    right = spsolve_triangular(l.T.tocsr(), u, lower=False)
    left = spsolve_triangular(l.T.tocsr(), v, lower=False)
    def dual(x):
        return spsolve_triangular(l, x, lower=True)
    nominalColumns = np.linalg.norm(dual(np.vstack([columns.T,np.zeros((2,3))])),axis=0)
    if np.any(np.abs(nominalColumns-np.array([2.21734,.382991,1.45435])) > .04):
        raise ValueError("independent material column normalization failed "+str(nominalColumns))
    rightres = dual(jac @ right) - v/s
    leftres = dual(jac.T @ left) - u/s
    nr, nl = np.linalg.norm(rightres, axis=0), np.linalg.norm(leftres, axis=0)
    e = m+1
    radii = np.array([4.65, 6.60])
    memberships = np.digitize(grid, radii)
    def breakdown(x):
        field = x[:-2].reshape(grid.size, e, 4)**2
        return {"angular": field.sum(axis=0).T.tolist(),
                "southMiddleNorth": np.stack([field[memberships==i].sum(axis=(0, 1)) for i in range(3)], axis=1).tolist(),
                "borderCoordinates": x[-2:].T.tolist()}
    data = {"m": m, "nominalSmallSingular": (1/s).tolist(), "right": breakdown(u), "left": breakdown(v),
            "projected": (left.T @ (jac @ right)).tolist(), "nominalColumnNorms": nominalColumns.tolist(),
            "nominalResidualRight": nr.tolist(), "nominalResidualLeft": nl.tolist(),
            "rawRightGauges": (gauge@right[:-2]).T.tolist(),
            "rawLeftColumnPairEtaKwMetric": (columns@left[:-2]).T.tolist(),
            "rightCoefficientHash": hashlib.sha256(right.astype('<f8').tobytes()).hexdigest(),
            "leftCoefficientHash": hashlib.sha256(left.astype('<f8').tobytes()).hexdigest()}
    np.savez(destination/("selected-m%d.npz"%m),right=right[:,:2],left=left[:,:2])
    return data


def main():
    dest = Path(sys.argv[1])
    head = json.loads((dest/'directional-head.json').read_text())
    datafile = dest/'directional-head.bin'
    if hashlib.sha256(datafile.read_bytes()).hexdigest() != head["coefficientHash"]:
        raise ValueError("sample coefficient hash mismatch")
    raw = np.memmap(datafile, dtype='<f8', mode='r').reshape(len(head["grid"])-1, 3, 9, 2*head["m"]+1)
    for m in (3, 7):
        report = direction_receipt(head, raw, m, dest)
        print("SELECTED_WEAK_DIRECTIONS "+json.dumps(report, separators=(",",":")), flush=True)


if __name__ == "__main__":
    main()
