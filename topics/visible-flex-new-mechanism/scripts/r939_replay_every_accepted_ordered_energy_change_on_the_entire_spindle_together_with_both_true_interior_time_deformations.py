"""Restore the eight registered terminal deformations on top of the saved entire physical family."""
import json
from pathlib import Path
import numpy as np
import r939_recover_both_time_compact_spindle_shape_changes_and_all_their_actual_spatial_derivatives_on_a_registered_family as interior
import r939_lower_the_actual_curvature_peaks_of_eight_spindle_layouts_with_compact_normal_quadratics_and_two_global_upper_annulus_fields as base
import r939_differentiate_the_phase_independent_ordered_energies_of_two_true_rims_and_choose_spatial_strain_fields_from_their_physical_stress as ordered

class Movie:
    def __init__(self,cfg,folder):
        self.parent=interior.Movie(cfg,folder)
        self.initial=self.parent.initial
        self.groups=[]
        for p in cfg.get('accepted_ordered_physical',[]):
            with np.load(Path(folder)/p) as z:
                self.groups.append({key:z[key].copy() for key in z})

    def cap(self,t):
        return self.parent.parent.cap(t)

    def additions(self,t):
        cap=self.cap(t);actions=[]
        for rec in self.groups:
            op=json.loads(str(rec['op_json'].item()));lo,hi=map(float,op['time_activation'])
            u=np.clip((t-lo)/(hi-lo),0.,1.);w=u**3*(10+u*(-15+6*u))
            if w==0:continue
            broad=base.make(op,cap,float(rec['theta']),int(rec['iteration']))
            if len(broad)!=len(rec['steps']):raise ArithmeticError('Saved broad field count changed')
            for f,n in zip(broad,rec['steps']):f.steps=int(n)
            bends=[base.local.Local(c,e,v,float(r),cap,op) for c,e,v,r in
                   zip(rec['centers'],rec['normals'],rec['tangents'],rec['radii'])]
            strains=[ordered.strain.Strain(c,e,float(r),cap,op) for c,e,r in
                     zip(rec['strain_center'],rec['strain_axis'],rec['strain_radius'])]
            for f,n in zip(strains,rec['strain_steps']):f.steps=int(n)
            fields=broad+bends+strains
            if sum(f.size for f in fields)!=len(rec['coeff']):raise ArithmeticError('Saved column count changed')
            coeff=np.split(w*rec['coeff'],np.cumsum([f.size for f in fields])[:-1])
            actions.extend(zip(fields,coeff))
            actions.extend((base.area.Axis(i,cap,op),np.array([w*float(rec['area_correction'])])) for i in (0,1))
        return actions

    def eval(self,t,x,u,second=True):
        Y=self.parent.eval(t,x,u,True);actions=self.additions(t)
        if actions:
            F=base.compose(Y,actions)
            F.update(frame=F['T'],I=F['G'],q=Y['q'],angle=Y['angle'],J=Y['J'])
            Y=F
        if not second:Y.pop('acc',None)
        return Y

    def hard(self,t):
        X,N=self.parent.hard(t);actions=self.additions(t)
        if not actions:return X,N
        F=base.compose(base.prev.base.hard_frame(X,N),actions)
        return F['X'],F['N']
