"""Convex cuts for every angular speed of a positive full-annulus registration of the same shape."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from r937_global_compatible_projection_of_material_tangent_frames import row
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap


class Cone:
    def __init__(self,st,chart,t,p):
        pt,pp=chart.matrices(t,p);self.Pt=pt;self.Pp=pp
        self.n=chart.n;self.nr=chart.clock.n;self.k2=(st['m']/st['mu'])**2
        self.floor=float(abs(1/self.k2-1).max())
        self.xbase=st['D']*(st['c']-st['q'])/st['mu']
        self.zbase=st['D']/st['v']
        self.X=row(st['D']/st['mu'],pt-row(st['q'],pp))
        self.Z=row(st['D']/st['v'],pp)

    def cuts(self,eta,q,batch):
        a=1/(1+eta);b=1/(1-eta)
        da=self.k2-a;db=b-self.k2
        if min(da.min(),db.min())<=0:return None
        x=self.xbase+self.X@q;z=self.zbase+self.Z@q
        lo=np.sqrt(1+x*x/da);up=np.sqrt(z*z/b+x*x/db)
        if np.min(up)<=0 or not np.isfinite(lo+up).all():raise ArithmeticError('angular cone evaluation')
        vc=[lo-z/np.sqrt(a),up-1.]
        cuts=[]
        for j,h in enumerate(vc):
            ids=np.argsort(h)[-min(len(h),batch):]
            if j==0:J=row(x[ids]/(da[ids]*lo[ids]),self.X[ids])-self.Z[ids]/np.sqrt(a)
            else:J=row(x[ids]/(db[ids]*up[ids]),self.X[ids])+row(z[ids]/(b*up[ids]),self.Z[ids])
            cuts.append((J,J@q-h[ids]))
        return max(float(h.max()) for h in vc),cuts


def canonical(q):
    z=q.copy();z[:,1:]-=z[:,1:].mean(axis=1,keepdims=True);return z


def angular_feasibility(cones,eta,chart,anchor,warm):
    # Solve in the affine coefficient space with one redundant mean per radial row eliminated.
    # Every row density stays >=.045 everywhere, including angular cells missing from both observation grids.
    n=anchor.size;shape=anchor.shape;ids=np.arange(n).reshape(shape)[:,1:]
    E=sparse.csr_matrix((np.ones(ids.size),(np.repeat(np.arange(shape[0]),shape[1]-1),ids.ravel())),shape=(shape[0],n))
    E=sparse.hstack((E,sparse.csr_matrix((shape[0],n+1))),format='csr')
    I=sparse.eye(n,format='csr');zero=sparse.csr_matrix((n,1))
    absrows=sparse.vstack((sparse.hstack((I,-I,zero)),sparse.hstack((-I,-I,zero))),format='csr')
    A=[absrows];rhs=[np.r_[anchor.ravel(),-anchor.ravel()]]
    bounds=[(-2*np.pi,2*np.pi) if i%shape[1]==0 else (-.955,5.) for i in range(n)]
    bounds+=[(0.,None)]*n+[(0.,None)]
    cost=np.r_[np.zeros(n),np.full(n,1.e-7/n),1.]
    trial=warm.ravel().copy();best=float('inf');bestq=trial.copy();history=[]
    for iteration in range(35):
        values=[s.cuts(eta,trial,25) for s in cones]
        if any(v is None for v in values):return None,dict(eta=eta,reason='sampled radial Schur obstruction')
        worst=max(v[0] for v in values)
        if worst<best:best=worst;bestq=trial.copy()
        h=dict(full_cone_violation=worst);history.append(h)
        if worst<=1.5e-7:break
        for _,cuts in values:
            for J,r in cuts:
                A.append(sparse.hstack((J,sparse.csr_matrix((J.shape[0],n)),
                          -np.ones((J.shape[0],1))),format='csr'));rhs.append(r)
        sol=linprog(cost,A_ub=sparse.vstack(A,format='csr'),b_ub=np.concatenate(rhs),A_eq=E,
                    b_eq=np.zeros(shape[0]),bounds=bounds,method='highs')
        if not sol.success:
            h['solver']=sol.message;break
        trial=sol.x[:n];h['restricted_cone_slack']=float(sol.x[-1])
        # The epigraph objective includes a tiny coefficient penalty. Subtract its entire
        # attainable range before interpreting a positive optimal slack even numerically.
        if sol.fun>3e-7+1.e-7*(4*np.pi+6):break
    qc=canonical(bestq.reshape(shape));candidate=AngularMap(chart.clock,chart.n,qc)
    now=max(s.cuts(eta,qc.ravel(),1)[0] for s in cones)
    return candidate,dict(eta=eta,iterations=history,sampled_cone_violation=now,
                           positive_density_floor=candidate.floor,sampled_feasible=now<=1.5e-7)


def solve_angular(grids,chart):
    anchor=canonical(chart.q);cones=[Cone(s,chart,t,p) for s,t,p in grids]
    lo=max(c.floor for c in cones);history=[];winners=[]
    if lo>=1.-2.e-6:return winners,dict(necessary_sampled_floor=lo,reason='sampled radial compression',trials=history)
    hi=1.-1.e-6;warm=anchor;best=None
    for i in range(10):
        eta=hi if i==0 else (lo+hi)/2
        if eta<=lo+2e-8:break
        cand,info=angular_feasibility(cones,eta,chart,anchor.ravel().reshape(chart.q.shape),warm)
        history.append(info)
        if cand is not None and info.get('sampled_feasible'):
            hi=eta;warm=cand.q;best=cand;winners.append((eta,cand.q.copy()))
        else:
            if i==0:break
            lo=eta
    return winners,dict(necessary_sampled_floor=max(c.floor for c in cones),numerical_feasibility_scan=history,
                        solved_upper=None if best is None else hi,whole_feasibility_certified=False)
