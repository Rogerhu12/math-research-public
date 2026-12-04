"""All-direction vector covariant-acceleration cuts and an actual Cartesian material spline."""
import numpy as np
from scipy.interpolate import BSpline


class Position:
    def __init__(self,knots,count):
        self.knots=np.asarray(knots)
        t=np.r_[np.repeat(self.knots[0],5),self.knots,np.repeat(self.knots[-1],5)]
        self.b=BSpline(t,np.eye(len(t)-6)[:,3:-3],5,extrapolate=False)
        self.nrad=self.b.c.shape[1];self.count=count
        self.freq=(np.arange(1,2*count,2),np.arange(1,2*count,2),2*np.arange(count))
        self.size=3*self.nrad*count

    def bases(self,q,u):
        rad=[np.nan_to_num(self.b(q,i)) for i in range(3)]
        out=[]
        for j,f in enumerate(self.freq):
            fun=np.sin if j==1 else np.cos
            angular=[f**k*fun(u[:,None]*f+k*np.pi/2) for k in range(3)]
            out.append(np.stack([np.einsum('ni,nj->nij',rad[a],angular[b]).reshape(len(q),-1)
                                for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]))
        return out

    def move(self,Y,q,u,coef,columns=False):
        b=self.bases(q,u);corners=np.split(coef,3);Z=Y.copy()
        for i in range(3):Z[:,:,i]+=b[i]@corners[i]
        if not columns:return Z
        n=self.nrad*self.count
        D=np.zeros((*Y.shape,self.size))
        for i in range(3):D[:,:,i,i*n:(i+1)*n]=b[i]
        return Z,D


def acceleration(Y,metric,q):
    p,l,pl,ll=metric.first(q)
    ext=(slice(None),)+(None,)*(Y.ndim-2)
    p,l,pl,ll=[v[ext] for v in (p,l,pl,ll)]
    return np.stack(((Y[3]-ll*Y[1])/l**2,(Y[4]-pl*Y[2])/(p*l),
                     (Y[5]+p**2*pl/l**2*Y[1])/p**2))


def angular_maximum(H,count=32,quartic=False):
    A,M,C=H;b=(A+C)/2;c=(A-C)/2;d=M
    angles=2*np.pi*np.arange(count)/count
    norm2=lambda v:np.einsum('...i,...i->...',v,v)
    p=np.sum(b*c,axis=1);q=np.sum(b*d,axis=1);e=np.sum(c*d,axis=1)
    cc=norm2(c);dd=norm2(d)
    # |b+c cos t+d sin t|^2 only uses the five harmonics 0,1,2.
    squared=(norm2(b)+(cc+dd)/2)[:,None]+2*p[:,None]*np.cos(angles)+2*q[:,None]*np.sin(angles)
    squared+=(cc-dd)[:,None]/2*np.cos(2*angles)+e[:,None]*np.sin(2*angles)
    ix=squared.argmax(axis=1);angle=angles[ix]
    lower=np.sqrt(np.maximum(0.,squared[np.arange(len(b)),ix]))
    # Norm is convex. The linear interpolant of the vector arc gives an upper
    # bound once its vector second-derivative interpolation error is added.
    upper=lower+(np.sqrt(cc)+np.sqrt(dd))*(2*np.pi/count)**2/8
    if quartic:
        for j in range(len(b)):
            g=dd[j]-cc[j];p0=p[j];q0=q[j];e0=e[j]
            co=[e0-q0,-2*(p0+g),-6*e0,2*(g-p0),q0+e0]
            roots=np.roots(np.trim_zeros(co,'f')) if any(co) else []
            real=[z.real for z in roots if abs(z.imag)<1e-8*(1+abs(z.real))]
            test=np.r_[angle[j],np.pi,2*np.arctan(real)]
            h=b[j]+np.cos(test)[:,None]*c[j]+np.sin(test)[:,None]*d[j]
            w=norm2(h);best=w.argmax();angle[j]=test[best];lower[j]=np.sqrt(w[best])
            upper[j]=max(upper[j],lower[j])
    return lower,upper,angle


def acceleration_gradient(H,columns,t):
    V=np.stack(((1+np.cos(t))/2,np.sin(t),(1-np.cos(t))/2))
    h=np.einsum('kn,knj->nj',V,H);norm=np.linalg.norm(h,axis=1)
    w=h/np.maximum(norm,1e-13)[:,None]
    return norm,np.einsum('ni,kn,knij->nj',w,V,columns)


def proper_tangent_rows(Y,D,metric,q):
    p,l,_,_=metric.first(q);s=np.stack((l,p),axis=1)
    F=Y[1:3].transpose(1,2,0)/s[:,None,:]
    E,sv,V=np.linalg.svd(F,full_matrices=False);polar=E@V
    J=D[1:3].transpose(1,2,0,3)/s[:,None,:,None]
    G=np.einsum('nci,ncjk->nijk',polar,J)
    # At the base the upper singular value and the lower projected symmetric
    # value have the same eigenvectors. In either sign the ray is affine.
    rows=[]
    for i in range(2):
        v=V[:,i];d=np.einsum('ni,nijk,nj->nk',v,G,v)
        rows.extend(((sv[:,i]-1,d),(1-sv[:,i],-d)))
    return rows


def metric_window(Y,metric,q,base):
    p,l,_,_=metric.first(q);den=np.stack((l,p),axis=1)
    T=Y[1:3].transpose(1,2,0)/den[:,None,:]
    U=base[1:3].transpose(1,2,0)/den[:,None,:]
    E,_,V=np.linalg.svd(U,full_matrices=False)
    B=(E@V).transpose(0,2,1)@T
    lower=np.linalg.eigvalsh((B+B.transpose(0,2,1))/2)[:,0]
    normal=np.cross(base[2],base[1]);normal/=np.linalg.norm(normal,axis=1)[:,None]
    leakage=np.linalg.norm(np.einsum('ni,nij->nj',normal,T),axis=1)
    # A pointwise rigorous implication for exact input data when lower is positive.
    sinbound=np.minimum(1.,leakage/np.maximum(1e-9,lower))
    eta=np.sqrt(2.)*sinbound/np.sqrt(1+np.sqrt(np.maximum(0.,1-sinbound**2)))
    return lower,eta
