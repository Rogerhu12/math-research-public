"""Price every sampled free common material tensor, with a primal matrix and a separate crossing-ray lower witness."""
import numpy as np
from common_projectors import Chords,continuous_at_site

def eig_top(A):
    u=A[...,0,0];v=A[...,0,1];w=A[...,1,1];m=.5*(u+w);x=.5*(u-w);h=np.hypot(x,v)
    return m+h
def projector(A):
    x=.5*(A[...,0,0]-A[...,1,1]);y=A[...,0,1];r=np.hypot(x,y)
    c=np.divide(x,r,out=np.ones_like(r),where=r>1e-16);d=np.divide(y,r,out=np.zeros_like(r),where=r>1e-16)
    return .5*np.stack([1+c,d,d,1-c],-1).reshape(*x.shape,2,2)

def price_all(G,m=16):
    Q=np.linalg.inv(np.linalg.cholesky(G.mean(0)));QQ=np.linalg.inv(Q);F=Q@G@Q.swapaxes(-1,-2)
    lower,_,_,_,_=Chords(m).evaluate(G,Q);n=len(lower);p=np.arange(n);mine=(-eig_top(-F)).min(0)
    test=lower*(1+8e-6);Y=np.tile(np.eye(2),(n,1,1))*eig_top(F).max(0)[:,None,None]
    def residual(A):
        hi=eig_top(A);ix=np.argmax(hi,axis=0);v=hi[ix,p]
        return np.maximum(0.,v),projector(A[ix,p])
    for _ in range(38):
        d,V=residual(F-Y);Y+=d[:,None,None]*V
        d,V=residual(Y-test[None,:,None,None]*F);Y-=d[:,None,None]*V
    d,_=residual(F-Y);e,_=residual(Y-test[None,:,None,None]*F)
    Y+=(d+2e-12)[:,None,None]*np.eye(2)
    upper=test+(d+e+6e-12)/mine;exact=0
    for _ in range(min(n,220)):
        i=np.argmax(upper)
        if upper[i]<=lower.max()+7e-5:break
        l,h,y,it=continuous_at_site(F[:,i]);lower[i]=max(lower[i],l-2e-10);upper[i]=h+2e-10;Y[i]=y;exact+=1
        if upper[i]-lower[i]<7e-5 and upper.max()-lower.max()<7e-5:break
    target=((1+upper)/(2*upper))[:,None,None]*(QQ@Y@QQ.swapaxes(-1,-2))
    V=np.linalg.inv(np.linalg.cholesky(target));e=np.linalg.eigvalsh(V@G@V.swapaxes(-1,-2))
    eps=max(float(e.max()-1),float(1-e.min()))
    return dict(pairwise_or_crossing_lower_epsilon=float(((lower-1)/(lower+1)).max()),whole_table_primal_epsilon=eps,
        reference_spectrum=[float(e.min()),float(e.max())],refined_sites=exact,material=n,phases=len(G)),target
