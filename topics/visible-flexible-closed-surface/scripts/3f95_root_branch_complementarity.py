"""Continuous two-sign elliptic compatibility, including both initial and future jets.

This is a discovery objective. It neither fixes a metric nor proves that an
approximately isometric field is close to an exact solution.
"""
import numpy as np
from scipy.sparse import csr_matrix


def fields(grid, c, ih):
    with grid.slice(ih):
        frame = grid.base[0]
        return [frame[..., k, :] + grid.apply(c, k)[0] for k in range(1, 6)]


def least_signed(V, U, A, B, D, sign, covectors=True):
    """Smallest eigenvalue of sign times the true shape operator and its covectors."""
    dot = lambda a, b: np.einsum('...i,...i->...', a, b)
    normal = -np.cross(V, U)
    area = np.linalg.norm(normal, axis=-1)
    if np.any(area <= 0) or not np.isfinite(area).all():
        raise ArithmeticError('nonimmersed point in elliptic compatibility')
    normal /= area[..., None]
    E, F, G = dot(V, V), dot(V, U), dot(U, U)
    p = 1 / np.sqrt(E)
    q, r = -F * p / area, 1 / (area * p)
    L, M, N = (dot(normal, z) for z in (A, B, D))
    aa, bb, dd = p*p*L, p*(q*L+r*M), q*q*L+2*q*r*M+r*r*N
    gap = np.hypot(aa-dd, 2*bb)
    smallest = (sign*(aa+dd)-gap)/2
    if not covectors:
        return smallest, None, gap == 0
    ratio = np.divide(sign, gap, out=np.zeros_like(gap), where=gap > 0)
    xx, xy = (1-(aa-dd)*ratio)/2, -bb*ratio
    yy = 1-xx
    hpp = p*p*xx+2*p*q*xy+q*q*yy
    hpq, hqq = r*(p*xy+q*yy), r*r*yy
    second = hpp[..., None]*A+(2*hpq)[..., None]*B+hqq[..., None]*D
    av, au = dot(V, second), dot(U, second)
    alpha, beta = (G*av-F*au)/area**2, (E*au-F*av)/area**2
    unsigned = sign*smallest
    dV = -alpha[..., None]*normal-2*unsigned[..., None]*(hpp[..., None]*V+hpq[..., None]*U)
    dU = -beta[..., None]*normal-2*unsigned[..., None]*(hpq[..., None]*V+hqq[..., None]*U)
    cov = [dV, dU, hpp[..., None]*normal,
           (2*hpq)[..., None]*normal, hqq[..., None]*normal]
    return smallest, [sign*z for z in cov], gap == 0


def value(grid, c):
    initial = fields(grid, c, 0)
    a = [np.maximum(least_signed(*initial, s, covectors=False)[0], 0.) for s in (-1., 1.)]
    total, peak, positive = 0., 0., 0
    for ih in range(len(grid.h)):
        future = fields(grid, c, ih)
        for sign, aa in zip((-1., 1.), a):
            bb = np.maximum(-least_signed(*future, sign, covectors=False)[0], 0.)
            product = aa*bb
            total += float(np.vdot(product, product))
            peak = max(peak, float(np.max(product)))
            positive += int(np.count_nonzero(product))
    return dict(sum=total, maximum_product=peak, positive=positive)


def overall(C, grids, c, old):
    denominator = sum(g.npoints for g in grids)
    gradient, initial_gradient, future_gradient = (np.zeros_like(c) for _ in range(3))
    total, peak, positive, ties = 0., 0., 0, 0
    for g in grids:
        initial = fields(g, c, 0)
        data = [least_signed(*initial, sign) for sign in (-1., 1.)]
        initial_weights = [np.zeros_like(x[0]) for x in data]
        for ih in range(len(g.h)):
            future = fields(g, c, ih)
            accumulated = [np.zeros_like(z) for z in future]
            for j, sign in enumerate((-1., 1.)):
                aa = np.maximum(data[j][0], 0.)
                eigenvalue, covariance, tie = least_signed(*future, sign)
                bb = np.maximum(-eigenvalue, 0.)
                product = aa*bb
                total += float(np.vdot(product, product))
                peak = max(peak, float(np.max(product)))
                active = product > 0
                positive += int(np.count_nonzero(active))
                ties += int(np.count_nonzero(active & (tie | data[j][2])))
                initial_weights[j] += 2*aa*bb*bb/denominator
                weight = (-2*aa*aa*bb/denominator)[..., None]
                for k, cov in enumerate(covariance):
                    accumulated[k] += weight*cov
            with g.slice(ih, need_base=False):
                for k, cov in enumerate(accumulated, 1):
                    future_gradient += g.adjoint(cov[None], k)
        initial_cov = [np.zeros_like(z) for z in initial]
        for weight, (_, covariance, _) in zip(initial_weights, data):
            for k, cov in enumerate(covariance):
                initial_cov[k] += weight[..., None]*cov
        with g.slice(0, need_base=False):
            for k, cov in enumerate(initial_cov, 1):
                initial_gradient += g.adjoint(cov[None], k)
    gradient[:] = initial_gradient+future_gradient
    mean = total/denominator
    if not np.isclose(mean, old[1], rtol=2e-12, atol=1e-20):
        raise ArithmeticError(('continuous objective and true observer disagree', mean, old))
    return dict(gradient=csr_matrix(gradient.reshape(1, -1)), mean=mean,
                maximum=old[0], maximum_product=peak, positive=positive,
                points=denominator, ties=ties, hot=[],
                initial_gradient=initial_gradient, future_gradient=future_gradient)


def constraints(C, contacts, data):
    return [(data['gradient'], data['mean'], 'continuous-two-sign-complementarity', True)]


def fd(C, grids, c, data):
    dc = np.random.default_rng(1201261435).normal(size=c.shape)*2e-5
    exact = float((data['gradient']@dc.ravel())[0])
    initial = float(np.vdot(data['initial_gradient'], dc))
    future = float(np.vdot(data['future_gradient'], dc))
    checks = []
    for epsilon in (1e-3, 2e-4, 4e-5):
        samples = [sum(value(g, c+sign*epsilon*dc)['sum'] for g in grids)/data['points']
                   for sign in (-1., 1.)]
        numerical = (samples[1]-samples[0])/(2*epsilon)
        checks.append(dict(step=epsilon, numerical=numerical,
                           absolute_error=abs(exact-numerical)))
    if data['ties']:
        raise ArithmeticError('active repeated eigenvalue: numerical gradient check is not applicable')
    if min(x['absolute_error'] for x in checks) > 3e-8*max(abs(exact), 1e-10):
        raise ArithmeticError(('two-phase complementarity derivative', exact, checks))
    return dict(objective='continuous-two-sign-elliptic-complementarity',
                mean=data['mean'], maximum_product=data['maximum_product'],
                points=data['points'], positive_terms=data['positive'], ties=data['ties'],
                derivative=exact, initial_part=initial, future_part=future,
                finite_differences=checks, whole_continuous_proof=False)
