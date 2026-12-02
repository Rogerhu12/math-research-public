"""Whole-cell real Wiener differences of the two complete signed Fourier/quintic references."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from keep_codazzi_collar import en, sha
from keep_quintic_residual import field


def main(a):
    assert sha(a.lower) == '5e7d424777fc4e1fe0127b13021532d006b84be6d8b0e676faed9e333887e9bf'
    assert sha(a.higher) == 'ae0553d6f098196afbfd6f0441ab1c3e064ff88db8ee1dfbd7eccf2bd897d1fd'
    with np.load(a.lower) as low, np.load(a.higher) as high:
        assert np.array_equal(low['rational'], high['rational'])
        radial = list(map(Q, low['rational']))
        trial = [(z['y'], z['dy']) for z in (low, high)]
    assert [y.shape for y, dy in trial] == [(361, 2, 225), (361, 2, 385)]
    peaks = {}
    snapshots = {}
    for i in range(180):
        hi, mid, lo = radial[2*i:2*i+3]
        assert 2*mid == lo+hi
        for phase, name in enumerate(('b', 'v')):
            f, g = [field(y, dy, 2*i, lo-hi, phase) for y, dy in trial]
            d = g-f
            modes = np.arange(-d.m, d.m+1, dtype=object)*2
            absolute = np.abs(d.a)
            diff = {
                'field': Q(absolute.sum(), d.d),
                'raw_derivative': Q((absolute*np.abs(modes)).sum(), d.d),
                'log_radial_derivative': hi/(hi-lo)*Q(sum(j*absolute[j].sum() for j in range(1,len(absolute))), d.d),
                'new_above_raw448': Q(absolute[:,np.abs(modes)>448].sum(), d.d),
            }
            for key, value in diff.items():
                label = name+'_'+key
                peaks[label] = max((value, i), peaks.get(label,(Q(-1), -1)))
        if i+1 in (166, 173, 180):
            snapshots[str(i+1)] = {key:dict(bound=en(v),cell=j) for key,(v,j) in peaks.items()}
    receipt=dict(source=sha(Path(__file__)),quintic_builder=sha(Path(__file__).with_name('keep_quintic_residual.py')),
                 lower=sha(a.lower),higher=sha(a.higher),prefix_bounds=snapshots)
    a.out.write_text(json.dumps(receipt,indent=2)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('lower','higher','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    main(parser.parse_args())
