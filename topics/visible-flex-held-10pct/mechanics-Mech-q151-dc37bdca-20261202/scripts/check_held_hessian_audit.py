"""Exercise the finite-difference audit on a polynomial and a small q151 shell."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
from held_polish import HeldHessian, audit_held_hessian
from held_path import HeldPath
from q151_ritz import Ritz
from ritz_reduced import ReducedGrid
from run_held_d150 import scale_factor


def polynomial_check():
    # E(t) = t^2/2 + 250 t^4, hence D_h(grad E)(0) = 1 + 1000 h^2.
    class Polynomial:
        def value(self, x):
            t = x[0]
            return t*t/2 + 250*t**4, np.array([t + 1000*t**3])

    args = Polynomial(), np.zeros(1), np.array([0]), np.eye(1)
    anchor_error, log = audit_held_hessian(*args, lambda d: d)
    assert np.isclose(anchor_error, 4.e-5, atol=3.e-14, rtol=0.)
    steps = log['steps']
    assert all(np.isclose(row['centeredRelative'], 1000*row['h']**2,
                          atol=5.e-14, rtol=0.) for row in steps)
    assert max(row.get('richardsonRelative', 0.) for row in steps) < 2.e-14
    try:
        audit_held_hessian(*args, lambda d: 1.001*d)
    except ArithmeticError:
        return
    raise AssertionError('A 0.1% Hessian bias passed the audit')


def shell_check(source):
    # Separate scratch grid and tangent cache; read the three original fields.
    with TemporaryDirectory() as directory:
        cache = Path(directory)
        for name in ('15391484434', '15391678210', 'joined'):
            (cache / name).symlink_to((source / name).resolve(), target_is_directory=True)
        _, c = scale_factor(cache)
        shell = Ritz(ReducedGrid.from_cache(cache, 10, 24, .05, 2), 8, 4, 'both', 'q151', cache)
        shell.Cm *= c*c
        control = HeldPath(shell, phase_symmetry=True, fix_amplitude=True)

        def evaluate(x, wh, maxiter, bounds):
            ind, A, _ = wh
            hessian = HeldHessian(shell, x, ind)
            _, log = audit_held_hessian(shell, x, ind, A, hessian)
            # Compare mixed virtual works for two independent tangent directions.
            rng = np.random.default_rng(613)
            u, v = A @ rng.normal(size=A.shape[1]), A @ rng.normal(size=A.shape[1])
            a, b = u @ hessian(v), v @ hessian(u)
            asymmetry = abs(a-b) / max(abs(a), abs(b), 1.e-9)
            jac_min = float(np.min(hessian.j))
            print('SMALL_SHELL', 'dimension', A.shape[1], 'minJacobian', jac_min,
                  'mixedWorkRelative', asymmetry, 'stepTriple', log['acceptedStepTriple'])
            assert jac_min > 1.e-18 and asymmetry < 1.e-9
            return x, shell.value(x, True)

        shell.relax = evaluate
        control.step(np.zeros(shell.size), np.pi/4, 0, False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path)
    args = parser.parse_args()
    polynomial_check()
    if args.cache is not None:
        shell_check(args.cache)
