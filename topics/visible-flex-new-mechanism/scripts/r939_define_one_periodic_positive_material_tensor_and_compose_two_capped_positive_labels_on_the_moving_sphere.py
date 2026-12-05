"""A single positive frozen tensor in common material coordinates, with exact spherical caps."""
import numpy as np
from scipy.interpolate import CubicSpline,BSpline
from r939_solve_one_global_integrable_height_while_moving_both_real_poles_and_preserving_their_exact_spherical_disks import Height
TAU=2*np.pi


def gate(x):
    w=np.clip(x,0,1)
    return w**3*(10-15*w+6*w*w),30*w*w*(1-w)**2


class Reference:
    def __init__(self,s,u,g,S,pole):
        self.rad=np.unique(s);self.ang=np.unique(u);self.S=S;self.pole=pole
        nr,na=len(self.rad),len(self.ang)
        if len(u)!=nr*na or not np.array_equal(u,np.tile(self.ang,nr)):raise ValueError('material grid')
        self.h=TAU/na;self.u0=self.ang[0]
        if np.max(abs(self.ang-(self.u0+self.h*np.arange(na))))>2e-12:raise ValueError("uniform periodic angular net required")
        p=self.radius(s)[0]
        P=np.stack([np.ones(len(p)),p],axis=-1)
        c=np.linalg.cholesky(g/P[:,:,None]/P[:,None,:])
        z=np.stack([np.log(c[:,0,0]),c[:,1,0],np.log(c[:,1,1])],axis=-1).reshape(nr,na,3)
        a=CubicSpline(np.r_[self.ang,self.ang[0]+TAU],np.concatenate([z,z[:,:1]],axis=1),axis=1,bc_type='periodic')
        self.C=CubicSpline(self.rad,a.c.transpose(2,0,1,3),axis=0,bc_type='natural').c

    def radius(self,s):
        z=(self.pole-np.abs(s))/self.S
        # Equal exactly the given round meridian radius on the hard disks, and constant through the middle.
        w,wp=gate((z-.735)/.6)
        p=self.S*((1-w)*np.sin(z)+w)
        dp=-np.sign(s)*((1-w)*np.cos(z)+wp*(1-np.sin(z))/.6)
        return p,dp

    def jets(self,s,u):
        j=np.minimum(np.searchsorted(self.rad,s,side='right')-1,len(self.rad)-2).clip(0)
        a=((u-self.u0)%TAU)/self.h;k=np.floor(a).astype(int)%len(self.ang)
        dr=s-self.rad[j];du=(a-np.floor(a))*self.h
        def powers(x):return np.stack([x**3,x*x,x,np.ones_like(x)],axis=-1),np.stack([3*x*x,2*x,np.ones_like(x),0*x],axis=-1)
        B,Bs=powers(dr);W,Wu=powers(du)
        C=self.C[:,j,:,k,:]
        # Advanced radial/angular indices share the leading point index.
        if C.shape!=(len(s),4,4,3):raise ValueError(('spline cells',C.shape))
        v=np.einsum('nikd,ni,nk->nd',C,B,W);vs=np.einsum('nikd,ni,nk->nd',C,Bs,W);vu=np.einsum('nikd,ni,nk->nd',C,B,Wu)
        phase=(self.pole-abs(s))/self.S;w,wd=gate((phase-.666)/.018);wd*=(-np.sign(s)/(.018*self.S))
        vs=w[:,None]*vs+wd[:,None]*v;vu*=w[:,None];v*=w[:,None]
        p,dp=self.radius(s)
        a,m,c=np.exp(v[:,0]),v[:,1],np.exp(v[:,2])
        L=np.zeros((len(s),2,2));L[:,0,0]=a;L[:,1,0]=p*m;L[:,1,1]=p*c
        G=L@L.swapaxes(-1,-2)
        def der(z,d):
            U=np.zeros_like(L);U[:,0,0]=a*z[:,0];U[:,1,0]=p*z[:,1]+d*m;U[:,1,1]=(p*z[:,2]+d)*c
            H=U@L.swapaxes(-1,-2);return H+H.swapaxes(-1,-2)
        return G,der(vs,dp),der(vu,0.)


class Labels:
    def __init__(self,S,nrad,deg):
        self.bas=Height(S,nrad,deg);self.n=self.bas.n;self.deg=deg

    def first(self,s,u):
        # Use the same named physical spline family, with one exact radial and angular derivative.
        b=self.bas;rad=b.spline(s,nu=0);dr=b.spline(s,nu=1)
        rad=np.nan_to_num(rad,nan=0.);dr=np.nan_to_num(dr,nan=0.)
        k=np.arange(1,self.deg+1)
        C=np.cos(u[:,None]*k);S=np.sin(u[:,None]*k)
        v=np.column_stack([np.ones_like(u),np.stack([C,S],axis=-1).reshape(len(u),-1)])
        vu=np.column_stack([np.zeros_like(u),np.stack([-S*k,C*k],axis=-1).reshape(len(u),-1)])
        prod=lambda a,c:(a[:,:,None]*c[:,None,:]).reshape(len(u),-1)
        return prod(rad,v),prod(dr,v),prod(rad,vu)

    def certificate(self,ctl):
        # The global derivative bounds use the positive B-spline and Bernstein time partitions.
        b=self.bas.spline;d=self.deg
        mr=ma=0.
        for arr in ctl:
            f,h=arr.reshape(2,-1,2*d+1)
            fc=b.c@f;hc=b.c@h
            idx=np.arange(len(fc)-1);den=b.t[idx+6]-b.t[idx+1]
            df=5*(fc[1:]-fc[:-1])/den[:,None]
            fmax=abs(df[:,0])+np.linalg.norm(df[:,1:].reshape(len(df),d,2),axis=2).sum(axis=1)
            hmax=(np.arange(1,d+1)*np.linalg.norm(hc[:,1:].reshape(len(hc),d,2),axis=2)).sum(axis=1)
            mr=max(mr,float(fmax.max()));ma=max(ma,float(hmax.max()))
        return mr,ma

    def rigorous_certificate(self,ctl):
        from fractions import Fraction
        def frac(x):return Fraction.from_float(float(x))
        b=self.bas.spline;knot=[frac(x) for x in b.t];deg=self.deg
        mr=ma=Fraction(0)
        for arr in ctl:
            f,h=arr.reshape(2,-1,2*deg+1)
            fc=b.c@f;hc=b.c@h
            for i in range(len(fc)-1):
                mr=max(mr,sum(abs(frac(a)-frac(bv)) for a,bv in zip(fc[i+1],fc[i]))*5/(knot[i+6]-knot[i+1]))
            for row in hc:
                ma=max(ma,sum((k+1)*(abs(frac(row[2*k+1]))+abs(frac(row[2*k+2]))) for k in range(deg)))
        return dict(radial_bound=str(mr),angular_bound=str(ma),positive=bool(mr<1 and ma<1),
                    det_lower=str((1-mr)*(1-ma)) if max(mr,ma)<1 else None)

    def step(self,t,s,u,oldJ,ctl):
        f,h=(Height.time(t)@ctl).reshape(2,self.n)
        B,Bs,Bu=self.first(s,u)
        y=s+B@f;fs=Bs@f;fu=Bu@f
        D,Ds,Du=self.first(y,u)
        v=u+D@h;hs=Ds@h;hu=Du@h
        J=np.zeros_like(oldJ);J[:,0,0]=1+fs;J[:,0,1]=fu
        J[:,1,0]=hs*(1+fs);J[:,1,1]=1+hu+hs*fu
        return y,v,J@oldJ

    def all(self,ref,t,s,u,stages):
        J=np.broadcast_to(np.eye(2),(len(s),2,2)).copy()
        for z in stages:s,u,J=self.step(t,s,u,J,z)
        G,Gs,Gu=ref.jets(s,u)
        return s,u,J,G,Gs,Gu,J.swapaxes(-1,-2)@G@J

    def variation(self,t,indices,V,lamb,sign,y,u,J,G,Gs,Gu):
        s=y[indices];a=u[indices];B,Bs,Bu=self.first(s,a)
        v=np.einsum('lij,lj->li',J[indices],V);cov=np.einsum('lij,lj->li',G[indices],v)
        vB=v[:,0,None]*Bs+v[:,1,None]*Bu
        cols=[np.einsum('li,lij,lj->l',v,d[indices],v)[:,None]*B+2*cov[:,k,None]*vB for k,d in enumerate([Gs,Gu])]
        grad=-sign*lamb[:,None]*np.concatenate(cols,axis=1)
        return (Height.time(t)[None,:,None]*grad[:,None,:]).reshape(len(V),-1)
