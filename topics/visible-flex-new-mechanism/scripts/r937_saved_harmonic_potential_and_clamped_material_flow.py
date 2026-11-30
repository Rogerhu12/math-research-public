"""Use a saved R937 constant-boundary harmonic field to propose a clamped material flow.

This file performs no solve at import. Scientific fitting and flow evaluations belong
to the public runner's ordinary operand ledger. It reuses the existing R925 rhs and
physical two-jet push; it does not replace the fixed target metric.
"""
from math import comb, factorial
import numpy as np
from r925_complete_time_flow_and_actual_metric_at_fixed_labels import rhs, push


def bernstein(n, x, order=0):
    out = np.zeros((len(x), n + 1))
    if order > n:
        return out
    m = n - order
    low = np.column_stack([comb(m, i) * x**i * (1-x)**(m-i) for i in range(m+1)])
    factor = factorial(n) / factorial(m)
    for i in range(n+1):
        for k in range(order+1):
            j = i-k
            if 0 <= j <= m:
                out[:, i] += factor * (-1)**(order-k) * comb(order, k) * low[:, j]
    return out


def radial(n, x, order=0):
    q = x*(1-x)
    out = q[:, None] * bernstein(n, x, order)
    if order:
        out += order*(1-2*x)[:, None] * bernstein(n, x, order-1)
    if order > 1:
        out -= 2*comb(order, 2)*bernstein(n, x, order-2)
    return out


def angular(m, p, order=0):
    cols = [np.ones_like(p) if order == 0 else np.zeros_like(p)]
    for k in range(1, m+1):
        z = k*p + order*np.pi/2
        cols.extend([k**order*np.cos(z), k**order*np.sin(z)])
    return np.column_stack(cols)


def constant(a, x):
    return (np.full_like(x, a), np.zeros((len(x), 2)), np.zeros((len(x), 2, 2)))


def add(a, b):
    return tuple(x+y for x, y in zip(a, b, strict=True))


def scale(c, a):
    return tuple(c*x for x in a)


def product(a, b):
    av, ag, ah = a
    bv, bg, bh = b
    return (av*bv, ag*bv[:, None] + bg*av[:, None],
            ah*bv[:, None, None] + bh*av[:, None, None]
            + ag[:, :, None]*bg[:, None, :] + bg[:, :, None]*ag[:, None, :])


def reciprocal(a):
    v, g, h = a
    if np.any(v <= 0):
        raise ArithmeticError("nonpositive smooth flow denominator")
    return (1/v, -g/v[:, None]**2,
            2*g[:, :, None]*g[:, None, :]/v[:, None, None]**3 - h/v[:, None, None]**2)


class HarmonicDirection:
    """A smooth two-component velocity, exactly zero on two declared open collars.

    The fitted potential is only a direction proposal. Its discrete harmonic origin
    does not certify its level sets. A positive denominator makes this smooth even
    if the fit has a critical point; the exact compact flow is still a diffeomorphism.
    """
    def __init__(self, coefficients, interval, protected=(.03, .97),
                 angular_weight=1., denominator_floor=.05, window_ramps=None):
        self.co = np.asarray(coefficients, float)
        if self.co.ndim != 2 or self.co.shape[1] % 2 != 1 or not np.isfinite(self.co).all():
            raise ValueError("expected finite radial by real-Fourier coefficients")
        self.n = self.co.shape[0]-1
        self.m = (self.co.shape[1]-1)//2
        self.left, self.right = map(float, interval)
        self.span = self.right-self.left
        self.lo, self.hi = map(float, protected)
        self.weight = float(angular_weight)
        self.floor = float(denominator_floor)
        self.ramps = None if window_ramps is None else tuple(map(float, window_ramps))
        if not (self.span > 0 and 0 < self.lo < self.hi < 1 and self.weight > 0 and self.floor > 0):
            raise ValueError("invalid coordinate span, collars or regularization")
        if self.ramps is not None and (len(self.ramps) != 2 or min(self.ramps) <= 0 or sum(self.ramps) >= self.hi-self.lo):
            raise ValueError("positive separated plateau transitions are required")

    def potential_derivative(self, x, p, a=0, b=0):
        ans = np.einsum("ni,ij,nj->n", radial(self.n, x, a), self.co, angular(self.m, p, b))
        if b == 0:
            if a == 0:
                ans += x
            elif a == 1:
                ans += 1.
        return ans

    def potential_jet(self, x, p, a=0, b=0):
        read = lambda i, j: self.potential_derivative(x, p, a+i, b+j)
        cross = read(1, 1)
        return (read(0, 0), np.stack([read(1, 0), read(0, 1)], axis=-1),
                np.stack([np.stack([read(2, 0), cross], axis=-1),
                          np.stack([cross, read(0, 2)], axis=-1)], axis=-2))

    def window(self, x):
        if self.ramps is not None:
            def step(z, speed):
                t = np.clip(z, 0., 1.)
                on = (z > 0.) & (z < 1.)
                value = t**4*(35+t*(-84+t*(70-20*t)))
                first = np.where(on, 140*t**3*(1-t)**3*speed, 0.)
                second = np.where(on, 420*t*t*(1-t)**2*(1-2*t)*speed**2, 0.)
                return value, first, second
            left, right = self.ramps
            a, da, dda = step((x-self.lo)/left, 1/left)
            b, db, ddb = step((self.hi-x)/right, -1/right)
            g = np.zeros((len(x), 2)); g[:, 0] = da*b+a*db
            h = np.zeros((len(x), 2, 2)); h[:, 0, 0] = dda*b+2*da*db+a*ddb
            return a*b, g, h
        z = (x-self.lo)/(self.hi-self.lo)
        width = self.hi-self.lo
        w = 256*z**4*(1-z)**4
        dw = 1024*(z**3*(1-z)**4-z**4*(1-z)**3)/width
        ddw = 256*(12*z*z*(1-z)**4-32*z**3*(1-z)**3+12*z**4*(1-z)**2)/width**2
        g = np.zeros((len(x), 2)); g[:, 0] = dw
        h = np.zeros((len(x), 2, 2)); h[:, 0, 0] = ddw
        return w, g, h

    def evaluate(self, labels):
        labels = np.asarray(labels, float)
        if labels.ndim != 2 or labels.shape[1] != 2 or not np.isfinite(labels).all():
            raise ValueError("expected finite radial and unwrapped angular labels")
        size = len(labels)
        out = np.zeros((size, 2))
        jac = np.zeros((size, 2, 2))
        hess = np.zeros((size, 2, 2, 2))
        x = (labels[:, 0]-self.left)/self.span
        active = (x > self.lo) & (x < self.hi)
        if not active.any():
            return out, jac, hess
        x = x[active]; p = labels[active, 1]
        rb = [radial(self.n, x, k) @ self.co for k in range(4)]
        ab = [angular(self.m, p, k) for k in range(4)]
        cache = {}
        def read(a, b):
            if (a, b) not in cache:
                z = np.sum(rb[a]*ab[b], axis=1)
                if b == 0:
                    if a == 0: z += x
                    elif a == 1: z += 1.
                cache[a, b] = z
            return cache[a, b]
        def jet(a, b):
            cross = read(a+1, b+1)
            return (read(a, b), np.stack([read(a+1, b), read(a, b+1)], axis=-1),
                    np.stack([np.stack([read(a+2, b), cross], axis=-1),
                              np.stack([cross, read(a, b+2)], axis=-1)], axis=-2))
        U = jet(0, 0)
        Ux = jet(1, 0)
        Up = jet(0, 1)
        identity = constant(0., x)
        identity[0][:] = x
        identity[1][:, 0] = 1.
        error = add(U, scale(-1., identity))
        denominator = add(add(product(Ux, Ux), scale(self.weight, product(Up, Up))),
                          constant(self.floor**2, x))
        common = scale(-1., product(product(self.window(x), error), reciprocal(denominator)))
        components = [product(common, Ux), scale(self.weight, product(common, Up))]
        input_scale = np.array([1/self.span, 1.])
        output_scale = [self.span, 1.]
        for a, (v, g, h) in enumerate(components):
            out[active, a] = output_scale[a]*v
            jac[active, a] = output_scale[a]*g*input_scale[None, :]
            hess[active, a] = output_scale[a]*h*input_scale[None, :, None]*input_scale[None, None, :]
        return out, jac, hess


def from_saved_harmonic(data, radial_degree=6, angular_modes=4, ridge=1.e-10, **settings):
    """Read weak(...)[1] directly; its first primal column is the zero-trace correction.

    The constant boundary lift is (r-r[0])/(r[-1]-r[0]). No stiffness matrix or
    physical shape is rebuilt by this adapter.
    """
    r = np.asarray(data["r"], float)
    p = np.asarray(data["theta"], float)
    U = np.asarray(data["primal"], float)
    if r.ndim != 1 or p.ndim != 1 or len(r) < 3 or len(p) < 3 or not np.all(np.diff(r) > 0):
        raise ValueError("invalid saved annular harmonic grid")
    if U.ndim != 2 or U.shape[0] != len(r)*len(p) or U.shape[1] < 1:
        raise ValueError("the saved primal table must retain its constant-boundary column")
    if radial_degree < 0 or angular_modes < 0 or ridge < 0:
        raise ValueError("invalid finite fitting parameters")
    x = (r-r[0])/(r[-1]-r[0])
    xx, pp = np.meshgrid(x, p, indexing="ij")
    xx = xx.ravel(); pp = pp.ravel()
    R = radial(radial_degree, xx)
    P = angular(angular_modes, pp)
    A = np.einsum("ni,nj->nij", R, P).reshape(len(xx), -1)
    target = U[:, 0]
    if ridge:
        mat = np.vstack([A, np.sqrt(ridge)*np.eye(A.shape[1])])
        b = np.r_[target, np.zeros(A.shape[1])]
    else:
        mat, b = A, target
    coef, _, rank, singular = np.linalg.lstsq(mat, b, rcond=None)
    measured = A@coef-target
    velocity = HarmonicDirection(coef.reshape(radial_degree+1, 2*angular_modes+1),
                                 (r[0], r[-1]), **settings)
    description = dict(radial_nodes=len(r), angles=len(p), rank=int(rank),
                       radial_degree=radial_degree, angular_modes=angular_modes,
                       ridge=ridge, protected=[velocity.lo, velocity.hi], window_ramps=velocity.ramps,
                       angular_weight=velocity.weight, denominator_floor=velocity.floor,
                       maximum_potential_fit_error=float(np.max(abs(measured))),
                       rms_potential_fit_error=float(np.sqrt(np.mean(measured**2))),
                       source="first saved constant-boundary harmonic correction; no new harmonic solve",
                       continuous_harmonic_foliation_certified=False)
    return velocity, description


def flow(velocity, labels, amount=1., steps=12):
    """Finite RK4 adapter for the existing true two-jet rhs.

    Positive sampled determinants are observations, not an interval certificate
    of this finite integrator. Its continuous reference is a compact smooth flow.
    """
    labels = np.asarray(labels, float)
    if labels.ndim != 2 or labels.shape[1] != 2 or not len(labels) or steps < 1 or not np.isfinite(amount):
        raise ValueError("invalid finite flow request")
    D = np.broadcast_to(np.eye(2), (len(labels), 2, 2)).copy()
    y = np.column_stack([labels, D.reshape(-1, 4), np.zeros((len(labels), 8))])
    dt = float(amount)/int(steps)
    for _ in range(int(steps)):
        a = rhs(velocity, y)
        b = rhs(velocity, y+dt*a/2)
        c = rhs(velocity, y+dt*b/2)
        d = rhs(velocity, y+dt*c)
        y += dt*(a+2*b+2*c+d)/6
        if not np.isfinite(y).all():
            raise ArithmeticError("nonfinite finite material flow")
    D = y[:, 2:6].reshape(-1, 2, 2)
    H = y[:, 6:].reshape(-1, 2, 2, 2)
    det = np.linalg.det(D)
    if np.any(det <= 0):
        raise ArithmeticError("the finite integrated material Jacobian is not positive")
    return y[:, :2], D, H, dict(steps=int(steps), amount=float(amount),
                               minimum_sampled_determinant=float(det.min()),
                               rhs_calls=4*int(steps), continuous_map_certified=False)


def registered_phase(seed_six, velocity, labels, beta=0., amount=1., steps=12):
    """Evaluate Q_{-beta} X Phi S_beta with the actual complete physical chain."""
    shifted = np.asarray(labels, float).copy()
    shifted[:, 1] += float(beta)
    mapped, D, H, report = flow(velocity, shifted, amount=amount, steps=steps)
    old = np.asarray(seed_six(mapped[:, 0], mapped[:, 1]), float)
    if old.shape != (len(mapped), 6, 3):
        raise ValueError("the declared seed chart must return its true six-jet")
    return push(old, D, H, float(beta)), report
