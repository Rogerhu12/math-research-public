"""Ordered material-angle chords and sparse minimax rows for a finite spatial update."""
import math

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import r938_mix_a_true_spatial_donor_into_a_convex_cartesian_control_net as donor_core

cart=donor_core.cart
dot=cart.dot


def angle(a,b):
    return np.abs(np.arctan2(np.sin(a-b),np.cos(a-b)))


def chord_tests(X,t,u,s,r,opt):
    """Select far and near chords between the same two latitudes. All original angles are horizontal."""
    ng=opt['angle_bins'];unit=np.pi/ng
    times=np.unique(t);pick=[int(np.argmin(abs(times-z))) for z in opt['witness_latitudes']]
    ids=sorted(set(pick));sets=[]
    for i in ids:
        p=np.flatnonzero(s==i)
        desired=np.arange(opt['witness_angles'])*2*np.pi/opt['witness_angles']
        sets.append(np.unique(p[np.argmin(angle(u[p,None],desired[None,:]),axis=0)]))
    pool=[]
    for ii,I in enumerate(sets):
        for jj in range(ii,len(sets)):
            J=sets[jj];a,b=np.meshgrid(I,J,indexing='ij');a=a.ravel();b=b.ravel()
            dist=np.linalg.norm(X[a]-X[b],axis=-1);delta=angle(u[a],u[b])
            # Directed rounding of the search bins is conservative. The exact two
            # observed angles are tested again below, independently of the bins.
            fc=np.minimum(ng,np.ceil(delta/unit).astype(int))
            nc=np.maximum(0,np.floor(delta/unit).astype(int))
            best=None
            for k in range(ng+1):
                ni=np.flatnonzero((nc>=k)&(dist>opt['near_min'])&(dist<2*r*opt['near_fraction']))
                fi=np.flatnonzero(fc<=k)
                if not len(ni) or not len(fi):continue
                ia=ni[np.argmin(dist[ni])];ib=fi[np.argmax(dist[fi])]
                dn,df=dist[ia],dist[ib]
                if delta[ib]>delta[ia] or df<opt['far_min']:continue
                f=2*r*np.arcsin(dn/(2*r));ratio=df/f
                if best is None or ratio>best[0]:
                    best=(float(ratio),[int(a[ib]),int(b[ib]),int(a[ia]),int(b[ia])])
            if best is not None:pool.append(best)
    return sorted(pool,reverse=True)[:opt['witness_count']]


def metric_gradient(J,i,v):
    tangent=v[:,0,None]*J[1,i]+v[:,1,None]*J[2,i]
    g=np.zeros((len(i),6,3))
    g[:,1]=2*v[:,0,None]*tangent;g[:,2]=2*v[:,1,None]*tangent
    return g


def epigraph(d,m,clock,extras,n):
    if clock is None:clock=sparse.csr_matrix((m,n))
    return sparse.hstack([d,clock,sparse.csr_matrix(extras)],format='csr')


def shared_clock(E,F,G,old):
    p=np.sqrt(G.mean());e,a,b=old.common_ring(E,F/p,G/(p*p))
    return max(0.,e),a,p*p*b


def solve(J,rows,station,t,u,y,opt,global_v,model,old,priority):
    n=rows.model.n;ns=station.max()+1;nclock=2*ns
    N,area,G,ev,directions=cart.shape(J)
    ref=[max(1.,model.radius*global_v['k'][0]),global_v['common'][0],np.log1p(global_v['phase'][0])]
    free=opt['upper_reward'];M=[];h=[];w=chord_tests(J[0],t,u,station,model.radius,opt)
    def add(D,base,goal,kind,sp=None):
        base=np.atleast_1d(base);m=len(base)
        extra=np.zeros((m,3))
        if kind is not None:extra[:,kind]=max(ref[kind]-(1. if kind==0 else 0.),1e-12)
        M.append(epigraph(D,m,sp,extra,nclock));h.extend(np.broadcast_to(goal,(m,))-base)
    for grad,val,kind in cart.shape_rows(J,model):
        if kind=='curvature':
            ids=np.flatnonzero(val>max(.62,ref[0]*(1-free)-.12))
            if ids.size:add(rows.jac(grad[ids],ids),val[ids],ref[0],0)
        else:
            ids=np.flatnonzero(val>-.13)
            if ids.size:add(rows.jac(grad[ids],ids),val[ids],-.012,None)
    shared=[];phase=[]
    for i in range(ns):
        ids=np.flatnonzero(station==i);gg=G[ids]
        e,f,g=gg[:,0,0],gg[:,0,1],gg[:,1,1]
        err,h0,h1=shared_clock(e,f,g,old)
        H=np.array([h0,h1])
        K=gg/np.sqrt(H[None,:,None]*H[None,None,:]);val,vec=np.linalg.eigh(K)
        for b,sgn in [(0,-1.),(1,1.)]:
            vv=val[:,b]
            p=np.flatnonzero(sgn*(vv-1)>ref[1]*(1-free)-.06)
            if not len(p):continue
            v=vec[p,:,b]/np.sqrt(H);ind=ids[p]
            grad=metric_gradient(J,ind,v)*sgn
            c=-sgn*vv[p,None]*v**2*H
            loc=np.repeat(np.arange(len(p)),2);cols=np.tile([i,ns+i],len(p))
            E=sparse.csr_matrix((c.ravel(),(loc,cols)),shape=(len(p),nclock))
            shared.append((ind,grad,sgn*(vv[p]-1.),E))
        # All pairs are scanned before retaining active rays. Equal labels can
        # come from separate layouts at the same physical t.
        det=e*g-f*f
        tr=(g[:,None]*e+e[:,None]*g-2*f[:,None]*f)/det[:,None]
        lam=.5*(tr+np.sqrt(np.maximum(0.,tr*tr-4*det[None,:]/det[:,None])))
        ll=np.log(lam);kk=np.argsort(ll.ravel())[::-1][:opt['phase_per_ring']]
        for k in kk:
            j,k0=np.unravel_index(k,ll.shape)
            if j==k0 or ll[j,k0]<=max(.015,ref[2]*(1-free)-.08):continue
            C=np.linalg.inv(np.linalg.cholesky(gg[j]))
            V,P=np.linalg.eigh(C@gg[k0]@C.T);v=C.T@P[:,-1]
            phase.append((ids[j],ids[k0],v,V[-1]))
    if shared:
        inds,grads,val,aux=zip(*shared,strict=True)
        I=np.concatenate(inds)
        add(rows.jac(np.concatenate(grads),I),np.concatenate(val),ref[1],1,sparse.vstack(aux))
    if phase:
        j,k,v,L=zip(*phase,strict=True);j,k,v,L=map(np.asarray,(j,k,v,L))
        a=rows.jac(metric_gradient(J,j,v),j);b=rows.jac(metric_gradient(J,k,v)/L[:,None,None],k)
        add(b-a,np.log(L),ref[2],2)
    # Linear componentwise trust on the actual changed tangents and on each
    # physical position. The spherical constraint below is checked separately.
    idx=np.arange(0,len(t),opt['trust_stride'])
    for k,budget in enumerate(opt['jet_limits']):
        if budget<=0:continue
        for ax in range(3):
            grad=np.zeros((len(idx),6,3));grad[:,k,ax]=1.
            A=rows.jac(grad,idx)
            add(A,np.zeros(len(idx)),budget,None);add(-A,np.zeros(len(idx)),budget,None)
    pre=sparse.vstack(M).tocsr();rhs=list(h)
    # Bounds are for the centered model increment (db+da*C, da). The absolute
    # scalar perspective bounds are kept on every coefficient.
    scal=y[rows.model.nb:]
    bounds=[(-opt['coordinate_step'],opt['coordinate_step'])]*rows.model.nb
    bounds+=[(max(-a,-opt['donor_step']),min(1-a,opt['donor_step'])) for a in scal]
    bounds+=[(-.22,.22)]*nclock+[(0.,free)]*3
    costs=np.r_[np.zeros(n+nclock),-np.asarray(priority)]
    X=J[0];rr=model.radius;q=opt['witness_ratio'];cutrows=[];cutrhs=[]
    def support_row(index,unitvec):
        z=np.array([index],int);grad=np.zeros((1,6,3));grad[0,0]=unitvec
        return rows.jac(grad,z)
    refs=[]
    for rat,(f1,f2,n1,n2) in w:
        far=X[f1]-X[f2];near=X[n1]-X[n2];dn=np.linalg.norm(near)
        slope=(near/dn)/np.sqrt(1-(dn/(2*rr))**2)
        F=2*rr*np.arcsin(dn/(2*rr))
        row=support_row(n1,slope)-support_row(n2,slope)
        slack=max(0.,np.linalg.norm(far)-q*F)
        refs.append((f1,f2,n1,n2,row,F,slope,slack))
    def pad(row):return sparse.hstack((row,sparse.csr_matrix((row.shape[0],nclock+3))),format='csr')
    def cut(f1,f2,unit):
        return support_row(f1,unit)-support_row(f2,unit)
    def add_cut(row,upper):
        cutrows.append(pad(row));cutrhs.append(float(upper))
    for f1,f2,n1,n2,row,F,_,slack in refs:
        vec=X[f1]-X[f2];unit=vec/np.linalg.norm(vec)
        add_cut(cut(f1,f2,unit)-q*row,q*F+slack-np.dot(unit,vec))
    records=[];best=None
    for it in range(opt['cone_cuts']):
        A=sparse.vstack([pre,*cutrows],format='csr') if cutrows else pre
        sol=linprog(costs,A_ub=A,b_ub=np.r_[rhs,cutrhs],bounds=bounds,method='highs')
        if not sol.success:
            records.append(dict(status=int(sol.status),message=sol.message));break
        # Select a small physical coefficient change while keeping 94% of the
        # best weighted reward. This avoids arbitrary null-space oscillation.
        nvar=len(costs);I=sparse.eye(n,format='csr')
        selector=sparse.hstack((I,sparse.csr_matrix((n,nvar-n))),format='csr')
        ext=sparse.vstack([sparse.hstack((A,sparse.csr_matrix((A.shape[0],n)))),
            sparse.hstack((sparse.csr_matrix(costs[None,:]),sparse.csr_matrix((1,n)))),
            sparse.hstack((selector,-I)),sparse.hstack((-selector,-I))],format='csr')
        penalties=np.r_[np.ones(rows.model.nb),np.full(rows.model.ns,.12)]
        close=linprog(np.r_[np.zeros(nvar),penalties],A_ub=ext,
             b_ub=np.r_[rhs,cutrhs,.94*sol.fun+1e-9,np.zeros(2*n)],
             bounds=[*bounds,*([(0.,None)]*n)],method='highs')
        proposal=close.x[:nvar] if close.success else sol.x
        x=proposal[:n];dJ=rows.action(x);Y=X+dJ[0]
        b,alpha=rows.model.coefficients(y+rows.model.increment(x))
        length=np.linalg.norm(b,axis=-1);vg=length-(1-alpha)*model.R
        # Finite cutting planes for the perspective balls. Coefficient indexing
        # uses the same reflection fold as full position evaluation.
        for id in np.argsort(vg.ravel())[::-1][:32]:
            i,j=np.unravel_index(id,alpha.shape)
            if vg[i,j]<=3e-9:break
            unit=b[i,j]/length[i,j];og,oa=rows.model.coefficients(y)
            col={rows.model.nb+id:model.R-unit@rows.model.C[i,j]};off=0
            for axis,ids in enumerate(model.active):
                loc=np.flatnonzero(ids==j)
                if len(loc):col[off+i*len(ids)+loc[0]]=unit[axis]
                off+=model.sizes[axis]
            rrow=sparse.csr_matrix(([col[k] for k in col],([0]*len(col),list(col))),shape=(1,n))
            add_cut(rrow,(1-oa[i,j])*model.R-unit@og[i,j])
        worst=0.
        for f1,f2,n1,n2,row,F,slope,slack in refs:
            far=Y[f1]-Y[f2];near=Y[n1]-Y[n2]
            df,dn=np.linalg.norm(far),np.linalg.norm(near)
            rhsf=q*(F+slope@(near-X[n1]+X[n2]))+slack
            viol=max(df-rhsf,dn-2*rr*opt['near_ceiling'])
            worst=max(worst,viol)
            if df>rhsf+2e-8:
                unit=far/df
                add_cut(cut(f1,f2,unit)-q*row,q*F+slack-unit@(X[f1]-X[f2]))
            if dn>2*rr*opt['near_ceiling']+2e-8:
                unit=near/dn
                add_cut(cut(n1,n2,unit),2*rr*opt['near_ceiling']-unit@(X[n1]-X[n2]))
        residual=max(worst,float(vg.max()),0.)
        records.append(dict(status=0,rows=int(A.shape[0]),iterations=int(sol.nit),rewards=proposal[-3:].tolist(),minimum_change_status=int(close.status),
                            remaining_ball=float(vg.max()),remaining_chord=worst,objective=float(sol.fun)))
        if best is None or residual<best[0]:best=(residual,x.copy(),proposal[-3:].copy())
        if residual<3e-8:break
    if best is None:return None,dict(exchanges=records,witnesses=len(w),status='no LP direction')
    summary=[dict(ratio=rat,work_indices=ids,labels=[[float(t[h]),float(u[h])] for h in ids],
                  seed_chord_lengths=[float(np.linalg.norm(X[ids[0]]-X[ids[1]])),float(np.linalg.norm(X[ids[2]]-X[ids[3]]))]) for rat,ids in w]
    return best[1],dict(exchanges=records,witnesses=summary,reference=ref,selected_linear_residual=best[0],
                        selected_rewards=best[2].tolist(),status='finite direction; trials recheck the complete physical fields')
