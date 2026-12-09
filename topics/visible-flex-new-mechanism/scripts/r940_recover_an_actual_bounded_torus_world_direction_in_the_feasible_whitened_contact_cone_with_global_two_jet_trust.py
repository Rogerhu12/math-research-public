"""Retain a feasible tangent cone and control the entire Cartesian coefficient two-jet."""
from pathlib import Path
import json
import osqp
import numpy as np
from scipy.sparse import csc_matrix,eye
import supported_world_step as parent
from supported_world_step import Cuts,SH

def jet_sup(coef):
    def maximum(v):return float(np.linalg.norm(v,axis=-1).max())
    def diff(v,axis):return SH[axis]*(np.roll(v,-1,axis=axis)-v)
    x=diff(coef,0);y=diff(coef,1)
    return np.array([maximum(coef),max(maximum(x),maximum(y)),
                     max(maximum(diff(x,0)),maximum(diff(x,1)),maximum(diff(y,1)))])
def trust(v):
    bounds=jet_sup(v.reshape(*SH,3));limits=np.array([.075,.81,22.])
    return v*min(1.,float(np.min(limits/np.maximum(bounds,1.e-21))))

class FeasibleCuts(Cuts):
    def __init__(self,project,raw):
        super().__init__(project,trust(raw))
        self.last=None
    def extend(self,rows,rhs):
        # Isolated active sites can have no available normal direction. The hard
        # linear model must keep zero feasible there. Physical merit drives the
        # requested improvements, followed by re-evaluation on every true trial.
        super().extend(rows,np.maximum(rhs,0.))
    def solve(self):
        if not len(self.b):return self.raw
        K=self.rows@self.z.T
        lam,U=np.linalg.eigh((K+K.T)*.5)
        keep=lam>max(1.e-10,1.e-9*lam[-1])
        if not np.any(keep):return self.raw
        lam=lam[keep];U=U[:,keep];d=np.sqrt(lam)
        a=U*d;y0=(U.T@(self.rows@self.raw))/d
        # y=0 is explicitly feasible in the resolved constraint space. Its
        # residual norm bounds the optimal cost and forbids arbitrarily large
        # cancelling multipliers on nearly dependent rigid/support constraints.
        model=osqp.OSQP()
        model.setup(P=eye(len(d),format='csc'),q=-y0,A=csc_matrix(a),
                    l=np.full(len(self.b),-np.inf),u=self.b,verbose=False,
                    eps_abs=2.e-8,eps_rel=2.e-8,max_iter=12000,polishing=False)
        result=model.solve();y=result.x
        if (y is None or not np.all(np.isfinite(y)) or
            np.linalg.norm(y-y0)>np.linalg.norm(y0)*(1+3.e-5)+1.e-8 or
            np.max(a@y-self.b,initial=0.)>3.e-6):
            y=np.zeros_like(y0)
        dx=self.raw+self.z.T@(U@((y-y0)/d))
        eq=self.project.eq@dx;dx-=(eq@self.project.inv)@self.project.z
        dx=trust(dx);actual=self.rows@dx
        tol=1.e-7+1.e-5*np.maximum(self.b,0.);bad=actual>self.b+tol
        if np.any(bad):
            # This is a numerical search direction. The independently evaluated
            # nonlinear tube and metric remain the acceptance tests.
            dx*=min(1.,float(np.min((self.b[bad]+tol[bad])/actual[bad])))
        self.last=[len(d),len(self.b),*jet_sup(dx.reshape(*SH,3))]
        return dx

def direction(*args):
    position,diag=parent.joint_direction(*args,cuts_type=FeasibleCuts)
    caps=jet_sup(position)
    if np.any(caps>np.array([.075,.81,22.])*(1+1.e-9)):raise ArithmeticError('global Cartesian trust bound')
    return position,[*caps,*diag]

def main():
    prev=json.loads((Path('previous')/'actual_masked_full_coframe_and_two_period_response_with_spatially_fixed_tight_spline_patches.json').read_text())
    if prev['selection']!='parent' or prev['selected']!=0:
        raise ValueError('unexpected earlier physical update')
    parent.main(direction=direction,steps=(0,8,32,80,144,224,320,512),prefix='feasible_jet_')
if __name__=='__main__':main()
