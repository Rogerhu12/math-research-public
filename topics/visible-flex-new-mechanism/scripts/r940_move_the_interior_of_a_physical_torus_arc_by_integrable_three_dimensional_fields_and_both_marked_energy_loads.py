"""Integrable spatial Fourier corrections to a true curved torus arc with fixed end sections."""
import numpy as np
from scipy.optimize import linprog

from affine_conformal_rows import Periods

CDEN=2**35
WAVES=np.asarray([(i,j) for i in range(4) for j in range(-3,4)
                  if 0<abs(i)+abs(j)<=3 and (i>0 or j>0)],dtype=int)


def basis(q):
    w=2*np.pi*WAVES
    v=np.exp(1j*(q@w.T))/np.sum(w*w,axis=1)
    out=[]
    for f in (1.,1j*w[:,0],1j*w[:,1],-w[:,0]**2,-w[:,0]*w[:,1],-w[:,1]**2):
        u=v*f
        out.append(np.concatenate((u.real,u.imag),axis=1))
    return np.stack(out,axis=1)


class Field:
    def __init__(self,rows,q,kind,whiten=None):
        self.rows=rows;self.q=q;self.kind=kind
        F=basis(q)
        self.U=F if kind=='geometry' else F[:,1:3] if kind=='tangent' else whiten@F[:,1:3]

    def __getitem__(self,k):return self.rows[k]

    def correction(self,coeff):
        return self.U@(np.asarray(coeff,dtype=float)/CDEN)


def harmonic(T,basis_t,hshape,target):
    p=Periods(T.reshape(*hshape,2,3));H=p.H
    inv=p.inverse.reshape(-1,2,2);rho=p.density.reshape(-1)
    L=np.linalg.inv(np.linalg.cholesky(target));v,U=np.linalg.eigh(L@H@L.T)
    rows=[]
    for i in range(2):
        u=L.T@U[:,i]
        z=p.D.reshape(-1,2,2)@u
        a=(inv@z[...,None])[...,0]
        S=rho[:,None,None]*(.5*np.einsum('ni,ni->n',z,a)[:,None,None]*inv-a[:,:,None]*a[:,None,:])
        row=2*np.einsum('nim,nic->mc',basis_t,S@T)/len(T)
        rows.append((float(v[i]),row,u))
    return rows


def focal_and_pair(F,B,r,fun):
    X=F[:,0];T=F[:,1:3];N=np.cross(T[:,0],T[:,1])
    area=np.linalg.norm(N,axis=1)
    if area.min()<1.e-9:raise ArithmeticError('singular proposed physical time slice')
    N/=area[:,None]
    L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)));inv=L.swapaxes(1,2)@L
    X2=F[:,[3,4,4,5]].reshape(-1,2,2,3)
    b=np.einsum('nijk,nk->nij',X2,N)
    val,V=np.linalg.eigh(L@b@L.swapaxes(1,2));result=[]
    for s in (0,1):
        sign=2*s-1;ids=np.argsort(sign*val[:,s])[-6:]
        k=val[ids,s];v=(L[ids].swapaxes(1,2)@V[ids,:,s:s+1])[...,0]
        Tv=np.einsum('ni,nij->nj',v,T[ids]);Xvv=np.einsum('ni,nj,nijc->nc',v,v,X2[ids])
        a=(inv[ids]@T[ids]@Xvv[...,None])[...,0]
        phi=np.einsum('ni,nim->nm',v,B[ids,1:3])
        P2=B[ids][:,[3,4,4,5]].reshape(len(ids),2,2,-1)
        hess=np.einsum('ni,nj,nijm->nm',v,v,P2)-np.einsum('ni,nim->nm',a,B[ids,1:3])
        grad=hess[:,:,None]*N[ids,None,:]-2*k[:,None,None]*phi[:,:,None]*Tv[:,None,:]
        result.extend((score,dr,(0,int(p),v[a],sign)) for a,(p,score,dr) in enumerate(zip(ids,sign*r*k,sign*r*grad)))
    chosen=np.empty((len(X),2),dtype=np.int32);previous=np.empty((len(X),2))
    fun(len(X),np.ascontiguousarray(X),np.ascontiguousarray(N),previous,chosen)
    for c in (0,1):
        d=X[chosen[:,c]]-X;dd=np.einsum('ni,ni->n',d,d)
        if dd.min()<=0:raise ArithmeticError('coincident different geometric stations')
        k=2*np.einsum('ni,ni->n',N,d)/dd;ids=np.argsort(abs(k))[-6:];other=chosen[ids,c]
        z=B[other,0]-B[ids,0]
        a=(inv[ids]@T[ids]@d[ids,:,None])[...,0]
        left=z-np.einsum('ni,nim->nm',a,B[ids,1:3])
        j=2*(left[:,:,None]*N[ids,None,:]-k[ids,None,None]*z[:,:,None]*d[ids,None,:])/dd[ids,None,None]
        result.extend((score,dr,(1,int(p),int(other[a]),float(np.sign(k[p]))))
                      for a,(p,score,dr) in enumerate(zip(ids,r*abs(k[ids]),r*np.sign(k[ids])[:,None,None]*j)))
    return result


def one_contact(F,pin,r):
    typ,p,v,sign=pin;T=F[p,1:3]
    N=np.cross(T[0],T[1]);N/=np.linalg.norm(N)
    if typ==1:
        d=F[v,0]-F[p,0]
        return sign*2*r*(N@d)/(d@d)
    h=v[0]**2*F[p,3]+2*v[0]*v[1]*F[p,4]+v[1]**2*F[p,5]
    d=v@T
    return sign*r*(N@h)/(d@d)


def check(F,T,Bh,Bg,hr,contacts,hshape,r):
    a=np.sin(np.arange(Bg.shape[-1]*3).reshape(-1,3)+.271)
    a*=.02/np.sqrt(len(a));h=2.**-14
    D=Bg@a;U=Bh@a
    Gminus=Periods((T-h*U).reshape(*hshape,2,3)).H
    Gplus=Periods((T+h*U).reshape(*hshape,2,3)).H
    err=[]
    for _,row,probe in hr:
        numerical=float(probe@(Gplus-Gminus)@probe/(2*h));active=float((row*a).sum())
        err.append(abs(active-numerical)/(1+abs(active)+abs(numerical)))
    for _,row,pin in contacts:
        numerical=(one_contact(F+h*D,pin,r)-one_contact(F-h*D,pin,r))/(2*h)
        active=float((row*a).sum())
        err.append(abs(active-numerical)/(1+abs(active)+abs(numerical)))
    return max(err)


def propose(metric_curve,geom_curve,h_curve,W,G,H,hshape,hstar,r,fun,hweight):
    """All positions, two-jets and derivatives are in the same left physical frame."""
    dims=W.U.shape[2]*3;records=[];rhs=[]
    def add(v,err,slack=None,node=None,scale_load=0.):
        row=np.zeros(dims+5);row[:dims]=v.reshape(-1)
        if node is not None:row[dims+node]=scale_load
        if slack is not None:row[dims+3+slack]=-1.
        records.append(row);rhs.append(float(-err))
    summaries=[]
    for j,t in enumerate((.25,.5,.75)):
        gain=4*t*(1.-t);T=metric_curve.at(t);evals,V=np.linalg.eigh(T@T.swapaxes(1,2))
        q=float((evals[:,0].min()+evals[:,1].max())/2)
        if q<1.e-7:return None
        for side,sign in enumerate((-1,1)):
            v=V[:,:,side];worst=sign*(evals[:,side]/q-1)
            I=np.argsort(worst)[-24:]
            Tv=np.einsum('ni,nik->nk',v[I],T[I])
            d=np.einsum('ni,nim->nm',v[I],W.U[I])
            shape=(sign*2*gain/q)*d[:,:,None]*Tv[:,None,:]
            for n,row in zip(I,shape):
                add(row,worst[n],slack=0,node=j,scale_load=-sign*evals[n,side]/q)
        hr=harmonic(h_curve.at(t),H.U,hshape,hstar)
        for value,row,_ in hr:
            for sign in (-1,1):add(sign*gain*row,sign*(value-1),slack=1)
        geometry=focal_and_pair(geom_curve.at(t),G.U,r*np.sqrt(q),fun)
        for score,row,_ in geometry:
            add(gain*row,score-1,node=j,scale_load=score/2)
        summaries.append(dict(time=t,interval=[float(evals[:,0].min()),float(evals[:,1].max())],
                              H=[u for u,_,_ in hr],geometry=max(v for v,_,_ in geometry)))
        if j==1:
            err=check(geom_curve.at(t),h_curve.at(t),H.U,G.U,hr,geometry,hshape,r*np.sqrt(q))
            summaries[-1]['independent_derivative_relative_error']=err
            if not np.isfinite(err) or err>3e-4:return None
    A=np.asarray(records);rhs=np.asarray(rhs)
    r=linprog(np.r_[np.zeros(dims+3),1.,hweight],A_ub=A,b_ub=rhs,
              bounds=[(-.12,.12)]*dims+[(-.3,.3)]*3+[(0.,2.),(0.,2.)],method='highs')
    if not r.success:return None
    C=np.rint(CDEN*r.x[:dims].reshape(-1,3)).astype(np.int64)
    return C,dict(predicted_tensor=float(r.x[-2]),predicted_period=float(r.x[-1]),
                  finite_constraints=len(rhs),sections=summaries)
