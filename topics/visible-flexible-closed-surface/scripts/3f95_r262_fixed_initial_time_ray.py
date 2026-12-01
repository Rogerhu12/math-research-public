"""Test a physical Green direction after projection onto a literally fixed initial immersion."""
import argparse
from fractions import Fraction
from importlib import import_module
from pathlib import Path
import sys

import numpy as np


def initial_value(values):
    return sum(((-1)**j)*Fraction.from_float(float(x)) for j, x in enumerate(values))


def project(c, d, method):
    if c.shape != d.shape or c.ndim != 4 or not np.isfinite(c).all() or not np.isfinite(d).all():
        raise ValueError("a finite time by radial by angle by XYZ field is required")
    count = c.shape[0]
    signs = (-1.)**np.arange(count)
    weight = np.zeros(count)
    if method == 'constant':
        weight[0] = 1
    elif method == 'euclidean':
        weight = signs/count
    elif method == 'time-integral':
        # The Gram of the unnormalized Legendre basis on [0,1] has diagonal 1/(2j+1).
        weight = signs*(2*np.arange(count)+1)/count**2
    else:
        raise ValueError(method)
    base = c.reshape(count,-1)
    incoming = d.reshape(count,-1)
    real = incoming - weight[:,None]*np.sum(signs[:,None]*incoming,axis=0)
    exp = np.frexp(np.max(abs(base)+np.sum(abs(real),axis=0),axis=0))[1]
    spacing = np.ldexp(np.ones(base.shape[1]), exp-43)
    counts = np.rint(real[1:]/spacing).astype(np.int64)
    constant = -np.sum(signs[1:,None].astype(np.int64)*counts,axis=0)
    candidate = np.vstack((constant,counts))*spacing
    disabled = 0
    alphas = [2.**-j for j in range(8)]
    for i in range(base.shape[1]):
        original = initial_value(base[:,i])
        for alpha in alphas:
            if initial_value(base[:,i]+alpha*candidate[:,i]) != original:
                candidate[:,i] = 0.
                disabled += 1
                break
    for j in range(base.shape[1]):
        if initial_value(candidate[:,j]) != 0:
            raise ArithmeticError("the exact mathematical initial jet changed")
    direction = candidate.reshape(c.shape)
    return direction,dict(method=method,spatial_components=base.shape[1],disabled=disabled,
        verified_fractions=alphas,relative_projection_change=float(np.linalg.norm(real-candidate)/
                      max(np.finfo(float).tiny,np.linalg.norm(real))))


def main():
    opt = argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    opt.add_argument('--project-time-ray',required=True,choices=('time-integral','euclidean','constant'))
    a, args = opt.parse_known_args()
    if '--near-physical-stage' not in args or args[args.index('--near-physical-stage')+1]!='observe':
        raise ValueError('this observer consumes a previously priced physical packet')
    sys.argv[1:] = args
    dest = Path(args[args.index('--out')+1])
    stage = import_module('3f95_r262_near_physical_stage')
    original = stage.physical_candidate

    def candidate(folder,C,gs,c,old,ceiling,signature,radius):
        raw,rays = original(folder,C,gs,c,old,ceiling,signature,radius)
        d,summary = project(c,raw,a.project_time_ray)
        archive = folder/f'priced-{radius:g}.npz'
        with np.load(archive,allow_pickle=False) as z:
            retained=z['retained']
        dest.mkdir(parents=True,exist_ok=True)
        np.savez(dest/'projected-direction.npz',direction=d,base=C.R.sha(c),
                 direction_sha=C.R.sha(d),grid_sha=signature,retained=retained,
                 raw_direction_sha=C.R.sha(raw),raw_archive=stage.digest(archive),
                 method=a.project_time_ray,shared_exact_initial_immersion=True)
        C.R.emit('actual-fixed-initial-time-projection',parent=C.R.sha(c),raw=C.R.sha(raw),
                 direction=C.R.sha(d),retained=len(rays),**summary)
        return d,rays

    stage.physical_candidate = candidate
    import_module('3f95_r262_corotating_registered').main()


if __name__ == '__main__':
    main()
