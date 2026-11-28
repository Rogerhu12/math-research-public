"""Actual R772 chart domains and the finite-width, noncritical bridge on the true high plateau."""
import numpy as np
from r758_material_jet_and_angles import J
from r738_negative_tail_and_macro_source import FIRST,RATIO,A0,B0
from r764_positive_slope_material import PEAK
from r772_joint_physical_rays import cutoff_jet


def domains(r,w,wp):
    radial=np.asarray(r).ravel()
    side=np.where(radial<PEAK,-1,1)
    xi=np.where(side==-1,radial-A0,B0-radial)
    scale=np.where(side==-1,RATIO[-1]*np.ldexp(1/512,-FIRST[-1]),np.ldexp(1/512,-FIRST[1]))
    t=xi/scale
    pure=t<=.84
    bridge=(t>.84)&(t<.90)
    chi=[]
    for side_id in (-1,1):
        chi.append(cutoff_jet(side_id,radial,w,wp))
    def select(i):
        v=chi[0][i].at(side==-1,chi[1][i])
        return J(v.value[:,None],v.jet(1,0)[:,None])
    return pure[:,None],np.flatnonzero(bridge),select(0),select(1)


def bridge_guards(amp,grad,shift,ray_amp,ray_grad,ray_shift,ray_size,gain):
    # All margins use radius-independent triangle bounds of the actual real parameter.
    # On both bridges W=8*(t*L_first)^3; e=gain, q=g=0.
    Wmin=min(8*(.84*np.ldexp(1/512,-FIRST[s]))**3 for s in (-1,1))
    mm=np.sqrt(1+Wmin**2);pmin=Wmin*np.sqrt(2/(mm*(mm+1)))
    cap=abs(float(np.real(gain)))/pmin*(1+1e-13)+1e-30
    one=amp+ray_amp;two=grad+ray_grad
    if max(amp,one,shift+ray_shift)>=1:
        raise FloatingPointError('The physical polar area or angle is unseparated.')
    k=np.sqrt(2/3)
    floor=np.sqrt(1-one);ceil=np.sqrt(1+one)
    beta=cap*k/floor
    if beta>=1:raise FloatingPointError('Unseparated physical plateau tilt.')
    width=np.arcsin(beta);rad=floor*np.cos(width)-2*k*cap
    low_implicit=floor*np.cos(width)-two*beta/(2*floor)
    sup_implicit=ceil+two*beta/(2*floor)
    if min(rad,low_implicit)<=0:
        raise FloatingPointError('Unseparated R772 overlap coordinates.')
    area=min(1-amp,rad**2-cap**2)
    delta_Bt=ray_amp+grad*width+4*k*cap*ceil+(1+5*k*k)*cap**2
    low=min(1-shift,(1-shift-ray_shift)*rad/sup_implicit)-4.71*delta_Bt
    increase=(1+amp)*width+ray_size+(ceil+2*k*cap)*cap*k+cap**2/4
    if min(low,area)<=0:
        raise FloatingPointError('The actual two-chart generating blend has a nonpositive margin.')
    return dict(bounds=(cap,one,two),lower=low,polar_lower=1-shift-ray_shift,
                area=area,additional_lift_width=width+4.71*increase)
