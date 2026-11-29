"""Full radial and mixed material gradients of the physical-area Gram energy on a real circle."""
import numpy as np


def angular_integral(s, values):
    return np.trapezoid(values, x=s, axis=1)


def moments(s, jets, h, h_u, direction=None):
    """Use original material arc labels, both end labels and the actual source area h du ds.

    Each input has radial, angular and Cartesian axes; its six leading entries
    are position, u, s, uu, us, ss. A direction is one complete variation of
    these six entries at the same labels. Source h and h_u remain fixed.
    """
    s = np.asarray(s, float)
    h, h_u = np.asarray(h), np.asarray(h_u)
    jet = np.asarray(jets)
    if jet.shape != (6, *h.shape, 3) or h.ndim != 2 or h_u.shape != h.shape or len(s) != h.shape[1]:
        raise ValueError('Incomplete original whole-ring material tensor')
    if s.ndim != 1 or np.any(np.diff(s) <= 0.) or np.any(h <= 0.) or not np.isfinite(jet).all():
        raise ValueError('Nonpositive material weight or unordered angular rule')
    _, u, t, uu, ut, _ = jet
    dot = lambda a,b: np.sum(a*b, axis=-1)
    radial = dot(u,u)-1.
    mixed = dot(u,t)
    radial_u = 2.*dot(u,uu)
    mixed_u = dot(uu,t)+dot(u,ut)
    U, T, UU, UT = (v[...,1:] for v in (u,t,uu,ut))
    integrate = lambda v: angular_integral(s,v)
    E, F = h*radial, mixed/h
    Eu, Fu = h_u*radial+h*radial_u, mixed_u/h-mixed*h_u/h**2
    if direction is None:
        return dict(D=integrate(E[...,None]*U+F[...,None]*T),
                    Du=integrate(Eu[...,None]*U+E[...,None]*UU+Fu[...,None]*T+F[...,None]*UT))
    variation = np.asarray(direction)
    if variation.shape != jet.shape or not np.isfinite(variation).all():
        raise ValueError('Missing actual material parameter direction')
    _, du, dt, duu, dut, _ = variation
    de = 2.*dot(u,du)
    df = dot(du,t)+dot(u,dt)
    deu = 2.*(dot(du,uu)+dot(u,duu))
    dfu = dot(duu,t)+dot(uu,dt)+dot(du,ut)+dot(u,dut)
    dU, dT, dUU, dUT = (v[...,1:] for v in (du,dt,duu,dut))
    dE,dF = h*de,df/h
    dEu,dFu = h_u*de+h*deu,dfu/h-df*h_u/h**2
    return dict(D=integrate(dE[...,None]*U+E[...,None]*dU+dF[...,None]*T+F[...,None]*dT),
                Du=integrate(dEu[...,None]*U+Eu[...,None]*dU+dE[...,None]*UU+E[...,None]*dUU+
                             dFu[...,None]*T+Fu[...,None]*dT+dF[...,None]*UT+F[...,None]*dUT))
