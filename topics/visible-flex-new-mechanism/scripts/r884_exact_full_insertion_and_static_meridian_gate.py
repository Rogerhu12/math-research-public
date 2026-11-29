"""Exact necessary whole-shell gate for the fully inserted R884 source at the reference phase."""
from fractions import Fraction as Q
from math import isqrt
import numpy as np
from r851_marked_closed_shell import STATIC_RADIUS, ROUNDING
from r884_complete_nonrotational_cone_and_all_six_jets import Oval
from r884_log_transverse_speed_closed_port import SlopeShoulders
from r884_two_full_shoulders_one_registered_position import Joined


def binary(value):
    return Q.from_float(float(value))


def sqrt_lower(x):
    if x<=0:return Q(0)
    scale=1<<80
    return Q(isqrt((x.numerator*scale*scale)//x.denominator),scale)


def axis_data(joined,amplitude):
    c=joined.clock
    d=binary(c['d0'])
    if type(joined) is SlopeShoulders:
        p=joined.source(amplitude)
        k=[int(m) for m in p.odd]
        if len(k)!=len(p.tx) or not k or any(m<=0 or m%2!=1 for m in k):
            raise ArithmeticError('unexpected finite horizontal primitive')
        right=-d*sum(binary(v)/m for v,m in zip(p.tx,k,strict=True))
        x=2*(binary(p.root)+binary(p.a))
        if not -2<x<0:raise ArithmeticError('unresolved logarithmic vertical speed')
        # Taylor's theorem at zero: the remainder after degree 16 has the sign of x.
        term=upper=Q(1)
        for n in range(1,17):
            term*=x/n
            upper+=term
        if upper>=1:raise ArithmeticError('finite transverse coefficient has no positive lower bound')
        A=sqrt_lower(1-upper)
        return right,A
    if type(joined) is Joined and joined.port is None:
        p=Oval(c['d0'],-.75,joined.zcut,amplitude)
        if not all(m%2 for m in p.coeff):raise ArithmeticError('unexpected even primitive')
        return d*sum(binary(v)/m for m,v in p.coeff.items()),Q(3,4)/(1+binary(amplitude))
    raise ArithmeticError('different port family')


def witness(joined,amplitude):
    c=joined.clock
    # Choose an interior point of the exact plateau, clear of both quintic joins.
    sample_t=float(binary(c['t0'])+(Q(11,25)-binary(c['s0']))/binary(c['m']))
    t=binary(sample_t)
    s=binary(c['s0'])+binary(c['m'])*(t-binary(c['t0']))
    if not binary(c['t0'])<t<binary(c['t1']) or not binary(c['left'])<s<binary(c['right']):
        raise ArithmeticError('chosen material point is outside the full-insertion plateau')
    right,A=axis_data(joined,amplitude)
    # The two exact material axes have opposite horizontal positions, equal height,
    # zero w, and the identical negative ruling length s-right.
    half=right+(binary(c['right'])-s)*A
    if half<=0:raise ArithmeticError('unresolved horizontal sign')
    radius=max(Q(73,1000),binary(STATIC_RADIUS)+binary(ROUNDING))
    factor=min(Q(3,100),binary(.03))
    lower=2*half
    # Independently evaluate the two points with the finite search and the same
    # binary inputs used by the shape reader. Its result cannot upgrade the exact gate.
    actual=joined.prepare(np.array([sample_t]),np.array([0.,np.pi]),amplitude)
    plateau=(actual['mask'].tolist()==[True] and [float(a[0]) for a in actual['weights']]==[1.,0.,0.])
    if not plateau:raise ArithmeticError('the finite renderer did not select the direct cone')
    points=actual['body'][0,0]
    dd=sum((binary(x)-binary(y))**2 for x,y in zip(points[0],points[1],strict=True))
    exact_reject=factor*lower>radius
    measured_reject=factor**2*dd>radius**2
    return dict(excluded=bool(exact_reject and measured_reject),reference_phase=0.,
                reason='stationary meridian curvature and two attained diameter witnesses',
                exact_port=joined.port_id,amplitude=float(amplitude),blend=1.,
                material_t=str(t),material_s=str(s),angles=['0','pi'],transverse_lower=str(A),
                primitive_axis=str(right),diameter_lower=str(lower),meridian_reach_upper=str(radius),
                required_relative_factor=str(factor),literal_points=points,native_squared_chord=str(dd),
                exact_exclusion=bool(exact_reject),finite_witness_exclusion=bool(measured_reject))


def full_insertion_gate(book,joined,amplitude,blend):
    if blend!=1:return None
    if not (type(joined) is SlopeShoulders or (type(joined) is Joined and joined.port is None)):return None
    c=joined.clock
    key=[joined.port_id,float(amplitude),[c[k] for k in ('t0','t1','s0','m','left','right','d0')],
         joined.zcut,STATIC_RADIUS,ROUNDING]
    def read():
        try:return witness(joined,amplitude)
        except (ArithmeticError,ValueError,FloatingPointError) as exc:
            return dict(excluded=False,reason=repr(exc))
    return book.unit('R884_reference_phase_full_insertion_and_stationary_meridian_reach_gate',key,read)
