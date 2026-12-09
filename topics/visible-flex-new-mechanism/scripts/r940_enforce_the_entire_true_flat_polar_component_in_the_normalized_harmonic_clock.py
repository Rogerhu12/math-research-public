"""Complete harmonic trace of the central flat disk, with its exact P1 boundary mass derivative."""
import numpy as np


def polar_trace(v,m,center_density,cfg,gradient):
    r=.02;wanted=r/np.sqrt(center_density)
    phase=np.exp(2j*np.pi*np.arange(m)/m)
    tr=v[:m]
    # Exact trace is r exp(i theta) + the periodic piecewise-linear correction.
    s=np.sinc(1./m)**2
    c=s*np.vdot(phase,tr)/m
    first=r+c
    pose=first/abs(first) if abs(first)>1.e-14 else 1.+0j
    offset=r-wanted*pose
    mass=(4*tr+np.roll(tr,1)+np.roll(tr,-1))/(6*m)
    e2=max(0.,float(np.vdot(tr,mass).real+abs(offset)**2+2*(offset.conjugate()*c).real))
    relative=e2/wanted**2
    scale=cfg.get('flat_polar_trace_weight',0.)
    cost=scale*np.log1p(relative)**2
    zero=tr.mean()
    report=dict(expected_rim_radius=float(wanted),first_fourier_amplitude=float(abs(first)),
                harmonic_value_at_physical_center=[float(zero.real),float(zero.imag)],
                complete_relative_rms=float(np.sqrt(relative)),cost=float(cost))
    if not gradient:return cost,report,None
    source=2*(mass+offset*s*phase/m)
    source*=2*scale*np.log1p(relative)/(wanted**2+e2)
    return cost,report,source
