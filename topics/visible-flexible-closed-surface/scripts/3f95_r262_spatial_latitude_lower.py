"""Uniform obstruction for arbitrary fibre-preserving angle charts on the pulse capsule."""
from fractions import Fraction as Q
import hashlib, importlib.util, json
from pathlib import Path
path=Path(__file__).with_name('3f95_r262_spatial_marked_origin.py')
if hashlib.sha256(path.read_bytes()).hexdigest()!='da682f15c6c8a4f936dda09277c29e14fa033125487ea192c056430a29e95022':
    raise ValueError('Wrong spatial curve, chart or reference')
spec=importlib.util.spec_from_file_location('marked',path)
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)

def prove(eps=Q(12,1000)):
    D=M.D; pulse=D.pulse();o=D.model(pulse)
    d=Q(3,20);w=D.B+D.E
    Fmin=1-o['w']*o['kbarhi']
    error=((o['z']+o['w']*o['J'])*o['h']+o['w']*o['I'])/Fmin
    a0=o['I']+o['kbarhi']*error
    v0=1+o['J']+a0
    # Square-root lower bound 1-e/2-e^2, checked by exact squaring.
    qlo=1-eps/2-eps**2; qhi=1+eps/2
    assert 0<qlo and qlo*qlo<=1-eps and qhi*qhi>=1+eps
    drift=((a0+eps*v0)/qlo+o['h']*(1+o['J']))/o['jac']
    speed=1+d*(pulse['m']+o['c'])/Fmin
    pulse_low=pulse['positive_lo']*(D.B-D.A)-w*o['c']
    assert pulse_low>0
    # Real copy at lo+w has signed S<0, so the outer arc is at most w+error.
    material_arc=(w+error)/qlo
    # b lower follows by integrating the exact nonnegative arc from E to 1/2.
    mid=Q(1,2); e0=D.M.S.E; pi=D.PI1
    b0=(1-e0)*(1-(pi*e0/(2*(1-e0)))**2/2)/pi
    assert b0>Q(311,1000)
    x=b0*o['kbarlo']
    reference_jump=d*(2*x/(1-x*x))*pulse_low-2*error
    # Compare the two arcs transported from the outer to the inner seam.
    # Each evaluation of the inner arc's smooth primitive has remainder <=error.
    allowed_jump=2*(speed*drift+2*error)+(qhi-qlo)*material_arc
    assert reference_jump>allowed_jump
    return {k:float(v) for k,v in dict(epsilon_excluded=eps,outer_arc=material_arc,
      theta_drift_if_accurate=drift,nonplanar_primitive_error=error,
      actual_two_cuff_arc_jump_lower=reference_jump,
      allowable_two_cuff_arc_jump_upper=allowed_jump).items()}

if __name__=='__main__':print(json.dumps(prove(),sort_keys=True))
