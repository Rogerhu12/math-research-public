"""Insert a rigid copy of a material disk of the true initial surface in a measured closed torus."""
import numpy as np


def polar(T,n):
    w,V=np.linalg.eigh(T@T.T)
    if w[0]<=0:raise ArithmeticError('singular initial disk coordinate')
    E=((V*w**(-.5))@V.T)@T
    return E,n


def step(z):
    z=np.clip(z,0.,1.)
    return z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2,60*z*(1-z)*(1-2*z)


def cutoff(X,r,width):
    length=np.linalg.norm(X,axis=1)
    safe=np.maximum(length,.5*r*np.exp(-width))
    z=np.clip(np.log(r/safe)/width,0.,1.)
    f,fp,fpp=step(z)
    d=-fp/(width*safe);dd=(fp/width+fpp/width**2)/safe**2
    unit=X/safe[:,None];ratio=d/safe
    return f,d[:,None]*unit,(dd-ratio)[:,None,None]*unit[:,:,None]*unit[:,None,:]+ratio[:,None,None]*np.eye(3)


def clipped_height(h,a):
    # Integral of a C2 switch in its transition. The exact plateau is 3a/4.
    size=np.abs(h);x=np.clip(2*size/a-1.,0.,1.)
    f,df,_=step(x)
    integral=x-x**6+3*x**5-2.5*x**4
    value=np.where(size<=a/2,h,np.sign(h)*a*(.5+.5*integral))
    return value,1-f,-np.sign(h)*2*df/a


def periodic_difference(q):
    d=(q+.5)%1.-.5
    x=(abs(d)-.16)/.22
    f,df,_=step(x)
    return d*(1-f),1-f-abs(d)*df/.22


class InitialDisk:
    def __init__(self,initial,p):
        self.evaluate=initial;self.p=p.copy()
        X,T,n,N=initial(p[None,:])
        self.origin=X[0];self.E,self.axis=polar(T[0],n[0])
        self.at_center=np.linalg.inv(T[0]@self.E.T)

    def chart(self,z):
        # Continue the local positive projection inverse from the center.
        q=np.broadcast_to(self.p,(len(z),2)).copy();inv=np.broadcast_to(self.at_center,(len(q),2,2)).copy()
        for a in (.5,1.):
            q+=.5*np.einsum('ni,nij->nj',z,inv)
            for j in range(12):
                X,T,n,N=self.evaluate(q%1.)
                A=T@self.E.T;inv=np.linalg.inv(A);angle=n@self.axis
                if angle.min()<=.35:raise ArithmeticError('left the chosen branch of the initial graph')
                residual=(X-self.origin)@self.E.T-a*z
                if abs(residual).max()<2e-12:break
                q-=np.einsum('ni,nij->nj',residual,inv)
            else:raise ArithmeticError('initial graph inverse did not converge')
        height=(X-self.origin)@self.axis
        slope=(inv@(T@self.axis)[:,:,None])[:,:,0]
        b=-T@N.swapaxes(1,2)
        Hess=(inv@((b+b.swapaxes(1,2))/2)@inv.swapaxes(1,2))/angle[:,None,None]
        return q,height,slope,Hess,inv


class Section:
    def __init__(self,initial,raw,p,c,E,axis,q,R):
        F,T,n,N=raw;self.raw=raw;self.q=q
        self.which=np.linalg.norm(F-c,axis=1)<R
        if not self.which.any():return
        ii=self.which;X=F[ii]-c;z=X@E.T
        qi,h,g,B,iq=initial.chart(z)
        self.E=E;self.axis=axis;self.X=X
        self.dist=h-X@axis;self.grad=g@E-axis
        self.Hess=E.T@B@E
        self.Dq,dp=periodic_difference(qi-q[ii])
        Du=T[ii]@E.T@iq
        self.Jdiff=(Du-np.eye(2))*dp[:,None,:]
        self.b=-T[ii]@N[ii].swapaxes(1,2)

    def apply(self,radius,width,gain,clip):
        F,T,n,N=self.raw;Y,U,m,W,Q,J=[a.copy() for a in (F,T,n,N,self.q,np.broadcast_to(np.eye(2),(len(F),2,2)))]
        if not self.which.any():return (Y,U,m,W),Q,J
        ii=self.which;X=self.X;axis=self.axis
        f,df,ff=cutoff(X,radius,width);f*=gain;df*=gain;ff*=gain
        v,v1,v2=clipped_height(self.dist,clip)
        dv=v1[:,None]*self.grad
        Hv=v1[:,None,None]*self.Hess+v2[:,None,None]*self.grad[:,:,None]*self.grad[:,None,:]
        delta=f*v
        dphi=df*v[:,None]+f[:,None]*dv
        Hphi=ff*v[:,None,None]+f[:,None,None]*Hv+df[:,:,None]*dv[:,None,:]+dv[:,:,None]*df[:,None,:]
        Y[ii]=F[ii]+delta[:,None]*axis
        U[ii]=T[ii]+(T[ii]@dphi[:,:,None])*axis
        nor=np.cross(U[ii,0],U[ii,1])
        orient=np.sign(np.einsum('ni,ni->n',np.cross(T[ii,0],T[ii,1]),n[ii]))
        G=U[ii]@U[ii].swapaxes(1,2);length=np.linalg.norm(nor,axis=1)
        if length.min()<=1e-11:raise ArithmeticError('rank loss in physical graph')
        m[ii]=orient[:,None]*nor/length[:,None]
        nJ=n[ii]+np.einsum('ni,ni->n',dphi,n[ii])[:,None]*axis
        b=(self.b*np.einsum('ni,ni->n',m[ii],nJ)[:,None,None]
           +(m[ii]@axis)[:,None,None]*(T[ii]@Hphi@T[ii].swapaxes(1,2)))
        W[ii]=-b@np.linalg.solve(G,U[ii])
        Q[ii]+=f[:,None]*self.Dq
        dweight=(T[ii]@df[:,:,None])[:,:,0]
        J[ii]+=f[:,None,None]*self.Jdiff+dweight[:,:,None]*self.Dq[:,None,:]
        return (Y,U,m,W),Q%1.,J
