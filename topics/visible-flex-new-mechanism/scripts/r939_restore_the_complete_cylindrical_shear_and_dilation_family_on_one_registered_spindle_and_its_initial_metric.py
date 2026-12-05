"""Evaluate the continuous family after ordered transverse shears, conditional expansions and endpoint-fixed vertical flows."""
from pathlib import Path
import numpy as np
import r939_reclose_the_measured_outer_annular_area_with_one_compact_height_dependent_horizontal_dilation_after_a_finite_spatial_step as area
import r939_restore_the_whole_spindle_film_after_joint_positive_material_and_exact_cap_fixing_spatial_cone_updates as previous
import r939_transport_the_whole_polar_spindle_by_unconditionally_invertible_transverse_shears_which_translate_the_true_upper_cap_rigidly as shift
import r939_change_actual_horizontal_section_widths_and_vertical_material_heights_by_globally_invertible_conditional_dilations_and_two_fixed_plane_flows as wide
import r939_fit_both_the_actual_spatial_annulus_and_two_positive_material_coordinates_with_exact_two_cone_spectral_rows_and_the_complete_marked_polar_cap_fixed as prior

def make_systems(op,cap,angle):
    # All three Cartesian components change in one prediction. Integrate their full finite maps in this order.
    return [wide.Horizontal(angle,cap,op,True),wide.Horizontal(angle+np.pi/2,cap,op,True),
            wide.Vertical(cap,op,[0,1]),wide.Vertical(cap,op,[.12,.69])]

class Movie:
    def __init__(self,cfg,folder):
        self.parent=previous.Movie(cfg,folder);self.initial=self.parent.initial;self.groups=[]
        for tag,kind in [('accepted_full_width','shift'),('accepted_conditional','conditional')]:
            for name in cfg.get(tag,[]):
                with np.load(Path(folder)/name) as d:self.groups.append((kind,{k:d[k].copy() for k in d.files}))
    def actions(self,t):
        cap,_,_=self.parent.prepare(t);actions=[]
        for kind,f in self.groups:
            lo,hi=f['time_activation'];a=np.clip((t-lo)/(hi-lo),0,1);a=a**3*(10+a*(-15+6*a))
            if a==0:continue
            op={k:f[k].item() if f[k].ndim==0 else f[k] for k in f}
            if kind=='shift':
                actions.extend((shift.Shear(theta,cap,op),a*c) for theta,c in zip(f['angles'],f['coeff']))
            else:
                if f['coeff'].size:
                    ss=make_systems(op,cap,float(f['angle']));n=np.cumsum([s.size for s in ss])[:-1]
                    actions.extend(zip(ss,np.split(a*f['coeff'],n)))
                actions.extend((area.Axis(k,cap,op),np.array([a*float(f['area_correction'])])) for k in (0,1))
        return actions
    def eval(self,t,x,u,second=True):
        y=self.parent.eval(t,x,u,True);actions=self.actions(t)
        if actions:
            Y=shift.compose(y,actions);Y.update(frame=Y['T'],I=Y['G'],q=y['q'],angle=y['angle'],J=y['J'])
        else:Y=y
        if not second:Y.pop('acc',None)
        return Y
    def hard(self,t):
        X,N=self.parent.hard(t);actions=self.actions(t)
        if not actions:return X,N
        Y=shift.compose(prior.hard_frame(X,N),actions)
        return Y['X'],Y['N']
