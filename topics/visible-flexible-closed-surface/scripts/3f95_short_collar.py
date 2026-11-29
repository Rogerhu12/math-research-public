"""Reconstruct W040 material position by integrating its angular Gauss equations.

Nonzero displacement modes use X_uu and X_xu from the evolved frame.
The zero Fourier mode is taken from radial integration.  Embed the exact
nonanalytic source curve as the baseline for all radial quintics.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[variable] = "1"
import numpy as np


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(filename))
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


prev = module("w040", "2ecf-r328-w040-exact-collar-position-source.py")
source = Path(__file__).with_name("2ecf-r262-adjacent-low-ports-two-moment-physical-cut.py")
physics = prev.phys_module(source)


def reconstructed_flow(geo, n, nr, steps):
    u = np.arange(n) * (2*np.pi/n)
    pos, tangent, acc, curv = prev.own_central(geo, u)
    state = np.zeros((n, 14))
    state[:, 1] = 1/curv
    state[:, 2:5] = pos
    state[:, 4] = prev.C
    state[:, 7] = 1
    state[:, 8:11] = tangent
    state[:, 11:14] = np.cross(state[:, 5:8], tangent)
    k = np.arange(n//2+1)
    ik = (1j*k*(k <= n//3))[:, None]
    def field(x, state):
        b, q = state[:, :2].T
        bu, qu = np.fft.irfft(np.fft.rfft(state[:, :2], axis=0)*ik, n=n, axis=0).T
        f, a, mu2 = prev.metric(x)
        ell = (b*b-mu2*q*q)/q
        m = b/q
        e1, e2, normal = [state[:, j:j+3] for j in (5, 8, 11)]
        return np.column_stack(((b*bu-mu2*q*qu)/f-a*b*(1+b*b-mu2*q*q),
                                (b*qu-q*bu)/f+a*q*(1-b*b+mu2*q*q),
                                e1, ell[:, None]*normal, m[:, None]*normal,
                                -ell[:, None]*e1-m[:, None]*e2))
    mesh = np.linspace(0, prev.L, nr+1)
    h = prev.L/(nr*steps)
    coefficients = []
    for j, x in enumerate(mesh):
        f, a, mu2 = prev.metric(x)
        b, q = state[:, :2].T
        e1, e2, normal = [state[:, i:i+3] for i in (5, 8, 11)]
        ell = (b*b-mu2*q*q)/q
        jets = np.stack((-f*f*a*e1 + (f*f/q)[:, None]*normal - acc,
                         f*a*e2 + (f*b/q)[:, None]*normal, ell[:, None]*normal))
        cs = np.fft.rfft(jets, axis=1, norm="forward")
        cs[0, 1:] /= -k[1:, None]**2
        cs[1, 1:] /= 1j*k[1:, None]
        cs[0, 0] = np.mean(state[:, 2:5]-pos, axis=0)-np.array([0, 0, prev.C+x])
        cs[1, 0] = e1.mean(axis=0)-np.array([0, 0, 1])
        # Reflections and rotations exclude any horizontal constant and any
        # constant vertical contribution at x=0 to the displacement/velocity.
        cs[:2, 0, :2] = 0
        if j == 0:
            cs[:] = 0
        coefficients.append(cs)
        if j == nr:
            break
        for substep in range(steps):
            now = (j*steps+substep)*h
            k1 = field(now, state)
            k2 = field(now+h/2, state+h*k1/2)
            k3 = field(now+h/2, state+h*k2/2)
            k4 = field(now+h, state+h*k3)
            state += h*(k1+2*k2+2*k3+k4)/6
    return mesh, np.array(coefficients)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", type=Path)
    ap.add_argument("--level", type=int, nargs=3, action="append", metavar=("ANGLES","CELLS","STEPS"))
    args = ap.parse_args()
    geo = physics.NormalCurve()
    for n, cells, steps in args.level:
        mesh, cs = reconstructed_flow(geo, n, cells, steps)
        obj = prev.Collar(geo, mesh, cs)
        obs = prev.observe(obj, physics, 829, 2*cells+5)
        digest = hashlib.sha256(np.asarray(cs, dtype="<c16").tobytes()).hexdigest()
        print(json.dumps(dict(n=n,cells=cells,steps=steps,spectrumSHA=digest,**obs)), flush=True)
        np.savez_compressed(args.folder/f'reconstructed-{n}.npz', mesh=mesh, coefficients=cs)


if __name__ == "__main__":
    main()
