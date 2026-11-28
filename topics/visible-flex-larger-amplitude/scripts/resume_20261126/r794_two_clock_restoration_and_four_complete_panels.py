"""R794. Unit-speed entrance clocks with both original endpoint coordinates restored.

The two conjugate clocks give all four signed planar panels. All angles, two
endpoint residuals, quadratures and two-jets are evaluated on the public runner.
"""
from functools import lru_cache
import numpy as np
from scipy.optimize import least_squares

import r787_preloaded_two_complete_caps_and_four_returning_meridians as g
from r742_tilted_disk_two_jets import J, unary

LEAD = .024
BLEND = .048
SUPPORTS = ((g.E+.18*g.OLD_L, g.E+.38*g.OLD_L),
            (g.E+.60*g.OLD_L, g.E+.84*g.OLD_L))
CUTS = tuple(sorted(set((*g.RANGES, LEAD, BLEND,
                         *(z for interval in SUPPORTS for z in interval)))))


def s7(y):
    y = np.clip(y, 0., 1.)
    return y**4*(35.+y*(-84.+y*(70.-20.*y))), 140.*(y*(1.-y))**3


def bumps(u):
    values, derivatives = [], []
    for a,b in SUPPORTS:
        x = np.clip((u-a)/(b-a), 0., 1.)
        h = 4.*x*(1.-x)
        values.append(h**4)
        derivatives.append(16.*h**3*(1.-2.*x)/(b-a))
    return np.stack(values, axis=-1), np.stack(derivatives, axis=-1)


def base_angles(u, phase, which):
    original = g.angles(u, phase)
    a, ap = original[2*which:2*which+2]
    a0, ap0 = g.angles(u, 0.)[:2]
    weight, derivative = s7((u-LEAD)/(BLEND-LEAD))
    aa = a0+weight*(a-a0)
    aap = ap0+weight*(ap-ap0)+derivative*(a-a0)/(BLEND-LEAD)
    # Reuse native arithmetic where the corresponding clocks are fully active.
    return (np.where(u>=BLEND, a, aa),
            np.where(u>=BLEND, ap, aap))


def angle_and_curvature(u, phase, which, coefficient):
    u = np.asarray(u, float)
    a, ap = base_angles(u, phase, which)
    b, bp = bumps(u)
    return a+b@coefficient, ap+bp@coefficient


@lru_cache(maxsize=32)
def nodes(order):
    n,w = g.m.old.disk.rule(order)
    lower = np.array(CUTS[:-1])
    width = np.diff(CUTS)
    return (lower[:,None]+width[:,None]*n).ravel(), (width[:,None]*w).ravel()


def end_target(phase, order, which):
    q = g.meridians(J(np.asarray(g.T)), phase, order)
    return np.array([float(q[2*which].v), float(q[2*which+1].v)])


def endpoint_equations(phase, order, which):
    u, weights = nodes(order)
    base = base_angles(u, phase, which)[0]
    b = bumps(u)[0]
    target = end_target(phase, order, which)
    def equations(coefficient):
        ang = base+b@coefficient
        c, s = np.cos(ang), np.sin(ang)
        residual = np.array([weights@c, weights@s])-target
        jac = np.stack(((-weights*s)@b, (weights*c)@b))
        return residual, jac
    return equations


@lru_cache(maxsize=2048)
def restoration(phase, order, which):
    """Follow the zero-phase root on a fixed phase lattice; retain actual status."""
    if not (0.<=phase<=.90000000000001):
        raise ValueError("R794 phase outside the complete R787 interval")
    equations = endpoint_equations(phase, order, which)
    if phase == 0.:
        z = np.zeros(2)
        residual, jac = equations(z)
        return z, residual, jac, True, 0
    # Every requested off-lattice phase branches from its preceding lattice
    # node rather than depending on the order in which science requests it.
    step = 1./32
    previous = (int(np.ceil(phase/step))-1)*step
    seed,_,_,path_ok,previous_count = restoration(previous, order, which)
    output = least_squares(lambda z:equations(z)[0], seed,
                           jac=lambda z:equations(z)[1], method="lm",
                           ftol=1.e-14, xtol=1.e-14, gtol=1.e-14, max_nfev=160)
    z = output.x
    residual, jac = equations(z)
    ok = bool(path_ok and np.all(np.isfinite(z)) and
              np.max(abs(residual))<=2.e-12 and abs(np.linalg.det(jac))>2.e-13)
    return z, residual, jac, ok, previous_count+output.nfev


def normalized_meridians(u, phase, order):
    phase, order = float(phase), int(order)
    if not phase:
        return g.meridians(u, 0., order)
    result = []
    for which in (0,1):
        z = restoration(phase, order, which)[0]
        def integrand(x):
            a = angle_and_curvature(x, phase, which, z)[0]
            return np.stack((np.cos(a),np.sin(a)), axis=-1)
        pos = g.integrate(u.v, CUTS, integrand, order)
        a, ap = angle_and_curvature(u.v, phase, which, z)
        c, s = np.cos(a), np.sin(a)
        result.extend((unary(u,pos[...,0],c,-ap*s),unary(u,pos[...,1],s,ap*c)))
    return tuple(result)


@lru_cache(maxsize=512)
def audit_clocks(phase, order):
    phase, order = float(phase), int(order)
    rows = []
    # Each distinct material knot, interval midpoint, and independent
    # double-order Gauss rule is included in the reported curvature sample.
    check = 2*order
    u = np.unique(np.r_[CUTS, (np.array(CUTS[:-1])+CUTS[1:])*.5, nodes(check)[0]])
    jt = J(np.array([0.,LEAD,g.T]), s=1.)
    f = normalized_meridians(jt, phase, order)
    native = g.meridians(jt, phase, order)
    rest = g.meridians(jt, 0., order)
    for which in (0,1):
        z, residual, jac, ok, count = restoration(phase, order, which)
        double = endpoint_equations(phase, check, which)(z)[0]
        a,k = angle_and_curvature(u, phase, which, z)
        tip = max(abs(float((x.v-y.v)[2])) for x,y in
                  zip(f[2*which:2*which+2],native[2*which:2*which+2]))
        def differences(ref,indices):
            vals = []
            for x,y in zip(f[2*which:2*which+2],ref[2*which:2*which+2]):
                vals.extend(np.max(abs(p[indices]-q[indices])) for p,q in
                            ((x.s,y.s),(x.ss,y.ss)))
            return float(max(vals))
        lead = max(np.max(abs((x.v-y.v)[:2])) for x,y in
                   zip(f[2*which:2*which+2],rest[2*which:2*which+2]))
        rows.append(dict(c=z.tolist(),end=residual.tolist(),double=double.tolist(),
                         jac=jac.tolist(),det=float(np.linalg.det(jac)),path_ok=ok,nfev=count,
                         endpoint_value=float(tip),endpoint_d1_d2=differences(native,[2]),
                         entrance_value=float(lead),entrance_d1_d2=differences(rest,[0,1]),
                         unit_error=float(np.max(abs(np.hypot(np.cos(a),np.sin(a))-1.))),
                         sampled_max_k=float(np.max(abs(k)))))
    return dict(phase=phase,order=order,check_order=check,initial_clock_through=LEAD,
                clock_labels=["good: upper + and lower -", "bad: lower + and upper -"],
                clocks=rows)
