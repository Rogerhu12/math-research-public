"""Price the known R607 narrow-collar field after moving it to the R628 source trial."""
import argparse
import hashlib
import io
import json
from pathlib import Path

import numpy as np


UP = 1.00000002
MU = 4.79154174e-10
RESERVES = (MU, 2.43e-10)
NODE_SHA = "83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff"
LOCAL_SHA = "c6058dfb520afb274dad5df35c2b74c04a83e009e976cf5daf5f2002d7a4b6b8"
POWER_SHA = "0b99409f052ac6ab54c0344f6fec48a1f061822932fc3e9ea94489f7c1e3bef6"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def signed_form_change():
    # R608 complex comparison holds on the real circle at the selected R607 lock.
    j = 2.09
    dj = 1.5 * 2e-6 / .612**2.5
    radial = j * .000010 + 12.251 * dj
    cross = j * .000018 + 1.475 * dj
    # (M^2+KW)/C compared to X_b, retaining the original F_b/C_b.
    typed = (.000018 * (2 * 1.475 + .000018)
             + 14.64 / .898**2 * 2e-6 + 1e-7 * 7.278 + 8.207 * .000010) / .242
    typed += 8e-8 / .242298
    angular = j * max(.0103, typed) + 8.206 * dj
    potential = (2 * (14.64 * dj + j * (2.4**2 * 1e-7 + 14.64 * 7e-12))
                 + 3 * (.79 + 2.4**2 * 8e-8 * j) / .612)
    return np.array([radial, cross, angular, potential]) * UP


def norm(a, axis):
    return np.sqrt(np.sum(a*a, axis=axis)) * UP + 1e-130


def main(short, weights, out):
    head = json.loads((short / "short-collars.json").read_text())
    locfile = short / "local-h1.npy"
    pfile = short / "collar-powers.npy"
    for path, sha in ((locfile, LOCAL_SHA), (pfile, POWER_SHA)):
        if digest(path) != sha or head["files"][path.name] != sha:
            raise ValueError(f"different original collar input {path.name}")
    with np.load(weights, allow_pickle=False) as data:
        nodes = data["nodes"]
        principal = data["principal"]
    buf = io.BytesIO()
    np.save(buf, nodes, allow_pickle=False)
    if hashlib.sha256(buf.getvalue()).hexdigest() != NODE_SHA:
        raise ValueError("different material knots")
    h = np.diff(nodes)
    powers = np.load(pfile, allow_pickle=False)
    loc = np.load(locfile, allow_pickle=False)
    if powers.shape != (4119, 2) or loc.shape != (4119, 3, 3, 3):
        raise ValueError("different number of physical controls or radii")
    if principal.shape != (4119, 3) or not np.all(np.isfinite(principal)) or np.min(principal) < 0:
        raise ValueError("invalid physical comparison weights")
    if not np.all(np.isfinite(loc)) or np.min(loc) < 0 or powers.min() < 20 or powers.max() > 30:
        raise ValueError("invalid collar data")
    if h.min() <= 0 or h.max() >= .011980:
        raise ValueError("different material element lengths")
    # The discrepancy vanishes at both ends of each of the two disjoint half-collars.
    # This derivative-driven value estimate applies separately to every angular mode.
    half = h * np.exp2(-powers.min(axis=1).astype(float)) * UP
    v = half / 3.14159265358979 * UP
    ad = 1062 * v
    d = loc[:, 1, 0, :] * UP
    rr, ra, aa, vv = signed_form_change()
    flux = np.stack((rr + ra*ad, ra + aa*ad, vv*v), axis=1) * UP
    slot = flux[:, :, None] * d[:, None, :] * UP
    diagonal = []
    for reserve in RESERVES:
        w = (principal / 34 + reserve) * (1 - 3e-12)
        diagonal.append(norm(norm(slot / np.sqrt(w)[:, :, None], 1), 0))
    derivative = (flux[:,0] + .061151*h*(1062*flux[:,1] + flux[:,2])) * UP
    zcell = derivative[:,None] * d * UP
    ordinary = norm(norm(slot, 1), 0)
    value_energy = v[:,None] * d * UP
    # |f(t)| <= sqrt(width/4) ||f'|| on a two-sided zero-height interval.
    # Full material degree and the normalized cosine masses are fixed.
    point = []
    n = 3*np.arange(355)
    mass = np.where(n, .5, 1.)
    for strip in (0., .0009, .00225, .005):
        costs = []
        for order in (0, 1, 2):
            constant = float(norm(np.cosh(n*strip)*n**order / np.sqrt(mass), 0))
            costs.append(constant * np.sqrt(half[:,None]/4) * d * UP)
        point.append(costs)
    out.mkdir(parents=True, exist_ok=True)
    tab = out / "collar-trial-bounds.npz"
    np.savez_compressed(tab, nodes=nodes, physicalH1=d, collarWidth=half, fieldL2=value_energy,
                        ordinarySquared=slot**2*UP, derivativeSquared=zcell**2*UP,
                        pointUpper=point, weights=principal, reserve=RESERVES)
    report = dict(comparison=signed_form_change().tolist(), h1=norm(d,0).tolist(),
                  ordinary=ordinary.tolist(), weighted=np.array(diagonal).tolist(),
                  radialComplement=norm(zcell,0).tolist(), phase=600*float(max(norm(d,0)))*UP,
                  pointMax=np.max(point,axis=(2,3)).tolist(), files={tab.name:digest(tab)},
                  inputs={locfile.name:LOCAL_SHA, pfile.name:POWER_SHA,
                          weights.name:digest(weights), "nodes.npy":NODE_SHA},
                  controls="three original R607 Bernstein fields, fixed selected rotation")
    (out/"collar-trial.json").write_text(json.dumps(report,indent=2)+"\n")
    print("KNOWN_COLLAR_TRIAL",json.dumps(report),flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("short",type=Path)
    p.add_argument("weights",type=Path)
    p.add_argument("out",type=Path)
    args = p.parse_args()
    main(args.short, args.weights, args.out)
