"""Finite Cartesian reconstruction of the R1162 two-row theorem.

The lower-half angular shooting flow is solved once at each phase. Full
positions use its actual mirror return, original R1152 charts and a single
periodic Fourier / quintic height interpolant. All six returned finite jets
differentiate that one interpolant. No numerically exact metric is assumed.
"""
from functools import lru_cache

import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp
from scipy.interpolate import make_interp_spline

import r1152_moving_parallel_thick_sphere as original


CUT = 3.095
TURN_EDGE = 3.08
RAMP = 1.22
TAPER = .04
WAVE_EDGE = 3.06
OMEGA = np.pi / 2.04
AXIS_LENGTH = np.pi / 2.


def wave_clock(z):
    if abs(z) >= WAVE_EDGE:
        return z, 1., 0., 0.
    s, c = np.sin(OMEGA*(z+WAVE_EDGE)), np.cos(OMEGA*(z+WAVE_EDGE))
    e = .016*s**6
    p = 6.*.016*OMEGA*s**5*c
    pp = 6.*.016*OMEGA**2*(5.*s**4*c*c-s**6)
    norm = np.hypot(1., p)
    return z-.95*p/norm, 1.-.95*pp/norm**3, e+.95*(1./norm-1.), p


def rising(s):
    if s <= 0.:
        return 0.
    if s >= RAMP:
        return 1.
    if s > RAMP-TAPER:
        return 1.-rising(RAMP-s)
    if s < TAPER:
        x = s/TAPER
        return TAPER*x**4*(2.5-3.*x+x*x)/(RAMP-TAPER)
    return (s-.5*TAPER)/(RAMP-TAPER)


def normal_radius(a, b, angle):
    return (a*b)**2/np.hypot(a*np.cos(angle), b*np.sin(angle))**3


def lower_section(phase, quadrants, layers, tolerance):
    count = quadrants+1
    a = np.linspace(0., AXIS_LENGTH, count)
    sine, cosine = np.sin(a), np.cos(a)
    base = 1.15+normal_radius(1., .001, a)+normal_radius(.0005, .020, a)
    original_n = np.stack((cosine, sine, np.zeros(count)), axis=-1)
    original_t = np.stack((-sine, cosine, np.zeros(count)), axis=-1)
    angular_tolerance = max(5e-15, .025*tolerance)

    def rhs(z, state):
        zeta, speed, f, p = wave_clock(z)
        theta = .37*phase**2*rising(TURN_EDGE-abs(zeta))
        ct, st = np.cos(theta), np.sin(theta)
        axis = np.array([0., st, ct])
        v = state[:3*count].reshape(count, 3)
        alpha = a.copy()
        for _ in range(80):
            ca, sa = np.cos(alpha), np.sin(alpha)
            tr = np.stack((-sa, ca*ct, -ca*st), axis=-1)
            dot = np.einsum('ij,ij->i', v, tr)
            if not np.all(dot > 0.):
                raise ArithmeticError('the finite angular shoot lost positive orientation')
            cumulative = cumulative_trapezoid(1./dot, a, initial=0.)
            scale = cumulative[-1]/AXIS_LENGTH
            candidate = cumulative/scale
            if np.max(np.abs(candidate-alpha)) <= angular_tolerance:
                alpha = candidate
                break
            alpha = candidate
        else:
            raise ArithmeticError('the finite angular fixed point did not converge')
        ca, sa = np.cos(alpha), np.sin(alpha)
        tr = np.stack((-sa, ca*ct, -ca*st), axis=-1)
        nr = np.stack((ca, sa*ct, -sa*st), axis=-1)
        dot = np.einsum('ij,ij->i', v, tr)
        scale = cumulative_trapezoid(1./dot, a, initial=0.)[-1]/AXIS_LENGTH
        mu = np.sqrt(1.+(1.-scale**2)*p*p)
        dv = (speed*p/(base+f))[:, None]*(tr/dot[:, None]-v)
        db = speed*p*(scale*nr-original_n)
        daxis = speed*(mu*axis-np.array([0., 0., 1.]))
        return np.concatenate((dv.ravel(), db.ravel(), daxis))

    grid = np.unique(np.r_[np.linspace(-CUT, 0., layers+1),
                           -TURN_EDGE, -WAVE_EDGE, -2.04, -1.02])
    initial = np.concatenate((original_t.ravel(), np.zeros(3*count+3)))
    result = solve_ivp(rhs, (-CUT, 0.), initial, t_eval=grid, method='DOP853',
                       rtol=tolerance, atol=max(1e-15, .01*tolerance),
                       max_step=min(.035, 2.*CUT/layers))
    if not result.success or result.y.shape[1] != len(grid):
        raise ArithmeticError('the finite lower-half flow did not reach its endpoint: '
                              + result.message)
    b = result.y[3*count:6*count].T.reshape(-1, count, 3)
    axis = result.y[6*count:].T
    b[:, 0, 1:] = 0.
    b[:, -1, 0] = 0.
    return grid, b, axis


def reflected_section(b):
    n = b.shape[1]-1
    j = np.arange(4*n)
    fold = np.minimum(j % (2*n), 2*n-j % (2*n))
    samples = b[:, fold, :].copy()
    samples[:, (j > n) & (j < 3*n), 0] *= -1.
    samples[:, j > 2*n, 1:] *= -1.
    return samples


@lru_cache(maxsize=4)
def reconstruction(phase, quadrants=192, layers=128, tolerance=1e-10):
    if not 0. < phase <= 1. or quadrants < 8 or layers < 8 or tolerance <= 0.:
        raise ValueError('invalid phase or discretization')
    grid, b, axis = lower_section(phase, quadrants, layers, tolerance)
    full = reflected_section(b)
    lower = full+axis[:, None, :]
    upper = full[-2::-1]+(2.*axis[-1]-axis[-2::-1])[:, None, :]
    both_z = np.r_[grid, -grid[-2::-1]]
    values = np.concatenate((lower, upper), axis=0)
    fft = np.fft.rfft(values, axis=1)/values.shape[1]
    packed = np.stack((fft.real, fft.imag), axis=-1)
    zeros = np.zeros_like(packed[0])
    conditions = ([(1, zeros), (2, zeros)], [(1, zeros), (2, zeros)])
    spline = make_interp_spline(both_z, packed, k=5, bc_type=conditions, axis=0)
    modes = np.arange(fft.shape[1], dtype=float)
    weights = np.full(len(modes), 2.)
    weights[[0, -1]] = 1.
    return spline, modes, weights, 2.*axis[-1]


def evaluate(chart, a, u, phase, *, quadrants=192, layers=128, tolerance=1e-10):
    a, u = np.broadcast_arrays(np.asarray(a, float), np.asarray(u, float))
    ref = original.evaluate(chart, a, u, 0.)
    if phase == 0.:
        return ref
    spline, modes, weights, shift = reconstruction(float(phase), int(quadrants),
                                                   int(layers), float(tolerance))
    if chart != 'wall':
        if chart.startswith('upper_'):
            ref['p'] = ref['p']+shift
        return ref
    # Here u is the original marked core z, not the exterior height zeta.
    aa, zz = a.ravel(), u.ravel()
    terms = dict(p=(0, 0), a=(1, 0), u=(0, 1), aa=(2, 0), au=(1, 1), uu=(0, 2))
    jets = {key: np.empty((len(aa), 3)) for key in terms}
    for start in range(0, len(aa), 128):
        select = slice(start, min(start+128, len(aa)))
        z = zz[select]
        argument = np.clip(z, -CUT, CUT)
        angular = np.exp(1j*aa[select, None]*modes)*weights
        for j in (0, 1, 2):
            coefficients = spline(argument, nu=j)
            c = coefficients[..., 0]+1j*coefficients[..., 1]
            for key, (i, radial) in terms.items():
                if radial != j:
                    continue
                v = np.einsum('bk,bkc->bc', angular*(1j*modes)**i, c).real
                if j:
                    v[np.abs(z) > CUT] = 0.
                jets[key][select] = v
    return {key: ref[key]+value.reshape(a.shape+(3,)) for key, value in jets.items()}
