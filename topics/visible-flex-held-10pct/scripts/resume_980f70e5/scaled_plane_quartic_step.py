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


def coordinate_windows(F,L,Q,extra=()):
    # Boundaries in the original two-direction rectangle. Short windows resolve
    # minimizers close to a coordinate axis without removing the full rectangle.
    residual=max(maximum(F),np.finfo(float).tiny)
    choices=[1.,*extra]
    if maximum(Q)>0:
        natural=min(1.,np.sqrt(residual/maximum(Q)))
        choices.extend((natural,min(1.,4*natural)))
    if maximum(L)>residual:
        choices.append(residual/maximum(L))
    selected=[]
    for value in sorted(choices,reverse=True):
        if 0.<value<=1. and all(abs(np.log(value/v))>.25 for v in selected):
            selected.append(value)
    return selected


def rescaled_proposals(columns,first):
    F,Lp,Lq,Qp,cross,Qq=columns.T
    small_a=coordinate_windows(F,Lp,Qp,(min(1.,4*first),))
    small_b=coordinate_windows(F,Lq,Qq)
    candidates=[]
    fscale=max(maximum(F),np.finfo(float).tiny)
    origin=float((F/fscale)@(F/fscale))
    for wa in small_a:
        for wb in small_b:
            powers=np.array([1.,wa,wb,wa**2,wa*wb,wb**2])
            transformed=columns*powers
            local=maximum(transformed)
            table=transformed/local
            G=table.T@table;G=(G+G.T)*.5
            for a,b in proposals(G,min(1.,first/wa)):
                z=monomial(a,b)
                # Compare different boxes on one residual scale. Each optimizer
                # works with its own O(1) coefficients and local gradients.
                energy=float(z@G@z)
                cancellation=64*np.finfo(float).eps*float(abs(z)@abs(G)@abs(z))
                if energy-cancellation>origin*(fscale/local)**2:continue
                real=(columns@monomial(wa*a,wb*b))/fscale
                score=float(real@real)
                candidates.append((score,wa*a,wb*b))
    distinct=[]
    for score,a,b in sorted(candidates):
        if any(abs(a-x)<=1e-5*max(abs(a),abs(x),1e-300) and
               abs(b-y)<=1e-5*max(abs(b),abs(y),1e-300) for x,y in distinct):
            continue
        distinct.append((a,b))
        if len(distinct)==12:break
    return distinct,dict(first_axis=small_a,second_axis=small_b,proposals=len(candidates))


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
    # Polarize with comparable direction sizes before subtracting: evaluating
    # Q(P+Q)-Q(P)-Q(Q) directly loses the mixed term for very unequal scales.
    if maximum(pp)>0 and maximum(qq)>0:
        ratio=np.sqrt(maximum(qq))/np.sqrt(maximum(pp))
    else:
        ratio=maximum(Q)/max(maximum(P),np.finfo(float).tiny)
    balance=float(np.exp2(np.clip(np.rint(np.log2(ratio)),-480,480))) if ratio>0 else 1.
    _,both=quadratic_rows(model,t,state,balance*P+Q)
    cross=(both-balance**2*pp-qq)/balance
    columns=np.stack((F,lp,lq,pp,cross,qq),axis=1)
    normalization=float(np.max(np.abs(columns)))
    if not np.isfinite(normalization) or normalization==0:return one,{'used':False,'reason':'zero or nonfinite scale'}
    old_score=float((F/normalization)@(F/normalization)); inc_score=float((incumbent/normalization)@(incumbent/normalization));inc_max=maximum(incumbent)
    report=dict(used=False,normalization=normalization,newton_cap=cap,second_direction='previous actually accepted displacement in the same model',origin_max=old_max,origin_domain=float(domain),
                origin_squared=old_score,fallback_max=inc_max,fallback_squared=inc_score,fallback_domain=float(domain1),actual_trials=[])
    best,best_score,best_max=one,inc_score,inc_max
    candidates,boxes=rescaled_proposals(columns,min(1.,alpha1/cap))
    report.update(coordinate_windows=boxes,polarization_balance=balance)
    for a,b in candidates:
        predicted=columns@monomial(a,b)
        estimate=float(np.dot(predicted/normalization,predicted/normalization))
        if estimate>inc_score*(1+1e-8)+np.finfo(float).tiny:continue
        displacement=a*P+b*Q
        # Concavity of sampled D along a line ensures the segment remains valid if its endpoints are positive.
        for damping in (1.,.5,.25,.125):
            aa,bb=a*damping,b*damping; trial=state+damping*displacement
            raw,D=assemble(model,t,trial,scale);val=np.asarray(raw).ravel()
            if not np.isfinite(D) or D<=0 or not np.isfinite(val).all():continue
            expected=columns@monomial(aa,bb); replay=maximum(expected-val)
            denom=max(1.,maximum(F),maximum(val),*(maximum(col)*abs(coef) for col,coef in zip(columns.T,monomial(aa,bb),strict=True)))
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
