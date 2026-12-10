"""Pointwise and global time-slice prices for an equal-area similarity of a signed parallel torus."""
import numpy as np
from scipy.linalg import eigh
from scipy.spatial import cKDTree
from affine_conformal_rows import Periods
from parallel_envelope import power_pairs


def transpose(a):
    return a.swapaxes(-1,-2)


def pieces(T,N):
    G=T@transpose(T);C=T@transpose(N)
    if np.max(abs(C-transpose(C)))>2.e-7*(1+abs(C).max()):
        raise ArithmeticError('nonsymmetric second form')
    return G,C+transpose(C),N@transpose(N)


def integrals(T,N):
    G,C,D=pieces(T,N);mass=np.sqrt(np.linalg.det(G))
    shape=np.linalg.solve(G,-C/2)
    A=mass.mean();M=(.5*np.trace(shape,axis1=1,axis2=2)*mass).mean()
    curvature=np.linalg.det(shape)*mass
    return np.array([A,M,curvature.mean(),np.maximum(curvature,0.).mean()])


def spectrum(coeff,d,scale):
    G,C,D=coeff;g=scale**2*(G+d*C+d*d*D)
    tr=(g[:,0,0]+g[:,1,1])/2;rad=np.hypot((g[:,0,0]-g[:,1,1])/2,g[:,0,1])
    return np.array([max(0.,(1-tr+rad).max()),max(0.,(tr+rad-1).max())])


class Slice:
    def __init__(self,F,T,n,N,X,target,r):
        L=np.linalg.inv(np.linalg.cholesky(target))
        self.coeff=pieces(L@T,L@N);self.r=r
        G,TN,_=pieces(T,N);W=np.linalg.solve(G,-TN/2)
        P=np.linalg.cholesky(G);W=transpose(P)@W@np.linalg.inv(transpose(P))
        self.k=np.linalg.eigvalsh((W+transpose(W))/2)
        self.F,self.n=F,n;chord=[];tr=cKDTree(F)
        for v in (-1,1):
            j=tr.query(F+v*r*n,k=min(len(F),16))[1];i=np.broadcast_to(np.arange(len(F))[:,None],j.shape)
            keep=i!=j;chord.append(np.stack((i[keep],j[keep]),axis=1))
        i,j=np.unique(np.concatenate(chord),axis=0).T
        v=F[i]-F[j];dn=n[i]-n[j];self.c0=(v*v).sum(1);self.c1=2*(v*dn).sum(1);self.c2=(dn*dn).sum(1)
        self.ordinary=(n[i]*v).sum(1);self.ordinary1=(n[i]*dn).sum(1);self.opposite=abs(((n[i]+n[j])*v).sum(1))
        class Center:
            pass
        center=Center();center.X=X
        f=((F-X)*n).sum(1);rows=[];tree=cKDTree(X)
        for off,i,j,v,di,_ in power_pairs(center,F,n,r,tree):
            nd=(n[i]*v).sum(1);diff=f[i]-f[j]
            rows.append(np.column_stack((1+(2*f[i]*nd+diff*(f[i]+f[j]))/di,2*(nd+diff)/di)))
        table=np.concatenate(rows)
        a,b=table.T
        self.constant_power=float(np.min(a[b==0],initial=np.inf))
        def shortest(sign):
            mask=sign*b>0
            row=np.min(a[mask]/abs(b[mask]),initial=np.inf)
            k=self.k[-sign*self.k>0]
            return min(float(row),1/abs(k).max() if k.size else np.inf)
        self.side=np.array([shortest(1),shortest(-1)])
        self.power=table

    def upper_support(self,alpha,beta,d):
        G,C,D=self.coeff
        z=alpha+beta*d
        B=G+d*C+d*d*D
        val,vec=np.linalg.eigh(B);idx=np.argmax(val[:,-1]);u=vec[idx,:,-1]
        value=val[idx,-1]/z
        slope=(u@(C[idx]+2*d*D[idx])@u-beta*value)/z
        return float(value),float(slope)

    def best_upper(self,alpha,beta,lo,hi):
        # The largest strain eigenvalue is the maximum of convex scalar quadratic-over-linear functions.
        # Every active eigenvector supplies a subgradient, including a multiple-eigenvalue station.
        a,b=lo,hi
        fa,da=self.upper_support(alpha,beta,a);fb,db=self.upper_support(alpha,beta,b)
        if da>=0:return a,fa,fa
        if db<=0:return b,fb,fb
        for _ in range(24):
            m=(a+b)/2;fm,dm=self.upper_support(alpha,beta,m)
            if dm<0:a,fa,da=m,fm,dm
            else:b,fb,db=m,fm,dm
        x=np.clip((fb-db*b-fa+da*a)/(da-db),a,b)
        lb=max(fa+da*(x-a),fb+db*(x-b));point=a if fa<fb else b
        return point,min(fa,fb),lb

    def window_breaks(self,alpha,beta,lo,hi):
        # The numerator of every focal or ordered-center condition is a + b(d +/- r/s).
        # Its allowed simultaneous radius is min(side[0]+d,side[1]-d).
        breaks=[]
        for side,sign in zip(self.side,(1.,-1.)):
            if not np.isfinite(side):continue
            b=2*side*sign-self.r**2*beta;c=side**2-self.r**2*alpha
            disc=b*b-4*c
            if disc<0:continue
            other=-.5*(b+np.copysign(np.sqrt(disc),b))
            roots=(other,c/other) if other else (0.,0.)
            breaks.extend(x for x in roots if lo<=x<=hi and side+sign*x>=0.)
        return breaks

    def price(self,d,s):
        error=spectrum(self.coeff,d,s);rr=self.r/s
        local=1-d*self.k
        if local.min()<=0:return np.r_[error,[1.e12]*4]
        focal=np.max(rr*abs(self.k)/local)
        chord=self.c0+d*self.c1+d*d*self.c2
        den=np.maximum(chord,1.e-28)
        ordinary=np.max(2*rr*np.abs(self.ordinary+d*self.ordinary1)/den)
        opposite=np.max((2*rr*self.opposite+rr*rr*self.c2)/den)
        power=np.max(1-self.power[:,0]-d*self.power[:,1]+rr*abs(self.power[:,1]))
        return np.r_[error,focal,ordinary,opposite,power]


def harmonic_rows(T,N,shape,reference):
    P=Periods(T.reshape(*shape,2,3));l,v=eigh(P.H,reference)
    tangent=N.reshape(*shape,2,3);response=[]
    for a in v.T:
        u=(P.D@a[...,None])[...,0];u=(P.inverse@u[...,None])[...,0]
        uu=u[...,None]*u[...,None,:]
        length=np.einsum('...i,...ij,...j->...',u,P.T@transpose(P.T),u)
        stress=.5*length[...,None,None]*P.inverse-uu
        response.append(float(2*np.einsum('...ia,...ia->...',stress@P.T,tangent).reshape(-1)@P.density.reshape(-1)/(np.prod(shape)*(a@P.H@a))))
    return np.log(l),np.array(response)


def constrained_radius_rows(T,N,d,s):
    """Return material quadrature weights for parallel-area and simultaneous A/M first variations."""
    G,C,_=pieces(T,N);mass=np.sqrt(np.linalg.det(G));S=np.linalg.solve(G,-C/2)
    H=.5*np.trace(S,axis1=1,axis2=2);K=np.linalg.det(S);M=np.mean(H*mass)
    if abs(M)<1e-12:raise ArithmeticError('zero integrated mean curvature')
    dA=-2*H*mass/len(T);dM=-K*mass/len(T)
    area_only=(dA-2*d*dM)/(2*M)
    logscale=-dM/M
    old_area=np.mean(mass)-2*d*M
    simultaneous=(dA-2*d*dM+2*old_area*logscale)/(2*M)
    return area_only,simultaneous,s*logscale


def constrained_actions(T,N,dt,dN,d,s,dd,ds):
    """Apply the projected normal changes, including the time-dependent constant scale and offset."""
    return (s*(dt+d*dN+N[...,None]*dd[None,None,None,:])
            +(T+d*N)[...,None]*ds[None,None,None,:])


def sampled_area_mean_loads(T,N,dT,dN):
    """Differentiate the actual numerical area and total mean curvature at every quadrature site."""
    G=T@transpose(T);inv=np.linalg.inv(G);mass=np.sqrt(np.linalg.det(G))
    second=-.5*(N@transpose(T)+T@transpose(N));S=inv@second
    H=.5*np.trace(S,axis1=1,axis2=2)
    dmetric=np.einsum('piam,pja->pijm',dT,T)
    dmetric=dmetric+dmetric.swapaxes(1,2)
    dsecond=-np.einsum('piam,pja->pijm',dT,N)-np.einsum('pia,pjam->pijm',T,dN)
    dlog=.5*np.einsum('pij,pijm->pm',inv,dmetric)
    dH=.5*(np.einsum('pij,pijm->pm',inv,dsecond)-np.einsum('pij,pijm->pm',S@inv,dmetric))
    return mass[:,None]*dlog/len(T),mass[:,None]*(dH+H[:,None]*dlog)/len(T)
