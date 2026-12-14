"""Endpoint cone measurements on the actual finite CK geometry, including a whole-angular bound at each returned time."""
from fractions import Fraction
from functools import lru_cache
from types import SimpleNamespace
import numpy as np
import safe_moment_five_arc_world as field
import safe_five_arc_endpoint_cone as cone
import safe_five_arc_endpoint_density as weight
import consistent_prefix_rotating_facts as physical
import positive_macro_director as reference

identity,measure_flow=physical.identity,physical.measure_flow
independent_prefix_and_collars=physical.independent_prefix_and_collars

@lru_cache(maxsize=1)
def donor_bound():
    # Exact rational moment residual of the actual published binary quadrature.
    # An affine subinterval of [-eps,eps] gives a degree-eight kernel whose
    # monomial absolute sum is <=16 before its positive normalization.
    F=Fraction.from_float
    x=list(map(F,reference.GX.tolist()));w=list(map(F,reference.GW.tolist()))
    error=max(abs(sum(b*a**k for a,b in zip(x,w))-(Fraction(2,k+1) if k%2==0 else 0)) for k in range(9))
    eps=F(float(reference.EPS))
    mass=1+eps*Fraction(315,256)/eps*16*error
    # Both tiny markers are included even if their supports met the broad lobe.
    fmax=F(float(reference.BASE))+Fraction(3,1000000)+(F(.90)-F(.10))*mass
    bound=Fraction(727,1000)
    okay=all(t>0 for t in w) and fmax<Fraction(941,1000) and bound**2*(1+fmax**2)<1
    return dict(max_absolute_quadrature_moment_error=float(error),positive_kernel_mass_upper=float(mass),
                slope_upper=float(fmax),certified_horizontal_lower=float(bound) if okay else None,
                inequality_evaluated_in_rational_arithmetic=bool(okay))

def high(x):return np.nextafter(x,np.inf)
def low(x):return np.nextafter(x,-np.inf)

def whole_angular(collar):
    return physical.shared_whole_angular(donor_bound, high, low, collar)

def addressed(world,side,t,q):
    return physical.shared_addressed(SimpleNamespace, cone, field, weight, whole_angular, world, side, t, q)

def endpoint_moment_domain(world,phases,angular_count):
    return physical.shared_endpoint_moment_domain(addressed, cone, donor_bound, world, phases, angular_count)

def measure(world,phases,nx,nq):
    out=physical.measure(world,phases,nx,nq)
    result=getattr(world,"stored_endpoint_domain",None)
    out["positive_endpoint_domain"]=endpoint_moment_domain(world,phases,nq) if result is None else result
    return out

def certificate(world):
    note=physical.certificate(world)
    note.update(scope="Run99 finite C2 shell with real CK incoming data, smooth five-arc sphere deflections and positive endpoint measures.",
            new_angular_and_phase_continuum_threshold=None,actual_continuous_reach_verified=False)
    return note
