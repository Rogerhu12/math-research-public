"""Relative log-strain, full physical spline columns and active signed contact on one fixed material."""
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import lsmr
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,closest_signed,diameter_pair
from r935_whole_core_sparse_cartesian_spline_differential import scaled,component_columns
from r935_whole_shell_search_on_the_bounded_flat_return_material import invariants
from r935_public_all_coefficients_periodic_spatial_solve import finite_report


def spectra(C):
    lam=np.linalg.eigvalsh(C)
    if not np.isfinite(lam).all() or np.min(lam)<=0.:raise ValueError('nonpositive normalized physical first form')
    return np.log(lam)


def log_report(grid,C):
    z=spectra(C);a=abs(z);i,j=np.unravel_index(a.argmax(),a.shape)
    w=(grid.radial_weights[:,None]*grid.angular_weights[None,:]).ravel()
    w=w/w.sum();p6=float((w@(np.sum(a**6,axis=1)/2))**(1/6))
    p2=float(np.sqrt(w@(np.sum(a*a,axis=1)/2)))
    return dict(max_log=float(a[i,j]),log_p6=p6,log_rms=p2,objective=p6+.35*p2,
                y=float(grid.y[i]),phi=float(grid.p[i]),log_eigenvalues=z[i].tolist())


def quality(grids,diffs=None,direction=None):
    return [log_report(g,g.B@g.B.swapaxes(1,2) if diffs is None else d.gram(direction))
            for g,d in zip(grids,[None]*len(grids) if diffs is None else diffs,strict=True)]


def better(a,la,b,lb):
    peak=lambda z:max(v['eta'] for v in z)
    log=lambda z:max(v['objective'] for v in z)
    return (peak(a)<=peak(b)+min(.00001,max(1.e-11,.001*peak(b))) and
            log(la)<log(lb)-2e-8*max(1.e-3,log(lb))) or (
            peak(a)<peak(b)-2e-7*max(.001,peak(b)) and log(la)<=log(lb)*(1+1e-6))


def log_model(d):
    B=d.grid.B;C=B@B.swapaxes(1,2)
    l,E=np.linalg.eigh(C)
    if l.min()<=0:raise ValueError('logarithm outside the positive cone')
    u,v=(E.swapaxes(1,2)@B).transpose(1,0,2);la,lb=l.T
    x,y=d.units
    p=scaled(x,E[:,0,0])+scaled(y,E[:,1,0]);q=scaled(x,E[:,0,1])+scaled(y,E[:,1,1])
    gap=(lb-la)/la
    c=np.divide(np.log1p(gap),gap,out=np.ones_like(gap),where=gap!=0.)/la
    A=component_columns((p,),(2*u/la[:,None],))
    H=component_columns((p,q),(np.sqrt(2.)*c[:,None]*v,np.sqrt(2.)*c[:,None]*u))
    G=component_columns((q,),(2*v/lb[:,None],))
    z=np.log(l)
    mag=np.max(abs(z),axis=1);w=(d.grid.radial_weights[:,None]*d.grid.angular_weights[None,:]).ravel()
    w=np.sqrt(np.maximum(w*len(w),1e-6))*(1.+3.*(mag/max(mag.max(),1.e-9))**2)
    return sp.vstack([scaled(A,w),scaled(H,w),scaled(G,w)],format='csr'),np.r_[w*z[:,0],np.zeros(len(w)),w*z[:,1]]


def sample_row(phase,basis,ids,slot,world_weight):
    ids=np.asarray(ids,int);w=np.asarray(world_weight,float).copy()
    move=phase.iy[ids]>=0
    w[:,2]*=phase.sign[ids]
    c,s=np.cos(phase.beta),np.sin(phase.beta);vx,vy=w[:,0].copy(),w[:,1].copy()
    w[:,0]=c*vx-s*vy;w[:,1]=s*vx+c*vy
    if not np.any(move):return sp.csr_matrix((len(ids),3*basis.size))
    y=phase.y[phase.iy[ids[move]]];p=phase.p[phase.ip[ids[move]]]+phase.beta
    mat=basis.matrices(y,p)[slot]
    row=component_columns((mat,),(w[move],))
    lift=sp.csr_matrix((np.ones(int(move.sum())),(np.nonzero(move)[0],np.arange(int(move.sum())))),
                       shape=(len(ids),int(move.sum())))
    return lift@row


def contact_model(S,grids,basis,limit,cutoff):
    rows=[];res=[];details=[]
    for gr in grids:
        zero=Phase(S,gr,0.);D,di=diameter_pair(zero.base[:,0])
        dia=(zero.base[di[0],0]-zero.base[di[1],0])/D;tau=.03*D
        diam=(sample_row(zero,basis,[di[0]],0,dia[None])-sample_row(zero,basis,[di[1]],0,dia[None]))
        for beta in gr.phases:
            phase=zero if beta==0 else Phase(S,gr,beta);Y=phase.base
            for sign,targets,_ in closest_signed(Y,D):
                ids=np.arange(len(Y));delta=Y[targets,0]-Y[ids,0]
                tang=Y[:,1:3];N=np.cross(tang[:,0],tang[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
                dd=np.sum(delta*delta,axis=1)
                if np.any(dd<=1.e-26):
                    raise ValueError('distinct assembled vertices coincide in the signed contact model')
                nd=np.sum(N*delta,axis=1);margin=2*sign*tau*nd/dd-1.
                active=np.flatnonzero(margin>cutoff)
                if not len(active):continue
                if len(active)>limit:active=active[np.argsort(margin[active])[-limit:]]
                i=active;j=targets[i];z=delta[i];t=tang[i];n=N[i];qq=dd[i];r=margin[i]
                coeff=np.linalg.solve(t@t.swapaxes(1,2),(t@z[:,:,None]))[:,:,0]
                g=2*sign*tau*n/qq[:,None]-2*(r+1)[:,None]*z/qq[:,None]
                row=sample_row(phase,basis,j,0,g)-sample_row(phase,basis,i,0,g)
                for k in range(2):
                    row+=sample_row(phase,basis,i,k+1,-(2*sign*tau*coeff[:,k]/qq)[:,None]*n)
                row+=sp.csr_matrix((2*sign*.03*nd[i]/qq)[:,None])@diam
                rows.append(row);res.append(np.maximum(r+.12,0.))
                details.append(dict(beta=beta,sign=sign,grid=gr.observer.id,diameter=D,diameter_pair=list(di),
                    sources=i.tolist(),targets=j.tolist(),signed_normalized=r.tolist()))
    if not rows:return sp.csr_matrix((0,3*basis.size)),np.empty(0),details
    return sp.vstack(rows,format='csr'),np.concatenate(res),details


def proposals(S,diffs,basis,limit,lev):
    grids=[d.grid for d in diffs]
    sys=[log_model(d) for d in diffs];J=sp.vstack([k for k,_ in sys],format='csr')
    z=np.concatenate([q for _,q in sys]);bend=sp.vstack([d.physical_bending() for d in diffs],format='csr')
    bend=sp.block_diag((bend,)*3,format='csr');kl=[];kv=[]
    for d in diffs:
        for k in range(2):
            near=abs(d.curv[:,k])>lev['curvature_warning']*limit
            if near.any():
                v=d.curv[near,k]/limit
                kl.append(d.curv_row(k)[near]/limit)
                kv.append(np.sign(v)*np.maximum(abs(v)-lev['curvature_target'],0))
    K=sp.vstack(kl) if kl else sp.csr_matrix((0,J.shape[1]));wK=np.concatenate(kv) if kv else np.empty(0)
    P,wP,events=contact_model(S,grids,basis,lev['pairs_per_sign'],lev['contact_band'])
    sys=[];candidates=[]
    for b,k,p in lev['physical_weights']:
        A=sp.vstack((J,b*bend,k*K,p*P),format='csr')
        rhs=-np.r_[z,np.zeros(bend.shape[0]),k*wK,p*wP]
        sc=1./np.maximum(np.sqrt(np.asarray(A.multiply(A).sum(axis=0)).ravel()),lev['column_floor'])
        out=lsmr(A.multiply(sc).tocsr(),rhs,damp=lev['ridge'],atol=lev['linear_tol'],
                 btol=lev['linear_tol'],maxiter=lev['lsmr_steps'])
        d=(sc*out[0]).reshape(3,basis.size).T
        if not np.isfinite(d).all():raise ArithmeticError('nonfinite contact-dependent log-metric increment')
        d*=min(1.,lev['displacement']/max(1.e-50,np.linalg.norm(d,axis=1).max()))
        sys.append(dict(weights=[b,k,p],shape=list(A.shape),iterations=out[2],residual=float(out[3])))
        for a in lev['fractions']:
            q=a*d;L=quality(grids,diffs,q);ordinary=[finite_report(e,q) for e in diffs]
            candidates.append((max(x['objective'] for x in L),q,ordinary,L,dict(fraction=a,weights=[b,k,p])))
    return sys,events,candidates


def check_log(grids,diffs,basis,S,seeds,eps):
    from r935_whole_core_sparse_cartesian_spline_differential import Surface
    from r935_true_point_polar_correction_and_full_step_gram_bounds import Grid
    numbers=[]
    for seed in seeds:
        d=np.random.default_rng(seed).normal(size=(basis.size,3));d/=np.linalg.norm(d)
        for g,df in zip(grids,diffs,strict=True):
            C=g.B@g.B.swapaxes(1,2);l,E=np.linalg.eigh(C);mag=abs(np.log(l)).max(axis=1)
            w=(g.radial_weights[:,None]*g.angular_weights[None,:]).ravel()
            w=np.sqrt(np.maximum(w*len(w),1.e-6))*(1.+3.*(mag/max(mag.max(),1.e-9))**2)
            reads=[]
            for sign in (1,-1):
                v=Grid(Surface(S,basis,sign*eps*d),g.observer,g.phases)
                t,U=np.linalg.eigh(v.B@v.B.swapaxes(1,2))
                Q=E.swapaxes(1,2)@U
                Z=(Q*np.log(t)[:,None,:])@Q.swapaxes(1,2)
                reads.append(np.r_[w*Z[:,0,0],np.sqrt(2.)*w*Z[:,0,1],w*Z[:,1,1]])
            fd=(reads[0]-reads[1])/(2*eps);J,_=log_model(df);direct=J@d.T.ravel()
            numbers.append(float(np.linalg.norm(fd-direct)/max(1.,np.linalg.norm(fd))))
    return numbers


def check_contacts(S,grids,basis,limit,cutoff,seed,eps):
    from r935_whole_core_sparse_cartesian_spline_differential import Surface
    J,_,events=contact_model(S,grids,basis,limit,cutoff)
    if not J.shape[0]:return dict(rows=0,relative=0.,largest_diameter_switch=0.)
    d=np.random.default_rng(seed).normal(size=(basis.size,3));d/=np.linalg.norm(d)
    read=[];switch=0.
    for sign in (1.,-1.):
        T=Surface(S,basis,sign*eps*d);rows=[]
        pos=0
        for g in grids:
            Z=Phase(T,g,0.);actual_D=diameter_pair(Z.base[:,0])[0]
            for beta in g.phases:
                P=Z if beta==0. else Phase(T,g,beta)
                for sg in (-1,1):
                    if pos==len(events):continue
                    e=events[pos]
                    if e['grid']!=g.observer.id or e['beta']!=beta or e['sign']!=sg:continue
                    pos+=1;i,j=e['sources'],e['targets'];a,b=e['diameter_pair']
                    t=P.base[i,1:3];n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
                    diff=P.base[j,0]-P.base[i,0];dia=np.linalg.norm(Z.base[a,0]-Z.base[b,0])
                    switch=max(switch,float(actual_D-dia))
                    rows.extend(2*sg*.03*dia*np.sum(n*diff,axis=1)/np.sum(diff*diff,axis=1)-1)
        if pos!=len(events):raise ValueError('contact derivative check missed an observed physical pair')
        read.append(np.array(rows))
    fd=(read[0]-read[1])/(2*eps);direct=J@d.T.ravel()
    return dict(rows=len(fd),relative=float(np.linalg.norm(fd-direct)/max(1.,np.linalg.norm(fd))),
                largest_diameter_switch=switch)
