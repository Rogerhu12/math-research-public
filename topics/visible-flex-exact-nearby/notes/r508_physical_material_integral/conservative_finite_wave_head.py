"""Conservative time projection of the physically generated optical sample.
Only the finite reference is certified in R523. This screening command retains
a selected optical window and a specified angular band of the sample.
"""
import argparse, json
from pathlib import Path
import numpy as np
from scipy.special import gammaln, gamma
from scipy.linalg import svd
p = argparse.ArgumentParser()
p.add_argument('data', type=Path)
p.add_argument('--bins', type=int, default=2048)
p.add_argument('--last', type=int, default=128)
p.add_argument('--band', type=int, default=64)
o = p.parse_args()
z = np.load(o.data / 'opt-normal-U-256.npz')
clock = z['st'][1:-1]
field = z['pot'][1:-1]
S = np.pi / 3 * (1114 - 3 * np.sqrt(3)) / 1693
alpha = (1114 - 3 * np.sqrt(3)) / 1693
nb = o.bins
K = o.last
J = 8
idx = np.arange(J, K + 1)
H = min(o.band, 128)
c = np.array([0.0, 0.25, 0.75, 1.0])
cuts = np.linspace(0.005 * S, 0.998 * S, nb + 1)
h = cuts[1] - cuts[0]
T = (cuts[:-1, None] + h * c).ravel()
weights = np.zeros((nb, 4, 256))
g, gwt = np.polynomial.legendre.leggauss(5)

def smooth(x):
    u = np.clip(x, 0.0, 1.0)
    return u * u * (3.0 - 2 * u)
for i in range(256):
    st = clock[:, i].astype(float)
    u = field[:, i].astype(float)
    valid = np.r_[True, np.diff(st) > 2e-13]
    st = st[valid]
    u = u[valid]
    knots = np.unique(np.r_[cuts, st[(st > cuts[0]) & (st < cuts[-1])], S * 0.015, S * 0.995])
    delta = np.diff(knots)
    mid = (knots[1:] + knots[:-1]) / 2
    nodes = mid[:, None] + delta[:, None] * g[None, :] / 2
    v = np.interp(nodes, st, u) * smooth((nodes / S - 0.005) / 0.01) * smooth((0.998 - nodes / S) / 0.003) * gwt[None, :] * delta[:, None] / 2
    bins = np.clip(np.searchsorted(cuts, mid) - 1, 0, nb - 1)
    y = (nodes - cuts[bins, None]) / h
    for l in range(4):
        lagrange = np.ones_like(y)
        for k in range(4):
            if k != l:
                lagrange *= (y - c[k]) / (c[l] - c[k])
        weights[:, l, i] = np.bincount(bins, weights=np.sum(v * lagrange, axis=1), minlength=nb)
F = np.fft.rfft(weights, axis=2).real.reshape(-1, 129) / 256
del weights
X = np.pi * T / S

def coeffs():
    ans = [[1.0]]
    V = 5 / 36
    for j in range(16):
        z = ans[-1]
        out = [0.0] * (len(z) + 1)
        for k, v in enumerate(z):
            if k > 1:
                out[k - 1] += k * v
            out[k + 1] += (k + V / (k + 1)) * v
        ans.append(out)
    return ans
polys = coeffs()

def wave(j, X):
    n = 3 * j
    mu = j * alpha
    cot = 1 / np.tan(X)
    core = (j >= 32) & (abs(cot) <= mu / 20)
    v = np.empty(len(X))
    a, b = (1 / 6, 5 / 6)
    if np.any(core):
        x = mu / 2
        A = np.exp(0.5 * (np.log(x) + sum((gammaln(x + d / 2) - gammaln(x + (1 + d) / 2) for d in (a, b)))))
        sf = 1 + sum(((-1) ** ((l - 1) // 2) * polys[l][1] / (2 ** l * mu ** (l + 1)) for l in range(1, 17, 2)))
        z = np.exp(1j * mu * (X[core] - np.pi / 2)) * sum((np.polynomial.polynomial.polyval(cot[core], row) / (2j * mu) ** l for l, row in enumerate(polys)))
        ph = mu * np.pi / 2 + np.pi / 4
        v[core] = A * np.sin(ph) * z.real + np.cos(ph) * z.imag / (sf * A)
    nth = X[~core] > np.pi / 2
    dX = np.minimum(X[~core], np.pi - X[~core])
    z = np.sin(dX / 2) ** 2
    rc = 3 * 2 ** (-2 / 3) * gamma(2 / 3) / gamma(1 / 3)
    rr = rc * np.exp(gammaln(mu + b) - gammaln(mu + a))
    c = np.sqrt(np.sqrt(3) * mu / (4 * rr))
    ph = np.pi * mu
    slow = np.where(nth, 2 * (np.cos(ph) + np.sin(np.pi / 6 + ph)) / np.sqrt(3), 1)
    fast = rr * np.where(nth, -2 * (np.sin(np.pi / 6 - ph) + np.cos(ph)) / np.sqrt(3), 1)
    ev = 0
    for e, multi in [(a, slow), (b, fast)]:
        T = np.ones_like(z)
        total = T.copy()
        for q in range(131):
            T *= z * ((q + e) ** 2 - mu ** 2) / ((q + e + 0.5) * (q + 1))
            total += T
        ev += c * multi * np.sin(dX) ** e * total
    v[~core] = ev
    return v
L = np.array([wave(int(j), X) for j in idx])
R = np.array([wave(int(j), np.pi - X) for j in idx])
p = np.array(json.load(open(o.data / 'directional-short-observation.json'))['zSlow'])
zslow = np.zeros(H + 1, complex)
zslow[:min(H + 1, len(p))] = p[:min(H + 1, len(p)), 0] + 1j * p[:min(H + 1, len(p)), 1]
zslow[0] = 3 * np.pi * 0.6998685161
rawDir = np.sum(F[:, :H + 1] * np.exp(-3j * T[:, None] * np.arange(H + 1)), axis=0)
rank = len(idx)
out = np.diag(2 * idx * np.cos(3 * idx * S))
plane = out.copy()
for d in range(-H, H + 1):
    m = idx[max(0, -d):min(rank, rank - d)] if d else idx
    n = m + d
    for mm, nn, kp in zip(m, n, m + n):
        D = F[:, abs(d)] + (F[:, kp] if kp <= H else 0.0)
        raw = -(2 / 3) * np.dot(R[mm - J] * L[nn - J], D)
        approx = -(2 / 3) * np.dot(np.sin(3 * mm * (S - T) + np.pi / 4) * np.sin(3 * nn * T + np.pi / 4), D)
        traced = -2 * zslow[abs(d)] - rawDir[abs(d)]
        traced = traced.conj() if d > 0 else traced
        complete = -(1 / 3) * np.imag(np.exp(3j * mm * S) * traced)
        out[mm - J, nn - J] += raw + complete
        plane[mm - J, nn - J] += approx + complete
wt = np.maximum(0.6, abs(2 * idx * np.cos(3 * idx * S) + 2 * np.pi * 0.6998685161 * np.sin(3 * idx * S))) ** (-0.5)
for name, mat in [('finite', out), ('plane', plane)]:
    U, values, V = svd(wt[:, None] * mat * wt[None, :], full_matrices=False)
    order = np.argsort(abs(U[:, -1]))[-5:][::-1]
    print(json.dumps(dict(kind=name, bins=nb, range=[J, K], band=H, minimum=float(values[-1]), second=float(values[-2]), modes=idx[order].tolist(), matrixSum=float(mat.sum()), maxWave=float(np.max(abs(L))))), flush=True)
