#!/usr/bin/env python3
"""Physical cap-placement columns for the pre-freeze arc bridge fit.

Use a D3-registered Ports.right(end,scale,height,u). Scaling and shifting the
entire receiving cap makes these actual PVA variations, including the 1/scale
outgoing acceleration. Freezing a metric also freezes both placement values.
"""
import importlib.util
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky_banded,cho_solve_banded,cho_factor,cho_solve


HERE=Path(__file__).resolve().parent
def module(name):
    s=importlib.util.spec_from_file_location(name,HERE/(name+'.py'))
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m

geo=module('3f95_short_geometry_projection')
dynamic=module('3f95_short_dynamic_metric')
K=geo.KEYS


def placement_jets(ports,d,model,polynomials,cut_derivative=None):
    end,scale,height,L=d
    right=ports.right(end,1.,0.,model.u)
    radial={a:polynomials(model.t,a) for a in range(3)}
    cut=None if cut_derivative is None else cut_derivative(ports,end,scale,height,model.u)
    if cut is not None and cut.shape!=(3,3,len(model.u),3):
        raise ValueError('Expected all nine native cut-derivative jets')
    fields=[]
    for a,b in K:
        h=radial[a]
        dx=np.zeros((*model.shape,3,2 if cut is None else 3))
        dx[:,:,:,0]=(h[:,3,None,None]*right[0,b][None,:,:]/L**a
                    -h[:,5,None,None]*right[2,b][None,:,:]*L**(2-a)/scale**2)
        if b==0:
            dx[:,:,2,1]=h[:,3,None]/L**a
        if cut is not None:
            for j in range(3):
                dx[:,:,:,2]+=h[:,3+j,None,None]*L**(j-a)*cut[j,b][None,:,:]
        fields.append(dx)
    return fields


def assemble(band,model,x,target,opts,placement,*,fixed_metric=False):
    """Banded Hxx, the physical border, Hpp and the full gradient."""
    xyz,metric,op,supp,dirs=band.arrays(model,x,target)
    P,V,U,A,B,D,n,area=xyz
    E,F,G=geo.product(V,V),geo.product(V,U),geo.product(U,U)
    if not fixed_metric and not np.allclose(target,np.stack((E.mean(1),G.mean(1)),axis=1),rtol=3e-14,atol=0):
        raise ValueError('Moving 181-point E,G means must use the training angles')
    w=1+opts.peak_weight*(op/max(op.max(),1e-18))**2
    nr,ch=model.factors[0,0][0].shape[1],model.factors[0,0][1].shape[2]
    nx=nr*ch
    np_=placement[0].shape[-1]
    H=np.zeros((min(6,nr)*ch,nx))
    border=np.zeros((nx,np_))
    edge=np.zeros((np_,np_))
    grad=np.zeros(nx+np_)
    for i in range(model.shape[0]):
        active=np.flatnonzero(np.any(np.stack([model.factors[a,0][0][i]!=0 for a in range(3)]),axis=0))
        ids=np.arange(active[0],active[-1]+1) if len(active) else np.array([],dtype=int)
        flat=(ids[:,None]*ch+np.arange(ch)).ravel()
        # Placements can move endpoint jets even where every x column vanishes.
        def dot(vec,k):
            rv,av=model.factors[K[k]]
            local=np.einsum('uc,uck->uk',vec,av)[:,None,:]*rv[i,ids][None,:,None]
            global_cols=np.einsum('uc,ucp->up',vec,placement[k][i])
            return np.column_stack((local.reshape(model.shape[1],len(flat)),global_cols))
        dE=2*dot(V[i],1)
        dF=dot(U[i],1)+dot(V[i],2)
        dG=2*dot(U[i],2)
        if fixed_metric:
            e,g=target[i]
            blocks=(dE/e,np.sqrt(2/(e*g))*dF,dG/g)
        else:
            blocks=dynamic.metric_blocks(E[i],F[i],G[i],*target[i],dE,dF,dG)
        jac=[val*w[i,:,None] for val in blocks]
        res=[metric[i,:,k]*w[i] for k in range(3)]
        active_sup=supp[i]<opts.support
        if opts.sw and active_sup.any():
            Q=-(P[i]-geo.times(geo.product(P[i],n[i]),n[i]))/area[i,:,None]
            row=dot(-n[i],0)+dot(np.cross(U[i],Q),1)+dot(np.cross(Q,V[i]),2)
            jac.append(opts.sw*row[active_sup])
            res.append(opts.sw*(supp[i,active_sup]-opts.support))
        for y,z,speed,acc,speed2,kap in dirs:
            mask=abs(kap[i])>opts.kappa
            if not opts.kw or not mask.any():
                continue
            Q=(acc[i]-geo.times(geo.product(n[i],acc[i]),n[i]))/area[i,:,None]
            row=dot(np.cross(U[i],Q)-geo.times(2*kap[i]*y[i],speed[i]),1)
            row+=dot(np.cross(Q,V[i])-geo.times(2*kap[i]*z[i],speed[i]),2)
            for scalar,k in ((y[i]**2,3),(2*y[i]*z[i],4),(z[i]**2,5)):
                row+=dot(geo.times(scalar,n[i]),k)
            jac.append(opts.kw*row[mask]/speed2[i,mask,None])
            res.append(opts.kw*(kap[i,mask]-np.clip(kap[i,mask],-opts.kappa,opts.kappa)))
        M=np.concatenate(jac)
        r=np.concatenate(res)
        X,Q=M[:,:len(flat)],M[:,len(flat):]
        if len(flat):
            xx=X.T@X
            for j in range(len(flat)):
                H[j,flat[:len(flat)-j]]+=xx.diagonal(j)
            border[flat]+=X.T@Q
            grad[flat]+=X.T@r
        edge+=Q.T@Q
        grad[-np_:]+=Q.T@r
    return H,border,edge,grad,w


def scaled_inverse(H,border,edge,mu):
    nx=H.shape[1]
    scl=1/np.sqrt(np.maximum(np.r_[H[0],edge.diagonal()],1e-10))
    sx,sp=scl[:nx],scl[nx:]
    hx=H.copy()
    for k in range(len(hx)):
        hx[k,:nx-k]*=sx[k:]*sx[:nx-k]
    hx[0]+=mu
    C=cholesky_banded(hx,lower=True,check_finite=False)
    Kb=border*sx[:,None]*sp[None,:]
    B=cho_solve_banded((C,True),Kb,check_finite=False)
    S=edge*sp[:,None]*sp[None,:]+mu*np.eye(len(sp))-Kb.T@B
    factor=cho_factor((S+S.T)*.5,lower=True,check_finite=False)
    def solve(rhs):
        v=cho_solve_banded((C,True),rhs[:nx],check_finite=False)
        w=cho_solve(factor,rhs[nx:]-Kb.T@v,check_finite=False)
        return np.concatenate((v-B@w,w),axis=0)
    return scl,solve


def cuts(prepared,placement_tables,dx0,params,lower,upper,top):
    np_=len(params)
    rows=[];slack=[];seen=set()
    for (model,fields),pcols in zip(prepared,placement_tables):
        jets=geo.direction_jets(model,dx0[:-np_])
        for k in range(6):
            jets[k]+=np.einsum('tucp,p->tuc',pcols[k],dx0[-np_:])
        nr,ch=model.factors[0,0][0].shape[1],model.factors[0,0][1].shape[2]
        for name,v,bound,der in fields:
            dp=sum(geo.product(co,jets[k]) for k,co in der.items())
            for i,j in geo.sites(v,top)+geo.sites(v+dp,top):
                key=(name,float(model.t[i]),float(model.u[j]))
                if key in seen:
                    continue
                seen.add(key)
                local=np.zeros((nr,ch));glob=np.zeros(np_)
                for k,co in der.items():
                    R,Q=model.factors[K[k]]
                    local+=R[i,:,None]*(co[i,j]@Q[j])[None,:]
                    glob+=co[i,j]@pcols[k][i,j]
                rows.append(np.r_[local.ravel(),glob]);slack.append(bound-v[i,j])
    for j in range(np_):
        row=np.zeros(len(dx0));row[-np_+j]=1
        rows.extend([row,-row])
        slack.extend([upper[j]-params[j],params[j]-lower[j]])
    return np.array(rows),np.asarray(slack)


def project_system(H,border,edge,grad,mu,prepared,placements,params,lower,upper,top=3,tol=1e-7):
    scl,solve=scaled_inverse(H,border,edge,mu)
    y0=solve(-scl*grad)
    A,b=cuts(prepared,placements,scl*y0,params,lower,upper,top)
    As=A*scl[None,:]
    rhs=As@y0-b
    active=np.any(As!=0,axis=1)
    if np.any((~active)&(rhs>tol)):
        raise ValueError('An immutable sampled jet violates the requested box')
    if np.max(rhs,initial=0.)<=0:
        return scl*y0,dict(optimized=True,linear_max_violation=0.,dual_kkt=0.,cuts=len(A),sweeps=0)
    if not np.any(active):
        raise ValueError('No movable constraint row')
    W=As[active]
    Z=solve(W.T)
    gram=W@Z
    gram=(gram+gram.T)*.5
    if np.any(gram.diagonal()<=0) or not np.isfinite(gram).all():
        raise ArithmeticError('Invalid bordered dual diagonal')
    diag=np.sqrt(gram.diagonal())
    dual,sweeps,kkt=geo.dual_coordinate(gram/diag[:,None]/diag[None,:],rhs[active]/diag,tol,1200)
    dx=scl*(y0-Z@(dual/diag))
    error=float(np.max(A@dx-b,initial=0.))
    return dx,dict(optimized=bool(kkt<=tol and error<=2e-7),linear_max_violation=error,
                   dual_kkt=kkt,cuts=len(A),sweeps=sweeps,active=int(np.count_nonzero(dual>tol)))


def self_test():
    rng=np.random.default_rng(349352)
    n=12
    H=np.zeros((3,n))
    H[0]=3.+rng.random(n)
    H[1,:-1]=rng.normal(size=n-1)*.17
    H[2,:-2]=rng.normal(size=n-2)*.08
    dense=np.diag(H[0])+np.diag(H[1,:-1],1)+np.diag(H[1,:-1],-1)
    dense+=np.diag(H[2,:-2],2)+np.diag(H[2,:-2],-2)
    radial=dense.copy()
    B=rng.normal(size=(n,2))*.1
    P=np.array([[1.73,.22],[.22,2.08]])
    dense=np.block([[dense,B],[B.T,P]])
    mu=.012
    sc,solve=scaled_inverse(H,B,P,mu)
    dense=dense*sc[:,None]*sc[None,:]+mu*np.eye(n+2)
    rhs=rng.normal(size=(n+2,7))
    error=float(np.max(abs(solve(rhs)-np.linalg.solve(dense,rhs))))
    if error>1e-12:
        raise ArithmeticError(error)
    B3=np.column_stack((B,.05*rng.normal(size=n)))
    P3=np.array([[1.73,.22,-.08],[.22,2.08,.17],[-.08,.17,1.91]])
    large=np.block([[radial,B3],[B3.T,P3]])
    sc3,inv3=scaled_inverse(H,B3,P3,mu)
    full=large*sc3[:,None]*sc3[None,:]+mu*np.eye(n+3)
    rhs3=rng.normal(size=(n+3,6))
    e3=float(np.max(abs(inv3(rhs3)-np.linalg.solve(full,rhs3))))
    if e3>1e-12:
        raise ArithmeticError(e3)
    return dict(bordered_multirhs_dense_error=error,three_column_dense_error=e3,band_width=3)


if __name__=='__main__':
    import json
    print(json.dumps(self_test(),allow_nan=False))
