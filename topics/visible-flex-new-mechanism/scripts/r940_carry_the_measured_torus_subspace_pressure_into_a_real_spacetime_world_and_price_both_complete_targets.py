"""Carry the measured canonical-correlation jet pressure into a globally defined ambient movie."""
import numpy as np
from flint import arb
from scipy.spatial.distance import cdist
from affine_conformal_rows import Periods
from finite_cylindrical_world_cones import spectrum
from full_normal_chord_prices import chords
from physical_conormal_world import focal
from joint_period_physical_torus_step import points,unique_rows,distances


def dyad(x):
    a,b=float(x).as_integer_ratio();return arb(a)/b


def size(array):
    return sum((dyad(x)**2 for x in array.ravel()),arb(0)).sqrt()


class Extension:
    def __init__(self,A,loads):
        sites,J,H=loads;self.X=A.frame(1.,sites)[0];self.J=J;self.H=H
        d=cdist(self.X,self.X);np.fill_diagonal(d,np.inf)
        self.r=np.minimum(.09*float(A.D),.32*d.min(1))
        if np.min(self.r)<=0:raise ArithmeticError('identical physical centers with different material coordinates')
        Jv=[size(j) for j in J];Hv=[size(h) for h in H];r=list(map(dyad,self.r))
        # Independence of the supports is checked on the exact binary centers.
        disjoint=all(sum(((dyad(a)-dyad(b))**2 for a,b in zip(self.X[i],self.X[j])),arb(0)).lower() > ((r[i]+r[j])**2).upper()
                     for i in range(len(r)) for j in range(i))
        self.disjoint=disjoint
        den=[9*a+5*b*c for a,b,c in zip(Jv,Hv,r)];amp=[c*a+c*c*b/2 for a,b,c in zip(Jv,Hv,r)]
        take=(lambda z:max(a.upper() for a in z)) if disjoint else (lambda z:sum(z,arb(0)).upper())
        self.der=take(den);self.amp=take(amp)
        Dlo=arb(A.Dlo).lower();bounds=[arb(1)]
        if self.der>0:bounds.append(arb('.2')/self.der)
        if self.amp>0:bounds.append(arb('.00032')*Dlo/self.amp)
        self.maxstep=np.floor(float(min(x.lower() for x in bounds))*2**42)/2**42
        while dyad(self.maxstep)*self.der>arb('.2') or dyad(self.maxstep)*self.amp>arb('.00032')*Dlo:
            self.maxstep=max(0.,self.maxstep-2.**-42)

    def data(self,raw):
        X,T,n,N=raw;move=np.zeros_like(X);J=np.zeros((len(X),3,3));H=np.zeros((len(X),3,3,3))
        for center,r,A,B in zip(self.X,self.r,self.J,self.H):
            z=X-center;s=np.einsum('pi,pi->p',z,z)/r**2;mask=s<1.
            if not np.any(mask):continue
            z=z[mask];u=1.-s[mask];d0=u**4;d1=-4*u**3;d2=12*u**2
            az=z@A.T;b=np.einsum('oij,pj->poi',B,z);p=az+.5*np.einsum('poi,pi->po',b,z)
            ds=2*z/r**2;dc=d1[:,None]*ds
            ec=d2[:,None,None]*ds[:,:,None]*ds[:,None,:]+(2*d1/r**2)[:,None,None]*np.eye(3)
            dp=A[None,:,:]+b
            move[mask]+=d0[:,None]*p
            J[mask]+=d0[:,None,None]*dp+p[:,:,None]*dc[:,None,:]
            H[mask]+=d0[:,None,None,None]*B+p[:,:,None,None]*ec[:,None,:,:]+dp[:,:,:,None]*dc[:,None,None,:]+dp[:,:,None,:]*dc[:,None,:,None]
        return raw,move,J,H

    @staticmethod
    def frame(data,h):
        (X,T,n,N),V,J,H=data
        if not h:return X,T,n,N
        M=np.eye(3)+h*J;U=T@M.swapaxes(1,2)
        nn=np.linalg.solve(M.swapaxes(1,2),n[:,:,None])[:,:,0];nn/=np.linalg.norm(nn,axis=1)[:,None]
        B=-.5*(T@N.swapaxes(1,2)+N@T.swapaxes(1,2))
        C=np.einsum('ni,nij,nj->n',nn,M,n)[:,None,None]*B
        C+=h*np.einsum('po,pojf,pij,pkf->pik',nn,H,T,T,optimize=True)
        return X+h*V,U,nn,-C@np.linalg.solve(U@U.swapaxes(1,2),U)


def price(A,loads):
    K=Extension(A,loads)
    q=unique_rows(np.vstack((A.missed[:,1:],np.asarray(A.A.source)[:,1:],loads[0],A.A.raw.qh[::5],points((31,37),.348))))
    f=unique_rows(np.vstack((A.missed[:,1:],loads[0],points((29,35),.651))))
    ts=np.unique(np.r_[0.,1.,A.missed[:,0],A.A.raw.ts[::12],(np.arange(25)+.513)/25])
    sh=(23,27);hq=points(sh);R0=A.ref.at(q);T0=A.frame(0.,q)[1];R1=T0@T0.swapaxes(1,2)
    H0=Periods(A.frame(0.,hq,False)[1].reshape(*sh,2,3)).H;Hs=A.ref.period(sh)
    steps=K.maxstep*np.array([0.,1.,.5,.125,-.5]);out=np.zeros((len(steps),9))
    for t in ts:
        one=K.data(A.frame(t,q));two=K.data(A.frame(t,f,False));three=K.data(A.frame(t,hq,False));g=t*t*(3.-2*t)
        for i,h in enumerate(steps):
            _,T,_,N=K.frame(one,g*h);X,U,n,V=K.frame(two,g*h)
            ev=[spectrum(T,R)[0].max(0) for R in (R0,R1)]
            a,_=focal(T,N,limit=1);b,_=focal(U,V,limit=1);ball,_=chords(X,n,A.r)
            P=Periods(K.frame(three,g*h)[1].reshape(*sh,2,3));hh=[distances(P.H[None],ref)[0] for ref in (Hs,H0)]
            out[i]=np.maximum(out[i],np.r_[ev[0],ev[1],A.r*np.sqrt(max(a[0],b[0])),ball[:2],hh])
    loss=(dyad(abs(K.maxstep))*K.amp).upper()
    source_signed,source_image=A.end_bounds(np.zeros(2,dtype=np.int64))
    return dict(steps=steps.tolist(),grid=[len(ts),len(q),len(f)],probes=out.tolist(),reserved_signed=[str((arb(z)-loss/arb(A.Dlo)).lower()) for z in source_signed],
                reserved_image=str((arb(source_image)-loss).lower()),unchanged_initial_D=str(A.D),max_gradient=str((dyad(K.maxstep)*K.der).upper()),
                status='finite physical probes; no selected replacement',disjoint=K.disjoint),(K.X,K.r,K.J,K.H)
