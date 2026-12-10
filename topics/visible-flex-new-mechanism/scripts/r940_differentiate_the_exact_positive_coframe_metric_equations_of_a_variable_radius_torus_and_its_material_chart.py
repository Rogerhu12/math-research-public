"""Three metric equations in the positive spherical-envelope branch, with physical and material differentials."""
import numpy as np
from scipy.sparse import hstack,vstack
from ambient_quartic_jets import AmbientQuartic,response_columns
from affine_conformal_rows import Basis
from true_radius_material_rows import SIZE,move


def transpose(a):
    return a.swapaxes(-1,-2)


def center_tangents(state):
    return state.center.C@state.center.E


def tensors(state):
    X=center_tangents(state)
    b=state.T@transpose(X)
    p=(X@state.n[...,None])[...,0]
    q=X@transpose(X)-p[:,:,None]*p[:,None,:]
    miss=np.max(abs(b-transpose(b)))
    if miss>1.e-8*(1.+abs(b).max()):
        raise ArithmeticError(('asymmetric envelope tangential form',miss))
    return (b+transpose(b))*.5,q


def polar(b,q,H):
    L=np.linalg.inv(np.linalg.cholesky(H))
    Q=L@q@transpose(L);S=L@b@transpose(L)
    eig,V=np.linalg.eigh(Q)
    if eig.min()<=0. or np.linalg.eigvalsh(S).min()<=0.:
        raise ArithmeticError('center projection or positive envelope branch failed')
    u=np.sqrt(eig);U=(V*u[:,None,:])@transpose(V)
    return L,S,U,u,V


def residual(b,q,H,weight):
    _,s,U,_,_=polar(b,q,H)
    r=(s-U)*weight[:,None,None]
    return np.r_[r[:,0,0],np.sqrt(2.)*r[:,0,1],r[:,1,1]]


def forms(P,Q,S,derB,derQ,world_B,world_Q,Mbasis):
    grid,value,dv=Mbasis
    b,q=S
    world=grid.sparse(np.einsum('pij,pijk->pk',P,world_B)+np.einsum('pij,pijk->pk',Q,world_Q))
    adv=np.einsum('pij,paij->pa',P,derB)+np.einsum('pij,paij->pa',Q,derQ)
    dvload=2*(P@b+Q@q)
    mat=hstack([value.multiply(adv[:,k,None])+sum((dv[j].multiply(dvload[:,j,k,None]) for j in range(2))) for k in range(2)],format='csr')
    return hstack((world,mat),format='csr')


def frame_rows(A,t,q,H,S=None):
    if S is None:S=A.frame(t,q)
    X=center_tangents(S);b,Q=tensors(S);L,bb,U,u,V=polar(b,Q,H)
    # Freezing this row scale at the current surface makes each local error bound
    # the corresponding normalized coframe discrepancy under the operator norm.
    weight=1/u[:,0];res=residual(b,Q,H,weight)
    _,dT,dn,_=response_columns(S)
    dB=np.einsum('piak,pja->pijk',dT,X)
    p=(X@S.n[...,None])[...,0]
    dp=np.einsum('pia,pak->pik',X,dn)
    dQ=-np.einsum('pik,pj->pijk',dp,p)-np.einsum('pi,pjk->pijk',p,dp)
    db=[];dq=[];h=2**-16
    for e in np.eye(2):
        bm,qm=tensors(A.frame(t,(q-h*e)%1.));bp,qp=tensors(A.frame(t,(q+h*e)%1.))
        db.append((bp-bm)/(2*h));dq.append((qp-qm)/(2*h))
    grid=AmbientQuartic(S.X)
    bas=Basis(q,*SIZE,1);eta,gradient,_,nearest=A.marks.mask(q,t)
    anchor=Basis(A.marks.q,*SIZE,0).b[0].tocsr()[nearest]
    value=(bas.b[0]-anchor.multiply((1-eta)[:,None])).tocsr()
    dv=[(bas.b[j+1]+anchor.multiply(gradient[:,j,None])).tocsr() for j in range(2)]
    rows=[]
    for D in (np.diag([1.,0.]),np.array([[0.,1.],[1.,0.]])/np.sqrt(2.),np.diag([0.,1.])):
        P=D*weight[:,None,None]
        eigrow=transpose(V)@P@V
        Z=V@(eigrow/(u[:,:,None]+u[:,None,:]))@transpose(V)
        rows.append(forms(transpose(L)@P@L,-transpose(L)@Z@L,(b,Q),np.stack(db,axis=1),np.stack(dq,axis=1),dB,dQ,(grid,value,dv)))
    return vstack(rows,format='csr'),res,weight


def check(A,t,q,H):
    S=A.frame(t,q);J,res,w=frame_rows(A,t,q,H,S)
    rng=np.random.default_rng(9401210)
    grid=AmbientQuartic(S.X)
    d=np.r_[rng.normal(0,.007,grid.size),rng.normal(0,.002,2*SIZE[0]*SIZE[1])]
    h=2**-16;rr=[]
    for sign in (-1.,1.):
        tau=sign*h;z,M=move(q,t,tau*d[grid.size:],A.marks)
        Z=A.frame(t,z);v=AmbientQuartic(Z.X).action(d[:grid.size])
        _,T,n,_,_=Z.center.evaluate(*(a+tau*x for a,x in zip(Z.ambient,v)))
        X=M@center_tangents(Z);T=M@T
        b=T@transpose(X);p=(X@n[:,:,None])[...,0]
        rr.append(residual((b+transpose(b))/2,X@transpose(X)-p[:,:,None]*p[:,None,:],H,w))
    pred=J@d;err=np.max(abs((rr[1]-rr[0])/(2*h)-pred))/(1+abs(pred).max())
    if err>6e-5:raise ArithmeticError(('actual normalized envelope coframe row',t,err))
    return float(err)
