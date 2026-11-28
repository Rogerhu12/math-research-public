"""Exact R772 cap coordinates for the positive R764 metric. Public Actions only.

The radial inputs are R758 Taylor jets of the actual material. A Fourier row is
(frequency, parity, B, D), where G=mu*B and G_r=mu_r*D in the POLAR chart.
B,D include all design amplitudes and their genuine radial derivatives.
"""
import numpy as np

from r726_closed_spinor_fourier import public
from r758_material_jet_and_angles import J, arcsine, lift
from r762_high_regular_circle import Two, sin, cos, sqrt_two
from r764_positive_slope_lambert import curve


def angle_jet(t):
    return Two(t, J(1.), J(0.))


def asin_two(x):
    norm = sqrt_two(1-x*x)
    return Two(arcsine(x.x), x.d/norm.x,
               x.dd/norm.x+x.x*x.d*x.d/(norm.x**3))


def axial(p, ratio, q, t):
    """Exact axial change of coordinates. ratio=e/p is its removable real material jet."""
    public()
    v, derivative, _, primitive = curve(angle_jet(t))
    u = Two(ratio)
    part = u*v
    circle = sqrt_two(1-part*part)
    delta = asin_two(part)
    a = Two(p)*(circle+u*derivative)
    b = part*circle+delta+u*u*(v*derivative-primitive)
    d = delta+Two(q)*(a*v-Two(p*ratio)*primitive)
    return b, d


def series(s, rows):
    b, d, bs, bss = (Two(J(0.)) for _ in range(4))
    for frequency, parity, radial_b, radial_d in rows:
        if not isinstance(frequency, (int, np.integer)) or frequency < 0:
            raise ValueError('A nonnegative integer material frequency is required.')
        if parity not in ('sin', 'cos') or (frequency == 0 and parity != 'cos'):
            raise ValueError('Incorrect material phase.')
        phase = frequency*s
        if parity == 'sin':
            z, zs = sin(phase), frequency*cos(phase)
        else:
            z, zs = cos(phase), -frequency*sin(phase)
        b += Two(radial_b)*z
        d += Two(radial_d)*z
        bs += Two(radial_b)*zs
        bss -= Two(radial_b)*(frequency**2)*z
    return b, d, bs, bss


def transformed(p, ratio, q, t, rows, bounds):
    """Full nonlinear change, including the original TWO independent angle derivatives.

    bounds = (maximum |e/p|, maximum |B_s|, maximum |B_ss|) on the
    part being evaluated. The caller records how all three were established.
    Results at complex-step design parameters use the same real lift.
    """
    public()
    cap, slope, bend = bounds
    if not (0 <= cap and 0 <= slope < 1 and 0 <= bend):
        raise ValueError('Missing positive polar area bound.')
    if np.max(abs(ratio.value.real)) > cap:
        raise FloatingPointError('The stored material exceeds its supplied chart ratio.')
    floor = np.sqrt(1-slope)
    shift = np.sqrt(2/3)*cap/floor
    if shift >= 1:
        raise FloatingPointError('The signed near-angle branch is unseparated.')
    width = np.arcsin(shift)
    derivative_lower = floor*np.cos(width)-bend*shift/(2*floor)
    root_margin = floor*np.cos(width)-2*np.sqrt(2/3)*cap
    if min(derivative_lower, root_margin) <= 0:
        raise FloatingPointError('The angular denominator or signed Lambert radius is unseparated.')
    arg = angle_jet(t)
    v, vp, _, prim = curve(arg)
    u = Two(ratio)

    def evaluate(s):
        b, d, bs, bss = series(s, rows)
        norm = sqrt_two(1+bs)
        sn, cs = sin(s-arg), cos(s-arg)
        return norm*sn-u*v, norm*cs+bss*sn/(2*norm), (b, d, norm, cs)

    # Solve a real bracket without discarding any later complex design derivative.
    center = np.asarray(t.value.real)
    x = center.copy()
    lo, hi = center-width, center+width
    iterations = 0
    for _ in range(52):
        iterations += 1
        f, jac, _ = evaluate(Two(J(x)))
        value = f.x.value.real
        if np.max(abs(value)) <= 5.e-15:
            break
        slope_at = jac.x.value.real
        if np.any(slope_at <= 0):
            raise FloatingPointError('Nonpositive material lift derivative.')
        lo = np.where(value < 0, x, lo)
        hi = np.where(value > 0, x, hi)
        new = x-value/slope_at
        x = np.where((new >= lo) & (new <= hi), new, (lo+hi)/2)
    s = Two(J(x))
    # Six Newton lifts cover the mixed jet algebra and the complex design tangent.
    for _ in range(6):
        f, jac, _ = evaluate(s)
        s -= f/jac
    f, _, (b, d, norm, cs) = evaluate(s)
    residual = max(float(np.max(abs(z))) for part in (f.x, f.d, f.dd)
                   for z in part.a.values())
    a_over_p = u*vp+norm*cs
    # A e/(2mu)=(A/p)(e/p) because p^2=2mu. No zero-mass division.
    born = s-arg+b+a_over_p*u*v-u*u*prim
    speed = d+s-arg+Two(q*p)*(a_over_p*v-u*prim)
    return born, speed, dict(real_bracket_steps=iterations, implicit_jet_steps=6,
                             chart_evaluations=iterations+7, raw_residual=residual,
                             implicit_denominator_lower=float(derivative_lower),
                             signed_radius_over_p_lower=float(root_margin))


def mixed(old_b, old_d, changed_b, changed_d, chi, mu_chi_mu):
    """The actual compact material blend, for chi depending on native radius only."""
    k = Two(lift(chi))
    return (old_b+k*(changed_b-old_b),
            old_d+k*(changed_d-old_d)+Two(lift(mu_chi_mu))*(changed_b-old_b))


def polar_mode_jet(radius, w, w_r, f, f_r, f_rr, mode):
    """One true positive-interior Jacobi field in physical units, before its material cutoff.

    The original mother displacement f is held fixed in length units and its
    derivatives are divided by rho and rho^2 on the inner material. At either
    exact physical cap the values and radial derivatives all have limit zero.
    W is the positive material slope. The port and its propagated derivative
    must be supplied by the same source and share one constant normalization.
    """
    public()
    if mode not in (2, 3):
        raise ValueError('Two archived physical frequencies are registered.')
    r, w, wp, f, fp, fpp = np.broadcast_arrays(radius, w, w_r, f, f_r, f_rr)
    if np.any(w <= 0) or np.any(r <= 0):
        raise ValueError('Use the separately identified true limit at either cap.')
    k = mode**2
    m = np.sqrt(1+w*w)
    mp = w*wp/m
    u = (r*w*fp-k*w*f)/(k-1)
    up = -w*fp
    b = (1+m)*fp/(mode*w)
    br = (1+m)*(fpp-fp*wp/w)/(mode*w)+mp*fp/(mode*w)
    d = mode*f/(r*w)-(mode-1/mode)*u/r
    dr = mode*(fp-f/r-f*wp/w)/(r*w)-(mode-1/mode)*(up-u/r)/r
    return J(b, br), J(d, dr)
