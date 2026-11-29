#!/usr/bin/env python3
"""Refine the nonlinear two-grid spectral Gram maximum of an already frozen bridge.

The target, physical placement, both observers and all actual geometry limits
are those of a surrounding fixed Stage. Each model step uses the true
differentials of both absolute eigenvalues at selected points on both grids.
"""
import json
import numpy as np
from scipy.linalg import cholesky_banded,LinAlgError


def spectral(V,U,g):
    """Both absolute relative eigenvalues and their physical V,U covectors."""
    e=g[:,0,None];w=g[:,1,None]
    q=np.sqrt(e*w)
    E=np.einsum('...k,...k->...',V,V)
    F=np.einsum('...k,...k->...',V,U)
    G=np.einsum('...k,...k->...',U,U)
    M=np.empty((*E.shape,2,2))
    M[...,0,0]=E/e-1.
    M[...,1,1]=G/w-1.
    M[...,0,1]=M[...,1,0]=F/q
    lam,vec=np.linalg.eigh(M)
    result=[]
    for j in range(2):
        y,z=vec[...,0,j],vec[...,1,j]
        signed=2*np.sign(lam[...,j])
        cross=y*z/q
        p=signed[...,None]*((y*y/e)[...,None]*V+cross[...,None]*U)
        b=signed[...,None]*((z*z/w)[...,None]*U+cross[...,None]*V)
        result.append((abs(lam[...,j]),p,b))
    return result


def field_tables(model,x,g):
    V,U=[v.reshape(*model.shape,3) for v in model.jets(x,[(1,0),(0,1)])]
    return spectral(V,U,g)


def velocity(model,key,dx):
    R,A=model.factors[key]
    dr=R@dx.reshape(R.shape[1],A.shape[2])
    return np.einsum('tk,uck->tuc',dr,A,optimize=True)


def spectral_cuts(geo,models,tables,dx,goal,top):
    choices={}
    for grid,(m,rows) in enumerate(zip(models,tables)):
        rv,av=m.factors[1,0]
        ru,au=m.factors[0,1]
        dV,dU=velocity(m,(1,0),dx),velocity(m,(0,1),dx)
        for k,(val,p,b) in enumerate(rows):
            pred=val+np.einsum('tuc,tuc->tu',p,dV)+np.einsum('tuc,tuc->tu',b,dU)
            for i,j in set(geo.sites(val,top)+geo.sites(pred,top)):
                if max(val[i,j],pred[i,j])<.85*goal:
                    continue
                key=('spectral',grid,k,i,j)
                row=(rv[i,:,None]*(p[i,j]@av[j])[None,:]
                     +ru[i,:,None]*(b[i,j]@au[j])[None,:]).ravel()
                choices[key]=(row,float(goal-val[i,j]))
    return choices


def refine(proj,stage,x,steps,top):
    if stage.frozen is None or steps<1 or top<1:
        raise ValueError('Require a fixed target and positive search counts')
    geo,band,design=proj.geo,proj.band,proj.design
    models=(stage.train,stage.common)
    gt,gc=stage.fixed
    obs=tuple(design.observe(m,x,g,stage.cap) for m,g in zip(models,(gt,gc)))
    row=stage.record(0,x,gt,gc,obs,'fixed_peak_input',{})
    if not row['feasible']:
        raise ValueError('Take a feasible frozen field before beginning minimax descent')
    damping=.002
    for it in range(1,steps+1):
        old=max(o['gram'] for o in obs)
        H,_,_=band.normal_system(stage.train,x,gt,proj.OPTIONS)
        sc=1/np.sqrt(np.maximum(H[0],1e-10))
        for k in range(len(H)):
            H[k,:len(x)-k]*=sc[k:]*sc[:len(x)-k]
        diag=H[0].copy()
        zero=np.zeros_like(x)
        tables=[field_tables(m,x,g) for m,g in zip(models,(gt,gc))]
        table_peak=max(v.max() for rows in tables for v,_,_ in rows)
        if abs(old-table_peak)>max(2e-13,2e-12*old):
            raise ArithmeticError(('Independent two-sided Gram spectrum differs',old,table_peak))
        geometry=geo.prepare(band,models,x)
        accepted=False
        attempts=[]
        for attempt,rate in enumerate((.075,.035,.015,.006,.002,.0006,.00015)):
            goal=(1-rate)*old
            H[0]=diag+damping
            try:
                chol=cholesky_banded(H,lower=True,check_finite=False)
                pool={}
                dx=zero
                for exchange in range(3):
                    A,b,sites=geo.cuts(geometry,dx,top)
                    for r,rhs,site in zip(A,b,sites):
                        pool[('geometry',*site)]=(r,rhs)
                    pool.update(spectral_cuts(geo,models,tables,dx,goal,top))
                    A=np.stack([v[0] for v in pool.values()])
                    b=np.asarray([v[1] for v in pool.values()])
                    dx,rep=geo.linear_projection(chol,sc,zero,A,b,y0=zero,tol=1e-7)
            except (ArithmeticError,ValueError,LinAlgError) as error:
                attempts.append(dict(rate=rate,error=str(error)))
                damping=min(1e5,damping*3)
                continue
            detail=dict(goal=float(goal),rate=rate,mu=damping,cuts=len(pool),**rep)
            attempts.append(detail)
            if not np.isfinite(dx).all():
                damping=min(1e5,damping*3);continue
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                y=x+alpha*dx
                trial=[]
                for m,g in zip(models,(gt,gc)):
                    o=design.observe(m,y,g,stage.cap)
                    if not geo.sample_feasible(o) or not np.isfinite(o['gram']) or o['gram']>=old:
                        break
                    trial.append(o)
                if len(trial)!=2 or trial[1]['gram']>=obs[1]['gram']:
                    continue
                x=y;obs=tuple(trial)
                row=stage.record(it,x,gt,gc,obs,'fixed_spectral_descent',
                                 dict(**detail,alpha=alpha,old_union_peak=old,
                                      new_union_peak=max(o['gram'] for o in obs)))
                damping=max(1e-8,damping*(1.1 if alpha<.25 else .7))
                accepted=True
                break
            if accepted:
                break
            damping=min(1e5,damping*2.5)
        if not accepted:
            proj.emit('fixed_spectral_stall',space=stage.space,step=it,attempts=attempts,
                      exact_target=row['target_sha'],common_target=row['common_target_sha'])
            break
    proj.emit('fixed_spectral_selected',selected=row,steps_sha=proj.arc.hashfile(stage.records))
    return x,row


def self_test():
    rng=np.random.default_rng(262350)
    V=rng.normal(size=(4,7,3))+.2
    U=rng.normal(size=(4,7,3))-.14
    g=.62+rng.random((4,2))
    dV=rng.normal(size=V.shape)
    dU=rng.normal(size=U.shape)
    direct=spectral(V,U,g)
    err=[]
    h=3e-5
    output=[[a[0] for a in spectral(V+step*dV,U+step*dU,g)] for step in (-2*h,-h,h,2*h)]
    for j,(val,p,b) in enumerate(direct):
        fd=(8*(output[2][j]-output[1][j])-(output[3][j]-output[0][j]))/(12*h)
        real=np.einsum('tuc,tuc->tu',p,dV)+np.einsum('tuc,tuc->tu',b,dU)
        err.append(float(np.max(abs(real-fd))/max(1.,np.max(abs(real)))))
    if max(err)>2e-8:
        raise ArithmeticError(('Frozen spectral covector test failed',err))
    return dict(two_signed_branch_jacobian_relative=err)


if __name__=='__main__':
    print(json.dumps(self_test(),allow_nan=False))
