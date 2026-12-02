"""Replay the E96/E192 knot-insertion diagnostic on the supplied predecessor."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import BSpline
from clamped_edge_modes import edge_knots, knot_sequence, transfer


def field(coeff, knots, global_k):
    count = len(knots)+2
    values = np.zeros((count, 41, 2, 3))
    values[2:-3] = coeff[:,global_k:].reshape(41,count-5,2,3).transpose(1,0,2,3)
    return BSpline(knot_sequence(knots), values, 3)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('state', type=Path)
    p.add_argument('--out', type=Path)
    args = p.parse_args()
    k = 96
    with np.load(args.state) as data:
        old = data['coeff']
        xp = data['x']
        old_knots = data['edgeKnotsD']
    if int(old.shape[1]) != k+2*(96-2) or not np.array_equal(old_knots, edge_knots(96)):
        raise ValueError('Expected a K96/E96 field')
    edges = edge_knots(192)
    shape = (41,k+2*(192-2),3)
    shell = SimpleNamespace(size=2+int(np.prod(shape)), basis=SimpleNamespace(shape=shape))
    x = transfer(args.state,shell,k,edges)
    new = x[2:].reshape(shape)
    a,b = field(old,old_knots,k),field(new,edges,k)
    t = np.unique(np.r_[np.linspace(0.,.3,513),edges,old_knots])
    with args.state.open('rb') as f:
        sha = hashlib.file_digest(f,'sha256').hexdigest()
    report = dict(input=args.state.name,sha256=sha,fromElements=96,toElements=192,
                  scalarPairIdentical=np.array_equal(xp[:2],x[:2]),
                  globalCoefficientsIdentical=np.array_equal(old[:,:k],new[:,:k]),uniqueSites=len(t),
                  abscissae='union of numpy.linspace(0,.30,513), E96 and E192 knots',
                  normalization='max absolute difference divided by the maximum absolute coarse derivative, all sites and components',
                  derivatives=[])
    for j in range(3):
        source = a(t,nu=j)
        scale = max(abs(source).max(),1.e-99)
        err = abs(source-b(t,nu=j)).max()
        report['derivatives'].append(dict(order=j,maxAbsDiff=float(err),relativeToMaxAbs=float(err/scale)))
    text = json.dumps(report,indent=2)+'\n'
    if args.out:
        args.out.write_text(text)
    else:
        print(text,end='')


if __name__=='__main__':
    main()
