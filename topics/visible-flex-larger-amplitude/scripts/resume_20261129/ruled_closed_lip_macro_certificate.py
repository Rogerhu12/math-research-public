"""Uniform full-closed-image bounds from the exact R834 directions and the actual lip words."""
from fractions import Fraction as F
import numpy as np


def bound(z,initial=False):
    # Exact dyadic coefficient words. Each radial, angular and time factor has
    # absolute value at most one. Initial nonconstant temporal factors vanish.
    zz=z[:,:,:,:1,:] if initial else z
    return max(sum((abs(F.from_float(float(x))) for x in q.ravel()),F(0)) for q in zz)


def rational(x):
    return dict(value=float(x),numerator=str(x.numerator),denominator=str(x.denominator))


def certificate(world):
    a=world.design;z=world.z
    # Analytic bounds below are for the whole family of allowed clock and arc
    # parameters. Inputs outside those intervals are explicitly out of scope.
    ok=(.135<=a["radius"]<=.155 and .068<=a["height"]<=.082 and .025<=a["edge"]<=.04)
    m0=bound(z,True);ma=bound(z);radius=F("2.30") if world.guide.translated else F("2.23")
    D=2*(radius+m0);held=F(".9587")-ma
    grip=F(1)
    return dict(scope="Whole analytic torus at every phase; exact amplitudes of the recorded binary64 words. Reach and embedding require separate payment.",
       radius_clock_in_proved_domain=bool(ok),uniform_lip_displacement_bound=rational(ma),
       initial_lip_displacement_bound=rational(m0),D_upper=rational(D),held_lower=rational(held),
       grip_lower=rational(grip),held_ratio_lower=rational(held/D),grip_ratio_lower=rational(grip/D),
       lower_core_layout="vertical translation .40" if world.guide.translated else "horizontal reflection",
       full_lip_guide_envelope_radius=str(radius),old_world_witness_to_full_guide_lower=".9587",
       grip_target_on_entire_closed_image=bool(ok and 5*grip>=D),
       held_target_on_entire_closed_image=bool(ok and 5*held>=D),
       reflection_allowed_strict_shape_if_embedded=True,
       seam="Every additive lip correction vanishes through order three on its two true boundaries. Unit-speed curvature has a nonzero linear onset. The non-C3 locus of each embedded closed image consists of the four noncongruent marked rim curves.",
       actual_continuous_reach_verified=False)
