"""One C2 finite circumference and angular map for the R940B moving sleeve and both shoulders."""
from functools import lru_cache
from math import comb
import numpy as np
from r940b_full_latitude_length_centers_and_physical_second_derivatives import (
    Reader,angle_terms,target_radius,integrate_spectrum,compose,TWOPI)
import r940b_tilted_blind_cap_and_curved_tube_physical_two_jets as base


def controls(knots,z):
    dx=np.diff(knots)[:,None]
    f,g,h=z
    return np.stack((f[:-1],f[:-1]+dx*g[:-1]/5,
        f[:-1]+2*dx*g[:-1]/5+dx*dx*h[:-1]/20,
        f[1:]-2*dx*g[1:]/5+dx*dx*h[1:]/20,f[1:]-dx*g[1:]/5,f[1:]),axis=1)


def bernstein(U,x):
    n=U.shape[1]-1
    weights=np.stack([comb(n,j)*(1-x)**(n-j)*x**j for j in range(n+1)],axis=1)
    return np.einsum('ni,nid->nd',weights,U)


def eval_jet(knots,control,t):
    ix=np.clip(np.searchsorted(knots,t,side='right')-1,0,len(knots)-2)
    h=knots[ix+1]-knots[ix];x=(t-knots[ix])/h
    if np.any((x < -1e-12)|(x>1+1e-12)):raise ValueError('radial chart outside its finite partition')
    C=control[ix]
    return bernstein(C,x),5/h[:,None]*bernstein(np.diff(C,axis=1),x),20/h[:,None]**2*bernstein(np.diff(C,n=2,axis=1),x)


def fourier_jet(coeff,p):
    modes=np.arange(1,coeff.shape[1]);phase=np.exp(1j*p[:,None]*modes)
    return coeff[:,0].real+2*np.sum(phase*coeff[:,1:],axis=1).real,2*np.sum(phase*coeff[:,1:]*(1j*modes),axis=1).real


class Canonical(Reader):
    def __init__(self,q,order,coeff=None,radial_count=54):
        super().__init__(q,order,coeff)
        self.radial_count=radial_count

    def node_jets(self,k,t):
        r,p=np.meshgrid(t,self.angle,indexing='ij')
        six=self.raw(r.ravel(),p.ravel(),k).reshape(len(t),self.order,6,3)
        v,vt,_,w,b,J,Jt,Jtt=angle_terms(six)
        transform=lambda x:np.fft.rfft(x,axis=1)/self.order
        modes=np.arange(self.order//2+1)
        spec=(transform(v),transform(vt),transform(w)+1j*modes*transform(b))
        L,Lt,Ltt=(TWOPI*a[:,0].real for a in spec)
        C=TWOPI*np.mean(J,axis=1)/L[:,None]
        Ct=(TWOPI*np.mean(Jt,axis=1)-Lt[:,None]*C)/L[:,None]
        Ctt=(TWOPI*np.mean(Jtt,axis=1)-2*Lt[:,None]*Ct-Ltt[:,None]*C)/L[:,None]
        return np.stack(spec),np.stack((C,Ct,Ctt))

    @lru_cache(maxsize=12)
    def donor(self,k):
        if k=='tube':
            r=np.unique(np.r_[np.linspace(0,base.L,self.radial_count+1),
                .1,.1+4.65*base.DELTA,.1+4.65*(1-base.DELTA),4.75,
                base.L*base.DELTA,base.L*(1-base.DELTA)])
        else:r=np.unique(np.r_[np.linspace(0,1,self.radial_count+1),.25,.75])
        S,C=self.node_jets(k,r)
        if k!='tube':
            # At the source v=0 the shoulder axial height is CAP*v+O(v**5).
            # The same registered side t has derivative -CAP above and +CAP below.
            sign=1 if k.startswith('lower') else -1
            end=base.L if sign==1 else 0.
            E,F=self.node_jets('tube',np.array([end]))
            factor=np.array([1,sign*base.CAP,base.CAP**2])
            S[:,0]=factor[:,None]*E[:,0];C[:,0]=factor[:,None]*F[:,0]
            # The terminal flat face is isometric even when it is cylindrically bent.
            # Its size factor and angle map agree with the identity to second order.
            D=target_radius(np.array([1.]),k)
            S[:,-1]=0
            S[:,-1,0]=[float(a[0]) for a in D]
        CS=controls(r,S);CC=controls(r,C)
        # A single sufficient global positive bound on this finite field. The six
        # controls at every radial cell cover its whole radial Bernstein segment.
        M=8*self.order;modes=np.arange(CS.shape[2])
        faces=np.fft.irfft(CS,n=M,axis=2)*M
        loss=2*np.pi/M*np.sum(np.abs(CS)*modes,axis=2)
        floor=float(np.min(np.min(faces,axis=2)-loss))
        return r,CS,CC,floor

    def read(self,k,t,p,size,arclength):
        if not size and not arclength:return self.raw(t,p,k)
        if k.endswith('flat'):return self.raw(t,p,k)
        r,S,C,lowest=self.donor(k);t,p=np.asarray(t),np.asarray(p)
        V,Vt,Vtt=eval_jet(r,S,t);ctr,ct,ctt=eval_jet(r,C,t)
        L,Lt,Ltt=(TWOPI*z[:,0].real for z in (V,Vt,Vtt))
        if np.any(L<=0) or (arclength>0 and lowest<=0):raise ArithmeticError('nonpositive finite circumference map')
        D,Dt,Dtt=target_radius(t,k);l=Lt/L
        lam=(TWOPI*D/L)**size;dlog=size*(Dt/D-l)
        dl=lam*dlog;ddl=lam*(dlog*dlog+size*(Dtt/D-(Dt/D)**2-Ltt/L+l*l))
        want=np.mod(p,TWOPI);fac=TWOPI*arclength/L
        spec=np.stack((V,Vt,Vtt),axis=2)
        if arclength:
            lo=np.zeros_like(t);hi=np.full_like(t,TWOPI)
            for _ in range(49):
                u=(lo+hi)/2;U=integrate_spectrum(spec[:,:,:1],u)[:,0]
                left=(1-arclength)*u+fac*U<want
                lo=np.where(left,u,lo);hi=np.where(left,hi,u)
            u=np.where(want==0,0.,(lo+hi)/2)
        else:u=want
        U,Ut,Utt=integrate_spectrum(spec,u).T
        v,vp=fourier_jet(V,u);vt,_=fourier_jet(Vt,u)
        At=fac*(Ut-l*U);Ap=1-arclength+fac*v
        Atp=fac*(vt-l*v);App=fac*vp;Att=fac*(Utt-2*l*Ut+(2*l*l-Ltt/L)*U)
        ut=-At/Ap;up=1/Ap
        J=np.zeros((len(t),2,2));H=np.zeros((len(t),2,2,2));J[:,0,0]=1
        J[:,1,0]=ut;J[:,1,1]=up
        H[:,1,0,0]=-(Att+2*Atp*ut+App*ut*ut)/Ap
        H[:,1,0,1]=H[:,1,1,0]=-(Atp+App*ut)*up/Ap
        H[:,1,1,1]=-App*up*up/Ap
        X,T,P,TT,TP,PP=np.moveaxis(self.raw(t,u,k),1,0)
        la,d1,d2=lam[:,None],dl[:,None],ddl[:,None]
        y=np.stack((ctr+la*(X-ctr),ct+d1*(X-ctr)+la*(T-ct),la*P,
            ctt+d2*(X-ctr)+2*d1*(T-ct)+la*(TT-ctt),d1*P+la*TP,la*PP),axis=1)
        return compose(y,J,H)
