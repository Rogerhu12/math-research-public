"""Try one energy-decreasing step with a measured preceding material matrix before the ordinary source corrector."""
from types import SimpleNamespace
import numpy as np
from contact_F15_30deg_fine_4f20805d import check
from contact_source_material_tangent_reuse_4f20805d import PathControl
from contact_source_predict_correct_4f20805d import LoadedControl,candidate


class PreviousEquilibriumDirection(PathControl):
    def offer_previous(self,x,record):
        self.previous=None
        if not record.get('stationary_on_fine_rule') or not record.get('stable_on_fine_rule'):return
        ob=record['actual'];key=self.fine_material_rule.stream.key(x,self.W)
        if key not in self.fine_material_rule.stream.entries:return
        check(ob['x_sha256']==key[1] and ob['projected_inf']<=self.p.gtol,'Incorrect preceding equilibrium')
        self.previous=(key,record['endpoint'])

    def solve_candidate(self,predictor,fine,x,d,save,guard):
        prior=getattr(self,'previous',None)
        if prior is None:return candidate(self,predictor,fine,x,d,save,guard)
        # Only the chronological predecessor can use the proposed step. Keep the native same-control candidate independent.
        self.previous=None
        cache=fine.stream;key,endpoint=prior
        here=cache.key(x,self.W)
        if key not in cache.entries or key!=here:
            return candidate(self,predictor,fine,x,d,save,guard)
        first=self.read(fine,x,d)
        if self.allowed(first[2]):
            return candidate(self,predictor,fine,x,d,save,guard,initial_fine=first)
        # The material coefficients themselves are still the preceding x. Contact and its complete tangent now use the new angle.
        matrix,old_checks=cache.entries[key]
        class DirectionMatrix:
            def tangent(inner,xq,Wq):
                check(xq is x and Wq is self.W,'The preceding-shape trial changed during assembly')
                return matrix,old_checks
        strategy=SimpleNamespace(name='preceding equilibrium material matrix on the unchanged shell shape',stream=DirectionMatrix())
        h,report=LoadedControl.local_matrix(self,strategy,x,d,guard,set())
        report.pop('shell_HVP_error',None)
        report.update(source_endpoint=endpoint,preceding_x_sha256=key[1],starting_x_sha256=here[1],W_sha256=here[3],
                      original_source_fine_gradient_inf=first[2]['projected_inf'],current_contact_reassembled=True,
                      accepted=False,loaded_spectrum_reused=False)
        seed_x,seed_d=x,d
        if h is not None:
            vals,vec=np.linalg.eigh(h)
            floor=max(1.e-7,1.e-8*max(abs(vals)))
            step=-(vec@((vec.T@first[1])/np.maximum(vals,floor)))
            slope=float(step@first[1]);report['directional_derivative_N_mm']=slope;report['trials']=[]
            if slope<0 and np.isfinite(step).all():
                for alpha in (1.,.5,.25):
                    guard();tx,td=self.trial(x,d,alpha*step)
                    try:trial=self.read(fine,tx,td)
                    except ValueError as exc:
                        if str(exc)!='Degenerate or nonfinite fine-rule field':raise
                        report['trials'].append(dict(alpha=alpha,degenerate=True));continue
                    ok=bool(trial[2]['proper_pose'] and trial[2]['constraint_residual']<1.e-7
                            and trial[0]<=first[0]+1.e-4*alpha*slope)
                    report['trials'].append(dict(alpha=alpha,accepted=ok,energy_N_mm=trial[0],projected_inf=trial[2]['projected_inf']))
                    if ok:
                        seed_x,seed_d,first=tx,td,trial;report['accepted']=True
                        save(tx,td,trial[2]);break
        final_x,final_d,trace=candidate(self,predictor,fine,seed_x,seed_d,save,guard,initial_fine=first)
        trace['preceding_material_direction']=report
        return final_x,final_d,trace
