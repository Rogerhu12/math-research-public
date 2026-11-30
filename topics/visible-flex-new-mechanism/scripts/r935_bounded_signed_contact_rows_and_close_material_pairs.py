"""Bounded-denominator signed ball residuals preserve both signs even for close and coincident vertices."""
import numpy as np
from scipy import sparse as sp
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,closest_signed,diameter_pair
from r935_full_log_metric_and_ordered_contact_spline_derivatives import sample_row
from r935_whole_core_sparse_cartesian_spline_differential import Surface

C=.16


def label(phase,i):
    iy,ip=int(phase.iy[i]),int(phase.ip[i])
    return dict(vertex=int(i),iy=iy,ip=ip,reflection=int(phase.sign[i]),beta=float(phase.beta),
        material=[float(phase.y[iy]),float(phase.p[ip])] if iy>=0 else None,
        position=phase.base[i,0].tolist())


def contact_model(S,grids,basis,limit,cutoff):
    rows=[];res=[];details=[]
    for gr in grids:
        zero=Phase(S,gr,0.);D,di=diameter_pair(zero.base[:,0]);tau=.03*D
        dia=(zero.base[di[0],0]-zero.base[di[1],0])/D
        dD=sample_row(zero,basis,[di[0]],0,dia[None])-sample_row(zero,basis,[di[1]],0,dia[None])
        for beta in gr.phases:
            phase=zero if beta==0. else Phase(S,gr,beta);Y=phase.base
            tangent=Y[:,1:3];N=np.cross(tangent[:,0],tangent[:,1])
            area=np.linalg.norm(N,axis=1)
            if not np.isfinite(area).all() or np.min(area)<=0:raise ValueError('nonregular surface jet')
            N/=area[:,None];ids=np.arange(len(Y))
            for sign,targets,_ in closest_signed(Y,D):
                delta=Y[targets,0]-Y[ids,0];dd=np.sum(delta*delta,axis=1);nd=np.sum(N*delta,axis=1)
                denom=dd+C*tau*tau;r=(2*sign*tau*nd-dd)/denom
                # Rank by actual proximity to the requested sphere, with an interior
                # buffer proportional to separation. An identical location receives no artificial gap target.
                intended=r+.12*dd/denom;active=np.flatnonzero((r>cutoff)&(intended>0.))
                if len(active)>limit:active=active[np.argsort(intended[active])[-limit:]]
                near=np.flatnonzero(dd<=1.e-26)
                det=dict(beta=beta,sign=sign,grid=gr.observer.id,diameter=D,diameter_pair=list(di),
                    sources=active.tolist(),targets=targets[active].tolist(),signed_normalized=r[active].tolist(),
                    minimum_squared_distance=float(dd.min()),close_count=len(near),exact_count=int(np.sum(dd==0)),
                    close_labels=[(label(phase,i),label(phase,targets[i]),float(dd[i])) for i in near[:6]])
                details.append(det)
                if not len(active):continue
                i=active;j=targets[i];z=delta[i];t=tangent[i];n=N[i];q=denom[i];u=r[i]
                cov=np.linalg.solve(t@t.swapaxes(1,2),t@z[:,:,None])[:,:,0]
                grad=(2*sign*tau*n-2*(1+u)[:,None]*z)/q[:,None]
                row=sample_row(phase,basis,j,0,grad)-sample_row(phase,basis,i,0,grad)
                for k in range(2):row+=sample_row(phase,basis,i,k+1,-(2*sign*tau*cov[:,k]/q)[:,None]*n)
                row+=sp.csr_matrix((.06*(sign*nd[i]-u*C*tau)/q)[:,None])@dD
                rows.append(row);res.append(np.maximum(intended[i],0.))
    return (sp.vstack(rows,format='csr') if rows else sp.csr_matrix((0,3*basis.size)),
            np.concatenate(res) if res else np.empty(0),details)


def check_contacts(S,grids,basis,limit,cutoff,seed,eps):
    J,_,events=contact_model(S,grids,basis,limit,cutoff);d=np.random.default_rng(seed).normal(size=(basis.size,3))
    d/=np.linalg.norm(d);reads=[];switch=0.
    for sign in (1.,-1.):
        Z=Surface(S,basis,sign*eps*d);data=[];cache={}
        for event in events:
            if not event['sources']:continue
            nr=next(i for i,g in enumerate(grids) if g.observer.id==event['grid'])
            def cloud(beta):
                if (nr,beta) not in cache:cache[(nr,beta)]=Phase(Z,grids[nr],beta)
                return cache[(nr,beta)].base
            x=cloud(0.);a,b=event['diameter_pair'];D=np.linalg.norm(x[a,0]-x[b,0]);tau=.03*D
            switch=max(switch,diameter_pair(x[:,0])[0]-D)
            P=cloud(event['beta']);i,j=event['sources'],event['targets']
            n=np.cross(P[i,1],P[i,2]);n/=np.linalg.norm(n,axis=1)[:,None]
            z=P[j,0]-P[i,0];dd=np.sum(z*z,axis=1)
            data.extend((2*event['sign']*tau*np.sum(z*n,axis=1)-dd)/(dd+C*tau*tau))
        reads.append(np.array(data))
    fd=(reads[0]-reads[1])/(2*eps);true=J@d.T.ravel()
    return dict(rows=len(fd),relative=float(np.linalg.norm(fd-true)/max(1.,np.linalg.norm(fd))),
                largest_diameter_switch=switch,near_pair_records=[e for e in events if e['close_count']])


from r935_full_log_metric_and_ordered_contact_spline_derivatives import log_model
from r935_actual_whole_image_witness_and_signed_restoration_columns import hold_model
from scipy.sparse.linalg import lsmr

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

