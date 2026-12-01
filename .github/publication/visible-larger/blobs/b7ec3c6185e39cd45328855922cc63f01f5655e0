"""Run164's R1280 finite improvement on the R1277 metric in the material (q,v).

baseline(q,v,time) returns (F,Fq,Fv,Fqq,Fqv,Fvv), each of shape
(len(q),len(v),3), for independent one-dimensional coordinates and a
scalar movie time in [0,1]. Derivatives are in the original q and v.
The mathematical field uses exact pi and the rational constants below.
NumPy evaluates these analytic expressions in ordinary binary floating point.
"""
import numpy as np


def _unit_jet(value, first, second):
    """Normalize a regular R^3-valued curve and differentiate twice."""
    length = np.linalg.norm(value, axis=-1, keepdims=True)
    unit = value / length
    length_q = np.sum(unit * first, axis=-1, keepdims=True)
    unit_q = (first - length_q * unit) / length
    length_qq = np.sum(unit_q * first + unit * second,
                       axis=-1, keepdims=True)
    unit_qq = (second - length_qq * unit - 2 * length_q * unit_q) / length
    return unit, unit_q, unit_qq


def baseline(q, v, time):
    q = np.asarray(q, dtype=np.float64)
    v = np.asarray(v, dtype=np.float64)
    if q.ndim != 1 or v.ndim != 1 or np.ndim(time) != 0:
        raise ValueError("expected two independent one-dimensional arrays and scalar time")
    epsilon = 1 / 100
    radius = 3 / 10
    alpha = (np.pi / 2) * float(time)
    phase_sine = np.sin(alpha / 2)
    scale = 1 - (61 / 100) * phase_sine
    beta = 2 * np.arcsin((29 / 25) * phase_sine)

    cq, sq = np.cos(q), np.sin(q)
    c2, s2 = np.cos(2 * q), np.sin(2 * q)
    center = np.stack((cq, sq, epsilon * s2), axis=-1)
    first = np.stack((-sq, cq, 2 * epsilon * c2), axis=-1)
    second = np.stack((-cq, -sq, -4 * epsilon * s2), axis=-1)
    third = np.stack((sq, -cq, -8 * epsilon * c2), axis=-1)
    fourth = np.stack((cq, sq, 16 * epsilon * s2), axis=-1)

    tangent, tangent_q, tangent_qq = _unit_jet(first, second, third)
    cross = np.cross(first, second)
    cross_q = np.cross(first, third)
    cross_qq = np.cross(second, third) + np.cross(first, fourth)
    binormal, binormal_q, binormal_qq = _unit_jet(cross, cross_q, cross_qq)
    normal = np.cross(binormal, tangent)
    normal_q = np.cross(binormal_q, tangent) + np.cross(binormal, tangent_q)
    normal_qq = (np.cross(binormal_qq, tangent)
                 + 2 * np.cross(binormal_q, tangent_q)
                 + np.cross(binormal, tangent_qq))

    # A parallel normal frame written in elementary periodic functions.
    # E=-e_r, D=T x E. Their signed normal spin in q is h/speed.
    zero = np.zeros_like(q)
    inward = np.stack((-cq, -sq, zero), axis=-1)
    inward_q = np.stack((sq, -cq, zero), axis=-1)
    inward_qq = -inward
    lateral = np.cross(tangent, inward)
    lateral_q = np.cross(tangent_q, inward) + np.cross(tangent, inward_q)
    lateral_qq = (np.cross(tangent_qq, inward)
                  + 2 * np.cross(tangent_q, inward_q)
                  + np.cross(tangent, inward_qq))
    h = 2 * epsilon * c2
    speed = np.sqrt(1 + h * h)
    gauge = 0.5 * np.arcsin(2 * epsilon * s2 / np.sqrt(1 + 4 * epsilon**2))
    gauge_q = (h / speed)[:, None]
    gauge_qq = (-4 * epsilon * s2 / speed**3)[:, None]

    # Evaluate D_s(a)=Re(a*exp(-i*gauge))*E+Im(...)*D directly,
    # including both derivatives of these material components.
    shift = radius * (np.exp(1j * beta) - np.exp(1j * alpha))
    comp = (shift * np.exp(-1j * gauge))[:, None]
    comp_q = -1j * gauge_q * comp
    comp_qq = (-1j * gauge_qq - gauge_q * gauge_q) * comp
    center_shift = comp.real * inward + comp.imag * lateral
    center_shift_q = (comp_q.real * inward + comp.real * inward_q
                      + comp_q.imag * lateral + comp.imag * lateral_q)
    center_shift_qq = (comp_qq.real * inward + 2 * comp_q.real * inward_q
                       + comp.real * inward_qq + comp_qq.imag * lateral
                       + 2 * comp_q.imag * lateral_q + comp.imag * lateral_qq)

    cv = np.cos(v + beta)[None, :, None]
    sv = np.sin(v + beta)[None, :, None]

    def transverse(n, b):
        return cv * n[:, None, :] + sv * b[:, None, :]

    def angular(n, b):
        return -sv * n[:, None, :] + cv * b[:, None, :]

    offset = radius * transverse(normal, binormal)
    position = (scale * center + center_shift)[:, None, :] + offset
    dq = ((scale * first + center_shift_q)[:, None, :]
          + radius * transverse(normal_q, binormal_q))
    dv = radius * angular(normal, binormal)
    dqq = ((scale * second + center_shift_qq)[:, None, :]
           + radius * transverse(normal_qq, binormal_qq))
    dqv = radius * angular(normal_q, binormal_q)
    dvv = -offset
    return position, dq, dv, dqq, dqv, dvv
