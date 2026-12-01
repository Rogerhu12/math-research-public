"""Rotate the complete auxiliary fields at a rational azimuth and keep all their actual Cartesian polar jets."""
from fractions import Fraction as Q
from math import atan2,pi
import numpy as np
from numpy.polynomial.legendre import Legendre
from r935_both_real_legs_and_directed_endpoints_of_a_new_sextic_material import Body as Parent,charts as previous
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,add,mul,trim,prange,box,I
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi


def bearing(t):
    t=Q(t);return (1-t*t)/(1+t*t),2*t/(1+t*t)


def add_phase(C,mod,axis,fields,rational):
    c,s=map(float,bearing(rational));n=C.labels
    e=np.eye(3)[np.argmin(abs(n),axis=1)];e-=n*np.sum(e*n,axis=1)[:,None];e/=np.linalg.norm(e,axis=1)[:,None]
    x,y,z=np.stack((n,e,np.cross(n,e),-n,np.zeros_like(n),-n),axis=1).transpose(2,0,1)
    one=z*0;one[:,0]=1;phase=(c-1j*s)*(x+1j*y);powers=[one+0j]
    for _ in range(max(max(v[0]) for v in fields)+1):powers.append(jd(powers[-1],phase))
    f=Legendre(mod['A']);at=lambda f:unary(z,f(z[:,0]),f.deriv()(z[:,0]),f.deriv(2)(z[:,0]))
    v=jd(z,z);S=one-v;b=mod['b'];a=mod['a']
    U=b*one+(1-b)*v+a*jd(v,S);r=np.sqrt(U[:,0])
    R=unary(U,r,.5/r,-.25/r**3);Ri=unary(U,1/r,-.5/r**3,.75/r**5)
    Rp=jd(jd(z,(1-b+a)*one-2*a*v),Ri);A=at(f)
    cc=(12*jd(jd(z,R),A)-jd(S,jd(R,at(f.deriv()))+8*jd(Rp,A)))/9
    def block(h,w):
        val=(c+1j*s)*h
        Y=np.stack((val.real,val.imag,w),axis=-1)/axis
        C.P=np.concatenate((C.P,Y),axis=2);C.dim+=9
    block(jd(A,powers[4])/3+2*jd(jd(S,A),powers[2].conj())/3,jd(cc,powers[3].real))
    for aligned,quad,swirl in fields:
        h=1j*jd(at(swirl),powers[1]);v=z*0
        for q,group in enumerate((aligned,quad)):
            for k,fs in group.items():
                if k==0:
                    h+=jd(at(fs[0]),powers[1]);v+=at(fs[1]);continue
                h+=(1 if not q else -1j)*jd(at(fs[0]),powers[k+1])
                h+=(1 if not q else 1j)*jd(at(fs[1]),powers[k-1].conj())
                v+=jd(at(fs[-1]),powers[k].real if not q else powers[k].imag)
        block(h,v)


def charts(model,axis,modes,old,new,grid,rational):
    C,B,R=previous(model,axis,modes,old,grid)
    for ch in (C,B):add_phase(ch,model,axis,new,rational)
    return C,B,R


def zmult(a,b):
    x,y=a;c,s=b
    return x*c-y*s,x*s+y*c


class Body(Parent):
    def __init__(self,model,axis,modes,old,new,power,rational):
        nb=9*(1+len(new));super().__init__(model,axis,modes,old,[p[:-nb] for p in power])
        co=[sum(F(q[j]) for q in power) for j in range(len(power[0])-nb,len(power[0]))]
        c,s=bearing(rational);z=[(Q(1),Q(0))]
        for _ in range(max(max(v[0]) for v in new)+2):z.append(zmult(z[-1],(c,s)))
        def term(j,k,t,v):self.rad[j,k,t]=trim(add(self.rad.get((j,k,t),[0]),v))
        self.extraC={}
        def addblock(index,k,field,imag,kind):
            # kind +1 / -1 is the high/low horizontal primitive; 0 the vertical part.
            n=k+1 if kind==1 else 1-k if kind==-1 else k
            ck,sk=z[k]
            if kind:
                u=(ck,-sk) if kind==1 else (ck,sk)
                if imag:u=zmult(u,(0,-1 if kind==1 else 1))
                a,b=u;sg=1 if n>=0 else -1
                for j in range(3):
                    X=co[9*index+j]/self.ax[0];Y=co[9*index+3+j]/self.ax[1]
                    term(j,abs(n),0,mul(field,X*a+Y*b))
                    if n:term(j,abs(n),1,mul(field,sg*(-X*b+Y*a)))
            else:
                d,e=(-sk,ck) if imag else (ck,sk)
                for j in range(3):
                    Z=co[9*index+6+j]/self.ax[2]
                    if field is None:self.extraC[j,0]=Z*d;self.extraC[j,1]=Z*e
                    else:
                        term(j,k,0,mul(field,Z*d))
                        if k:term(j,k,1,mul(field,Z*e))
        A=self.A;SA=add(A,[0,0]+mul(A,-1))
        addblock(0,3,mul(A,Q(1,3)),False,1);addblock(0,3,mul(SA,Q(2,3)),False,-1);addblock(0,3,None,False,0)
        for index,(main,quad,swirl) in enumerate(new,1):
            for j in range(3):
                X=co[9*index+j]/self.ax[0];Y=co[9*index+3+j]/self.ax[1];f=swirl.polynomial()
                term(j,1,0,mul(f,Y));term(j,1,1,mul(f,-X))
            for side,grp in enumerate((main,quad)):
                for k,t in grp.items():
                    addblock(index,k,t[0].polynomial(),side,1)
                    if k:addblock(index,k,t[1].polynomial(),side,-1)
                    addblock(index,k,t[-1].polynomial(),side,0)
        self.maxk=max(k for j,k,t in self.rad)
    
    def radial(self,l,r):
        vals=super().radial(l,r);z=I(l,r);V=z.sq();S=1-V
        U=prange([self.b,0,1-self.b+self.a,0,-self.a],l,r);R=U.sqrt();inv=I(1/R.b,1/R.a)
        Rp=z*(1-self.b+self.a-2*self.a*V)*inv
        A=prange(self.A,l,r);Ap=prange(self.Ap,l,r)
        C=(12*z*R*A-S*(R*Ap+8*Rp*A))*Q(1,9)*S*S.sqrt()
        return vals+[(j,3,t,box((C*v).a,(C*v).b)) for (j,t),v in self.extraC.items()]
