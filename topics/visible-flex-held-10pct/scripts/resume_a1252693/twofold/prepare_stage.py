"""Build a shared Cartesian field with the mean antiderivative on its actual knots."""
import argparse
from pathlib import Path
import sys

import numpy as np

from physical_port import SCRIPTS, install

sys.path.insert(0, str(SCRIPTS / "resume_605683e0/regular_prefix"))
import prepare


def main():
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--splits", type=int, default=1)
    p.add_argument("--extended-port", type=Path)
    p.add_argument("--bounded-development", action="store_true")
    opts, original = p.parse_known_args()
    if opts.extended_port:
        install(opts.extended_port)
    if opts.bounded_development:
        from bounded_development import mean
        prepare.build_mean = mean
    if opts.splits > 1:
        old_mean = prepare.build_mean

        def resolved_mean(flow, sol, angular, order):
            x = sol.x.copy()
            extras = np.r_[flow.breaks, flow.spline.x * flow.end, .75 * flow.end, .04]
            for piece in np.unique(extras):
                if x[0] < piece < x[-1] and np.min(abs(x - piece)) >= 1e-10:
                    x = np.sort(np.r_[x, piece])
            interior = (x[:-1, None] + np.diff(x)[:, None] *
                        np.arange(1, opts.splits)[None, :] / opts.splits).ravel()
            sol.x = np.sort(np.r_[x, interior])
            sol.y = sol.sol(sol.x)
            return old_mean(flow, sol, angular, order)

        prepare.build_mean = resolved_mean
    sys.argv = [sys.argv[0], *original]
    prepare.main()


if __name__ == "__main__":
    main()
