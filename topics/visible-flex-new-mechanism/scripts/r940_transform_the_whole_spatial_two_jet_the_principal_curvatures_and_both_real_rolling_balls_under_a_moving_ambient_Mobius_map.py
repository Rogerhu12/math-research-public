"""Exact finite ambient Möbius map, true spatial two-jets, ball images and scale-free invariants."""
import numpy as np


def factors(X,b):
    sq=np.einsum('...j,...j->...',X,X)
    bb=np.dot(b,b)
    den=1-2*(X@b)+bb*sq
    y=(X-sq[...,None]*b)/den[...,None]
    grad=2*(bb*X-b)
    return y,den,grad


def image_normal(X,N,b):
    y,den,grad=factors(X,b)
    normal=N-2*np.einsum('...j,...j->...',X,N)[...,None]*b-(grad*N).sum(axis=-1)[...,None]*y
    return y,normal


def image_six(W,b,scale=1.):
    X=W[...,0,:]
    Y,den,g=factors(X,b)
    Yjet=np.empty_like(W)
    Yjet[...,0,:]=Y
    H=np.dot(b,b)
    for p in (1,2):
        V=W[...,p,:]
        Yjet[...,p,:]=(V-2*(X*V).sum(axis=-1)[...,None]*b-Y*(g*V).sum(axis=-1)[...,None])/den[...,None]
    for n,p,q in ((3,1,1),(4,1,2),(5,2,2)):
        U,V,acc=W[...,p,:],W[...,q,:],W[...,n,:]
        uv=(U*V).sum(axis=-1)
        num=acc-2*((X*acc).sum(axis=-1)+uv)[...,None]*b
        dij=(g*acc).sum(axis=-1)+2*H*uv
        val=num-Y*dij[...,None]
        val-=Yjet[...,p,:]*(g*V).sum(axis=-1)[...,None]
        val-=Yjet[...,q,:]*(g*U).sum(axis=-1)[...,None]
        Yjet[...,n,:]=val/den[...,None]
    return scale*Yjet


def ball_radii(X,N,b,r,scale):
    _,d,g=factors(X,b)
    v=r*(g*N).sum(axis=-1)
    denom=np.stack([d-v,d+v],axis=-1)
    return scale*r/denom,denom


def principal(X,N,k,b,scale):
    _,d,g=factors(X,b)
    return (d[...,None]*k-(g*N).sum(axis=-1)[...,None])/scale


def dilated_area(X,mass,b):
    _,d,_=factors(X,b)
    return np.mean(mass/d**2)


def covariance_residual(first,last,w=None):
    if w is None:w=np.full(len(first),1/len(first))
    w=w/w.sum()
    x=first-np.einsum('i,ij->j',w,first)
    y=last-np.einsum('i,ij->j',w,last)
    a,ss,bt=np.linalg.svd((w[:,None]*x).T@y)
    r=a@bt
    diff=np.linalg.norm(x@r-y,axis=1)
    return float(np.sqrt(w@diff**2)),float(diff.max()),r


def test_jets():
    b=np.array([.017,-.009,.013]);mid=np.array([.31,-1.4,.22]);T=np.array([[.7,.2,1.8],[.4,1.7,.3]])
    A=np.array([[-.28,.7,.03],[.45,-.9,1.3],[.12,.33,-.41]])
    W=np.vstack([mid,T,A]);truth=image_six(W,b)
    def point(s,u):
        X=mid+s*T[0]+u*T[1]+s*s*A[0]/2+s*u*A[1]+u*u*A[2]/2
        return factors(X,b)[0]
    rows=[]
    for h in (.002,.001,.0005):
        uv=((point(h,h)-point(h,-h))-(point(-h,h)-point(-h,-h)))/(4*h*h)
        D=np.stack([(point(h,0)-point(-h,0))/(2*h),(point(0,h)-point(0,-h))/(2*h)])
        H=np.stack([(point(h,0)-2*point(0,0)+point(-h,0))/h**2,uv,(point(0,h)-2*point(0,0)+point(0,-h))/h**2])
        rows.append([h,np.max(abs(D-truth[1:3])),np.max(abs(H-truth[3:6]))])
    n=np.cross(*T);n/=np.linalg.norm(n)
    _,nnew=image_normal(mid,n,b)
    nn=np.cross(*truth[1:3]);nn/=np.linalg.norm(nn)
    assert np.linalg.norm(nn-nnew)<2e-12
    r=.91;center=mid+r*n
    pole=b/(b@b);v=np.array([.3,-.8,.5]);v/=np.linalg.norm(v)
    mapped_center=(center-b*(center@center-r*r))/(1-2*(b@center)+(b@b)*(center@center-r*r))
    rr=ball_radii(mid,n,b,r,1.)[0][1]
    ds=np.linalg.norm(factors(center+r*v,b)[0]-mapped_center)-rr
    assert abs(ds)<1e-12 and rows[-1][1]<1e-7 and rows[-1][2]<1e-7
    return rows,float(ds)
