"""A complete sphere, its low angular Jacobi field, and regular Cartesian material charts."""
import numpy as np
from numpy.polynomial.legendre import Legendre, leggauss
from scipy.linalg import eigh


def calibrate(order, quad):
    z, weight = leggauss(quad)
    s = 1-z*z
    tests = [Legendre.basis(2*j) for j in range(order)]
    A = np.column_stack([f(z) for f in tests])
    Ap = np.column_stack([f.deriv()(z) for f in tests])
    u = s[:, None]**1.5*A
    d = s[:, None]**.5*(-3*z[:, None]*A+s[:, None]*Ap)
    mass = (u.T*weight)@u
    def lowest(b, vectors=False):
        U=b+(1-b)*z*z
        pot=-1/s**2+b*(1-b)/U**2-2*(1-b)*z*z/(s*U)
        H=(d.T*weight)@d-3*(u.T*(weight*pot))@u
        return eigh((H+H.T)/2,mass,subset_by_index=[0,0],eigvals_only=not vectors)
    left,right=1/16,1.
    fl,fr=float(lowest(left)[0]),float(lowest(right)[0])
    if not fl<0<fr:
        raise ValueError('the finite model did not see both endpoint signs')
    for _ in range(49):
        mid=(left+right)/2
        if lowest(mid)[0] < 0:left=mid
        else:right=mid
    b=(left+right)/2
    vals,vec=lowest(b,True)
    coef=np.zeros(2*order-1);coef[::2]=vec[:,0]
    coef/=Legendre(coef)(0.)
    return dict(b=b,b_hex=b.hex(),A=coef.tolist(),bracket=[left,right],endpoint_signs=[fl,fr],eigenvalue=float(vals[0]),order=order,quad=quad)


def jd(x,y):
    """Pointwise product of two scalar material two-jets, including the complex Fourier case."""
    return np.column_stack((x[:,0]*y[:,0],x[:,1]*y[:,0]+x[:,0]*y[:,1],x[:,2]*y[:,0]+x[:,0]*y[:,2],
        x[:,3]*y[:,0]+2*x[:,1]*y[:,1]+x[:,0]*y[:,3],
        x[:,4]*y[:,0]+x[:,1]*y[:,2]+x[:,2]*y[:,1]+x[:,0]*y[:,4],
        x[:,5]*y[:,0]+2*x[:,2]*y[:,2]+x[:,0]*y[:,5]))


def unary(z,val,first,second):
    out=z*first[:,None]
    out[:,0]=val
    out[:,3:]+=second[:,None]*np.column_stack((z[:,1]**2,z[:,1]*z[:,2],z[:,2]**2))
    return out


def labels(nz,np_,shift,poles=True):
    z,w=leggauss(nz);z=np.repeat(z,np_);p=(np.tile(np.arange(np_)+shift,nz))*2*np.pi/np_
    w=np.repeat(w*2*np.pi/np_,np_)
    if poles:z=np.r_[z,1.,-1.];p=np.r_[p,0.,0.];w=np.r_[w,0.,0.]
    s=np.sqrt(np.maximum(0.,1-z*z))
    return np.column_stack((s*np.cos(p),s*np.sin(p),z)),w


class Chart:
    def __init__(self, model, pos, weights, modes):
        self.labels=pos;self.weights=weights
        # Intrinsic geodesic normal coordinates of the unit material sphere at each label.
        ix=np.argmin(np.abs(pos),axis=1);u=np.eye(3)[ix]
        u-=pos*(u*pos).sum(axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
        v=np.cross(pos,u);J=np.stack((pos,u,v,-pos,np.zeros_like(pos),-pos),axis=1)
        x,y,z=J.transpose(2,0,1);one=np.zeros_like(z);one[:,0]=1
        b=model['b'];zz=jd(z,z);U=b*one+(1-b)*zz
        q=np.sqrt(U[:,0]);root=unary(U,q,.5/q,-.25/q**3)
        inv=unary(U,1/q,-.5/q**3,.75/q**5)
        self.X=np.stack((jd(root,x),jd(root,y),z),axis=-1)
        f=Legendre(model['A']);z0=z[:,0]
        A=unary(z,f(z0),f.deriv()(z0),f.deriv(2)(z0))
        Ap=unary(z,f.deriv()(z0),f.deriv(2)(z0),f.deriv(3)(z0))
        C=(6*jd(jd(z,root),A)-jd(one-zz,jd(root,Ap)+3*(1-b)*jd(jd(z,inv),A)))/4
        self.V=np.stack((jd(A,jd(x,jd(x,x))),-jd(A,jd(y,jd(y,y))),jd(C,jd(x,x)-jd(y,y))),axis=-1)
        az=[one+0j]
        for _ in range(max(k for j,k,sig in modes)):az.append(jd(az[-1],x+1j*y))
        P=[]
        for j,k,sig in modes:
            h=Legendre.basis(j)
            hjet=unary(z,h(z0),h.deriv()(z0),h.deriv(2)(z0))
            P.append(jd(hjet,az[k].real if sig==0 else az[k].imag))
        self.P=np.stack(P,axis=-1)
        T=self.X[:,1:3]
        self.L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        self.dim=1+3*len(modes)

    def six(self,q):
        return self.X+q[0]*self.V+self.P@q[1:].reshape(-1,3)

    def row(self,d):
        # d assigns a 3-vector to each material derivative at each label.
        a=np.einsum('njc,njc->n',d,self.V)
        return np.column_stack((a,np.einsum('njk,njc->nkc',self.P,d).reshape(len(a),-1)))

    def material_modes(self):
        dT=self.L@self.V[:,1:3];T=self.L@self.X[:,1:3]
        S=T@dT.swapaxes(1,2);return np.max(np.abs(np.linalg.eigvalsh(S+S.swapaxes(1,2))))


def measured_moment(X,w):
    F=X[:,0];n=np.cross(X[:,1],X[:,2])
    s=w*np.einsum('ni,ni->n',F,n)
    volume=np.sum(s)/3;first=s@F/4
    C=(F.T*s)@F/5-np.outer(first,first)/volume
    return dict(volume=float(volume),center=first/volume,inertia=np.linalg.eigvalsh(C),horizontal_difference=float(C[0,0]-C[1,1]))
