"""Upper bound two complete physical Dirichlet energies by true rolling-ball normals.

The arithmetic guards for the elementary binary64 operations and the
one-dimensional elliptic quadrature are specified in the accompanying note.
Angles in arrays are bounded by pi. Trigonometric calls used for proof use
the fixed Taylor polynomials below. Nearest-neighbor search only chooses
actual witness points; its optimality is not used.
"""
import os
import json
from pathlib import Path
from math import factorial
import numpy as np
from scipy.spatial import cKDTree

PI=3.141592653589793
R=.202
RP=.225
L=R+RP
RR=.201
KER=.224
MAXRAD=2.25
VC=1.03
VH=1.025
ERROR=1.e-8
COEFF_S=[(-1.)**k/factorial(2*k+1) for k in range(18)]
COEFF_C=[(-1.)**k/factorial(2*k) for k in range(19)]


def poly(q,c):
    out=np.zeros_like(q,dtype=float)+c[-1]
    for a in c[-2::-1]:
        out=out*q+a
    return out


def sn(q):
    return q*poly(q*q,COEFF_S)


def cs(q):
    return poly(q*q,COEFF_C)


def norm(x):
    return np.sqrt(np.sum(x*x,axis=-1))


def unit(x):
    return x/norm(x)[...,None]


class Profile:
    def __init__(self,a,sigma):
        self.a=a
        self.cx=sigma*a*cs(1.70/a)
        self.h=sigma*(np.sqrt(1.12**2-(a*sn(1.70/a))**2)-RP)
        self.g=a*sn(VC)
        self.d=a*cs(VC)/np.sqrt(1-self.g**2)
        t=np.linspace(0.,VC,32769)
        step=VC/(len(t)-1)
        f=lambda u: np.sqrt(1-(a*sn(u))**2)
        dz=(step/6)*(f(t[:-1])+4*f((t[1:]+t[:-1])/2)+f(t[1:]))
        self.v=t
        self.Z=np.r_[0.,np.cumsum(dz)]
        self.tip=self.Z[-1]-self.d*self.g
        self.B=a*cs(t)
        self.G=a*sn(t)
        self.H=np.sqrt(1-self.G**2)
        d=np.linspace(0.,1.,16385)
        gh=np.column_stack(((1-d)*self.H[-1],(1-d)*self.g+d))
        H,G=unit(gh).T
        self.B=np.r_[self.B,self.d*H[1:]]
        self.Z=np.r_[self.Z,self.tip+self.d*G[1:]]
        self.H=np.r_[self.H,H[1:]]
        self.G=np.r_[self.G,G[1:]]
        self.slope=self.Z/np.maximum(self.B,1e-14)
        self.outer_slope=(self.Z+R*self.G)/np.maximum(self.B+R*self.H,1e-14)
        assert self.h>abs(self.cx)+.001
        assert self.B.max()<.831 and self.Z.max()<1.65 and abs(self.cx)+self.h+L<2.24
        assert np.all(self.B*self.H+self.Z*self.G>.226)
        assert np.all(np.diff(self.slope)>0) and np.all(np.diff(self.outer_slope)>0)

    def plate_delta(self,X):
        dx=X[:,0]-self.cx
        z=X[:,2]
        d=np.hypot(dx,z)
        factor=np.maximum(0.,1-self.h/np.maximum(d,1.e-30))
        return np.column_stack((factor*dx,X[:,1],factor*z))

    def outside_outer(self,Y):
        h=np.hypot(Y[:,0],Y[:,1])
        idx=np.searchsorted(self.outer_slope,Y[:,2]/np.maximum(h,1.e-16)).clip(0,len(self.H)-1)
        support=(h-self.B[idx])*self.H[idx]+(Y[:,2]-self.Z[idx])*self.G[idx]-R
        return support>2.e-6

    def crease(self,n):
        # Select only brackets with a verified sign margin. The true normal
        # at every convex-combination site is supplied by the two-offset
        # construction. No claim about completeness of this witness cloud.
        idx=np.unique(np.linspace(0,len(self.G)-1,n,dtype=int))
        B=self.B[idx]+R*self.H[idx]
        Z=self.Z[idx]+R*self.G[idx]
        def value(t):
            X=np.column_stack((B*cs(t),B*sn(t),Z))
            return norm(self.plate_delta(X))-L
        lo=np.zeros_like(B);hi=lo+PI
        good=(value(lo)>2.e-8)&(value(hi)<-2.e-8)
        B=B[good];Z=Z[good];idx=idx[good]
        lo=lo[good];hi=hi[good]
        for _ in range(35):
            mid=(lo+hi)/2
            pos=value(mid)>0
            lo=np.where(pos,mid,lo);hi=np.where(pos,hi,mid)
        mid=(lo+hi)/2
        wid=3.e-6
        verified=(mid>wid)&(mid<PI-wid)&(value(mid-wid)>4.e-9)&(value(mid+wid)<-4.e-9)
        idx=idx[verified];B=B[verified];Z=Z[verified];mid=mid[verified]
        cc=cs(mid);ss=sn(mid)
        Y=np.column_stack((B*cc,B*ss,Z))
        N1=np.column_stack((self.H[idx]*cc,self.H[idx]*ss,self.G[idx]))
        N2=unit(self.plate_delta(Y))
        step=np.linspace(0.,1.,385)[None,:,None]
        un=(1-step)*N1[:,None,:]+step*N2[:,None,:]
        assert np.min(norm(un))>.3
        self.fn=unit(un).reshape(-1,3)
        self.fx=(Y[:,None,:]-R*unit(un)).reshape(-1,3)
        self.tree=cKDTree(unit(self.fx))

    def witnesses(self,u):
        n=len(u);z=u[:,2];xy=np.hypot(u[:,0],u[:,1])
        idx=np.searchsorted(self.slope,z/np.maximum(xy,1.e-15)).clip(0,len(self.H)-1)
        ex=u[:,0]/xy;ey=u[:,1]/xy
        X=np.column_stack((self.B[idx]*ex,self.B[idx]*ey,self.Z[idx]))
        N=np.column_stack((self.H[idx]*ex,self.H[idx]*ey,self.G[idx]))
        kept=norm(self.plate_delta(X+R*N))>L+2.e-7
        perr=np.full(n,4.e-8);nerr=perr.copy()
        k=np.flatnonzero(~kept)
        if len(k):
            t=u[k]
            low=np.zeros(len(k));high=low+3.
            for _ in range(30):
                m=(low+high)/2
                inside=norm(self.plate_delta(m[:,None]*t))<RP
                low=np.where(inside,m,low);high=np.where(inside,high,m)
            probe=((low+high)/2)[:,None]*t
            delta=self.plate_delta(probe)
            assert np.min(norm(delta))>.224
            N2=unit(delta)
            X2=probe-delta+RP*N2
            valid=self.outside_outer(X2+R*N2)
            X[k[valid]]=X2[valid];N[k[valid]]=N2[valid]
            kept[k[valid]]=True
        k=np.flatnonzero(~kept)
        if len(k):
            # The true crease sites lie within the indicated bounds by the
            # verified angular brackets, normalization lower bound, and the
            # 1-Lipschitz plate projection residual.
            _,j=self.tree.query(u[k])
            X[k]=self.fx[j];N[k]=self.fn[j]
            perr[k]=.000030;nerr[k]=.00010
        return X,N,perr,nerr

    def first_exterior_latitude(self,upper):
        # Any azimuth whose upper edge is below this value lies inside the
        # hard patch on the whole latitude cell. The comparison uses cosine
        # rather than a floating-point inverse cosine.
        idx=np.searchsorted(self.slope,upper+1.e-8,side='left')
        lim=np.searchsorted(self.v,VH,side='right')
        return min(int(idx),lim-1),idx<lim


def energies(a,sigma,size):
    obj=Profile(a,sigma)
    obj.crease(max(3200,2*size))
    nr=size;na=2*size
    lam=np.arange(nr+1)*(PI/(2*nr))
    theta=np.arange(na+1)*(PI/na)
    tc=(theta[:-1]+theta[1:])/2
    ct=cs(tc);st=sn(tc)
    total=np.zeros(2);peak=0.
    for i in range(nr):
        lc=(lam[i]+lam[i+1])/2
        co=cs(lc);si=sn(lc)
        cell=np.ones(na,dtype=bool)
        if i<nr-1:
            vj,inband=obj.first_exterior_latitude(sn(lam[i+1])/max(cs(lam[i+1]),1.e-12))
            if inband:
                v=obj.v[vj]
                threshold=(-.157+.29*sn(v))/cs(v)
                inside=(a*theta[1:]<PI)&(cs(a*theta[1:])>threshold+2.e-7)
                cell=~inside
        if not cell.any():continue
        n=np.column_stack((co*ct[cell],co*st[cell],np.full(cell.sum(),si)))
        X,N,pe,ne=obj.witnesses(n)
        rad=norm(X);n0=X/rad[:,None]
        # Great-circle distance via chord/arc at small distances; otherwise
        # use the global bounds and skip local propagation.
        chord=norm(n-n0)+2*pe/np.maximum(rad-pe,.01)+1.e-9
        angle=np.where(chord<.1,1.0005*chord,PI)
        angle+=(lam[i+1]-lam[i])/2+cs(lam[i])*(PI/na)/2+1.e-9
        power=MAXRAD*angle/KER+1.e-10
        multiplier=np.where(power<.5,1/(1-np.minimum(power,.5)),1.e6)
        M=np.minimum(MAXRAD,(rad+pe)*multiplier)+1.e-8
        # rho' <= rho^2/KER globally, or log(rho)' <= MAXRAD/KER.
        c0=np.sum(n0*N,axis=1)-ne-2*pe/np.maximum(rad-pe,.01)-1.e-8
        assert np.min(c0)>.05
        base=np.maximum(KER/M,np.sqrt(np.maximum(0.,c0*c0-2*(1+M/RR)*angle)))
        base=np.maximum(KER/M,base-1.e-7)
        errN=ne+M*angle/(RR*base)+1.e-8
        peak=max(peak,float(errN.max()))
        cellangle=(lam[i+1]-lam[i])/2+cs(lam[i])*PI/(2*na)+1.e-9
        den=1-n[:,0]
        dmin=den-cellangle
        if np.min(dmin)<.15:raise ArithmeticError('outside the chart margin')
        # dOmega per latitude-azimuth cell, including all four symmetry copies.
        area=4*(sn(lam[i+1])-sn(lam[i])+2.e-13)*(PI/na+1.e-15)
        for h,coord in enumerate([1,2]):
            q=n[:,coord]/den
            T=q[:,None]*(np.array([1.,0.,0.])-n)
            T[:,coord]+=1.
            errT=cellangle*(np.sqrt(2*(den+cellangle))/dmin+abs(q))+1.e-8
            thick=np.maximum(0.,abs(np.sum(T*N,axis=1))-errN-errT-1.e-8)
            bound=(1-thick**2)/(base*dmin**2)
            total[h]+=area*np.sum(bound+2.e-8)
    total*=1+2.e-8
    print('ENCLOSED_STEREOGRAPHIC_ENERGY',a,size,total.tolist(),'normal_window',peak,flush=True)
    return total


def main():
    n=int(os.environ.get('RINGS','1400'))
    out=[energies(.83,.9294921875,n),energies(.66,.9091796875,n)]
    Path('short-world-energy.json').write_text(json.dumps([v.tolist() for v in out]))


if __name__=='__main__':
    main()
