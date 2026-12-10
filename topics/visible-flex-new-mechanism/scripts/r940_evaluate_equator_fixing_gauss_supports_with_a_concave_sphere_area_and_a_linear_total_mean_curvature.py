"""Equator-fixing physical support fields, their signed radius pencils and induced radial material velocities."""
from fractions import Fraction
from math import prod, comb
import numpy as np

def belt_moments(alpha,limit):
    if min(alpha)<0 or any(k%2 for k in alpha):return Fraction(0)
    a,b,c=map(int,alpha);m=(a+b)//2
    angular=Fraction(prod(range(1,a,2))*prod(range(1,b,2)),prod(range(2,a+b+1,2)))
    return angular*sum((-1)**j*comb(m,j)*limit**(c+2*j+1)/(c+2*j+1) for j in range(m+1))

class EquatorFields:
    def __init__(self):
        # Degree at most seven, even in the third normal component; every jet load preserves all waist points.
        self.exponents=[(i,j,2*k) for k in (1,2,3) for i in range(6) for j in range(6) if i+j+2*k<=7]
        # Remove polynomial dependencies on the sphere by retaining at most one power of n_y.
        self.exponents=[a for a in self.exponents if a[1]<2]
        self.n=len(self.exponents)
        self.limit=Fraction(22,25)
        self.terms=[]
        for a in self.exponents:
            self.terms.append([((a[0],a[1],a[2]+2*j),Fraction((-1)**j*comb(4,j),1)/self.limit**(2*j)) for j in range(5)])
        mom=lambda a:belt_moments(a,self.limit)
        self.mean=4*np.pi*np.array([float(sum(w*mom(a) for a,w in basis)) for basis in self.terms])
        def coeff(a,b):
            e=tuple(x+y for x,y in zip(a,b));value=-Fraction(2+sum(a)*sum(b),2)*mom(e)
            for j in range(3):
                if a[j]*b[j]:
                    q=list(e);q[j]-=2;value+=Fraction(a[j]*b[j],2)*mom(q)
            return value
        from functools import lru_cache
        cf=lru_cache(maxsize=None)(coeff)
        raw=[[sum(v*w*cf(a,b) for a,v in bra for b,w in ket) for ket in self.terms] for bra in self.terms]
        self.area_q=np.array(raw,float)*4*np.pi
        if np.min(np.linalg.eigvalsh(self.area_q))<=0:raise ValueError('dependent equatorial polynomial system')
    @staticmethod
    def mon(n,a):
        x=np.ones(len(n))
        for i,e in enumerate(a):
            if e:x*=n[:,i]**e
        return x
    def field(self,n,U):
        vals=[];grads=[];rads=[]
        for a in self.exponents:
            h=self.mon(n,a);D=np.zeros_like(n);H=np.zeros((len(n),3,3))
            for i in range(3):
                if not a[i]:continue
                e=list(a);e[i]-=1;D[:,i]=a[i]*self.mon(n,e)
                for j in range(3):
                    if not e[j]:continue
                    q=e.copy();q[j]-=1;H[:,i,j]=a[i]*e[j]*self.mon(n,q)
            z=n[:,2];q=1/float(self.limit)**2;b=np.maximum(1-q*z*z,0.);weight=b**4
            w1=-8*q*z*b**3;w2=48*q*q*z*z*b*b-8*q*b**3
            H*=weight[:,None,None];H[:,2,:]+=w1[:,None]*D;H[:,:,2]+=w1[:,None]*D;H[:,2,2]+=w2*h
            D=weight[:,None]*D;D[:,2]+=w1*h;h=weight*h
            dn=(D*n).sum(axis=1);g=D-dn[:,None]*n
            A=U@H@U.transpose(0,2,1)+(h-dn)[:,None,None]*np.eye(2)
            vals.append(h);grads.append(g);rads.append(A)
        return np.stack(vals,-1),np.stack(grads,-1),np.stack(rads,-1)
    def change(self,X,n,U,S,c):
        h,g,C=self.field(n,U);H=h@c;Z=C@c;W=np.eye(2)-Z@S
        CS=Z@S;tr=np.trace(CS,axis1=1,axis2=2);dd=np.linalg.det(CS);end=np.linalg.det(W)
        ok=dd>0;station=np.divide(tr,2*dd,out=np.zeros_like(tr),where=ok);inside=ok&(station>0)&(station<1)
        detmin=np.minimum(1.,end);detmin[inside]=np.minimum(detmin[inside],1-station[inside]*tr[inside]+station[inside]**2*dd[inside])
        if np.min(detmin)<=0:raise ValueError('the support ray crosses a singular physical shape')
        B=S@np.linalg.inv(W);Y=X[:,0]+n*H[:,None]+g@c
        F=(X[:,1:3]@U.transpose(0,2,1))@W.transpose(0,2,1)@U
        return Y,n,F,U,B,np.ones(3)
    def ray_velocity(self,X,n,U,S):
        h,g,C=self.field(n,U);p=X[:,0];s=(p*n).sum(axis=1)
        if min(s)<=0:raise ValueError('radial material support')
        D=-(X[:,1:3]@U.transpose(0,2,1))@S@U
        ds=D@p[:,:,None];a=h/s[:,None]
        grad=(D@g-ds*a[:,None,:])/s[:,None,None]
        return X[:,1:3,:,None]*a[:,None,None,:]+p[:,None,:,None]*grad[:,:,None,:]
    def pencils(self,X,n,U,S,r):
        h,g,C=self.field(n,U);k,P=np.linalg.eigh(S)
        for sign in (1.,-1.):
            val=np.maximum(sign*k,0.);A=(P*np.sqrt(val)[:,None,:])@P.transpose(0,2,1)
            M=np.eye(2)-r*(P*val[:,None,:])@P.transpose(0,2,1)
            yield M,-sign*np.einsum('nij,njkl,nkm->niml',A,C,A)

    def common_integrals(self,areas,c):
        # True image law with source integrals supplied by the caller. Closest return in the positive Q norm.
        left,right=areas;Q=self.area_q;m=self.mean
        a0,m0=left[:2];a1,m1,_,v=right
        w=np.linalg.solve(Q,m);den=m@w;required=m1-m0
        base=c+w*((required-m@c)/den)
        maximum=np.linalg.solve(Q,v)/2
        maximum+=w*((required-m@maximum)/den)
        R=maximum-base;cost=R@Q@R;val=a1+v@base-base@Q@base;debt=a0-val
        cap=a1+v@maximum-maximum@Q@maximum
        stats=dict(available_area=float(cap-a0),source_mean=float(m1-m0),source_area=float(a1-a0))
        if cost<=1e-18 or cap<a0-1e-10:return None,stats
        eta=debt/cost
        if eta>1+1e-8:return None,stats
        frac=eta/(1+np.sqrt(max(0.,1-eta)));new=base+frac*R
        stats.update(area_check=float((a1-a0)+v@new-new@Q@new),mean_check=float((m1-m0)-m@new))
        return new,stats
