"""Recover only unfinished inverse queries of the saved degree-one tangent clock."""
import numpy as np
from scipy.interpolate import make_interp_spline
import r938_true_transverse_rim_coordinates_for_the_saved_small_support as F
from r938_a_true_periodic_material_clock_from_the_bounded_tangent_primitive import TangentClock,TAU

class BracketedTangentClock(TangentClock):
    def __init__(self,world,saved,cfg,old_report):
        self.base=world;self.cfg=cfg;self.base_angle=float(saved['base_angle']);self.base_cache={}
        self.nodes=saved['nodes'].copy();self.coefficients=saved['coefficients'].copy()
        if float(saved['identity_width'])!=cfg['clock_identity_width'] or float(saved['full_width'])!=cfg['clock_full_width']:
            raise ValueError('The recovered clock must have its original cutoff')
        self.curve=make_interp_spline(self.nodes,self.coefficients,k=5)
        self.modes=np.arange(1,self.coefficients.shape[1])
        self.report=old_report.copy()
        self.report.update(maximum_inverse_residual=0.,maximum_inverse_iterations=0,
            recovered_inverse_queries=0,bracket_fallbacks=0,rounding_limited_queries=0,
            failed_inverse_queries=[],old_clock_refitted=False)
        self.last_state=None
    def evaluate(self,x,v):
        x,v=np.broadcast_arrays(np.atleast_1d(x),np.atleast_1d(v))
        near=(x<=self.cfg['clock_identity_width'])|(x>=1-self.cfg['clock_identity_width'])
        out=np.empty((6,len(x),3));self.last_state=None
        if near.any():out[:,near]=self.base.evaluate(x[near],v[near])
        take=~near
        if not take.any():return out
        xx=x[take];target=v[take];u=target+.173
        V,W=self.forward(xx,u)
        turns=np.floor((V[0]-target+np.pi)/TAU)
        u-=TAU*turns;V[0]-=TAU*turns
        # Exact degree one supplies a signed enclosing interval of length 4 pi.
        lower=u-TAU;upper=u+TAU;evaluated_u=u.copy()
        best=np.abs(V[0]-target);best_u=u.copy();bestV=V.copy();bestW=W.copy()
        counts=np.zeros(len(u),dtype=np.int64);stopped=np.zeros(len(u),dtype=bool)
        fallback=np.zeros(len(u),dtype=np.int64)
        def snapshot():
            self.last_state=dict(x=xx.copy(),target=target.copy(),u=evaluated_u.copy(),next_trial_u=u.copy(),
                lower=lower.copy(),upper=upper.copy(),forward_six=V.copy(),
                source_spatial_six=W.copy(),best_u=best_u.copy(),best_residual=best.copy(),
                best_forward_six=bestV.copy(),best_source_spatial_six=bestW.copy(),
                iterations=counts.copy(),bracket_fallbacks=fallback.copy())
        snapshot()
        for it in range(120):
            residual=V[0]-target
            lower=np.where(residual<0,u,lower);upper=np.where(residual>=0,u,upper)
            width=upper-lower
            narrow=width<=8*np.maximum(np.spacing(np.abs(u)),np.finfo(float).eps)
            stopped|=(best<=2e-11)|(narrow&(best<=2e-9))
            pending=~stopped
            if not pending.any():break
            trial=u-residual/V[2]
            safe=(trial>lower+.1*width)&(trial<upper-.1*width)&np.isfinite(trial)
            trial=np.where(safe,trial,(lower+upper)/2)
            stuck=(trial==u)
            stopped|=stuck&(best<=2e-9)
            pending=~stopped
            if not pending.any():break
            ids=np.flatnonzero(pending);fallback[ids]+=(~safe[ids]).astype(np.int64)
            u[ids]=trial[ids];counts[ids]+=1;snapshot()
            V[:,ids],W[:,ids]=self.forward(xx[ids],u[ids]);evaluated_u[ids]=u[ids]
            new=np.abs(V[0]-target);better=new<best
            best[better]=new[better];best_u[better]=u[better]
            bestV[:,better]=V[:,better];bestW[:,better]=W[:,better];snapshot()
        self.report['maximum_inverse_residual']=max(self.report['maximum_inverse_residual'],float(best.max()))
        self.report['maximum_inverse_iterations']=max(self.report['maximum_inverse_iterations'],int(counts.max())+1)
        self.report['recovered_inverse_queries']+=len(u)
        self.report['bracket_fallbacks']+=int(fallback.sum())
        self.report['rounding_limited_queries']+=int(np.sum(best>2e-11))
        snapshot()
        if best.max()>2e-9:
            k=int(np.argmax(best));record=dict(x=float(xx[k]),target=float(target[k]),u=float(best_u[k]),
                residual=float(best[k]),lower=float(lower[k]),upper=float(upper[k]),derivative=float(bestV[2,k]))
            self.report['failed_inverse_queries'].append(record)
            raise ValueError('A bracketed inverse is still unresolved: '+str(record))
        u,V,W=best_u,bestV,bestW
        us=-V[1]/V[2];uv=1/V[2]
        U=np.stack((u,us,uv,-(V[3]+2*V[4]*us+V[5]*us*us)/V[2],
            -(V[4]+V[5]*us)*uv/V[2],-V[5]*uv*uv/V[2]))
        z=np.zeros(len(xx));X=np.stack((xx,np.ones(len(xx)),z,z,z,z))
        out[:,take]=F.compose(W,X,U)
        self.last_state['inverse_six']=U
        self.last_state['resolved_forward_six']=V
        self.last_state['resolved_source_spatial_six']=W
        return out
