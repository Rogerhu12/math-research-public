#!/usr/bin/env python3
"""Simultaneous physical search on both bounded R822 center controls, two independent shoulder stresses and eight moments."""
import numpy as np
from r815_joint_two_shoulder_gauss_and_reach import Solver
from r825_true_four_shoulder_waist_and_spatial_two_jets import Trace
from r825_oriented_inside_outside_ball_constraints import objective
from r822_true_width_middle_and_terminal_correction import Boundary

def prolong_center(word,old,new):
    if word is None:return np.zeros(2*new.n)
    x=np.linspace(0.,1.,8*(old.n+new.n)+1)
    value=old.basis(x*old.S)@word.reshape(2,old.n).T
    return np.linalg.lstsq(new.basis(x*new.S),value,rcond=1e-11)[0].T.ravel()

class Joint:
    def __init__(self,g,grid,rays,bands,space,ts,base,tube):
        self.g=g;self.grid=grid;self.rays=rays;self.cap=rays.caps(g)
        self.bands=bands;self.space=space;self.ts=ts;self.base=base;self.tube=tube;self.waist=Trace(g,grid.pre,ts)
    def changed_center(self,c):
        ob=Boundary(self.g,self.grid,c)
        solver=Solver(self.bands,self.space,self.ts,ob,self.base,self.tube)
        return solver,self.rays.center_rows(ob,self.cap,c)
    def physical_price(self,solver,y,s,center,obs=None):
        if obs is None:obs=solver.observe(y)
        return np.r_[solver.price(y,s,obs),center,objective(solver,obs[2]),self.waist.measures(solver.ob,obs)]
    def priced(self,c,s,delta,pairs):
        solver,center=self.changed_center(c);solver.pairs=pairs
        return self.physical_price(solver,solver.base+delta,s,center)
    def fit(self,c,s,rounds,dc,ds,seed):
        if not self.g.phase:return c*0.,s*0.,[]
        rng=np.random.default_rng(seed);mu=.0002;eps=1e-5;history=[]
        for it in range(rounds):
            solver,center=self.changed_center(c);delta=self.space.lifted(s);y=solver.base+delta
            obs=solver.observe(y);solver.update_pairs(obs[2]);pairs=solver.pairs
            r=self.physical_price(solver,y,s,center,obs);old=float(r@r)
            U=np.linalg.qr(rng.normal(size=(len(c),dc)),mode='reduced')[0]
            V=np.zeros((len(s),ds+8));V[:self.space.nmode,:ds]=np.linalg.qr(
                rng.normal(size=(self.space.nmode,ds)),mode='reduced')[0];V[-8:,ds:]=np.eye(8)
            directions=np.stack([self.space.lifted(v) for v in V.T],axis=1)
            cols=[(self.priced(c+eps*u,s,delta,pairs)-r)/eps for u in U.T]
            for v,d in zip(V.T,directions.T):cols.append((self.physical_price(solver,y+eps*d,s+eps*v,center)-r)/eps)
            J=np.stack(cols,axis=1);H=J.T@J;coef=np.linalg.solve(H+mu*np.eye(len(H)),-J.T@r)
            coef/=max(1.,np.linalg.norm(coef)/5.);pc=U@coef[:dc];ps=V@coef[dc:];dy=directions@coef[dc:]
            cost=old;accepted=0.
            for step in (1.,.5,.25,.125,.0625,.03125):
                nc=c+step*pc;ns=s+step*ps;z=self.priced(nc,ns,delta+step*dy,pairs);p=float(z@z)
                if np.isfinite(p) and p<cost:c,s=nc,ns;cost=p;accepted=step;break
            history.append([it,old,cost,accepted,float(mu),len(pairs),dc,ds,8])
            mu=max(1e-8,.6*mu) if accepted else min(10.,4*mu)
        return c,s,history
