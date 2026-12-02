"""Directed exact strip operations for the two genuine Frenet collars. No surface is selected on import.

Use pure spatial quantities from one fixed true shoulder-parametrized exterior.
Trace nodes are exact arclengths, cyclic without a repeated endpoint. Values
can be Arb enclosures. The report covers the stated linear trace, not the
exterior geometry or Galerkin convergence to its actual harmonic solution.
"""
from fractions import Fraction as Q

from flint import arb


def ball(x):
    if isinstance(x, arb):
        return x
    q = Q(x)
    return arb(q.numerator) / q.denominator


def outward_abs(x):
    return x.abs_upper()


def symmetric_error(x):
    r = x.upper()
    return (-r).union(r)


def positive(x, name):
    if not x > 0:
        raise ValueError(name + " must have a certified positive lower bound")
    return x


def strip_trace(nodes, values, period, width, modes, problem):
    """Truncated energy, half gradient on physical nodes, and directed tails.

    For problem='measure', pass F=H at the lower shoulder and F=1-H at the
    upper one. The upper-row adjoint changes sign when scattered to H. For
    problem='angle', pass the periodic lift residual p-s; one strip baseline
    L*a is included once. Assembling twice therefore adds 2L*a. The returned
    full energy and gradient intervals include all unresolved Fourier modes
    of this same periodic piecewise-linear trace.
    """
    if problem not in ("measure", "angle") or type(modes) != int or modes < 1:
        raise ValueError("Expected one potential or angle strip and a positive cutoff")
    length = Q(period)
    nodes = [Q(x) for x in nodes]
    values = list(map(ball, values))
    n = len(nodes)
    if (length <= 0 or n < 3 or len(values) != n or not 0 <= nodes[0]
            or nodes[-1] >= length or any(b <= a for a,b in zip(nodes,nodes[1:]))):
        raise ValueError("Expected at least three ordered distinct physical labels in [0,L)")
    L = ball(length)
    a = positive(ball(width), "true transverse halfwidth").asinh()
    h = [ball((nodes[(i+1)%n]-nodes[i]) % length) for i in range(n)]
    slopes = [(values[(i+1)%n]-values[i])/h[i] for i in range(n)]
    jumps = [slopes[i]-slopes[i-1] for i in range(n)]
    variation = sum(outward_abs(e) for e in jumps)
    weights = [(h[i-1]+h[i])/(2*L) for i in range(n)]
    mean = sum(x*y for x,y in zip(values,weights))
    if problem == "measure":
        energy = L*mean**2/a
        gradient = [L*mean*z/a for z in weights]
    else:
        energy = L*a
        gradient = [arb(0) for _ in nodes]
    dual = [arb(0) for _ in nodes]
    coeff = []
    unit = 2*arb.pi()/L
    for k in range(1,modes+1):
        q = k*unit
        angles = [q*ball(s) for s in nodes]
        cosine = [v.cos() for v in angles]
        sine = [v.sin() for v in angles]
        real = -sum(v*c for v,c in zip(jumps,cosine))/(L*q**2)
        imag = sum(v*s for v,s in zip(jumps,sine))/(L*q**2)
        coeff.append((real,imag))
        tanh = (a*q).tanh()
        weight = q/tanh if problem == "measure" else q*tanh
        energy += 2*L*weight*(real**2+imag**2)
        factor = -2*weight/q**2
        for i in range(n):
            dual[i] += factor*(real*cosine[i]-imag*sine[i])
    for i,z in enumerate(dual):
        gradient[(i+1)%n] += z/h[i]
        gradient[i] -= z*(1/h[i]+1/h[i-1])
        gradient[i-1] += z/h[i-1]
    c = L**2/(8*arb.pi()**3*modes**2)
    if problem == "measure":
        c /= (a*unit*(modes+1)).tanh()
    tail = (c*variation**2).upper()
    full_gradient = []
    for i,g in enumerate(gradient):
        # The i-th nodal hat has slope-jump total variation 2/hleft+2/hright.
        halfgrad_error = c*variation*2*(1/h[i-1]+1/h[i])
        full_gradient.append(g+symmetric_error(halfgrad_error))
    return dict(mean=mean,coefficients=coeff,energy_retained=energy,
                half_gradient_retained=gradient,energy_tail_upper=tail,
                energy_full=energy+arb(0).union(tail),half_gradient_full=full_gradient,
                jump_matrix_psd_domination_multiplier=(n*c).upper())


def protected_chart(period, width, outer_height, s, y, angle_constant, normalized_positive_modes):
    """True flat coordinates (p,inward Z) and their four derivatives on y<=outer_height.

    normalized_positive_modes contains complex coefficient pairs measured on
    the TRUE outer shoulder: F_k/F_0 for k=1,...,m. The stated tail requires
    the genuine harmonic Dirichlet solution there, including F>=0 and
    F_0=Ca/L. An arbitrary fitted Galerkin trace lacks that guarantee until
    its error and its parent geometry have been bounded. Supply a physical
    angle lift (or real interval) and convert inward to absolute upper
    cylinder height via T-Z on the upper strip.
    """
    L = positive(ball(period),"physical period")
    a = positive(ball(width),"true transverse halfwidth").asinh()
    bound = ball(outer_height)
    s,y = ball(s),ball(y)
    if not bound >= 0 or not bound < a or not y >= 0 or not y <= bound:
        raise ValueError("Require 0 <= y <= the certified strict substrip height < asinh(w)")
    modes = len(normalized_positive_modes)
    unit = 2*arb.pi()/L
    p,z = s+ball(angle_constant),y
    ps,py = arb(1),arb(0)
    for k,(c,d) in enumerate(normalized_positive_modes,1):
        c,d = ball(c),ball(d)
        q = k*unit
        co,si = (q*s).cos(),(q*s).sin()
        real,imag = c*co-d*si,c*si+d*co
        fac = 2*a/(q*a).sinh()
        cs,sn = (q*y).cosh(),(q*y).sinh()
        p += fac*cs*imag
        z += fac*sn*real
        ps += fac*q*cs*real
        py += fac*q*sn*imag
    gap = positive(unit*(a-bound), "strict protected-strip margin")
    r = (-gap).exp()
    one_minus_r = positive(-(-gap).expm1(), "geometric tail denominator")
    den = positive(-(-2*unit*(modes+1)*a).expm1(), "hyperbolic tail denominator")
    e0 = (4*a/den * r**(modes+1)/one_minus_r).upper()
    e1 = (4*a*unit/den * r**(modes+1)*(1+modes*one_minus_r)/one_minus_r**2).upper()
    f0,f1 = symmetric_error(e0),symmetric_error(e1)
    return dict(p=p+f0,Z=z+f0,p_s=ps+f1,p_y=py+f1,Z_s=-py+f1,Z_y=ps+f1,
                coordinate_tail_upper=e0,individual_derivative_tail_upper=e1)
