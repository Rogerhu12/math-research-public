"""Full-annulus compatible Cartesian projection of the nearest material tangent frames.

The fixed eight-angle tensor and the two true open collars are shared by all stages. The sampled
polar frames used to define the right hand side need not be the derivative of any surface.
"""
from copy import copy
from functools import lru_cache
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r937_release_the_two_cartesian_sides_in_material_arclength import PositiveMeridian
from r937_actual_fixed_target_and_whole_shell_principal_steps import target
from r937_terminal_strip_as_six_physical_boundary_values import LEFT,HIGH

ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def periodic(p,n):
    h=2*np.pi/n;u=(p[...,None]/h-np.arange(n)+n/2)%n-n/2
    a=abs(u);d=np.sign(u);inside=a<=1;edge=(a>1)&(a<2);v=np.maximum(0.,2-a)
    return (np.where(inside,2./3-a*a+.5*a**3,np.where(edge,v**3/6,0.)),
            (np.where(inside,-2*a+1.5*a*a,np.where(edge,-.5*v*v,0.))*d)/h,
            np.where(inside,-2+3*a,np.where(edge,v,0.))/h**2)


class Surface:
    def __init__(self,base,clock,nsides,q=None):
        self.cap=base;self.clock=clock;self.nsides=nsides;self.w=base.w
        self.q=np.zeros((clock.n*nsides,3)) if q is None else np.asarray(q)
        if self.q.shape!=(clock.n*nsides,3):raise ValueError('different registered physical spline')
    def with_q(self,q):
        out=copy(self);out.q=np.asarray(q).reshape(self.q.shape);return out
    def basis(self,t,p):
        t,p=np.broadcast_arrays(t,p);R=self.clock.rows(t);W=periodic(p,self.nsides)
        return np.stack([(R[i][...,None]*W[j][...,None,:]).reshape(*t.shape,-1) for i,j in ORD],axis=-2)
    def apply(self,t,p):
        t,p=np.broadcast_arrays(t,p)
        if not np.any(self.q):return np.zeros(t.shape+(6,3),dtype=self.q.dtype)
        R=self.clock.rows(t);W=periodic(p,self.nsides)
        x=self.q.reshape(self.clock.n,self.nsides,3)
        return np.stack([np.einsum('...i,...j,ijk->...k',R[i],W[j],x,optimize=True)
                         for i,j in ORD],axis=-2)
    def field(self,t,p):return self.cap.field(t,p)+self.apply(t,p)
    def sparse_basis(self,t,p):
        # Each chart has at most four radial and four angular factors.
        t,p=np.broadcast_arrays(t,p);t=t.ravel();p=p.ravel()
        W=periodic(p,self.nsides);R=self.clock.rows(t)
        # At simple knots some zero entries have nonzero derivatives, so obtain the
        # union of the supports across the actual first and second derivatives.
        radial=np.stack(R);az=np.stack(W)
        ids=[];js=[];vv=[[] for _ in ORD]
        for m in range(len(t)):
            ii=np.flatnonzero(np.any(radial[:,m]!=0.,axis=0))
            jj=np.flatnonzero(np.any(az[:,m]!=0.,axis=0))
            if not len(ii) or not len(jj):continue
            a=np.repeat(ii,len(jj));b=np.tile(jj,len(ii))
            ids.extend([m]*len(a));js.extend(a*self.nsides+b)
            for d,(u,v) in enumerate(ORD):vv[d].extend(R[u][m,a]*W[v][m,b])
        return [sparse.csr_matrix((v,(ids,js)),shape=(len(t),len(self.q))) for v in vv]


def row(v,A):
    return A.multiply(v[:,None]).tocsr()


def component_row(C,xyz):
    """One directional scalar per material site, and three columns per Cartesian control."""
    n,k=C.shape;co=C.tocoo()
    r=np.repeat(co.row,3);c=(3*co.col[:,None]+np.arange(3)).ravel()
    a=(co.data[:,None]*xyz[co.row]).ravel()
    return sparse.csr_matrix((a,(r,c)),shape=(n,3*k))


def collocation(clock,base_t,nphi,shift):
    tt=np.asarray(base_t);inner=tt[(tt>LEFT)&(tt<HIGH)]
    # Equidistant in the actual monotone physical coordinate used by this basis,
    # together with the prescribed transition breaks of the complete reference.
    rad=np.linspace(0.,clock.total,3*clock.n+1)
    def invert(s):
        l,r=LEFT,HIGH
        for _ in range(48):
            v=(l+r)/2
            if clock.primitive(v)-clock.origin<s:l=v
            else:r=v
        return (l+r)/2
    t=np.unique(np.r_[LEFT,inner,[invert(s) for s in rad[1:-1]],HIGH])
    width=np.diff(t);tk=t[:-1]+shift*width
    phi=2*np.pi*(np.arange(nphi)+(1.-shift))/nphi
    T,P=np.meshgrid(tk,phi,indexing='ij')
    return T.ravel(),P.ravel(),np.repeat(width*2*np.pi/nphi,len(phi))


class Geometry:
    def __init__(self,Y,t,weights):
        self.Y=Y;X=Y[:,1:3];self.X=X;tt,ix=np.unique(t,return_inverse=True)
        c,m,D=target(tt,np.zeros(3));self.c,self.m,self.D=c[ix],m[ix],D[ix]
        V=np.stack(((X[:,0]-self.c[:,None]*X[:,1])/self.m[:,None],X[:,1]/self.D[:,None]),axis=1)
        self.V=V
        self.w=weights*self.m*self.D
        M=V@V.swapaxes(1,2)
        e,H=np.linalg.eigh(M)
        if min(e.ravel())<=0. or not np.isfinite(e).all():raise ArithmeticError('degenerate sampled material tangent')
        self.e=e
        self.polar=((H*(1/np.sqrt(e))[:,None,:])@H.swapaxes(1,2))@V
        self.polar_energy=float(self.w@np.sum((np.sqrt(e)-1.)**2,axis=1)/sum(self.w))
        self.eta=float(np.max(abs(e-1.)))
        self.rms=float(np.sqrt(self.w@np.sum((e-1.)**2,axis=1)/(2*sum(self.w))))
        cross=np.cross(X[:,0],X[:,1]);self.N=cross/np.linalg.norm(cross,axis=1)[:,None]
        L=np.linalg.cholesky(X@X.swapaxes(1,2))
        self.H=Y[:,[3,4,4,5]].reshape(-1,2,2,3)
        ii=np.einsum('nijk,nk->nij',self.H,self.N)
        K=np.linalg.solve(L,ii);K=np.linalg.solve(L,K.swapaxes(1,2)).swapaxes(1,2)
        self.k,U=np.linalg.eigh((K+K.swapaxes(1,2))/2)
        self.v=np.linalg.solve(L.swapaxes(1,2),U)
        self.Gamma=np.linalg.solve(X@X.swapaxes(1,2),X@Y[:,3:].swapaxes(1,2)).swapaxes(1,2)
    def stats(self,r):
        return dict(eta=self.eta,rms=self.rms,polar_energy=self.polar_energy,
                    curvature_times_r=float(abs(self.k).max()*r),sites=len(self.w))


def operator(g,S,r,joint,peak_weight=0.):
    # Matrix action for delta X is in the same Cartesian basis at all material points.
    C=[row(1/g.m,S[1])-row(g.c/g.m,S[2]),row(1/g.D,S[2])]
    rank=np.max(abs(g.e-1.),axis=1)/max(g.eta,1.e-12)
    weights=g.w*(1.+peak_weight*rank**6)
    w=np.sqrt(weights/sum(weights));mat=[];rhs=[]
    for i,B in enumerate(C):
        A=row(w,B);mat.append(sparse.kron(A,sparse.eye(3),format='csr'))
        rhs.append(((g.polar[:,i]-g.V[:,i])*w[:,None]).ravel())
    # Covariant second derivative: differentiation of N·X_i=0 subtracts Gamma^k_ij delta X_k.
    Hess=[B-row(g.Gamma[:,i,0],S[1])-row(g.Gamma[:,i,1],S[2]) for i,B in enumerate(S[3:])]
    # Intrinsic bending smoothing is a zero-right-hand-side quadratic. It does not bias
    # an actual zero step and the energy descent comparison for the plain branch remains valid.
    for kind in range(2):
        e=g.v[:,:,kind];gdot=e[:,0,None]*g.X[:,0]+e[:,1,None]*g.X[:,1];k=g.k[:,kind]
        A=row(e[:,0]**2,Hess[0])+row(2*e[:,0]*e[:,1],Hess[1])+row(e[:,1]**2,Hess[2])
        B=row(e[:,0],S[1])+row(e[:,1],S[2])
        normal=component_row(A,g.N)-row(2*k,component_row(B,gdot))
        mat.append(row(.016*w,normal));rhs.append(np.zeros(len(w)))
        if joint:
            weight=np.minimum(4.,np.maximum(0.,(abs(k)*r-.72)*10.))*w*.09
            want=np.clip(k,-.85/r,.85/r)-k
            mat.append(row(weight,normal));rhs.append(weight*want)
    mat.append(.003*sparse.eye(3*S[0].shape[1],format='csr'))
    rhs.append(np.zeros(3*S[0].shape[1]))
    M=sparse.vstack(mat,format='csr');b=np.concatenate(rhs)
    return M,b,g.polar_energy


def step(M,b):
    scale=np.sqrt(np.asarray(M.power(2).sum(axis=0)).ravel())
    if np.min(scale)<=0:raise ArithmeticError('unrepresented physical control')
    H=M@sparse.diags(1/scale)
    data=lsmr(H,b,atol=2e-8,btol=2e-8,maxiter=520)
    x=data[0]/scale;res=M@x-b
    return x.reshape(-1,3),dict(status=int(data[1]),iterations=int(data[2]),rhs_squared=float(b@b),
                                model_residual_squared=float(res@res),max_control=float(abs(x).max()),
                                rows=M.shape[0],columns=M.shape[1],nnz=M.nnz)

def physical_halfspaces(surface,grids):
    from r937_curvature_and_two_ordered_contact_derivatives import Cloud
    from r937_exact_time_swept_active_and_stationary_partner_rows import Swept
    groups=[]
    for grid in grids:
        C=Cloud(grid,surface,0.);groups.extend(C.rows(10));groups.extend(Swept(C).rows(10))
    mats=[];allow=[]
    for kind,values,J in groups:
        if kind=='gram':continue
        keep=np.max(abs(J),axis=1)>1e-12
        if np.any(keep):
            mats.append(J[keep])
            allow.extend(np.maximum(0.,-values[keep])+2.e-7)
    return np.vstack(mats),np.array(allow)


def project_to_halfspaces(x,M,A,margin):
    from scipy.optimize import minimize
    flat=x.ravel()
    scale=np.sqrt(np.asarray(M.power(2).sum(axis=0)).ravel());B=A/scale
    norm=np.linalg.norm(B,axis=1);keep=norm>0
    if not np.any(keep):return x,dict(rows=0)
    B=B[keep]/norm[keep,None];rhs=(A[keep]@flat-margin[keep])/norm[keep]
    def dual(l):
        w=l@B
        return .5*(w@w)-rhs@l,B@w-rhs
    res=minimize(dual,np.zeros(len(rhs)),jac=True,method='L-BFGS-B',bounds=[(0.,None)]*len(rhs),
                 options=dict(maxiter=350,ftol=1e-14,gtol=1e-10))
    adjusted=flat-(res.x@B)/scale
    leak=A@adjusted
    if not np.isfinite(adjusted).all():raise ArithmeticError('nonfinite projected global displacement')
    at=leak>margin
    factor=min(1.,float(np.min(margin[at]/leak[at]))) if np.any(at) else 1.
    adjusted=adjusted*factor
    return adjusted.reshape(x.shape),dict(rows=len(margin),solver=res.message,final_scale=factor,
        initial_violation=float(np.max(A@flat-margin)),final_violation=float(np.max(A@adjusted-margin)))
