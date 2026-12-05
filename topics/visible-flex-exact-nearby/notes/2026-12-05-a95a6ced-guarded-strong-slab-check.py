"""Run the R407 slab audit using the actual guard-bin coefficients in its generator."""
import argparse
from pathlib import Path
import importlib.util
import numpy as np

here = Path(__file__).parent
source = here / '2026-12-05-a95a6ced-negative-jet-slab-check.py'
spec = importlib.util.spec_from_file_location('guarded_slab_audit', source)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('input')
    parser.add_argument('cpp')
    parser.add_argument('output')
    parser.add_argument('--start', type=int, default=0)
    parser.add_argument('--stop', type=int, required=True)
    parser.add_argument('--stride', type=int, default=1)
    args = parser.parse_args()
    _, steps, _, degree, step, _, _, _, _, _, cells = audit.read(args.input)
    if not 0 <= args.start < args.stop <= steps:
        raise ValueError('invalid time block')
    intervals = cells[:, 7:].reshape(steps, 4, degree+1, 2)
    center = (intervals[..., 0] + intervals[..., 1]) / 2
    if not np.isfinite(center).all():
        raise ValueError('invalid radial coefficient')

    def guarded_jets(t, h, c, order):
        j = int(round(t / h))
        if not (h == step and 0 <= j < steps and order <= degree and abs(j*h-t) < h/8):
            raise ValueError('inconsistent generator time')
        return center[j, :, :order+1]

    audit.gen.gaussian_jets = guarded_jets
    audit.run(args)


if __name__ == '__main__':
    main()
