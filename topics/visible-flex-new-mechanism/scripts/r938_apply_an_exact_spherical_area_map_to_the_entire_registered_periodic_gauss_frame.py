"""Compose finite generating-function maps on the sphere without changing the two hard rim collars."""
import hashlib
import numpy as np
from r938_carry_the_first_short_turn_and_vary_the_complete_longitude_by_period_preserving_angular_functions import Shear,TAU


def smooth(x):
    z=np.clip(x,0.,1.);m=z*(1-z)
    # Use the small endpoint distance in the degree-eleven polynomial.
    a=np.minimum(z,1-z)
    v=a**6*(462+a*(-1980+a*(3465+a*(-3080+a*(1386-252*a)))))
    return np.where(z<=.5,v,1-v),2772*m**5,13860*m**4*(1-2*z)


class SphericalMap:
    def __init__(self,sigma,bands,step):
        self.sigma=float(sigma);self.lo,self.a,self.b,self.hi=map(float,bands);self.step=float(step)
        if not (0<self.sigma<=1 and -1<self.lo<self.a<=self.b<self.hi<1):raise ValueError('Invalid Hamiltonian plateau')
        # sup s'=2772/1024; g has the additional factor 2 from sin(2 theta).
        self.derivative_bound=(2*2772/1024/self.sigma)*(2772/1024)/min(self.a-self.lo,self.hi-self.b)
        self.monotonicity=1-abs(self.step)*self.derivative_bound
        if self.monotonicity<=.08:raise ValueError('One finite generating map lacks a positive implicit derivative')
    def g(self,x):
        s=np.sin(2*x);c=np.cos(2*x);u=.5*(1+s/self.sigma)
        f,d,dd=smooth(u);p=c/self.sigma;q=-2*s/self.sigma
        return 2*f-1,2*d*p,2*(dd*p*p+d*q)
    def chi(self,z):
        left=z<(self.a+self.b)/2
        width=np.where(left,self.a-self.lo,self.hi-self.b)
        arg=np.where(left,z-self.lo,self.hi-z)/width
        q,d,dd=smooth(arg);return q,np.where(left,d/width,-d/width),dd/(width*width)
    def advance(self,theta,z,phi,derivative,h=None):
        h=self.step if h is None else h
        if abs(h)>abs(self.step)*(1+1e-12):raise ValueError('Unverified step size')
        g,gp,gpp=self.g(theta);zz=z.copy()
        for i in range(9):
            chi,c1,c2=self.chi(zz);den=1+h*gp*c1
            res=zz+h*gp*chi-z
            if np.max(abs(res),initial=0)<4e-15:break
            zz-=res/den
        chi,c1,c2=self.chi(zz);den=1+h*gp*c1;res=zz+h*gp*chi-z
        if np.max(abs(res),initial=0)>4e-13:raise ArithmeticError('Unresolved generating function equation')
        th=theta+h*g*c1;phi=phi-h*g*(zz*c1-chi)
        if derivative is None:return th,zz,phi,None
        dt,dz=derivative;newz=(dz-(h*gpp*chi)[:,None]*dt)/den[:,None]
        newth=den[:,None]*dt+(h*g*c2)[:,None]*newz
        return th,zz,phi,(newth,newz)
    def path(self,theta,z,phi,derivative,count,save=()):
        # Identity or fixed-frame plateau points require no scalar solves in any composition.
        if count<0:raise ValueError('Negative composition count')
        active=((z>self.lo)&(z<self.hi))&~((abs(np.sin(2*theta))>=self.sigma)&(z>=self.a)&(z<=self.b))
        plateau=((abs(np.sin(2*theta))>=self.sigma)&(z>=self.a)&(z<=self.b))
        ids=np.flatnonzero(active);q=theta[ids].copy();r=z[ids].copy();p=phi[ids].copy()
        der=None if derivative is None else tuple(v[ids].copy() for v in derivative)
        def current(step):
            th=theta.copy();zz=z.copy();ang=phi.copy()
            th[ids]=q;zz[ids]=r;ang[ids]=p;ang[plateau]+=step*self.step*np.sign(np.sin(2*theta[plateau]))
            if derivative is None:return th,zz,ang,None
            d=[v.copy() for v in derivative]
            for k,a in enumerate(der):d[k][ids]=a
            return th,zz,ang,d
        for i in range(count+1):
            if i in save or i==count:yield i,current(i)
            if i<count and len(ids):q,r,p,der=self.advance(q,r,p,der)


class MappedFrame:
    def __init__(self,S,sigma,bands,step,count):
        self.S=S;self.g=S.g;self.C=S.C;self.T=S.T;self.breaks=S.breaks
        self.map=SphericalMap(sigma,bands,step);self.count=int(count)
        if self.count<0:raise ValueError('Negative count')
    def radial(self,y):return self.S.radial(y)
    def evaluate(self,y,u):
        y,u=np.broadcast_arrays(y,u);shape=y.shape
        W=self.S.evaluate(y,u)
        N=W['N'].reshape(-1,3);q=W['N_u'].reshape(-1,3);r=W['N_y'].reshape(-1,3)
        th=np.arctan2(N[:,1],N[:,0]);z=N[:,2];phi=W['phi'].ravel()
        t0=np.column_stack((np.cross(N,q)[:,2],np.cross(N,r)[:,2]))/(1-z*z)[:,None]
        z0=np.column_stack((q[:,2],r[:,2]))
        _,(th,z,phi,(dth,dz))=next(self.map.path(th,z,phi,(t0,z0),self.count))
        b=np.sqrt(1-z*z);ct=np.cos(th);st=np.sin(th)
        n=np.column_stack((b*ct,b*st,z));az=np.column_stack((-st,ct,np.zeros(len(z))));bz=np.cross(n,az)
        e=np.cos(phi)[:,None]*az+np.sin(phi)[:,None]*bz;T=np.cross(n,e)
        dN=(b[:,None,None]*dth[:,None,:])*az[:,:,None]+(dz[:,None,:]/b[:,None,None])*bz[:,:,None]
        nu=dN[:,:,0];ny=dN[:,:,1];sample,inv=np.unique(y.ravel(),return_inverse=True)
        _,P,t,K,*_=self.radial(sample);P=P[inv,None];t=t[inv,None];K=K[inv,None]
        pair=lambda a,b:np.sum(a*b,axis=-1)[:,None]
        eu=t*T-pair(nu,e)*n;ey=-pair(ny,e)*n;Tu=-t*e-pair(nu,T)*n;Ty=-pair(ny,T)*n
        uu=P*(ey-t*e);vt=P*Tu
        vals=dict(N=n,e=e,T=T,N_u=nu,N_y=ny,e_u=eu,e_y=ey,T_u=Tu,T_y=Ty,Uu=P*e,Uy=P*T,
            Uu_y=uu,Uy_u=vt,Uu_u=P*eu,Uy_y=P*(Ty-t*T),curl=uu-vt,div=P*(eu+Ty-t*T),
            gauss_area=pair(n,np.cross(nu,ny))[:,0],target_area=(P*P*K)[:,0],height=z,longitude=th,phi=phi,
            base_density=W['j'].ravel(),new_longitude_u=dth[:,0])
        return {k:v.reshape((*shape,*v.shape[1:])) for k,v in vals.items()}
    def archive(self,path,prior,hard):
        m=self.map
        np.savez_compressed(path,prior_sha256=prior,source_frame_sha256=hard,sigma=m.sigma,bands=[m.lo,m.a,m.b,m.hi],step=m.step,count=self.count)
    @classmethod
    def load(cls,raw,prior,path):
        with np.load(path,allow_pickle=False) as f:
            for p,k in [(raw,'source_frame_sha256'),(prior,'prior_sha256')]:
                with open(p,'rb') as fd:h=hashlib.file_digest(fd,'sha256').hexdigest()
                if h!=str(f[k]):raise ValueError('Different registered source')
            return cls(Shear.load(raw,prior),float(f['sigma']),f['bands'],float(f['step']),int(f['count']))
