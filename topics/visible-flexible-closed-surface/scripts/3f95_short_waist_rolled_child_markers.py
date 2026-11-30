"""Certified endpoint marker chords and horizontal rank after adding both Cartesian bands."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


G = module('3f95_short_waist_rolled_band_cover')
M = module('3f95_strong_waist_rolled_diameter')
I, rat = G.I, G.rat


def coefficient_norm_bound(coefficients, frequencies):
    absolute = I(np.maximum(-coefficients.l, coefficients.h))
    bound = [sum((absolute[i, k] * int(frequencies[i]) for i in range(len(frequencies))), I(0)) for k in range(3)]
    return sum((a.square() for a in bound), I(0)).sqrt()


def verify(archive, field, arc_cells):
    assert G.sha(archive) == G.E.expected
    with np.load(field, allow_pickle=False) as f:
        c, ks, n = f['c'], f['ks'], int(f['spans'])
        assert str(f['physics']) == G.E.expected and str(f['target']) == 'R395-original-angular-mean-and-original-inner-marks'
        assert str(f['radial']) == 'clamped-two-bands' and int(f['equator_multiplicity']) == 3
    assert c.dtype == np.float64 and n % 2 == 0 and np.isfinite(c).all() and np.array_equal(ks,np.arange(1,len(ks)+1))
    arc = G.NativeArc(False,arc_cells)
    band = G.Band(c.reshape(2,n+1,1+2*len(ks),3)[1],n,ks,arc)
    r = Q(101,100)
    q = rat(G.U.r0-r) / arc.length
    freq = np.r_[0,ks,ks]
    deviations = []
    for z in (q, 1-q):
        C, Cs, _ = band.cell(z)
        deviations.append([coefficient_norm_bound(C, np.ones(len(freq))),
                           coefficient_norm_bound(Cs, np.ones(len(freq))) / arc.length,
                           coefficient_norm_bound(C,freq)])
    pos, dr, du = [I(max(float(row[j].h) for row in deviations)) for j in range(3)]
    g0,e0,_ = M.base_constants()
    g,e=I(g0.l,g0.h),I(e0.l,e0.h)
    x,L0 = Q(1,54),Q(27,50)
    h0=(1-x)**3*(1+3*x+6*x*x)
    h1=x*(1-x)**3*(1+3*x)
    hp=30*x*x*(1-x)**2/L0
    h1p=1-18*x*x+32*x**3-15*x**4
    eps=Q(1,64)
    delta_gamma=G.U.r0*(1-eps**2/2)*(eps-eps**3/6)*Q(2,3)/(1+2*eps**2+eps**4/12)
    bare_chord_gap=rat(2*(h0*delta_gamma-L0*h1*6*eps))
    radial_perturbation=rat(hp)*g+rat(abs(h1p))*e
    # At all four distinguished centers and both phases the bare projected angular
    # derivative is r e_theta, and the bare radial vector differs from e_r by
    # at most this bound. A rigid rotation about z preserves these estimates.
    horizontal_det=rat(r)*(1-radial_perturbation)-rat(r)*dr-(1+radial_perturbation)*du-dr*du
    gap=bare_chord_gap-4*pos
    assert float(horizontal_det.l)>0 and float(gap.l)>0
    return dict(seed=G.sha(archive),field=hashlib.sha256(c.tobytes()).hexdigest(),
                archive=G.sha(field),sources=[G.sha(m.__file__) for m in (G,M,G.T,G.S)]+[G.sha(__file__)],
                max_displacement=float(pos.h),radial_derivative=float(dr.h),angular_derivative=float(du.h),
                projected_determinant_lower=float(horizontal_det.l),endpoint_chord_gap_lower=float(gap.l))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('seed',type=Path);p.add_argument('field',type=Path)
    p.add_argument('--arc',type=int,default=32768)
    a=p.parse_args();print(json.dumps(verify(a.seed,a.field,a.arc)),flush=True)
