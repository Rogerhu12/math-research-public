"""Physical moving annulus with finite angular, temporal and meridian coordinates.

The archive contains the Chebyshev coefficients of Cartesian position and of
its first two radial traces at common rational knots.  Each radial piece is
the unique quintic Hermite position.  With body angle u-h, the world position
is rotated about z by h.  The lower wing is its reflection.  No moving exterior
field or previously computed coefficient archive is required to construct it.
"""
import argparse
import importlib.util
import json
import tempfile
import shutil
import zipfile
from math import pi
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.fft import dct
from scipy.interpolate import BPoly


def load(name):
    path = Path(__file__).with_name(name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


A = load('3f95_strong_waist_analytic_cauchy_reference')
D, R, C = A.D, A.R, A.C
TARGET = 'b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db'


def uniform_knots(divisor, last):
    if divisor % 200 or last * 1. / divisor > .85 or last <= divisor * .045:
        raise ValueError('choose integer knots including the v=.045 join')
    return np.arange(last + 1, dtype=float) / divisor


def produce(path, divisor, last, modes, angles, time_degree):
    v = uniform_knots(divisor, last)
    if modes * 3 > angles or time_degree < 1:
        raise ValueError('spatial or temporal resolution')
    material = R.Parent(None)
    parent = SimpleNamespace(original=material.original, base=A.Reference(material))
    if parent.original.metric_id != TARGET:
        raise ValueError('different target')
    u = 2 * pi * np.arange(angles) / angles
    ticks = np.arange(time_degree + 1)
    h = pi / 6 * (1 - np.cos(pi * ticks / time_degree))
    scratch = tempfile.TemporaryDirectory(dir=path.parent)
    size = (time_degree+1,len(v),3,modes+1,3)
    samples = np.lib.format.open_memmap(Path(scratch.name)/'rows.npy',mode='w+',dtype=complex,shape=size)
    for j,phase in enumerate(h):
        correction = D.codazzi_phase(parent, phase, v, angles, modes)
        rot = R.rotation(phase)
        for start in range(0, len(v), 8):
            stop = min(start + 8, len(v))
            native = parent.base.six(2, v[start:stop], u + phase, phase)[[0, 1, 3]] @ rot
            native = np.moveaxis(native, 1, 0)
            modes_native = np.fft.rfft(native, axis=2) / angles
            correction[start:stop] += modes_native[:, :, :modes+1]
        samples[j] = correction
    # At time tau=h/(pi/3), the variable of T_l is 1-2*tau.
    coef = np.lib.format.open_memmap(Path(scratch.name)/'coeff.npy',mode='w+',dtype=complex,shape=size)
    maximum = 0.
    for lo in range(0,len(v),8):
        hi=min(len(v),lo+8)
        group=dct(samples[:,lo:hi],type=1,axis=0)/time_degree
        group[[0,-1]] *= .5
        maximum=max(maximum,float(np.max(abs(group))))
        coef[:,lo:hi]=group
    del samples
    np.savez_compressed(path, c=coef, radial_divisor=divisor, last=last,
                        time_degree=time_degree, modes=modes, angles=angles,
                        source=C.sha(__file__), state_source=C.sha(A.A.__file__),
                        cauchy_source=C.sha(D.__file__), g=TARGET)
    print(json.dumps(dict(stage='finite-position-archive', archive=C.sha(path),
          g=TARGET, c_shape=coef.shape, radial_divisor=divisor, last=last,
          max_abs_coefficient=maximum)), flush=True)
    del coef
    scratch.cleanup()


class Wing:
    def __init__(self, path):
        self.scratch = tempfile.TemporaryDirectory(dir=path.parent)
        self.coeff_path = Path(self.scratch.name)/'c.npy'
        with zipfile.ZipFile(path) as archive, archive.open('c.npy') as data, self.coeff_path.open('wb') as dest:
            shutil.copyfileobj(data,dest,1<<20)
        self.c = np.load(self.coeff_path,mmap_mode='r',allow_pickle=False)
        with np.load(path, allow_pickle=False) as f:
            self.g = str(f['g'])
            self.divisor = int(f['radial_divisor'])
            self.last = int(f['last'])
            self.time_degree = int(f['time_degree'])
            self.modes = int(f['modes'])
            if (self.c.shape != (self.time_degree+1, self.last+1, 3, self.modes+1, 3)
                or self.g != TARGET):
                raise ValueError('inconsistent wing archive')
        self.v = uniform_knots(self.divisor, self.last)
        self.sha = C.sha(path)

    def radial(self, h):
        coeff = np.empty(self.c.shape[1:],dtype=complex)
        for lo in range(0,len(self.v),8):
            hi=min(len(self.v),lo+8)
            coeff[lo:hi]=np.polynomial.chebyshev.chebval(1-6*h/pi, self.c[:,lo:hi])
            if not np.isfinite(coeff[lo:hi]).all():
                raise ArithmeticError('nonfinite coefficient')
        import mmap
        if hasattr(self.c._mmap,'madvise'):
            self.c._mmap.madvise(mmap.MADV_DONTNEED)
        return BPoly.from_derivatives(self.v, coeff)

    def derivatives(self, radial, v, angles):
        rank = np.arange(self.modes + 1)
        raw = [radial(v, i) for i in range(3)]
        jets = []
        for i, k in D.pairs:
            values = raw[i] * ((1j*rank)**k)[None, :, None]
            jets.append(np.fft.irfft(values, angles, axis=1) * angles)
        return jets


def observe(wing, phase_count, angles, cell_stride):
    if angles <= 2*wing.modes or phase_count < 2:
        raise ValueError('insufficient observation nodes')
    offset = np.array([.173, .5, .819])
    v = np.unique(np.r_[wing.v, (np.arange(0,wing.last,cell_stride)[:,None] + offset).ravel()/wing.divisor])
    Eg = np.array([(q[1]**2, q[0]**2) for q in map(D.metric,v)])
    peak = 0.
    curvature_peak = 0.
    positive = np.inf
    cell_peak = np.zeros(wing.last)
    where = None
    for phase in np.linspace(0, pi/3, phase_count):
        poly = wing.radial(phase)
        for first in range(0,len(v),10):
            x = v[first:first+10]
            gauge = Eg[first:first+10]
            _, V,U,AA,BB,CC = wing.derivatives(poly, x, angles)
            gV = V / np.sqrt(gauge[:,0,None,None])
            gU = U / np.sqrt(gauge[:,1,None,None])
            e = np.sum(gV*gV, axis=-1)-1
            f = np.sum(gV*gU, axis=-1)
            g = np.sum(gU*gU, axis=-1)-1
            norm = (abs(e+g) + np.hypot(e-g,2*f))/2
            indices = np.minimum((x * wing.divisor).astype(int),wing.last-1)
            np.maximum.at(cell_peak,indices,np.max(norm,axis=1))
            ij = np.unravel_index(np.argmax(norm),norm.shape)
            if norm[ij] > peak:
                peak = float(norm[ij])
                where = [float(x[ij[0]]), float(2*pi*ij[1]/angles), float(phase)]
            N = np.cross(V,U);N /= np.linalg.norm(N,axis=-1)[...,None]
            l,m,n = [np.sum(t*N,axis=-1) for t in (AA,BB,CC)]
            E,F,G = [np.sum(a*b,axis=-1) for a,b in ((V,V),(V,U),(U,U))]
            det = E*G-F*F
            tr = (G*l+E*n-2*F*m)/det
            disk = np.maximum(0,tr**2-4*(l*n-m*m)/det)
            curvature_peak = max(curvature_peak,float(np.max((abs(tr)+np.sqrt(disk))*.5)))
            positive = min(positive,float(np.min(det)))
    print(json.dumps(dict(stage='finite-moving-annulus-sampled',archive=wing.sha,g=wing.g,
          number_v=len(v),angles=angles, phases=phase_count, maximum=peak, where=where,
          K=curvature_peak, min_metric_determinant=positive,
          bands=[[float(l),float(min(r,wing.v[-1])),float(np.max(cell_peak[(wing.v[:-1]>=l)&(wing.v[:-1]<r)]))]
                 for l,r in [(0,.02),(.02,.045),(.045,.2),(.2,.5),(.5,1)]
                 if np.any((wing.v[:-1]>=l)&(wing.v[:-1]<r))])),flush=True)


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('path',type=Path)
    p.add_argument('--build',action='store_true')
    p.add_argument('--divisor',type=int,default=400)
    p.add_argument('--last',type=int,default=328)
    p.add_argument('--modes',type=int,default=240)
    p.add_argument('--angles',type=int,default=1024)
    p.add_argument('--time-degree',type=int,default=12)
    p.add_argument('--observe',type=int,nargs=3,default=(19,1024,2))
    o=p.parse_args()
    if o.build: produce(o.path,o.divisor,o.last,o.modes,o.angles,o.time_degree)
    observe(Wing(o.path),*o.observe)
