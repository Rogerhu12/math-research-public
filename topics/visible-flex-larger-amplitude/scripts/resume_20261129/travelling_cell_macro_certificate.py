"""Conservative continuous displacement and root ball for the frozen static cell word."""
from fractions import Fraction as F


def box(x):return dict(value=float(x),numerator=str(x.numerator),denominator=str(x.denominator))


def certificate(w):
    u=max(sum((abs(F.from_float(float(x))) for x in a.ravel()),F(0)) for a in w.z)
    r=2*(F(".0005")+F(".72")*u)/F(".224")
    ok=4*F(".72")*(u+r)<=F(".112")
    shift=F(".00051")+F(".72")*(u+r);D=F("4.70")+2*shift;held=F(".9587")-shift
    return dict(scope="True abstract unit tangent and its continuous endpoint root; measured finite angular quadrature is recorded separately.",
              certified_uniform_simple_endpoint_domain=bool(ok),uniform_input_bound=box(u),root_ball=box(r),
              uniform_displacement_bound=box(shift),D_upper=box(D) if ok else None,
              grip_lower=box(F(1)),held_lower=box(held) if ok else None,
              grip_ratio_lower=box(1/D) if ok else None,held_ratio_lower=box(held/D) if ok else None,
              grip_target_on_entire_closed_image=bool(ok and 5>=D),held_target_on_entire_closed_image=bool(ok and 5*held>=D),
              reflection_allowed_strict_shape_if_embedded=True,actual_continuous_reach_verified=False,
              normalization="The true velocity has unit material arclength even when its finite closed position quadrature is only approximate.")
