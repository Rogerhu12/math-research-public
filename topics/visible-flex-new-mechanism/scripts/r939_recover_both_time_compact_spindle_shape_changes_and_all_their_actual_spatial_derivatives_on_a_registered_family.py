"""Restore every time-local physical step in its recorded composition order."""
from pathlib import Path
import json
import numpy as np
import r939_evaluate_the_full_spindle_family_with_all_saved_cap_height_bends_and_an_independent_nine_time_material_registration as physical
import r939_move_true_intermediate_spindle_frames_with_cap_fixed_tangential_stretch_fields_and_focal_corrections_that_vanish_at_both_endpoint_times as local

class Movie:
    def __init__(self,cfg,folder):
        self.parent=physical.Movie(cfg,folder);self.initial=self.parent.initial;self.definitions=[]
        for path in cfg.get('accepted_interior_physical',[]):
            with np.load(Path(folder)/path) as z:self.definitions.append({k:z[k].copy() for k in z})
    def actions(self,t):
        cap=self.parent.cap(t);actions=[]
        for rec in self.definitions:
            w=local.activation(t,float(rec['left']),float(rec['time']),float(rec['right']))
            if not w:continue
            op=json.loads(str(rec['op_json'].item()));it=int(rec['iteration']);th=float(rec['theta'])
            broad=[physical.earlier.mid.Flow(th,(-1)**it*.32,cap,op),physical.earlier.mid.Flow(th+1.27,(-1)**it*.77,cap,dict(op,lower=op['second_lower']))]
            for f,n in zip(broad,rec['steps']):f.steps=int(n)
            strain=[local.Strain(c,e,float(r),cap,op) for c,e,r in zip(rec['strain_center'],rec['strain_axis'],rec['strain_radius'])]
            for f,n in zip(strain,rec['stretch_steps']):f.steps=int(n)
            bends=[local.bend.Local(c,e,v,float(r),cap,op) for c,e,v,r in zip(rec['bend_center'],rec['bend_axis'],rec['bend_tangent'],rec['bend_radius'])]
            fields=broad+strain+bends
            if sum(f.size for f in fields)!=len(rec['coeff']):raise ValueError('Incorrect physical field ordering')
            coeff=np.split(w*rec['coeff'],np.cumsum([f.size for f in fields])[:-1]);actions.extend(zip(fields,coeff))
        return actions
    def eval(self,t,x,u,second=True):
        Y=self.parent.eval(t,x,u,True);actions=self.actions(t)
        if actions:
            F=physical.earlier.mid.old.compose(Y,actions)
            F.update(frame=F['T'],I=F['G'],q=Y['q'],angle=Y['angle'],J=Y['J']);Y=F
        if not second:Y.pop('acc',None)
        return Y
    def hard(self,t):
        X,N=self.parent.hard(t);actions=self.actions(t)
        if not actions:return X,N
        H=physical.earlier.base.prior.hard_frame(X,N);Y=physical.earlier.mid.old.compose(H,actions)
        return Y['X'],Y['N']
