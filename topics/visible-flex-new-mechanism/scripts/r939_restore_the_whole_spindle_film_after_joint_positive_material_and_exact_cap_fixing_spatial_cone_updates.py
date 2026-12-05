"""Recover the complete continuously timed geometry and material registration from the two accepted joint fields."""
from pathlib import Path
import numpy as np
import r939_evaluate_the_entire_polar_pose_family_in_the_saved_positive_material_charts_at_arbitrary_time_and_position as previous
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as material
import r939_move_material_points_inside_the_polar_shell_by_a_spatial_displacement_that_vanishes_exactly_on_the_complete_spindle_cap as implicit
import r939_fit_the_complete_moving_cap_pose_and_its_annular_continuation_on_the_actual_registered_spindle_and_its_fixed_initial_metric as frame


class Movie:
    def __init__(self,cfg,folder):
        self.parent=previous.Movie(cfg,folder);self.initial=self.parent.initial
        self.fields=[]
        names=cfg.get('accepted_cap_joint', ['accepted-joint-material-and-spatial-fields-0.npz','accepted-joint-material-and-spatial-fields-1.npz'])
        for name in names:
            with np.load(Path(folder)/name) as z:
                self.fields.append({k:z[k].copy() for k in z.files})

    def prepare(self,t):
        if not 0<=t<=1:raise ValueError('Time outside the defined movie')
        c,pose=self.parent.parameters(t);cap=implicit.profile(self.parent.parent,t,c,pose)
        layers=[];fields=[]
        for f in self.fields:
            lo,hi=f['time_activation'];a=np.clip((t-lo)/(hi-lo),0,1);a=a**3*(10+a*(-15+6*a))
            if a==0:continue
            layer=material.Layer(f['knots'],int(f['angular']),float(f['entry_bound']))
            layer.c[:]=a*f['coeff'];layers.append(layer)
            regions=tuple(f[k] for k in ('centers','radii','axes','first','second'))
            opts={k:float(f[k]) for k in ('delta','external_width','soft_radius')}
            fields.append((regions,a*f['controls'],opts))
        return cap,layers,fields

    def eval(self,t,x,u,second=True):
        cap,layers,fields=self.prepare(t)
        if not fields:return self.parent.eval(t,x,u,second)
        actual={}
        class Source:
            def eval(inner,q,a):
                y=self.parent.eval(t,q,a,True);actual['normal']=y['N']
                return y
        old=material.compose(Source(),layers,np.asarray(x,float),np.asarray(u,float))
        Y=frame.spatial.frame({k:old[k] for k in ('X','T','acc')})
        sign=np.sign(np.einsum('nd,nd->n',Y['N'],actual['normal']))
        if np.any(sign==0):raise ArithmeticError('Singular material tangent frame')
        Y['N']*=sign[:,None];Y['II']*=sign[:,None,None];Y['K']=np.sort(sign[:,None]*Y['K'],axis=1)
        for regions,v,opts in fields:Y=implicit.Model(Y,regions,cap,opts).read(v)
        Y.update(frame=Y['T'],I=Y['G'],q=old['q'],angle=old['a'],J=old['J'])
        if not second:Y.pop('acc',None)
        return Y

    def hard(self,t):
        cap,_,fields=self.prepare(t);X,N=self.parent.hard(t)
        if not fields:return X,N
        u=np.cross(N,np.eye(3)[np.argmin(abs(N),axis=1)]);u/=np.linalg.norm(u,axis=1)[:,None]
        Y=dict(X=X,N=N,T=np.stack((u,np.cross(u,N)),axis=1),II=np.zeros((len(X),2,2)))
        for regions,v,opts in fields:Y=implicit.Model(Y,regions,cap,opts).read(v)
        return Y['X'],Y['N']
