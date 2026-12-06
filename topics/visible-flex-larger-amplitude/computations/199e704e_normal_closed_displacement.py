"""Bound all phase displacements on a reflected sphere and certify its waist witness."""
import argparse
import hashlib
import importlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

gram = importlib.import_module('199e704e_normal_closed_sphere_gram')


def run(world, expected):
    if hashlib.sha256(world.read_bytes()).hexdigest() != expected:
        raise ValueError('world identity')
    d = np.load(world, allow_pickle=False)
    upper2 = Q(0)
    for name, axis in [('waist_center_jet', 'meridional'), ('disk_jet', 'disk_radial')]:
        H = d[name]
        times = [Q(float(t)) for t in d[axis]]
        for i, (left, right) in enumerate(zip(times, times[1:])):
            endpoints = gram.jet(H[i:i+2])
            if name == 'waist_center_jet' and i+2 == len(times):
                endpoints[1] = gram.seam(d)
            P, _ = gram.k.controls(*endpoints, right-left)
            if P[:,:,0,1].any() or P[:,:,1,0].any() or P[:,:,2,1].any():
                raise ValueError('Fourier mirror convention')
            if P[:,[0,-1],1:].any():
                raise ValueError('transverse endpoint harmonic')
            xx, yy, zz = P[:,:,0,0], P[:,:,1,1], P[:,:,2,0]
            A = 4*np.abs(xx[:,1:-1]).sum(axis=1) + 2*np.abs(xx[:,-1])
            B = 2*(np.abs(yy[:,2:-1]+zz[:,2:-1]).sum(axis=1) +
                   np.abs(zz[:,1:-1]-yy[:,1:-1]).sum(axis=1))
            upper2 = max(upper2, max(A*A+B*B))
    W = gram.jet(d['waist_center_jet'][0,0])
    def sign(k):
        return (0,1,0,-1)[k % 4]
    yy = abs(-2*sum(sign(k)*W[k,1,1] for k in range(1,len(W)-1)))
    zz = abs(W[0,2,0] + W[-1,2,0] + 2*sum(W[1:-1,2,0]))
    gap = abs(yy-zz)
    poles = 2*abs(Q(float(d['disk_jet'][0,0,0,0].real)))
    print(json.dumps(dict(world=expected, uniform_upper_squared=str(upper2),
                          quarter_waist_lower=str(gap), pole_distance=str(poles))))
    if not (upper2 < Q('.322')**2 and gap > Q('.29084') and poles > Q('2.6286')):
        raise ArithmeticError('displacement bound')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('world', type=Path)
    p.add_argument('sha')
    a = p.parse_args()
    run(a.world, a.sha)
