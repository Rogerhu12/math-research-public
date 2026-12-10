"""Actual variational loads of both marked harmonic energies and area for diagonal world stretches."""
import numpy as np
from affine_conformal_rows import Periods


def coordinate_rows(A,K,R,t,shape,hq):
    X,T,n,_=A.frame(t,hq,False);X=X@R;T=T@R;n=n@R
    M=np.zeros((len(X),3,K.total))
    for i,axis in enumerate(K.axes):
        a=0 if not i else K.sizes[i-1];M[:,i,a:K.sizes[i]]=axis.design(X[:,i])[0]
    P=Periods(T.reshape(*shape,2,3));G=T@T.swapaxes(1,2);inv=np.linalg.inv(G)
    area=np.sqrt(np.linalg.det(G));C=inv*area[:,None,None]
    V=P.D.swapaxes(-1,-2).reshape(-1,2,2)
    harmonic_error=float(abs((V@C@V.swapaxes(1,2)).mean(0)-P.H).max())
    if harmonic_error>3e-8:raise ArithmeticError(('different harmonic covectors',harmonic_error))
    map=V@inv@T
    trace=(1-n*n)/2
    base=V@C@V.swapaxes(1,2)
    kernel=base[:,:,:,None]*trace[:,None,None,:]-(map[:,:,None,:]*map[:,None,:,:])*area[:,None,None,None]
    J=np.einsum('nabk,nkm->abm',kernel,M)/len(X)
    Ht=A.ref.period(shape);L=np.linalg.cholesky(Ht);Linv=np.linalg.inv(L)
    value,v=np.linalg.eigh(Linv@P.H@Linv.T)
    JJ=np.einsum('ij,jkm,lk->ilm',Linv,J,Linv)
    Jlog=np.einsum('ia,ijm,ja->am',v,JJ,v)/value[:,None]
    return np.log(value),Jlog,harmonic_error,(P,T,M,J)


def audit(A,K,R,t,shape,hq):
    _,_,_,data=coordinate_rows(A,K,R,t,shape,hq);P,T,M,J=data
    rng=np.random.default_rng(68431);a=rng.uniform(-.4,.4,K.total)
    x=M@a;h=2**-16
    one=Periods((T*np.sqrt(1+h*x)[:,None,:]).reshape(*shape,2,3)).H
    two=Periods((T*np.sqrt(1-h*x)[:,None,:]).reshape(*shape,2,3)).H
    discrepancy=float(np.max(abs((one-two)/(2*h)-J@a)))
    if discrepancy>3e-7:raise ArithmeticError(('diagonal physical harmonic derivative',t,discrepancy))
    return discrepancy
