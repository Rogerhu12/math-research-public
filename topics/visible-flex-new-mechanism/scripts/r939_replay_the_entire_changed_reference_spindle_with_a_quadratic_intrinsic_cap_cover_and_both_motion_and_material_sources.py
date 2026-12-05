"""Full corrected spindle and new fixed reference with a smooth protection factor for the complete polar disk."""
from pathlib import Path
import numpy as np
import r939_evaluate_the_closed_spectral_spindle_shape_layers_at_any_time_using_true_polar_clearances_and_both_material_derivatives as earlier
import r939_change_one_actual_initial_spindle_with_a_positive_radial_diffeomorphism_and_localized_normal_quadratics_continuously_in_time as change

def product(q):
    t=np.asarray(q);v=np.clip(t[t<1.],0.,1.)
    return float(np.prod(v**3*(10+v*(-15+6*v)))) if v.size else 1.

def cap_guard(hard,op):
    cap=hard[0][192*29:]
    if len(cap)!=192*29+1:raise ValueError('Incorrect polar disk sample cover')
    d=op['S']*op['cut']/(2*29)+op['S']*np.sin(op['cut'])*np.pi/192
    a=op['safe_upper_radius']
    q=a*a-(1+op['hard_curve_bound']*a)*d*d
    radial=product((q-np.einsum('ij,ij->i',cap,cap))/op['squared_pad'])
    vertical=product((cap[:,2]-d-op['safe_lower_height'])/op['height_pad'])
    return radial*vertical

class Reference:
    def __init__(self,movie):
        self.movie=movie
    def eval(self,x,u,second=True):
        return self.movie.eval(0.,x,u,second)

class Movie:
    def __init__(self,cfg,folder):
        self.parent=earlier.Movie(cfg,folder)
        self.op=cfg['new_initial'];self.protection=cfg['early_polar_protection']
        self.initial=Reference(self);self.layers=[]
        for name in cfg['initial_focal_definitions']:
            with np.load(Path(folder)/name) as saved:
                fs,c=change.retained(saved)
                for f,a in zip(fs,c):
                    if a and not (f.C[2]-f.r>.058 and f.C[2]+f.r<.94 and np.linalg.norm(f.C)+f.r<1.735):
                        raise ArithmeticError('An initial support left its open spatial gate')
                self.layers.append((fs,c.copy()))
        self.last_time=None
    def weight(self,t):
        if t==0:return 1.
        w=change.beta(t,self.op['first_positive_time'])
        if w==0:return 0.
        if self.last_time!=t:
            self.saved=cap_guard(self.parent.hard(t),self.protection);self.last_time=t
        return w*self.saved
    def eval(self,t,x,u,second=True):
        w=self.weight(t)
        if w==0:return self.parent.eval(t,x,u,second)
        F=self.parent.initial.eval(x,u,True) if t==0 else self.parent.eval(t,x,u,True)
        new,_=change.radial(change.base(change.jets(F),F['N']),w,self.op)
        for fields,c in self.layers:new=change.step(new,fields,c,w)
        result=dict(F,**new);result['frame']=new['T'];result['I']=new['G']
        if not second:result.pop('acc',None)
        return result
    def hard(self,t):
        return self.parent.hard(t)
