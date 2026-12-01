"""Azimuthally resolved self-stress and joint regular two-, three-, and four-jet continuation fields."""
import numpy as np
from numpy.polynomial.legendre import Legendre
from scipy.linalg import solve


def columns(modes,orders):
    shape=1+3*len(modes);index={key:i for i,key in enumerate(modes)};rows=[];names=[]
    def take(name,entries):
        col=np.zeros(shape)
        for group,axis,k in entries:col[1+3*index[group]+axis]=k
        rows.append(col);names.append(name)
    for n in orders:
        for j in sorted(set(a for a,b,h in modes)):
            if j%2==0:
                k=n+1
                take((n,j,'horizontal positive power'),[((j,k,0),0,1),((j,k,1),1,1)])
                if n:
                    k=n-1
                    take((n,j,'horizontal conjugate power'),[((j,k,0),0,1),((j,k,1),1,-1)])
            else:take((n,j,'vertical'),[((j,n,0),2,1)])
    return np.column_stack(rows),names


def strains(T,D):
    """T[n,2,3], D[n,2,3,k]. Return physical Mandel components of T.D+D.T."""
    d=np.einsum('nic,njck->nijk',T,D);d=d+d.swapaxes(1,2)
    return np.stack((d[:,0,0],np.sqrt(2.)*d[:,0,1],d[:,1,1]),axis=1)


def basis(C,control):
    a,b=control.shape
    mat=control[1:].reshape(-1,3,b)
    return C.V[:,:,:,None]*control[0]+np.einsum('njk,kcb->njcb',C.P,mat)


def tangents(C,fields):
    return np.einsum('nij,njck->nick',C.L,fields[:,1:3])


class Stress:
    def __init__(self,C,b,coeff):
        i=np.flatnonzero(C.weights>0);self.i=i
        n=C.labels[i];w=C.weights[i];z=n[:,2];s=np.sqrt(1-z*z);U=b+(1-b)*z*z
        P=s*s*U;rho=np.sqrt(P);P1=2*z*(1-2*b-2*(1-b)*z*z);rhoy=P1/(2*rho)
        P2=2*(1-2*b)-12*(1-b)*z*z
        rhoyy=P2/(2*rho)-P1**2/(4*rho**3)
        f=Legendre(coeff);A=f(z);ap=f.deriv()(z);app=f.deriv(2)(z)
        a=s**3*A
        self.r=(-3*s+3*z*z/s)*A-6*z*s*ap+s**3*app+3*rhoyy*a/rho
        self.t2=-2*a/rho
        self.t1=2*((-2*z*A+s*s*ap)/np.sqrt(U)-s*s*A*(1-b)*z/U**1.5)
        self.t0=-2*a*rhoyy/rho**2
        et=np.column_stack((-n[:,1]/s,n[:,0]/s,np.zeros_like(z)));self.et=et
        es=np.column_stack((z*n[:,0]/s,z*n[:,1]/s,-s))
        ix=np.argmin(abs(n),axis=1);u=np.eye(3)[ix];u-=n*(u*n).sum(axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
        v=np.cross(n,u);base=np.stack((u,v),axis=1)
        self.dz=-np.einsum('nci,ni->nc',base,es)/s[:,None]
        self.dp=np.einsum('nci,ni->nc',base,et)*s[:,None]
        co=(n[:,0]**2-n[:,1]**2)/(s*s);si=2*n[:,0]*n[:,1]/(s*s)
        self.ec=w[:,None]*np.column_stack((co,si))/np.pi
        self.fs=w[:,None]*np.column_stack((si,-co))/np.pi
        self.eta_mass=float(4/np.pi*np.sum((w/(2*np.pi))*(abs(self.t2)*(1+rhoy**2)+abs(self.t1)*rho*np.sqrt(1+rhoy**2)+abs(self.t0)*P)))

    def derivs(self,Y):
        T=Y[self.i,1:3]
        return np.einsum('nj,njd...->nd...',self.dz,T),np.einsum('nj,njd...->nd...',self.dp,T)

    def cross(self,Y,Z):
        # Y is one real spatial field, Z may contain k physical field columns.
        yt,yp=self.derivs(Y);zt,zp=self.derivs(Z)
        sc=lambda q,d:np.einsum('nd,nd...->n...',q,d)
        E=2*sc(yt,zt);F=sc(yt,zp)+sc(yp,zt);G=2*sc(yp,zp)
        f=lambda w,x:np.einsum('ni,n,n...->i...',w[0],w[1],x)
        return f((self.ec,self.t2),E)+f((self.fs,self.t1),F)+f((self.ec,self.t0),G)

    def linear_defect(self,Z):
        q=np.einsum('nd,nd...->n...',self.et,Z[self.i,0])
        return -2*np.einsum('ni,n,n...->i...',self.fs,self.r,q)

    def inspect(self,C,q):
        Z=C.six(q)-C.X
        quad=self.cross(Z,Z)/2;de=self.linear_defect(Z)
        # The measured original full tensor equals S(LZ)+S(dZ^2).
        direct=self.cross(C.X,Z)
        return dict(quadratic=quad,measured_linear=direct,exact_theory_linear_quadrature=de,
                    linear_identity_error=direct-de,whole_residual=quad+de,
                    quadrature_relative_necessary_floor=np.max(np.abs(quad+de))/max(self.eta_mass,1e-14))


def fit(C,other,stress,spaces,ridge,stress_weight):
    v=C.V;T=C.L@C.X[:,1:3];dV=(C.L@v[:,1:3]);qv=dV@dV.swapaxes(1,2)
    src=np.column_stack((qv[:,0,0],np.sqrt(2.)*qv[:,0,1],qv[:,1,1]))
    n=len(T);G2=basis(C,spaces[0]);G3=basis(C,spaces[1]);D2=tangents(C,G2);D3=tangents(C,G3)
    m2=spaces[0].shape[1];m3=spaces[1].shape[1]
    L2=strains(T,D2).reshape(-1,m2);L3=strains(T,D3).reshape(-1,m3)
    V2=strains(dV,D2).reshape(-1,m2)
    left=np.block([[L2,np.zeros((3*n,m3))],[V2,L3]])/np.sqrt(n)
    right=np.r_[-src.ravel()/np.sqrt(n),np.zeros(3*n)]
    rs=np.column_stack((stress.cross(v,G2),stress.linear_defect(G3)))
    scale0=max(stress.eta_mass,1e-12);left=np.vstack((left,stress_weight*rs/scale0));right=np.r_[right,0.,0.]
    def least(A,r):
        norms=np.maximum(np.linalg.norm(A,axis=0),.0005)
        B=A/norms
        return solve(B.T@B+ridge**2*np.eye(len(norms)),B.T@r,assume_a='pos')/norms
    q=least(left,right);q2=spaces[0]@q[:m2];q3=spaces[1]@q[m2:]
    w2=C.six(q2)-C.X;w3=C.six(q3)-C.X;t2=C.L@w2[:,1:3];t3=C.L@w3[:,1:3]
    h4=t2@t2.swapaxes(1,2)+dV@t3.swapaxes(1,2)+t3@dV.swapaxes(1,2)
    R4=-np.column_stack((h4[:,0,0],np.sqrt(2.)*h4[:,0,1],h4[:,1,1])).ravel()
    G4=basis(C,spaces[2]);L4=strains(T,tangents(C,G4)).reshape(-1,spaces[2].shape[1])
    a4=least(L4/np.sqrt(n),R4/np.sqrt(n));q4=spaces[2]@a4
    vq=np.zeros(C.dim);vq[0]=1.;qq=[np.zeros(C.dim),vq,q2,q3,q4]
    reports=[]
    for grid in (C,other):
        tang=[grid.L@grid.X[:,1:3]]+[grid.L@(grid.six(z)-grid.X)[:,1:3] for z in qq[1:]]
        full=[]
        for j in range(1,9):
            g=sum(tang[k]@tang[j-k].swapaxes(1,2) for k in range(max(0,j-4),min(4,j)+1))
            full.append(float(np.max(abs(np.linalg.eigvalsh(g)))))
        reports.append(full)
    return qq,dict(order_coefficient_spectral_peaks=reports,cubic_joint_stress=rs@q,actual_controls=qq)


def polynomial_bound(C,co,lo,hi):
    from math import comb
    # Translate the exact coefficient polynomial to [lo,hi], then to Bernstein coefficients.
    M=len(co)-1
    t=[C.L@C.X[:,1:3]]+[C.L@(C.six(q)-C.X)[:,1:3] for q in co[1:]]
    gram=[]
    for j in range(2*M+1):
        G=sum(t[k]@t[j-k].swapaxes(1,2) for k in range(max(0,j-M),min(j,M)+1))
        gram.append(G-np.eye(2) if j==0 else G)
    power=[sum(comb(j,k)*lo**(j-k)*(hi-lo)**k*gram[j] for j in range(k,2*M+1)) for k in range(2*M+1)]
    worst=0.;rec=None
    for j in range(2*M+1):
        B=sum(comb(j,k)/comb(2*M,k)*power[k] for k in range(j+1))
        ev=np.linalg.eigvalsh(B);i=int(np.argmax(np.max(abs(ev),axis=1)))
        v0=float(np.max(abs(ev[i])))
        if v0>=worst:worst=v0;rec=[j,C.labels[i],ev[i]]
    return dict(finite_labels_whole_time_gram_bound=worst,active=rec,degree=2*M,load_interval=[lo,hi])
