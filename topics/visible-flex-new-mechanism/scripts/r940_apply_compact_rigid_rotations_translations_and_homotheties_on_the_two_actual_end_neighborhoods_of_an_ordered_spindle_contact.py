"""Exact Cartesian two-jets for local rigid rotations, translations and positive radial dilations."""
import numpy as np
import r940_release_the_depth_derivative_of_a_marked_spindle_metric_ray_and_bound_its_complete_oriented_support_against_the_true_polar_disk as guard
from r940_apply_a_true_two_dimensional_spindle_graph_with_a_fixed_horizontal_normal_and_a_flat_normal_depth_window import smooth


def unit(x):
    x=np.asarray(x,float);n=np.linalg.norm(x)
    if n<1.e-13:raise ValueError("Missing physical direction")
    return x/n


def frame(axis,other=None):
    a=unit(axis);b=np.eye(3)[np.argmin(abs(a))] if other is None else unit(other)
    b=unit(b-(b@a)*a)
    return np.array([a,b,np.cross(a,b)])


def cross_matrix(a):
    x,y,z=a
    return np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])


class Plateau:
    def __init__(self,C,kind,direction,rotation,widths,flat=.45):
        self.center=np.asarray(C,float);self.kind=str(kind);self.axis=unit(direction)
        self.rotation=frame(rotation[0],rotation[1])
        self.depth,self.width,self.height=self.widths=np.asarray(widths,float)
        self.flat=float(flat)
        if not 0<self.flat<1 or min(self.widths)<=0:raise ValueError("Invalid compact plateau")
        self.form=self.rotation.T@np.diag(self.widths**-2)@self.rotation
        if self.kind=='rotation':
            if abs(abs(self.axis@self.rotation[0])-1)>1e-11 or self.width!=self.height:
                raise ValueError("The rotating cutoff must be a spheroid about the rotation vector")
            self.axis=self.rotation[0].copy()*(1. if self.axis@self.rotation[0]>0 else -1.)
            self.L=cross_matrix(self.axis)
        elif self.kind=='translation':self.L=np.zeros((3,3))
        elif self.kind=='scale':self.L=np.eye(3)
        else:raise ValueError(self.kind)

    def bound(self,c):
        # Rotations preserve the cutoff radius exactly. The other two preserve
        # the ordering on each translation line or radial half-line.
        D=15/(8*(1-self.flat))
        if self.kind=='rotation':return 1.
        if self.kind=='translation':return 1-abs(c)*D*np.linalg.norm(self.rotation@self.axis/self.widths)
        return 1-abs(c)*(1+D)

    def active(self,X):
        g=(X-self.center)@self.rotation.T/self.widths
        return np.sum(g*g,axis=1)<1.

    def window(self,X):
        u=X-self.center
        ar=u@self.form
        rr=np.sqrt(np.maximum(np.sum(ar*u,axis=1),0.))
        w,d,dd=smooth((1-rr)/(1-self.flat))
        sel=(rr>self.flat)&(rr<1.)
        g=np.zeros_like(X);H=np.zeros((len(X),3,3))
        if np.any(sel):
            q=ar[sel]/rr[sel,None]
            h=(self.form[None,:,:]-q[:,:,None]*q[:,None,:])/rr[sel,None,None]
            first=-d[sel]/(1-self.flat);second=dd[sel]/(1-self.flat)**2
            g[sel]=first[:,None]*q
            H[sel]=second[:,None,None]*q[:,:,None]*q[:,None,:]+first[:,None,None]*h
        return w,g,H

    def velocity(self,X):
        u=X-self.center;w,g,h=self.window(X)
        d=np.tile(self.axis,(len(X),1)) if self.kind=='translation' else u@self.L.T
        J=w[:,None,None]*self.L+d[:,:,None]*g[:,None,:]
        H=(d[:,:,None,None]*h[:,None,:,:]+self.L[None,:,:,None]*g[:,None,None,:]+
           self.L[None,:,None,:]*g[:,None,:,None])
        return w[:,None]*d,J,H

    def geometry(self,X,c):
        if self.kind!='rotation':
            v,J,H=self.velocity(X)
            return X+c*v,np.eye(3)+c*J,c*H
        u=X-self.center;w,g,h=self.window(X)
        phi=c*w;g=c*g;h=c*h
        R=np.eye(3)+np.sin(phi)[:,None,None]*self.L+(2*np.sin(phi/2)**2)[:,None,None]*(self.L@self.L)
        Ru=np.einsum('nij,nj->ni',R,u);qd=Ru@self.L.T;qdd=qd@self.L.T
        JR=self.L@R
        J=R+qd[:,:,None]*g[:,None,:]
        H=(JR[:,:,:,None]*g[:,None,None,:]+JR[:,:,None,:]*g[:,None,:,None]+
           qdd[:,:,None,None]*g[:,None,:,None]*g[:,None,None,:]+qd[:,:,None,None]*h[:,None,:,:])
        return self.center+Ru,J,H

    def apply(self,W,c):
        if abs(c)<1e-18:return W
        V=W.copy();ids=np.flatnonzero(self.active(W[0]))
        for i in range(0,len(ids),400):
            a=ids[i:i+400];q,J,H=self.geometry(W[0,a],c);V[0,a]=q
            for k in (1,2):V[k,a]=np.einsum('nab,nb->na',J,W[k,a])
            for j,k,n in ((1,1,3),(1,2,4),(2,2,5)):
                V[n,a]=np.einsum('nab,nb->na',J,W[n,a])+np.einsum('nabc,nb,nc->na',H,W[j,a],W[k,a])
        return V

    def move(self,X,N,c):
        y,J,_=self.geometry(X,c)
        m=np.linalg.solve(J.transpose(0,2,1),N[:,:,None])[:,:,0]
        return y,m/np.linalg.norm(m,axis=1)[:,None]


def pencil(F,P,N,V,k,metric=False):
    out=np.zeros(len(P));ix=np.flatnonzero(F.active(P))
    if not len(ix):return out
    _,J,H=F.velocity(P[ix]);v=V[ix];n=N[ix]
    t=np.einsum('ni,nij,nj->n',v,J,v)
    if metric:out[ix]=2*k[ix]*t
    else:out[ix]=k[ix]*(np.einsum('ni,nij,nj->n',n,J,n)-2*t)-np.einsum('na,nabc,nb,nc->n',n,H,v,v)
    return out


def contact_rows(F,edges,r):
    z=[]
    for sg,_,P,N,mask,*_ in edges:
        v,J,_=F.velocity(P);n=N[0];nd=-J[0].T@n;nd-=n*(n@nd)
        d=P[1]*mask[1]-P[0]*mask[0];dv=v[1]*mask[1]-v[0]*mask[0]
        z.append(2*sg*r*((nd*mask[0])@d+(n*mask[0])@dv)-2*d@dv)
    return np.asarray(z)


def chain(W,fs,c):
    for f,a in zip(fs,c):
        if a:W=f.apply(W,a)
    return W


def signed_after(edges,fs,c,r):
    X=np.stack([e[2] for e in edges]);N=np.stack([e[3] for e in edges]);mask=np.stack([e[4] for e in edges])
    shape=X.shape;X=X.reshape(-1,3);N=N.reshape(-1,3)
    for f,a in zip(fs,c):
        if a:X,N=f.move(X,N,a)
    X=X.reshape(shape)*mask;N=N.reshape(shape)*mask
    d=X[:,1]-X[:,0];sg=np.array([e[0] for e in edges])
    dd=np.sum(d*d,axis=1);sig=sg*np.sum(N[:,0]*d,axis=1)
    far=(2*r*sig-dd)/(r+np.linalg.norm(d-r*sg[:,None]*N[:,0],axis=1))
    inv=np.divide(2*sig,dd,out=np.zeros_like(sig),where=dd>1e-18)
    return far,inv
