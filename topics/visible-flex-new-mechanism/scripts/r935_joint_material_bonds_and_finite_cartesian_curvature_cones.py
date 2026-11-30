"""Finite Cartesian shell steps with separated Gram, pointwise curvature and material chord constraints."""
import numpy as np
from scipy import sparse as sp
from scipy.optimize import linprog
from r935_whole_core_sparse_cartesian_spline_differential import scaled,component_columns


def combine(matrices,weights):
    return sum((scaled(a,v) for a,v in zip(matrices,weights,strict=True)),sp.csr_matrix(matrices[0].shape))


def rows_at(matrices,vector,axis,idx):
    return component_columns([a[idx] for a in matrices],[vector[idx]*v[idx,None] for v in axis.T])


class Supports:
    def __init__(self,tolerance,max_points,cutting):
        self.tol=tolerance
        self.max_points=max_points
        self.cutting=cutting
        self.matrices=[]
        self.rhs=[]
        self.peaks={}

    def check(self,name,err,at,x):
        if err.size==0:return
        if not np.isfinite(err).all():raise ValueError('nonfinite '+name)
        self.peaks[name]=max(self.peaks.get(name,-np.inf),float(err.max()))
        ix=np.flatnonzero(err>self.tol)
        if self.cutting and len(ix):
            ix=ix[np.argsort(err[ix])[-self.max_points:]]
            mat=at(ix).tocsr()
            self.matrices.append(mat)
            self.rhs.append(mat@x-err[ix])


def tangent_cones(old,matrices,reference,co,cuts,prefix,lower,upper=None):
    tangent=old+np.stack([a@co for a in matrices],axis=1)
    flat=co.T.ravel()
    if upper is not None:
        eig,vec=np.linalg.eigh(tangent@tangent.swapaxes(1,2))
        s=np.sqrt(np.maximum(0.,eig[:,-1]))
        v=vec[:,:,-1]
        axes=np.einsum('ni,nij->nj',v,tangent)/np.maximum(s[:,None],1e-30)
        cuts.check(prefix+' upper',s-upper,
                   lambda ids:rows_at(matrices,axes,v,ids),flat)
    reference_norm=np.sqrt(np.linalg.eigvalsh(reference@reference.swapaxes(1,2))[:,-1])
    cross=reference@tangent.swapaxes(1,2)
    eig,vec=np.linalg.eigh((cross+cross.swapaxes(1,2))/2)
    v=vec[:,:,0]
    axes=-np.einsum('ni,nij->nj',v,reference)
    cuts.check(prefix+' oriented lower',lower*reference_norm-eig[:,0],
               lambda ids:rows_at(matrices,axes,v,ids),flat)


class Sample:
    def __init__(self,j,d,cutoff):
        self.j=j
        self.D=d
        b=j.grid.B
        eig,U=np.linalg.eigh(b@b.swapaxes(1,2))
        if np.min(eig)<=0:raise ValueError('irregular old material tangents')
        self.polar=(U*(1/np.sqrt(eig))[:,None,:])@U.swapaxes(1,2)@b
        ids=np.flatnonzero(np.max(abs(j.curv),axis=1)*.03*d>=cutoff)
        self.ids=ids
        self.hess=[]
        if not len(ids):return
        frame=j.axes[ids].swapaxes(1,2)@j.lg[ids]
        self.old=frame@j.six[ids,1:3]
        self.dm=[combine([j.h[1][ids],j.h[2][ids]],v.T) for v in frame.transpose(1,0,2)]
        u,v=frame[:,0,:].T
        w,z=frame[:,1,:].T
        cov=[a[ids] for a in j.cov]
        tang=j.six[ids,1:3]
        second=j.six[ids,3:6]
        gamma=np.linalg.solve(tang@tang.swapaxes(1,2),tang@second.swapaxes(1,2)).swapaxes(1,2)
        original=second-gamma@tang
        weights=np.stack((u*w,u*z+v*w,v*z),axis=1)
        cross=combine(cov,weights.T)
        mixed=np.einsum('nij,ni->nj',original,weights)
        for a,b in ((u,v),(w,z)):
            weight=np.stack((a*a,2*a*b,b*b),axis=1)
            diagonal=combine(cov,weight.T)
            base=np.einsum('nij,ni->nj',original,weight)
            for sign in (-1,1):
                self.hess.append((base+sign*mixed,diagonal+sign*cross))

    def constraints(self,co,cuts,eta,rho,budget,k_ratio):
        j=self.j
        tangent_cones(j.grid.B,j.units,self.polar,co,cuts,'normalized metric',
                      np.sqrt(1-eta),np.sqrt(1+eta))
        if not len(self.ids):return
        tangent_cones(self.old,self.dm,self.old,co,cuts,'old physical principal frame',rho)
        # A fixed Cartesian product-spline coefficient has norm at most budget.
        # The new phase-zero cloud diameter is bounded by D+2*budget.
        invK=.03*(self.D+2*budget)/k_ratio
        one=np.ones((len(self.ids),1))
        for i,(base,C) in enumerate(self.hess):
            h=(base+C@co)*invK
            n=np.linalg.norm(h,axis=1)
            unit=invK*h/np.maximum(n[:,None],1e-30)
            cuts.check('covariant two-jet support '+str(i),n-rho*rho,
                       lambda ids:rows_at([C],unit,one,ids),co.T.ravel())


def chord_constraints(models,co,cuts,eta):
    for model in models:
        z=model['raw'];H=model['H'];v=z+H@co
        l=np.linalg.norm(v,axis=1);old=np.linalg.norm(z,axis=1)
        if np.min(old)<=1e-12:raise ValueError('distinct endpoint labels require geometric review')
        L=model['L'];ell=model['ell'];r=model['r']
        upper=np.sqrt(1+eta)
        lower=2*r*np.sin(.5*np.minimum(np.sqrt(1-eta)*ell/r,np.pi))
        one=np.ones((len(L),1))
        updir=v/np.maximum(l[:,None],1e-30)/L[:,None]
        lowdir=-z/old[:,None]/ell[:,None]
        cuts.check('material chord upper',l/L-upper,lambda ix:rows_at([H],updir,one,ix),co.T.ravel())
        cuts.check('material chord oriented lower',lower/ell+np.sum(lowdir*v,axis=1),
                   lambda ix:rows_at([H],lowdir,one,ix),co.T.ravel())


def finite_steps(direct,diameters,basis,bonds,physical,cfg):
    grids=[Sample(j,D,cfg['curvature_on']) for j,D in zip(direct,diameters,strict=True)]
    base_eta=max(float(np.max(abs(np.linalg.eigvalsh(m.j.gram(np.zeros((basis.size,3))))-1))) for m in grids)
    n=3*basis.size
    offers=[];history=[]
    for proportion,rho,budget,ratio in cfg['finite_domains']:
        eta=min(.99999,max(1e-6,proportion*base_eta))
        P,b=physical
        mats=[sp.hstack((P,sp.csr_matrix((len(b),1))),format='csr')];right=[b]
        x=np.zeros(n);log=[];best=None
        for k in range(cfg['finite_cuts']+1):
            co=x.reshape(3,-1).T
            cuts=Supports(cfg['finite_tolerance'],cfg['finite_supports_per_family'],k<cfg['finite_cuts'])
            for g in grids:g.constraints(co,cuts,eta,rho,budget,ratio)
            chord_constraints(bonds,co,cuts,eta)
            err=max(cuts.peaks.values())
            rec=dict(cut=k,peak=err,by_family=cuts.peaks)
            log.append(rec)
            if k==0:initial=err
            elif err<initial and (best is None or err<best[0]):
                best=(err,co.copy())
            if err<=cuts.tol or not cuts.matrices:break
            A=sp.vstack(cuts.matrices,format='csr')
            mats.append(sp.hstack((A,sp.csr_matrix(-np.ones((A.shape[0],1)))),format='csr'))
            right.append(np.concatenate(cuts.rhs))
            cap=budget/np.sqrt(3)
            sol=linprog(np.r_[np.zeros(n),1.],A_ub=sp.vstack(mats,format='csr'),
                        b_ub=np.concatenate(right),bounds=[(-cap,cap)]*n+[(0.,None)],method='highs')
            rec['lp_status']=int(sol.status)
            if not sol.success:break
            rec['support_slack']=float(sol.x[-1]);x=sol.x[:-1]
        history.append(dict(target_eta=eta,target_curvature_ratio=ratio,rho=rho,displacement_bound=budget,
                        sites=[g.ids.size for g in grids],iterations=log))
        if best is not None:
            offers.append((best[1],dict(method='joint finite Cartesian metric, curvature and material chords',
                  finite_model_passed=best[0]<=cfg['finite_tolerance'],tolerance=cfg['finite_tolerance'],
                  finite_worst_residual=best[0],initial=initial,eta=eta,rho=rho,
                  displacement_bound=budget,curvature_ratio=ratio)))
    return offers,history
