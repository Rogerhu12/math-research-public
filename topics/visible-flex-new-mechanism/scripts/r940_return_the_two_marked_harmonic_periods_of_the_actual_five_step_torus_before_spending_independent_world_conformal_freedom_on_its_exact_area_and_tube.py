"""Separate the two physical period corrections from the special-conformal and similarity controls, and test their joint full-metric and signed tube on one material family."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from physical_ridge_work import Surface,Ridge
from wide_physical_endpoints import time_pair
from affine_seven_step import invariants,sqrtp
from conformal_equal_area_physical_family import Set
from geometry import Basis
from canonical_joint_normal import report


class Identity:
    def transformed(self,W,c):
        return W


class ReturnedWorld:
    def __init__(self,p,nodes=(43,49)):
        self.old=Surface(p);self.shape=self.old.shape;self.gpar=self.old.gpar;self.target=self.old.target;self.base=self.old.base
        self.nodes=nodes;self.grid=np.indices(nodes).reshape(2,-1).T/np.array(nodes)
        self.cache=self.old.chart(self.grid),[d.toarray() for d in Basis(self.grid,*self.shape,2).b]
        z=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz');self.coeff=z['control'][0]-z['control'][1]
        self.ridge=Ridge(z['normals'],z['levels'],z['widths']);self.tk=z['times']
        T=self.raw(0.,self.grid,self.cache)[:,1:3].reshape(*nodes,2,3)
        self.reference=invariants(T,np.zeros(6))[:2];self.records={};self.saved={}
        self.gauge=np.eye(6);self.gauge[:3,:3]-=1/3
    def chart(self,x):
        return self.old.chart(x)
    def yjet(self,t,x):
        return self.old.yjet(t,x)
    def raw(self,t,x,cache=None):
        i,h=time_pair(t,self.tk)
        return self.ridge.transformed(self.old.physical(t,x,cache),(1-h)*self.coeff[i]+h*self.coeff[i+1])
    def correction(self,t):
        t=float(t)
        if t in self.saved:return self.saved[t]
        T=self.raw(t,self.grid,self.cache)[:,1:3].reshape(*self.nodes,2,3)
        c=np.zeros(6);sv=[];before=None
        # Six fixed smooth iterations provide a definition with no time-site
        # stopping branch. The radial step bound enforces positive affine maps.
        for it in range(6):
            obs,J=invariants(T,c,True);J=J[:2]@self.gauge
            if it==0:before=obs[:2].copy()
            sv.append(np.linalg.svd(J,compute_uv=False)[-1]);e=self.reference-obs[:2]
            step=J.T@np.linalg.solve(J@J.T+1e-12*np.eye(2),e)
            c+=step/(1+(np.linalg.norm(step)/.014)**2)
        val=invariants(T,c)[:2];self.records[t]=[*before,*val,*self.reference,min(sv),np.linalg.norm(c)]
        self.saved[t]=c.copy();return c
    def physical(self,t,x,cache=None):
        A=sqrtp(self.correction(t))
        return self.raw(t,x,cache)@A


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    w=ReturnedWorld(p);meas=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())['measures']
    tm=np.unique(np.r_[np.linspace(0,1,25),(np.arange(13)+.491)/13])
    dummy=np.zeros((2,1));clock=np.array([0.,1.]);ridge=Identity()
    train=Set(p,(57,63),tm,.324,None,w,ridge,clock,dummy,meas)
    tk=np.linspace(0,1,9);C=np.zeros((len(tk),3))
    saved=p/'moving_conformal_physical_maps_with_whole_area_integral_normalization.npz'
    use=saved.exists()
    if use:
        z=np.load(saved)
        if not np.array_equal(tk,z['time']):raise ArithmeticError('wrong conformal predictor')
        C=z['parameter'].copy()
    start,ms,_=train.evaluate(C,tk);history=[];trust=.004
    for it in range(11):
        tab,m,(a,b)=train.evaluate(C,tk,True);vmax=tab[:,2:5].max(axis=0);geo=max(vmax[1:]);mu=35.
        ext=np.zeros(len(b));ext[a[:,-1]==0]=-1;ext[-len(m):]=0
        old=vmax[0]+mu*max(0,geo-.99993)
        fit=linprog(np.r_[np.zeros(C.size),1.,mu],A_ub=np.c_[a,ext],b_ub=b,
           bounds=[(0,0)]*3+[(max(-trust,-.04-x),min(trust,.04-x)) for x in C.ravel()[3:]]+[(0,vmax[0]+.04),(0,.04)],method='highs')
        if not fit.success:history.append(dict(iteration=it,failure=fit.message));break
        found=False
        for scale in (1,.5,.25,.125,.0625,.03125):
            new=np.rint((C+scale*fit.x[:C.size].reshape(C.shape))*2**39)/2**39
            v,m,_=train.evaluate(new,tk);r=v[:,2:5].max(axis=0);g=max(r[1:])
            if min(m)>.30038 and g<=max(.99997,geo+3e-6) and r[0]+mu*max(0,g-.99993)<old-1e-6:
                C=new;history.append(dict(iteration=it,fraction=scale,values=r.tolist(),signed=m.tolist()));found=True;break
        if not found:trust*=.48;history.append(dict(iteration=it,accepted=False))
    after,marks,_=train.evaluate(C,tk);ts=np.unique(np.r_[0,1,(np.arange(28)+.537)/28])
    held=Set(p,(83,97),ts,.621,None,w,ridge,clock,dummy,meas);fine,mm,_=held.evaluate(C,tk)
    # Independent spatial quadrature and periodic Hodge solve on the realized
    # same physical correction at each held time; ambient conformal factors
    # leave the exact two marked period integrals invariant.
    zh=(63,71);q=np.indices(zh).reshape(2,-1).T/np.array(zh);cache=w.chart(q),[v.toarray() for v in Basis(q,*w.shape,2).b]
    verify=[];prev=[]
    for t in ts:
        T=w.raw(t,q,cache)[:,1:3].reshape(*zh,2,3)
        verify.append(invariants(T,w.correction(t))[:2]);prev.append(invariants(T,np.zeros(6))[:2])
    rr=np.array([w.records[t] for t in sorted(w.records)]);vv=np.array(verify);pp=np.array(prev)
    res=dict(work_samples=len(tm),independent_samples=len(ts),initial_marked_periods=w.reference.tolist(),
        uncorrected_true_held_spread=np.ptp(pp,axis=0).tolist(),held_deviation_from_initial=np.max(abs(vv-vv[0]),axis=0).tolist(),
        internal_period_deviation=np.max(abs(rr[:,2:4]-rr[:,4:6]),axis=0).tolist(),minimum_period_response=float(rr[:,6].min()),
        maximum_affine_parameter=float(rr[:,7].max()),exact_area_definition='normalize by true deformed total area at each time',
        working_before=start[:,2:5].max(axis=0).tolist(),working_after=after[:,2:5].max(axis=0).tolist(),held=fine[:,2:5].max(axis=0).tolist(),
        terminal_signed=mm.tolist(),signed_start=ms.tolist(),predictor_loaded=use,events=history)
    np.savez_compressed(out/'physically_returned_five_step_torus_with_independent_conformal_area_and_contact_response.npz',
        tref=sorted(w.saved),affine=np.stack([w.saved[t] for t in sorted(w.saved)]),records=rr,
        mob=C,knots=tk,work=after,held=fine,held_H=vv,previous_H=pp)
    report(out,'true-marked-period-correction-and-independent-conformal-tube-control-on-the-five-step-torus.json',res)
    print('combined physical period, exact area and actual contact family',res,flush=True)


if __name__=='__main__':main()
