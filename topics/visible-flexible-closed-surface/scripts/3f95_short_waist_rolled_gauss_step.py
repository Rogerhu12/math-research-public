"""Differential of Gauss curvature on the actual surface, acting on coarse position coefficients."""
import numpy as np
from scipy.sparse.linalg import LinearOperator


def dot(v,w):
    return np.einsum('ij,ij->i',v,w)


def target(reference,grid):
    values=[]
    masks=[]
    eps=reference.m.eps
    for j,t in grid.block:
        r,z,b,c,v,w,bp,cp,vr,wr,bpp,cpp=reference._data(j,t)
        e=v*v+w*w+eps**2*.5*(10*bp**2+cp**2)
        g=r*r+eps**2*.5*(64*b*b+9*c*c)
        es=2*(v*vr+w*wr)+eps**2*(10*bp*bpp+cp*cpp)
        gs=2*r*v+eps**2*(64*b*bp+9*c*cp)
        gss=2*(v*v+r*vr)+eps**2*(64*(bp*bp+b*bpp)+9*(cp*cp+c*cpp))
        K=-gss/(2*e*g)+gs*(es*g+e*gs)/(4*(e*g)**2)
        mask=np.ones(len(t),dtype=bool)
        if j in (1,4):
            mask&=(r<1.0069)|(r>1.0131)
        # The angle-dependent marked metric is never replaced at its material
        # disk. These entire latitudes are omitted from the auxiliary residual.
        values.extend(np.repeat(K,len(grid.u)))
        masks.extend(np.repeat(mask,len(grid.u)))
    return np.asarray(values),np.asarray(masks)


def combine(original,grid,scale,data,target_K,valid,rhs,weight):
    V,U,A,B,C=data.V,data.U,data.A,data.B,data.D
    N=data.N;e,f,g,d=data.first
    l,m,k=[dot(N,x) for x in (A,B,C)]
    K=(l*k-m*m)/d
    hv=np.zeros_like(V);hu=np.zeros_like(U)
    h2=[]
    for H,cof in ((A,k),(B,-2*m),(C,l)):
        av,au=dot(H,V),dot(H,U)
        alpha,beta=(g*av-f*au)/d,(e*au-f*av)/d
        h2.append((cof/d)[:,None]*N)
        hv-=(cof*alpha/d)[:,None]*N
        hu-=(cof*beta/d)[:,None]*N
    hv-=2*(K/d)[:,None]*(g[:,None]*V-f[:,None]*U)
    hu-=2*(K/d)[:,None]*(e[:,None]*U-f[:,None]*V)
    cv=[z*(weight*valid)[:,None] for z in (hv,hu,*h2)]
    def forward(x):
        delta=x.reshape(-1,3)*scale[:,None]
        gk=sum(dot(a,b@delta) for a,b in zip(cv,grid.B[1:]))
        return np.r_[original.matvec(x),gk]
    def adjoint(y):
        y0=y[:original.shape[0]]
        dy=y[original.shape[0]:,None]
        grad=sum(b.adj(dy*a) for a,b in zip(cv,grid.B[1:]))
        return original.rmatvec(y0)+(grad*scale[:,None]).ravel()
    op=LinearOperator((original.shape[0]+len(K),original.shape[1]),matvec=forward,rmatvec=adjoint,dtype=float)
    new_rhs=np.r_[rhs,weight*valid*(target_K-K)]
    return op,new_rhs,float(np.max(abs((target_K-K)[valid])))


def check(grid,data,scale):
    rng=np.random.default_rng(423)
    raw=rng.normal(size=(len(scale),3))
    coeff=raw*scale[:,None]
    basis=[b@coeff for b in grid.B[1:]]
    def real(h):
        v,u,a,b,c=[x+h*y for x,y in zip((data.V,data.U,data.A,data.B,data.D),basis)]
        e,f,g=dot(v,v),dot(v,u),dot(u,u)
        normal=np.cross(v,u)
        normal/=np.linalg.norm(normal,axis=1)[:,None]
        L,M,N=dot(a,normal),dot(b,normal),dot(c,normal)
        return (L*N-M*M)/(e*g-f*f)
    n=data.N.shape[0]
    zero=LinearOperator((1,raw.size),matvec=lambda x:np.zeros(1),rmatvec=lambda y:np.zeros(raw.size),dtype=float)
    op,_,_=combine(zero,grid,scale,data,np.zeros(n),np.ones(n,bool),np.zeros(1),1)
    h=2e-7/max(np.max(np.abs(z)) for z in basis)
    fd=(real(h)-real(-h))/(2*h)
    true=op@raw.ravel()
    error=np.max(np.abs(true[1:]-fd))/max(1,np.max(np.abs(fd)))
    y=rng.normal(size=n+1);lhs=y@true;right=raw.ravel()@op.rmatvec(y)
    assert error<2e-6 and abs(lhs-right)<3e-9*(1+abs(lhs)+abs(right)),(error,lhs,right)
    return float(error)
