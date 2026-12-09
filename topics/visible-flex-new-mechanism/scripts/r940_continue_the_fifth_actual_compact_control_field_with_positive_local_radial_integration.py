"""Resume the actual fifth radial-control field in a positive local integrated basis.
The prior complete Cartesian driver is reused with explicit representation substitutions.
"""
import hashlib
import numpy as np
from pathlib import Path
import r940_continue_the_actual_compact_Darboux_carrier_in_local_clamped_radial_splines as run
from r940_use_positive_local_integral_weights_to_continue_the_actual_compact_darboux_equation import PositiveIntegralProblem,PositiveIntegralPosition,transfer_native

def save(out,name,P,z):
    f=out/(name+".npz")
    np.savez_compressed(f,state=z,positive_integral_parameters=z[:-1].reshape(P.K+1,P.N),
        controls=P.controlled.controls,K=P.K,N=P.N,degree=P.degree,amplitude=P.amplitude,
        representation="V=a+integral_0^y (y-t)t^2 P(t)dt; P is a local open B-spline")
    return dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())

if __name__=="__main__":
    run.ControlledSplineProblem=PositiveIntegralProblem
    run.SplinePosition=PositiveIntegralPosition
    run.fit_actual_height=transfer_native
    run.save=save
    run.main()
