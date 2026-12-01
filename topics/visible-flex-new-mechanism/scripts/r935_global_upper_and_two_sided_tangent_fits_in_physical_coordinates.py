"""Restricted least-squares steps toward the convex upper metric ball, and its two-sided polar counterpart."""
import numpy as np
from scipy.optimize import linprog


def methods(q,W,grids,ph,old,e,cfg):
    scale=W.scales
    names=('metric','curvature','ball','chord')
    rows=[r for r0,batch in old for r in batch]
    ix=np.array([names.index(a[0]) for a in rows]);vals=np.array([r[1] for r in rows]);J=np.stack([r[2] for r in rows])*scale
    n=len(q);I=np.eye(n)
    weights=np.array([1.9,.9,3.4,1.6]) if e%2==0 else np.array([2.8,.75,3.1,1.3])
    # Balance each physical category by its current worst finite level.
    unit=np.array([max(1.,np.max(vals[ix==j],initial=0.)) for j in range(4)])
    J=J/unit[ix,None];vals=vals/unit[ix]
    A=np.block([[J,-np.eye(4)[ix],np.zeros((len(ix),n))],
                [I,np.zeros((n,4)),-I],[-I,np.zeros((n,4)),-I],
                [np.zeros((1,n+4)),np.ones((1,n))]])
    lp=linprog(np.r_[np.full(n,0.),weights,np.full(n,1e-5)],A_ub=A,b_ub=np.r_[-vals,np.zeros(2*n),cfg['step_norm']],
               bounds=[(-1.,1.)]*n+[(0.,None)]*(n+4),method='highs',options={'time_limit':10})
    result=[];reports=[]
    # All three coordinates of both physical tangents occur in a common fit. The polar target can also expand lower singular values.
    for lo,hi in [(0.,1.),(.90,1.03)]:
        H=cfg['normal_ridge']*np.eye(n);rhs=np.zeros(n);smax=0.;count=0
        for grid,g in zip(grids,old):
            doc=g[0];rows_by_time=doc['phases']
            for j,(beta,obs) in enumerate(zip(ph,rows_by_time)):
                m=len(grid.interior);k=cfg['tangent_labels']
                ids=np.unique(np.r_[np.linspace(0,m-1,k,dtype=int),np.arange((j+e)%k,m,max(1,m//k)),
                    np.argmin((grid.u[:-2]-obs['gram_point'][0])**2+
                              abs(np.exp(1j*grid.p[:-2])-np.exp(1j*obs['gram_point'][1]))**2)])
                Z,dZ=W.six(grid.u[ids],grid.p[ids],beta,q,True)
                B=grid.inv[ids]@Z[:,1:3];U,s,V=np.linalg.svd(B,full_matrices=False)
                diff=(U*(np.clip(s,lo,hi)-s)[:,None,:])@V
                peak=np.linalg.norm(diff,axis=(1,2))
                weights_l=(1+.5*np.minimum(peak,4.))**.5
                wh=weights_l/np.sqrt(len(ids)*len(ph)*len(grids))
                dB=np.einsum('nij,njak->niak',grid.inv[ids],dZ[:,1:3])
                D=(dB*wh[:,None,None,None]).reshape(-1,n)*scale
                H+=D.T@D;rhs+=D.T@(diff*wh[:,None,None]).ravel()
                smax=max(smax,float(s.max()));count+=len(ids)
        geom=ix!=0;gw=weights[ix[geom]]/np.sqrt(np.bincount(ix,minlength=4)[ix[geom]])
        design=J[geom]*gw[:,None];H+=design.T@design;rhs-=design.T@(gw*np.maximum(vals[geom],0))
        direction=np.linalg.solve(H,rhs)
        denom=max(1.,np.max(abs(direction)),abs(direction).sum()/cfg['step_norm'])
        result.append((('upper singular-value ball' if lo==0 else 'two-sided local polar target'),scale*direction/denom))
        reports.append(dict(lower=lo,upper=hi,largest_old_singular=smax,actual_tangent_samples=count))
    if lp.x is not None:result.insert(e%3,('joint metric, shape, ball and shared-chord minimax',scale*lp.x[:n]))
    return result,dict(linear_program=lp.message,normalized_category_scales=unit,local_global=reports)
