"""Endpoint cone measurements on the actual finite CK geometry, including a whole-angular bound at each returned time."""
from fractions import Fraction
from functools import lru_cache
from types import SimpleNamespace
import numpy as np
import safe_polynomial_material_torus as field
import safe_five_arc_endpoint_cone as cone
import safe_five_arc_endpoint_density as weight
import consistent_prefix_rotating_facts as physical
import full_polynomial_material_director as material
import positive_polynomial_longitude_profile as profile

identity,measure_flow=physical.identity,physical.measure_flow
def independent_prefix_and_collars(world,phases,nq):
    result=physical.independent_prefix_and_collars(world,phases,nq)
    result["finite_polynomial_core"]=material.core_enclosure(world.donor.divisions)
    result["old_reference_scope"]="The historical cubic donor comparison uses its own different zero-phase metric. All spatial measurements on the repaired field use the new physical F0."
    return result

@lru_cache(maxsize=1)
def donor_bound():
    return physical.shared_donor_bound(Fraction, material, profile)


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
    return physical.shared_certificate(material, physical, world)
