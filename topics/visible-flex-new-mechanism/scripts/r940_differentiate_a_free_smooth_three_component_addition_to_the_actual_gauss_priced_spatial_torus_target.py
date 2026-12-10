"""Full smooth additive target increments, curvature from the known base curvature, and a measured area normalization."""
import numpy as np
from affine_conformal_rows import Basis

def transpose(x):
    return x.swapaxes(-1,-2)

def symmetric(p):
    return p[..., [0,1,1,2]].reshape(p.shape[:-1]+(2,2))

def components(M):
    return M[..., [0,0,1],[0,1,1]]

def chris(d):
    # d[p,a,i,j] is the partial derivative of metric ij in coordinate a.
    # Returned lower-index vectors are indexed by [p, ij=(00,01,11), k].
    return np.stack([.5*(d[:,i,j,:]+d[:,j,i,:]-d[:,:,i,j])
                     for i,j in ((0,0),(0,1),(1,1))],axis=1)

def quadratic(g,d):
    L=chris(d)
    V=np.linalg.solve(g,transpose(L))
    return np.einsum('pi,pi->p',L[:,1],V[:,:,1])-np.einsum('pi,pi->p',L[:,0],V[:,:,2])

def differential_quad(g,d,db,dd):
    L=chris(d);U=chris(dd);V=transpose(np.linalg.solve(g,transpose(L)))
    dot=lambda a,b:np.einsum('pi,pi->p',a,b)
    quad=lambda a,b:np.einsum('pi,pij,pj->p',a,db,b)
    return (2*dot(U[:,1],V[:,1])-dot(U[:,0],V[:,2])-dot(U[:,2],V[:,0])
            -quad(V[:,1],V[:,1])+quad(V[:,0],V[:,2]))

class AdditiveTarget:
    def __init__(self,q,size,control_frames,derivatives=2):
        self.B=[x.tocsr() for x in Basis(q,*size,derivatives).b]
        self.L=np.asarray(control_frames).reshape(-1,2,2)
        self.n=len(self.L)
        if self.n!=size[0]*size[1] or np.min(np.linalg.det(self.L))<=0:
            raise ValueError('positive fixed frames at every control')
    def values(self,c):
        C=self.L@symmetric(np.asarray(c).reshape(self.n,3))@transpose(self.L)
        raw=components(C)
        return [symmetric(B@raw) for B in self.B]
    def adjoint(self,loads):
        # With symmetric Frobenius loads Rk, return the ordinary Euclidean
        # derivative in each independent scalar of every local control matrix.
        v=0
        for B,M in zip(self.B,loads):
            raw=components(.5*(M+transpose(M)))
            raw[...,1]*=2
            v=v+B.T@raw
        v[...,1]*=.5
        S=transpose(self.L)@symmetric(v)@self.L
        r=components(S);r[...,1]*=2
        return r

def spatial_product_jets(tensor,weights,scale):
    state=tensor.state(weights)
    k,raw=tensor.curvature(state,scale,np.arange(len(state)))
    gamma=state[:,3:9].reshape(-1,2,3)
    ix=((0,1),(1,2));dg=np.empty((len(k),2,2,2))
    for a in range(2):
        for i in range(2):
            for j in range(2):
                dg[:,a,i,j]=gamma[:,i,ix[a][j]]+gamma[:,j,ix[a][i]]
    f=scale*tensor.ef;g=f[:,None,None]*raw
    dg=f[:,None,None,None]*dg+2*tensor.ds[:,:,None,None]*g[:,None]
    return g,dg,k

def add_metric(g,d,k,z):
    # The linear second-derivative combination annihilates every unavailable
    # third position derivative of a C² physical section.
    b,bx,by,bxx,bxy,byy=z
    h=g+b;e=d+np.stack((bx,by),axis=1)
    det=np.linalg.det(h)
    if np.any(h[:,0,0]<=0) or np.any(det<=0):raise ValueError('nonpositive updated metric')
    lin=bxy[:,0,1]-.5*(byy[:,0,0]+bxx[:,1,1])
    n=np.linalg.det(g)*k+lin+quadratic(h,e)-quadratic(g,d)
    return h,e,n/det

def positive_step(g,d,k,z,coefficients,keep):
    # Nonnegative spline evaluation weights sum to one. Keeping a fixed
    # positive proportion of the previous material metric gives a global
    # lower bound even between quadrature points.
    P=symmetric(np.asarray(coefficients).reshape(-1,3))
    if keep<=0 or keep>1 or np.min(np.linalg.eigvalsh(P))<0:
        raise ValueError('nonnegative additive control matrices and a positive retained metric required')
    return add_metric(keep*g,keep*d,k/keep,z)

def curvature_action(h,e,raw_K,z):
    b,bx,by,bxx,bxy,byy=z
    lin=bxy[:,0,1]-.5*(byy[:,0,0]+bxx[:,1,1])
    dk=(lin+differential_quad(h,e,b,np.stack((bx,by),axis=1)))/np.linalg.det(h)
    return dk-raw_K*np.trace(np.linalg.solve(h,b),axis1=1,axis2=2)

def area_scale(h,area,weights):
    det=np.linalg.det(h)
    if np.any(h[:,0,0]<=0) or np.any(det<=0):raise ValueError('nonpositive area quadrature metric')
    v=np.asarray(weights)*np.sqrt(det)
    if np.min(v)<0 or v.sum()<=0:raise ValueError('positive area quadrature')
    return area/v.sum(),v/v.sum()

def area_logscale_action(h,b,mass):
    return -.5*mass@np.trace(np.linalg.solve(h,b),axis1=1,axis2=2)

def gram_action(R,L,b,logscale):
    # R is the true spatial Gram whitened to the current normalized target.
    # L is the inverse Cholesky of the unscaled additive metric h. A symmetric
    # infinitesimal gauge preserves each eigenvalue and the Frobenius residual.
    D=L@b@transpose(L)+logscale*np.eye(2)
    return -.5*(D@R+R@D)

def gram_adjoint(R,L,load):
    M=-.5*(R@load+load@R)
    return transpose(L)@M@L,np.trace(M,axis1=-2,axis2=-1)
