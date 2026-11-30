"""Linearized joint spectral constraints for the fixed R937 material and two-sided rolling spheres."""
from dataclasses import dataclass
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import pullback
from r937_alternate_genuine_two_dimensional_registration_and_cartesian_shape_at_the_original_metric import space_jac
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import rows as geometric_rows
from r937_repair_the_verified_ordered_pairs_on_the_actual_twenty_step_shape import pair_data
from r937_finite_normal_radius_descent_and_compensated_signed_pair_checks import sampled_limit,signed_checks


@dataclass
class Bundle:
    value: np.ndarray
    jac: np.ndarray
    name: str
    bound: float



def eigen_rows(grid,S,C,M):
    # Compare both signs on the same generalized physical / fixed-material spectrum.
    t,p=grid.t,grid.p
    T=grid.Y[:,1:3]+grid.columns@S.q
    h=T@T.swapaxes(1,2)
    vals=[]
    for start in range(0,len(t),64):
        sl=slice(start,start+64)
        P=pullback(C,M,t[sl],p[sl],actual=True)
        L=np.linalg.inv(np.linalg.cholesky(P))
        vals.append(np.linalg.eigvalsh(L@h[sl]@L.swapaxes(1,2)))
    vals=np.concatenate(vals)
    ids=set()
    for j,sg in ((0,-1.),(1,1.)):
        ids.update((int(i),j) for i in np.argsort(sg*(vals[:,j]-1))[-56:])
        # Keep distinct active radii and actual angular neighborhoods.
        y=(t-t.min())/max(t.max()-t.min(),1e-16)
        tile=12*np.minimum(11,(y*12).astype(int))+((p%(2*np.pi))*12/(2*np.pi)).astype(int)
        for k in np.unique(tile):
            ii=np.flatnonzero(tile==k)
            ids.add((int(ii[np.argmax(sg*(vals[ii,j]-1))]),j))
    pairs=sorted(ids);indices=np.array([i for i,j in pairs]);branch=np.array([j for i,j in pairs])
    signs=2*branch-1
    group=[]
    for start in range(0,len(indices),48):
        ids=indices[start:start+48];branches=branch[start:start+48];sg=signs[start:start+48]
        PP,dP=pullback(C,M,t[ids],p[ids],True,True)
        dH=space_jac(S,t[ids],p[ids],T[ids])
        # At a multiple eigenvalue these are still valid fixed material tangent cuts.
        lam=[];directions=[]
        for H,G,j in zip(h[ids],PP,branches,strict=True):
            l,V=eigh(H,G)
            lam.append(l[j]);directions.append(V[:,j])
        v=np.asarray(directions);l=np.asarray(lam)
        dot=lambda D:np.einsum('ni,nijk,nj->nk',v,D,v,optimize=True)
        J=sg[:,None]*np.column_stack((-l[:,None]*dot(dP),dot(dH)))
        group.append((sg*(l-1.),J,v,l))
    gap=max(float(np.max(1-vals[:,0])),float(np.max(vals[:,1]-1)))
    V=np.concatenate([g[0] for g in group]);J=np.vstack([g[1] for g in group])
    fixed=dict(ids=indices,sign=signs,v=np.vstack([g[2] for g in group]),lam=np.concatenate([g[3] for g in group]))
    return Bundle(V,J,'fixed_metric',gap),fixed


def directional_metric_check(grid,S,C,M,fixed):
    from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import Chart
    q=C.q.size
    ix=np.unique(np.linspace(0,len(fixed['ids'])-1,35,dtype=int))
    ids=fixed['ids'][ix];v=fixed['v'][ix];sg=fixed['sign'][ix]
    t,p=grid.t[ids],grid.p[ids]
    T=grid.Y[ids,1:3]+grid.columns[ids]@S.q
    P,dP=pullback(C,M,t,p,True,True);dH=space_jac(S,t,p,T)
    take=lambda data:np.einsum('ni,nij...,nj->n...',v,data,v,optimize=True)
    l=take(T@T.swapaxes(1,2))/take(P)
    J=sg[:,None]*np.column_stack((-l[:,None]*take(dP),take(dH)))/take(P)[:,None]
    checks=[]
    for seed in (9372901,9372902):
        d=np.random.default_rng(seed).normal(size=J.shape[1]);d/=np.linalg.norm(d)
        an=J@d;err=[]
        for step in (1.e-6,2.5e-7):
            values=[]
            for z in (-step,step):
                chart=Chart(C.b,C.q+z*d[:q].reshape(C.q.shape))
                U=T+z*(grid.columns[ids]@d[q:].reshape(S.q.shape))
                G=pullback(chart,M,t,p,actual=True)
                values.append(sg*(take(U@U.swapaxes(1,2))/take(G)-1))
            delta=(values[1]-values[0])/(2*step)
            err.append(float(np.linalg.norm(delta-an)/max(1.,np.linalg.norm(an))))
        checks.append(dict(seed=seed,steps=[1.e-6,2.5e-7],errors=err,passes=min(err)<3.e-4 and np.isfinite(err).all()))
    return checks


def actual_contact_rows(S,dense,extra,nchart):
    actual,info=sampled_limit(dense);atoms=list(dict.fromkeys(tuple(v[:4]) for v in [*actual,*extra]))
    ids=[(*v,0.) for v in atoms]
    vals,J=pair_data(S,dense,ids)
    groups=[(n,v,j) for n,v,j in geometric_rows(S,dense) if n!='gram']
    groups.append(('limiting_radius',vals,J))
    ret=[]
    for name,v,j in groups:
        if not (np.isfinite(v).all() and np.isfinite(j).all()):raise ArithmeticError('nonfinite geometric active plane')
        ret.append(Bundle(v,np.pad(j,((0,0),(nchart,0))),name,max(0.,float(v.max()))))
    checks=signed_checks(S,dense,ids,J)
    return ret,checks,info


def proposal(bundle,chart_count,trust_c,trust_s,mode):
    # Each row is an actual upper-bound differential, with an independent baseline
    # for each mesh. One shared slack minimizes the worst relative improvement.
    if mode not in ('geometry','strain','both'):raise ValueError(mode)
    n=bundle[0].jac.shape[1]
    blocks=[];right=[]
    reach_peak=max(x.bound for x in bundle if x.name!='fixed_metric')
    for b in bundle:
        is_metric=b.name=='fixed_metric'
        if mode=='geometry':target=not is_metric
        elif mode=='strain':target=is_metric
        else:target=True
        current=b.bound if is_metric else reach_peak
        # Improving the physical objective near its zero needs tighter units
        # than improving a far-from-zero metric spectrum.
        scale=max(.002,current)
        slack=np.full(len(b.value),-scale if target else 0.)
        room=0. if target else (2.e-5 if is_metric else 2.e-6)
        bound=current if target or is_metric else b.bound
        blocks.append(np.column_stack((b.jac,np.zeros_like(b.jac),slack)))
        right.append(bound+room-b.value)
    eye=np.eye(n);z=np.zeros(n)
    blocks.extend((np.column_stack((eye,-eye,z)),np.column_stack((-eye,-eye,z))))
    right.extend((z,z))
    step=np.r_[np.full(chart_count,trust_c),np.full(n-chart_count,trust_s)]
    weight=1.e-7/np.maximum(step,1.e-20)
    result=linprog(np.r_[z,weight,1.],A_ub=np.vstack(blocks),b_ub=np.concatenate(right),
                   bounds=[(-s,s) for s in step]+[(0.,s) for s in step]+[(-.94,2.)],method='highs')
    report=dict(mode=mode,chart_trust=trust_c,space_trust=trust_s,status=result.message,
                predicted_relative=result.x[-1] if result.success else None)
    return result.x[:n] if result.success else None,report




class PolarSamples:
    def __init__(self,g,S,C,M):
        P=np.concatenate([pullback(C,M,g.t[j:j+64],g.p[j:j+64],actual=True) for j in range(0,len(g.t),64)])
        L=np.linalg.inv(np.linalg.cholesky(P))
        T=g.Y[:,1:3]+g.columns@S.q
        self.B=L@T
        self.J=L@g.columns
        G=self.B@self.B.swapaxes(1,2)
        ev,V=np.linalg.eigh(G)
        if not np.isfinite(ev).all() or ev.min()<=0:raise ArithmeticError('singular centre of the polar shape programme')
        self.U=((V/np.sqrt(ev)[:,None,:])@V.swapaxes(1,2))@self.B
        self.eta=float(np.max(abs(ev-1)))
        self.full_size=S.q.size

    def values(self,s,lower_model):
        X=self.B+self.J@s.reshape(-1,3)
        if lower_model=="polar":
            lower=X@self.U.swapaxes(1,2)
            lower=(lower+lower.swapaxes(1,2))*.5
        elif lower_model=="squared_tangent":
            mixed=X@self.B.swapaxes(1,2)
            lower=mixed+mixed.swapaxes(1,2)-self.B@self.B.swapaxes(1,2)
        else:raise ValueError(lower_model)
        low,v=np.linalg.eigh(lower);upper,w=np.linalg.eigh(X@X.swapaxes(1,2))
        return X,low[:,0],np.sqrt(upper[:,1]),v[:,:,0],w[:,:,1]

    def plane(self,indices,z,world):
        # z^T(delta tangent)world, including all actual Cartesian components.
        basis=np.einsum('ni,nik->nk',z,self.J[indices],optimize=True)
        return (basis[:,:,None]*world[:,None,:]).reshape(len(indices),self.full_size)


def polar_step(grids,physical_rows,directions,goal,geom_room,lower_model,iterations=12):
    # The sought finite space step is directions @ a. All tangent evaluations
    # below are affine in the same coefficients; the material chart stays fixed.
    n=directions.shape[1];a=np.zeros(n);rho=0.;rows=[];right=[]
    for name,value,J,bound in physical_rows:
        if not np.isfinite(J).all() or not np.isfinite(value).all():raise ArithmeticError('nonfinite physical halfspace')
        rows.append(np.column_stack((J@directions,np.zeros(len(value)))))
        right.append(bound+geom_room-value)
    record=[];trials=[];seen=set()
    for it in range(iterations):
        excess=0.;eta=[]
        for g in grids:
            delta=directions@a
            X,lo,hi,lv,hv=g.values(delta,lower_model)
            z0=g.eta;z1=max(0.,z0*(1-goal))
            a0=np.sqrt(max(0.,1-z0));a1=np.sqrt(max(0.,1-z1))
            if lower_model=="squared_tangent":a0=max(0.,1-z0);a1=max(0.,1-z1)
            b0=np.sqrt(1+z0);b1=np.sqrt(1+z1)
            # The polar lower support is sufficient at every point even when the
            # new tangent plane rotates out of its original two-dimensional span.
            lf=a0+rho*(a1-a0)-lo;hf=hi-(b0+rho*(b1-b0))
            excess=max(excess,float(max(lf.max(),hf.max())))
            eta.append(float(np.max(abs(np.linalg.eigvalsh(X@X.swapaxes(1,2))-1))))
            for sign,score,vector in ((-1,lf,lv),(1,hf,hv)):
                ids=np.argsort(score)[-30:][::-1]
                if it:ids=ids[score[ids]>2.e-9]
                if not len(ids):continue
                z=vector[ids]
                if sign<0:
                    if lower_model=="polar":
                        world=np.einsum('ni,nij->nj',z,g.U[ids])
                        J=-g.plane(ids,z,world)
                        value=-np.einsum('ni,nij,nj->n',z,g.B[ids],world)
                    else:
                        world=np.einsum('ni,nij->nj',z,g.B[ids])
                        J=-2*g.plane(ids,z,world)
                        value=-np.einsum('ni,ni->n',world,world)
                    rows.append(np.column_stack((J@directions,np.full(len(ids),a1-a0))))
                    right.append(-a0-value)
                else:
                    world=np.einsum('ni,nij->nj',z,X[ids])
                    world/=np.linalg.norm(world,axis=1)[:,None]
                    J=g.plane(ids,z,world)
                    value=np.einsum('ni,nij,nj->n',z,g.B[ids],world)
                    rows.append(np.column_stack((J@directions,np.full(len(ids),b0-b1))))
                    right.append(b0-value)
        info=dict(iteration=it,requested_fraction=float(rho),worst_cone_margin_violation=excess,full_true_eta=eta)
        record.append(info)
        if it and np.any(a):
            key=a.tobytes()
            if key not in seen:
                seen.add(key);trials.append((excess,rho,a.copy()))
            if excess<=2.e-8:break
        B=np.vstack(rows);b=np.concatenate(right)
        # A small L1 tie-break avoids arbitrary coordinates on a flat LP face.
        eye=np.eye(n);zero=np.zeros(n)
        B=np.vstack((np.column_stack((B[:,:-1],np.zeros((len(B),n)),B[:,-1])),
                     np.column_stack((eye,-eye,zero)),np.column_stack((-eye,-eye,zero))))
        b=np.r_[b,zero,zero]
        lp=linprog(np.r_[zero,np.full(n,1.e-7),-1.],A_ub=B,b_ub=b,
                   bounds=[(-1.,1.)]*n+[(0.,1.)]*n+[(0.,1.)],method='highs')
        info['solver']=lp.message
        if not lp.success:break
        a=lp.x[:n];rho=lp.x[-1]
    # Relaxed candidates still undergo the true three-Gram and hard physical replay.
    trials.sort(key=lambda x:(x[0]>2.e-8,x[0],-x[1]))
    return [(directions@v,dict(cone_grid_violation=float(e),requested_fraction=float(r))) for e,r,v in trials[:3]],record
