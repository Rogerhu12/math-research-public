"""Variation of the actual two-phase separation witness and a full-grid physical restoration step."""
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import lsmr
from r935_closed_r937_core_and_two_true_wings import assembly
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,diameter_pair
from r935_full_log_metric_and_ordered_contact_spline_derivatives import (
    log_model,sample_row,contact_model)


def triangle_sites(p,x,faces):
    """The closest point of every triangle to p, including all edge and corner cases."""
    z=x[faces];u=z[:,1]-z[:,0];v=z[:,2]-z[:,0];k=p-z[:,0]
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    a=dot(u,u);b=dot(u,v);c=dot(v,v);d=dot(k,u);e=dot(k,v)
    det=a*c-b*b
    v1=np.divide(c*d-b*e,det,out=np.zeros_like(det),where=det>0.)
    v2=np.divide(a*e-b*d,det,out=np.zeros_like(det),where=det>0.)
    weights=np.stack((1.-v1-v2,v1,v2),axis=1)
    best=np.where((det>0.)&(weights.min(axis=1)>=0.),dot(k-v1[:,None]*u-v2[:,None]*v,k-v1[:,None]*u-v2[:,None]*v),np.inf)
    for i,j in ((0,1),(1,2),(2,0)):
        line=z[:,j]-z[:,i];n=dot(line,line)
        t=np.clip(np.divide(dot(p-z[:,i],line),n,out=np.zeros_like(n),where=n>0.),0.,1.)
        delta=p-z[:,i]-t[:,None]*line;dd=dot(delta,delta);change=dd<best
        best[change]=dd[change];weights[change]=0.
        weights[change,i]=1-t[change];weights[change,j]=t[change]
    return np.sqrt(best),weights


def hold_model(S,grids,basis,geometry,clearance=.012):
    rows=[];res=[];events=[]
    for g,h in zip(grids,geometry,strict=True):
        win=h['maximizing_observed']
        if win is None:continue
        beta=float(win['beta']);direction=win['witness']['direction'];i=win['witness']['index']
        a=Phase(S,g,0.);b=Phase(S,g,beta);D,di=diameter_pair(a.base[:,0])
        d=(a.base[di[0],0]-a.base[di[1],0])/D
        dD=sample_row(a,basis,[di[0]],0,d[None])-sample_row(a,basis,[di[1]],0,d[None])
        o=g.observer
        src,tgt=(a,b) if direction==0 else (b,a)
        triangles=assembly(S,o.y,o.p,tgt.beta,max(4,o.order+3))['faces']
        p=src.base[i,0];T=tgt.base[:,0];dist,w=triangle_sites(p,T,triangles)
        ids=np.argsort(dist)[:16];ids=ids[dist[ids]<dist.min()+clearance/2]
        for j in ids:
            if dist[j]<=1e-13:continue
            verts=triangles[j];weights=w[j];axis=(p-weights@T[verts])/dist[j]
            deriv=sample_row(src,basis,[i],0,axis[None])
            for k,wa in zip(verts,weights,strict=True):
                if wa:deriv-=wa*sample_row(tgt,basis,[int(k)],0,axis[None])
            rows.append(.30*dD-deriv)
            res.append(max(.30*D+clearance-dist[j],0.))
            events.append(dict(beta=beta,source_phase=src.beta,source=int(i),face=list(map(int,verts)),
                weights=weights.tolist(),distance=float(dist[j]),diameter=D,diameter_pair=list(di),
                target_phase=tgt.beta,grid=o.id))
    return (sp.vstack(rows,format='csr') if rows else sp.csr_matrix((0,3*basis.size)),np.array(res),events)


def repair_directions(S,grids,diffs,geometry,basis,lev):
    JJ=[log_model(d) for d in diffs];J=sp.vstack([j for j,_ in JJ]);v=np.concatenate([w for _,w in JJ])
    P,rp,contact=contact_model(S,grids,basis,lev['pairs_per_sign'],lev['contact_band'])
    H,rh,hold=hold_model(S,grids,basis,geometry)
    kc=[];rc=[]
    for m,g in zip(diffs,geometry,strict=True):
        zero=Phase(S,m.grid,0.);D,di=diameter_pair(zero.base[:,0])
        edge=(zero.base[di[0],0]-zero.base[di[1],0])/D
        dD=sample_row(zero,basis,[di[0]],0,edge[None])-sample_row(zero,basis,[di[1]],0,edge[None])
        tau=.03*D
        for k in range(2):
            q=tau*m.curv[:,k];take=abs(q)>.82
            if take.any():
                kc.append(tau*m.curv_row(k)[take]+sp.csr_matrix((.03*m.curv[take,k])[:,None])@dD)
                rc.append(np.sign(q[take])*np.maximum(abs(q[take])-.94,0.))
    K=sp.vstack(kc) if kc else sp.csr_matrix((0,3*basis.size))
    rk=np.concatenate(rc) if rc else np.empty(0)
    B=sp.vstack([d.physical_bending() for d in diffs]);B=sp.block_diag((B,)*3,format='csr')
    result=[];systems=[]
    # Scale by block length. Physical rows compete with the entire Gram system even
    # when just one pair of triangles realizes the registered displacement.
    scale=lambda n:1./np.sqrt(max(1,n))
    for wj,wk,wp,wh,wb in lev['repair_weights']:
        factors=[w*scale(a.shape[0]) for w,a in zip((wj,wk,wp,wh,wb),(J,K,P,H,B))]
        A=sp.vstack([w*a for w,a in zip(factors,(J,K,P,H,B))],format='csr')
        rhs=-np.concatenate([w*e for w,e in zip(factors,(v,rk,rp,rh,np.zeros(B.shape[0])))])
        col=1./np.maximum(np.sqrt(np.asarray(A.multiply(A).sum(axis=0)).ravel()),lev['column_floor'])
        z=lsmr(A.multiply(col).tocsr(),rhs,atol=lev['linear_tol'],btol=lev['linear_tol'],
               damp=lev['ridge'],maxiter=lev['lsmr_steps'])
        co=(col*z[0]).reshape(3,basis.size).T
        if not np.isfinite(co).all():raise ValueError('nonfinite physical restoration direction')
        co*=min(1.,lev['displacement']/max(1e-16,np.max(np.linalg.norm(co,axis=1))))
        systems.append(dict(weights=[wj,wk,wp,wh,wb],shape=list(A.shape),iterations=z[2],residual=float(z[3])))
        result.append(co)
    return result,dict(operators=systems,contacts=contact,separation=hold)


def hold_fd(S,grids,basis,geometry,seed,eps):
    from r935_whole_core_sparse_cartesian_spline_differential import Surface
    rows,_,events=hold_model(S,grids,basis,geometry)
    if not len(events):return 0.
    c=np.random.default_rng(seed).normal(size=(basis.size,3));c/=np.linalg.norm(c)
    reads=[]
    for sign in (1,-1):
        shell=Surface(S,basis,sign*eps*c);by_phase={};out=[]
        for e in events:
            n=next(k for k,g in enumerate(grids) if g.observer.id==e['grid'])
            def values(beta):
                key=(n,beta)
                if key not in by_phase:by_phase[key]=Phase(shell,grids[n],beta).base[:,0]
                return by_phase[key]
            i,j=e['diameter_pair'];ref=values(0.);p=values(e['source_phase'])[e['source']]
            f=values(e['target_phase'])[e['face']]
            out.append(.30*np.linalg.norm(ref[i]-ref[j])-np.linalg.norm(p-np.array(e['weights'])@f))
        reads.append(np.array(out))
    fd=(reads[0]-reads[1])/(2*eps)
    return float(np.linalg.norm(fd-rows@c.T.ravel())/max(1.,np.linalg.norm(fd)))
