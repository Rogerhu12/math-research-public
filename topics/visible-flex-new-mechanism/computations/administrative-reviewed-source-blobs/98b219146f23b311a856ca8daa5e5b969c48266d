"""Start two material time-rotation axes from actual global Jacobi position jets.

The H88 adapter uses the two projected polar spatial fields of its own fixed
metric. No singular chart division or polar-coordinate torsion is used.
"""
import numpy as np
from scipy.optimize import least_squares
from r940b_two_material_rotation_axes_and_four_closed_Cartesian_differentials import (
    closure_forms, fit_position, physical_six)


def dot(a, b):
    return np.sum(a*b, axis=-1, keepdims=True)


def normalize(a):
    return a/np.sqrt(dot(a, a))


def angular_velocity(T, U):
    """Least-squares inverse of w cross T_i=U_i in the actual metric."""
    g = T @ T.swapaxes(1, 2)
    dual = np.linalg.solve(g, T)
    normal = normalize(np.cross(T[:, 0], T[:, 1]))
    b = np.cross(dual, U).sum(axis=1)
    return b - .5*normal*dot(b, normal)


def second_velocity(chart, nmodes):
    """World angular acceleration and its two covariant material derivatives.

    H88 stores a coefficient of load squared. Its actual acceleration is
    twice this field. The symmetric connection cancels from the derivative
    of the coordinate-invariant angular vector at the chosen normal chart.
    """
    X = chart.X
    W = 2.*chart.P[:, :, nmodes:nmodes+3]
    w = chart.rotation
    def evaluate(T, acceleration, omega):
        b = np.cross(omega[:, None], np.cross(omega[:, None], T))
        return angular_velocity(T, acceleration-b)
    T, acc = X[:, 1:3], W[:, 1:3]
    v = evaluate(T, acc, w[:, 0])
    h = 1.e-20
    jets = [v]
    for direction, indices in enumerate(((3, 4), (4, 5))):
        jets.append(evaluate(T+1j*h*X[:, indices], acc+1j*h*W[:, indices],
                             w[:, 0]+1j*h*w[:, direction+1]).imag/h)
    return np.stack(jets, axis=1)


def transformed_initial_positions(chart, nmodes, alpha, rigid_spin, rigid_rate, clock_second):
    """Return genuine first and second position derivatives after the same gauge."""
    X, V = chart.X, chart.V
    W = 2.*chart.P[:, :, nmodes:nmodes+3]
    c, d = np.asarray(rigid_spin), np.asarray(rigid_rate)
    v1 = alpha*V + np.cross(c, X)
    v2 = (alpha*alpha*W + clock_second*V + 2.*alpha*np.cross(c, V)
          + np.cross(c, np.cross(c, X)) + np.cross(d, X))
    return v1, v2


def sphere_frame(chart):
    n = chart.labels
    u = np.eye(3)[np.argmin(np.abs(n), axis=1)]
    u -= n*dot(n, u)
    u = normalize(u)
    return np.stack((n, u, np.cross(n, u)), axis=1)


def angles(chart):
    """A single global scalar basis for the remaining material angle."""
    f = sphere_frame(chart)
    n = f[:, 0]
    out = np.zeros((len(n), 3, 9))
    out[:, 0, 0] = 1.
    out[:, :, 1:4] = f
    for j, (a, b) in enumerate(((0, 0), (1, 1), (0, 1), (0, 2), (1, 2)), start=4):
        out[:, 0, j] = n[:, a]*n[:, b]
        out[:, 1:, j] = f[:, 1:, a]*n[:, None, b] + f[:, 1:, b]*n[:, None, a]
    return out


class JacobiFields:
    def __init__(self, chart, nmodes, alpha, rigid_spin, rigid_rate, clock_second):
        self.chart = chart
        self.psi = angles(chart)
        self.w = alpha*chart.rotation[:, :3].copy()
        self.w[:, 0] += rigid_spin
        self.v = alpha*alpha*second_velocity(chart, nmodes) + clock_second*chart.rotation[:, :3]
        self.v += np.cross(rigid_spin, alpha*chart.rotation[:, :3])
        self.v[:, 0] += rigid_rate
        self.first, self.second = transformed_initial_positions(
            chart, nmodes, alpha, rigid_spin, rigid_rate, clock_second)
        self.e = np.eye(3)[np.argmin(np.abs(rigid_spin))]
        self.weight = np.sqrt(np.maximum(chart.weights, 0.))
        self.weight /= np.linalg.norm(self.weight)
        w = self.w[:, 0]
        lengths = np.linalg.norm(w, axis=1)
        if (np.any(lengths <= 0.) or np.any(lengths >= 2.) or
                np.min(np.linalg.norm(np.cross(normalize(w), self.e), axis=1)) < 1.e-8):
            raise ArithmeticError("the chosen two-axis chart is singular on this rule")

    def axes(self, co):
        z = self.psi@co
        def value(w, phi):
            h = normalize(w)
            e = normalize(self.e - h*dot(h, self.e))
            q = np.sqrt(1.-dot(w, w)/4.) * (
                np.cos(phi[:, None])*e + np.sin(phi[:, None])*np.cross(h, e))
            return np.stack((w/2.+q, w/2.-q))
        out = [value(self.w[:, 0], z[:, 0])]
        eps = 1.e-20
        for j in (1, 2):
            out.append(value(self.w[:, 0]+1j*eps*self.w[:, j],
                             z[:, 0]+1j*eps*z[:, j]).imag/eps)
        return np.stack(out, axis=2)

    def residual(self, co, full=False):
        axes = self.axes(co)
        _, forms, curls = closure_forms(*axes, self.chart.X[:, 1:3])
        w = self.w[:, 0]
        actual_v = np.cross(axes[0, :, 0], axes[1, :, 0])
        err = actual_v-self.v[:, 0]
        if full:
            first_err = self.first[:, 1:3] - np.cross(w[:, None], self.chart.X[:, 1:3])
            desired = (np.cross(w[:, None], np.cross(w[:, None], self.chart.X[:, 1:3]))
                       + np.cross(actual_v[:, None], self.chart.X[:, 1:3]))
            return forms, dict(first_velocity_max=float(np.linalg.norm(first_err, axis=2).max()),
                               second_acceleration_max=float(np.linalg.norm(desired-self.second[:, 1:3], axis=2).max()),
                               angular_acceleration_max=float(np.linalg.norm(err, axis=1).max()),
                               four_round_curl_max=np.linalg.norm(curls[1:], axis=2).max(axis=1),
                               axis_dot_range=[float(np.min(dot(axes[0,:,0],axes[1,:,0]))),
                                               float(np.max(dot(axes[0,:,0],axes[1,:,0])))])
        return np.r_[((self.weight[:, None]*err)*.45).ravel(),
                     (curls[1:]*self.weight[None, :, None]).ravel()]

    def solve_angle(self, start, max_calls=28):
        sol = least_squares(self.residual, start, method="trf", max_nfev=max_calls,
                            ftol=2.e-7, xtol=2.e-7, gtol=2.e-7)
        return sol.x, {"calls": int(sol.nfev), "cost": float(sol.cost), "status": int(sol.status)}

    def fit(self, angle):
        forms, diag = self.residual(angle, True)
        co, stats = fit_position(self.chart.X, self.chart.P, forms, self.weight[:, None, None]*self.chart.L)
        return co, diag, stats

    def six(self, co, theta, retain_second):
        X = self.chart.X
        B = np.concatenate((self.chart.P, X), axis=2)
        Y = physical_six(X, self.chart.P, co, theta)
        c, s = np.cos(theta/2.), np.sin(theta/2.)
        # Retain the supplied genuine Jacobi position and its material derivatives
        # exactly in this finite family. The second derivative is an independent choice.
        Y += c**3*s*(2.*self.first-B@co[0])
        if retain_second:
            Y += c*c*s*s*(2.*self.second-B@co[1])
        return Y
