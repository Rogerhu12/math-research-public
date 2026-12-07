"""Freeze exact finite material Dirichlet and unsigned numerator polynomials at a turn."""
import argparse
import hashlib
from pathlib import Path

import numpy as np


def pack_material_heights(cap, side, orders, output):
    expected = (
        'fc9ddf424ac3595ae5c288961a04537752f5db7fdaf7b96d0d54acb736e71010',
        '4b4547da8772837d676b114546c3fb1c408cbdcb020e851c0ba4967e0f182a7b',
    )
    with cap.open('rb') as stream:
        if hashlib.file_digest(stream, 'sha256').hexdigest() != expected[side]:
            raise ValueError('unrecognized complete polar input')
    turn = (4.671418214845624, 6.230920331077978)[side]
    with np.load(cap) as data:
        indices = [list(data['orders']).index(j) for j in orders]
        values = np.zeros((len(orders), 4, 2, 269))
        for k, index in enumerate(indices):
            h = data['boundary'][:, index]
            p = (2*side-1)*data['flux'][0, 0, :, index]
            values[k, 0, 0, :len(h)] = h
            values[k, 0, 1, :len(p)] = p
        values[:, 2] = values[:, 0]
    # Constant radial cubics encode the same prescribed material traces at every
    # time in the root box; the high-degree wave itself is a separate trial.
    np.savez(output, raw=values, orders=orders, times=[turn, turn + .00001])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('cap', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--side', required=True, type=int, choices=(0, 1))
    parser.add_argument('--orders', required=True, type=int, nargs='+')
    args = parser.parse_args()
    pack_material_heights(args.cap, args.side, args.orders, args.output)
