"""Use the previous accepted displacement as a second direction in the original fixed-metric quadratic Lobatto residual."""
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import minimize

HERE=Path(__file__).resolve().parent
if not (HERE.parent/'resume_a1252693/geometry').is_dir():
    import os
    if 'HELD10_TOPIC_SCRIPTS' in os.environ:
        sys.path.insert(0,str(Path(os.environ['HELD10_TOPIC_SCRIPTS'])/'resume_980f70e5'))
import quartic_macro_solve
from annulus_lobatto import assemble, interpolated
from annulus_quartic_step import maximum,quartic_step,terms


def quadratic_rows(model,t,state,direction):
    """Return original signed F'(z)d and its quadratic coefficient for positive addition of d."""
    y,v=np.split(state,2,axis=1)
    dy,dv=np.split(direction,2,axis=1)
    h=np.diff(t); ymid,vmid=interpolated(y,v,h,.5);dymid,dvmid=interpolated(dy,dv,h,.5)
    ln,qn,_=terms(model,t,y,v,dy,dv,1.,0.)
    lm,qm,_=terms(model,(t[:-1]+t[1:])/2,ymid,vmid,dymid,dvmid,1.,0.)
    left,right=model.bc_jac(y[0],y[-1]);bc=left@dy[0]+right@dy[-1]
    linear=np.c_[ln,np.vstack((lm,bc))].ravel()
    quadratic=np.c_[qn,np.vstack((qm,np.zeros_like(bc)))].ravel()
    return linear,quadratic


def monomial(a,b):
    return np.array([1.,a,b,a*a,a*b,b*b])


def proposals(gram,first):
    def value(point):
        a,b=point;z=monomial(a,b);h=gram@z
        return float(z@h),2*np.array([h[1]+2*a*h[3]+b*h[4],h[2]+a*h[4]+2*b*h[5]])
    starts=[(first,0.),(0.,0.),(1.,0.),(0.,-.8),(0.,.8),(1.,-1.),(1.,1.),(.5,-.6),(.5,.6)]
    points={tuple(s) for s in starts}
    for start in starts:
        result=minimize(value,np.array(start),jac=True,method='L-BFGS-B',bounds=((0.,1.),(-1.,1.)),options={'ftol':1e-15,'gtol':1e-12,'maxiter':60})
        if np.all(np.isfinite(result.x)):
            points.add(tuple(map(float,result.x)))
    # Keep distinct proposals. Genuine original residuals and domain settle acceptance.
    result=[]
    for point in sorted(points,key=lambda z:(value(z)[0],z)):
        if abs(point[1])<1e-10 or min((np.linalg.norm(np.subtract(point,q)) for q in result),default=1.)<1e-6:
            continue
        result.append(point)
    return result


def improve(model,t,state,direction,previous,scale,one,line):
    """The point returned by quartic_step is the incumbent for both full squared residual and original maximum row."""
    F,domain=assemble(model,t,state,scale)
    old_max=maximum(F)
    inc=one if one is not None else state
    incumbent,domain1=assemble(model,t,inc,scale)
    if domain1<=0:raise ArithmeticError('Invalid fallback domain')
    # Keep the accepted one-dimensional point in the search rectangle and scale short steps for the polynomial basis.
    alpha1=float(line.get('step',0.));cap=min(1.,max(.05,4*alpha1)) if alpha1 else 1.
    P=-cap*direction;Q=previous
    lp,pp=quadratic_rows(model,t,state,P)
    lq,qq=quadratic_rows(model,t,state,Q)
    _,both=quadratic_rows(model,t,state,P+Q)
    columns=np.stack((F,lp,lq,pp,both-pp-qq,qq),axis=1)
    normalization=float(np.max(np.abs(columns)))
    if not np.isfinite(normalization) or normalization==0:return one,{'used':False,'reason':'zero or nonfinite scale'}
    table=columns/normalization;gram=table.T@table
    gram=(gram+gram.T)/2
    old_score=float((F/normalization)@(F/normalization)); inc_score=float((incumbent/normalization)@(incumbent/normalization));inc_max=maximum(incumbent)
    report=dict(used=False,normalization=normalization,newton_cap=cap,second_direction='previous actually accepted displacement in the same model',origin_max=old_max,origin_domain=float(domain),
                origin_squared=old_score,fallback_max=inc_max,fallback_squared=inc_score,fallback_domain=float(domain1),actual_trials=[])
    best,best_score,best_max=one,inc_score,inc_max
    candidates=proposals(gram,min(1.,alpha1/cap))
    for a,b in candidates:
        z=monomial(a,b);estimate=float(z@gram@z)
        if estimate>inc_score*(1+1e-10)+1e-27:continue
        displacement=a*P+b*Q
        # Concavity of sampled D along a line ensures the segment remains valid if its endpoints are positive.
        for damping in (1.,.5,.25,.125):
            aa,bb=a*damping,b*damping; trial=state+damping*displacement
            raw,D=assemble(model,t,trial,scale);val=np.asarray(raw).ravel()
            if not np.isfinite(D) or D<=0 or not np.isfinite(val).all():continue
            expected=columns@monomial(aa,bb); replay=maximum(expected-val)
            denom=max(1.,maximum(F),maximum(val),maximum(columns)*max(1.,abs(aa),abs(bb))**2)
            if replay>2e-9*denom:raise ArithmeticError('The assembled original rows failed the two-direction quadratic identity')
            maximum_row=maximum(val);ss=float((val/normalization)@(val/normalization))
            record=dict(a=aa*cap,b=bb,damping=damping,new_original_norm=maximum_row,original_squared=ss,domain=float(D),polynomial_replay=replay)
            report['actual_trials'].append(record)
            # Preserve the one-dimensional upper bounds in both norms, with exact nonlinear reread on every candidate.
            if ss<best_score and maximum_row<=inc_max and ss<old_score:
                best,best_score,best_max=trial,ss,maximum_row
                report.update(used=True,selected=record,selected_max=best_max,selected_squared=ss)
            break
    return best,report


class PlaneStepper:
    def __init__(self):
        self.model=None;self.last_state=None;self.previous=None

    def __call__(self,model,t,state,direction,scale):
        fallback,line=quartic_step(model,t,state,direction,scale)
        compatible=(self.model is model and self.last_state is not None and np.array_equal(state,self.last_state))
        result=fallback
        if compatible and self.previous is not None:
            result,plane=improve(model,t,state,direction,self.previous,scale,fallback,line)
            line['plane']=plane
        else:
            line['plane']={'used':False,'reason':'first original correction at this physical input'}
        if result is not None:
            self.previous=result-state;self.last_state=result.copy();self.model=model
            if line['plane']['used']:
                line['one_dimensional_new_original_norm']=line.get('new_original_norm')
                line['new_original_norm']=line['plane']['selected']['new_original_norm']
                line['one_dimensional_step']=line.get('step')
                line['one_dimensional_new_scaled_squared_norm']=line.get('new_scaled_squared_norm')
                line['step']=line['plane']['selected']['a']
                line['second_step']=line['plane']['selected']['b']
                line['new_scaled_squared_norm']=line['plane']['selected']['original_squared']*(line['plane']['normalization']/line['scale'])**2
                line['one_dimensional_new_domain']=line.get('new_domain')
                line['new_domain']=line['plane']['selected']['domain']
        else:
            self.model=None;self.previous=None;self.last_state=None
        return result,line


if __name__=='__main__':
    quartic_macro_solve.quartic_step=PlaneStepper()
    quartic_macro_solve.main()
