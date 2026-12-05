"""Recover a cap-fixed physical movie and establish its actual upper disk after all parent translations."""
from pathlib import Path
import json
import numpy as np
import r939_restore_the_complete_cylindrical_shear_and_dilation_family_on_one_registered_spindle_and_its_initial_metric as base
import r939_integrate_distributed_angular_spatial_fields_across_the_whole_upper_annulus_while_fixing_the_exact_implicit_spindle_disk_at_every_substep as mid

def profile(movie,t):
    cap=dict(movie.parent.prepare(t)[0]);shift=sum((s.e*c[-1] for s,c in movie.actions(t) if isinstance(s,mid.old.Shear)),start=np.zeros(3))
    cap['pole']=cap['pole']+shift;cap['center']=cap['center']+shift
    return cap

class Movie:
    def __init__(self,cfg,folder):
        self.parent=base.Movie(cfg,folder);self.initial=self.parent.initial;self.steps=[]
        for name in cfg.get('accepted_midpoint',[]):
            with np.load(Path(folder)/name) as z:self.steps.append({k:z[k].copy() for k in z})
    def actions(self,t):
        cap=profile(self.parent,t);result=[]
        for index,rec in enumerate(self.steps):
            op=json.loads(str(rec['op_json'].item()));lo,hi=op['time_activation'];a=np.clip((t-lo)/(hi-lo),0.,1.);a=a**3*(10+a*(-15+6*a))
            if a==0:continue
            theta=float(rec['theta'])
            # The field orientation uses the actual model index, including skipped candidates.
            it=int(rec.get('iteration',round((theta-op['angle'])/op['turn'])))
            fields=[mid.Flow(theta,(-1)**it*.32,cap,op),mid.Flow(theta+1.27,(-1)**it*.77,cap,dict(op,lower=op['second_lower']))]
            for s,n in zip(fields,rec['steps']):s.steps=int(n)
            coeff=np.split(rec['coeff'],np.cumsum([s.size for s in fields])[:-1])
            result.extend((s,a*c) for s,c in zip(fields,coeff))
            result.extend((base.area.Axis(i,cap,op),np.array([a*float(rec['area_correction'])])) for i in (0,1))
        return result
    def eval(self,t,x,u,second=True):
        Y=self.parent.eval(t,x,u,True);actions=self.actions(t)
        if actions:
            F=mid.old.compose(Y,actions);F.update(frame=F['T'],I=F['G'],q=Y['q'],angle=Y['angle'],J=Y['J']);Y=F
        if not second:Y.pop('acc',None)
        return Y
    def hard(self,t):
        X,N=self.parent.hard(t);actions=self.actions(t)
        if not actions:return X,N
        Y=mid.old.compose(base.prior.hard_frame(X,N),actions);return Y['X'],Y['N']
