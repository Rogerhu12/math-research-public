"""Positive clamped angular coordinates and full six-jet pullback for an actual R937 shape."""
from functools import lru_cache
import numpy as np
from scipy import sparse
from r937_global_compatible_projection_of_material_tangent_frames import periodic
from r937_actual_fixed_target_and_whole_shell_principal_steps import (
    target,read,PORTS,END,WIDTH,TRIM,variable,meridian,cutoff,START,SPAN)


def cdff(x):
    """Integral from -infinity of the centered cardinal cubic; use reflection on the right."""
    z=np.minimum(-abs(x),0.)
    lower=(np.maximum(z+2,0.)**4-4*np.maximum(z+1,0.)**4)/24
    return np.where(x<=0,lower,1.-lower)


def angle_parts(p,n):
    h=2*np.pi/n
    u=(p%(2*np.pi))/h
    j=np.arange(n)
    w=u[...,None]-j
    A=sum(cdff(w+k)-cdff(-j+k) for k in (-n,0,n))*h
    B,Bp,_=periodic(p,n)
    # Differentiate w_j=1+a_j-mean(a); the first column multiplied by each radial factor is a free twist.
    return (np.concatenate([np.ones_like(u)[...,None],A-A.mean(axis=-1,keepdims=True)],axis=-1),
            np.concatenate([np.zeros_like(u)[...,None],B-B.mean(axis=-1,keepdims=True)],axis=-1),
            np.concatenate([np.zeros_like(u)[...,None],Bp-Bp.mean(axis=-1,keepdims=True)],axis=-1))


def dot(a,b):return np.einsum('...i,...i->...',a,b)


class AngularMap:
    def __init__(self,clock,n,q=None):
        self.clock=clock;self.n=n
        self.q=np.zeros((clock.n,n+1)) if q is None else np.asarray(q,dtype=float).reshape(clock.n,n+1)
        a=self.q[:,1:]
        self.floor=float(min(1.,(1.+a-a.mean(axis=1,keepdims=True)).min()))
        if not np.isfinite(self.q).all() or self.floor<=0:raise ValueError('nonpositive angular density')

    def matrices(self,t,p):
        R=self.clock.rows(t);A=angle_parts(p,self.n);ans=[]
        for i,j in ((1,0),(0,1)):
            # The sparse radial support is shared by the twist and all angular components.
            rr,cc=np.nonzero(R[i])
            vals=R[i][rr,cc,None]*A[j][rr]
            col=cc[:,None]*(self.n+1)+np.arange(self.n+1)
            ans.append(sparse.csr_matrix((vals.ravel(),(np.repeat(rr,self.n+1),col.ravel())),
                                          shape=(len(t),self.q.size)))
        return ans

    def forward(self,t,p):
        t,p=np.broadcast_arrays(t,p);Rc=[r@self.q for r in self.clock.rows(t)]
        A=angle_parts(p,self.n)
        return np.stack((p+dot(Rc[0],A[0]),dot(Rc[1],A[0]),1+dot(Rc[0],A[1]),
                         dot(Rc[2],A[0]),dot(Rc[1],A[1]),dot(Rc[0],A[2])),axis=-1)

    def inverse(self,t,p):
        t,p=np.broadcast_arrays(t,p)
        R=self.clock.rows(t)[0]@self.q;lo=p-R[...,0]-2*np.pi;hi=p-R[...,0]+2*np.pi
        theta=p.copy()
        for it in range(64):
            A,B,_=angle_parts(theta,self.n)
            f=theta+dot(R,A)-p;d=1.+dot(R,B)
            if np.max(abs(f))<=4.e-14:break
            lo=np.where(f<0,theta,lo);hi=np.where(f>0,theta,hi)
            new=theta-f/d
            theta=np.where((new>=lo)&(new<=hi),new,(lo+hi)/2)
        y=self.forward(t,theta);err=float(np.max(abs(y[...,0]-p)))
        if err>2.e-12 or not np.isfinite(y).all() or y[...,2].min()<self.floor-1.e-12:
            raise ArithmeticError('angular inverse defect or inconsistent positivity')
        st=-y[...,1]/y[...,2];sp=1./y[...,2]
        tt=-(y[...,3]+2*y[...,4]*st+y[...,5]*st**2)/y[...,2]
        tp=-(y[...,4]+y[...,5]*st)*sp/y[...,2];pp=-y[...,5]*sp**2/y[...,2]
        return theta,st,sp,tt,tp,pp


class Registered:
    def __init__(self,base,chart):
        self.base=base;self.chart=chart

    def field(self,t,p):
        t,p=np.broadcast_arrays(t,p);shape=t.shape
        t=t.ravel();p=p.ravel();rows=[]
        for k in range(0,len(t),192):
            x=t[k:k+192];a=p[k:k+192]
            th,st,sp,stt,stp,spp=self.chart.inverse(x,a)
            y=self.base.field(x,th);v=y[:,2]
            st,sp,stt,stp,spp=[q[:,None] for q in (st,sp,stt,stp,spp)]
            rows.append(np.stack((y[:,0],y[:,1]+st*v,sp*v,
                y[:,3]+2*st*y[:,4]+st**2*y[:,5]+stt*v,
                sp*(y[:,4]+st*y[:,5])+stp*v,y[:,5]*sp**2+spp*v),axis=1))
        return np.concatenate(rows).reshape(shape+(6,3))


@lru_cache(maxsize=12)
def fixed_values(radial):
    """D' from the actual eight public seeds and the same low/return switches as target()."""
    t=np.asarray(radial,dtype=float);eq=2*np.pi*np.arange(8)/8
    y,_=read(list(PORTS),np.zeros(3),np.zeros(3),t[:,None],eq[None,:])
    C=dot(y[...,2,:],y[...,2,:]).mean(axis=1)
    Ct=2*dot(y[...,2,:],y[...,4,:]).mean(axis=1)
    mask=t>=END-3*WIDTH*TRIM
    if mask.any():
        s=variable(t[mask],(1,0,0));rho,_,w=meridian(s);v=(rho*rho)
        cut=cutoff((w-2*WIDTH)/WIDTH)
        Ct[mask]=v.at(1,0,0)+(Ct[mask]-v.at(1,0,0))*cut.value+(C[mask]-v.value)*cut.at(1,0,0)
        C[mask]=v.value+(C[mask]-v.value)*cut.value
    low=t<=START+SPAN*WIDTH;C[low]=.825**2;Ct[low]=0.
    c,m,D=target(t,np.zeros(3))
    if np.max(abs(C-D**2))>2.e-12:raise ArithmeticError('different frozen angular coefficient')
    return c,m,D,Ct/(2*D)


def sampled(g,t,tol=0.):
    """Unregistered shape data on fixed physical labels. Report every invariant on its actual latitude."""
    r,ix,counts=np.unique(t,return_inverse=True,return_counts=True)
    c,m,D,Dt=[v[ix] for v in fixed_values(tuple(r))]
    X,V,W=g[:,1],g[:,2],g[:,5];G=dot(V,V);v=np.sqrt(G);F=dot(X,V);q=F/G
    u=X-q[:,None]*V;mu=np.linalg.norm(u,axis=1);e=u/mu[:,None]
    if not np.isfinite(g).all() or min(mu.min(),v.min(),m.min(),D.min())<=0:
        raise ArithmeticError('singular meridional coframe')
    mk=dot(u,W)/G
    periods=np.bincount(ix,weights=v/D)/counts
    return dict(c=c,m=m,D=D,Dt=Dt,u=u,e=e,mu=mu,G=G,v=v,F=F,q=q,mk=mk,
                At=F/(D*v)-c,Ap=v/D,rad=r,ix=ix,periods=periods,
                radial_error=mu**2/m**2-1,curvature_error=(mk+Dt/D)*D/m)


def summary(s,t,p):
    def worst(y):
        i=int(np.argmax(abs(y)))
        return dict(value=float(y[i]),t=float(t[i]),theta=float(p[i]))
    return dict(radial_schur=worst(s['radial_error']),latitude_curvature=worst(s['curvature_error']),
        largest_full_circle_quadrature_error=float(np.max(abs(s['periods']-1.))),
        exact_registration_necessary_rows_only=True,
        sampled_angular_registration_eta_floor=float(np.max(abs(s['radial_error']))))


def normalized(y,z,fwd):
    rt=fwd[:,1];rp=fwd[:,2];X=y[:,1];V=y[:,2]
    U=(X-(rt+z['c'])[:,None]/rp[:,None]*V)/z['m'][:,None];W=V/(z['D']*rp)[:,None]
    mat=np.stack((U,W),axis=1);e=np.linalg.eigvalsh(mat@mat.swapaxes(1,2))
    if np.any(e<=0) or not np.isfinite(e).all():raise ArithmeticError('singular trial')
    return e-1.
