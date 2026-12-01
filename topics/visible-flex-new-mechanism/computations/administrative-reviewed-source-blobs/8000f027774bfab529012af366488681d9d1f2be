"""Two polar charts of a static elliptic sextic and support of the whole moving initial image."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from numpy.polynomial.legendre import Legendre
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import Chart,jd,unary,labels
from r935_fourier_cartesian_third_and_fourth_fields_on_the_whole_elliptic_material import append
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (
    Body as AbstractBody,F,basis,combine,add,mul,trim,prange,box,I,ceiling_sqrt)
from r935_complete_bernstein_meridian_charts_and_two_sided_rational_balls import I as BallI
from collections import deque


def charts(model,axis,modes,fields,grid):
    n,w=labels(*grid);R=np.diag([-1.,-1.,1.])
    def one(n):
        C=Chart(model,n,w,modes)
        u=np.eye(3)[np.argmin(abs(n),axis=1)];u-=n*np.sum(n*u,axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
        x,y,z=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1).transpose(2,0,1)
        one=z*0;one[:,0]=1;v=jd(z,z);S=one-v
        b=model['b'];a=model['a'];U=b*one+(1-b)*v+a*jd(v,S)
        bias=model.get('secondary_bias',0.)
        if bias:U+=bias*jd(jd(v,S),2*v-one)
        R0=np.sqrt(U[:,0])
        Rj=unary(U,R0,.5/R0,-.25/R0**3);inv=unary(U,1/R0,-.5/R0**3,.75/R0**5)
        Uv=(1-b+a)*one-2*a*v
        if bias:Uv+=bias*(-one+6*v-6*jd(v,v))
        Rp=jd(jd(z,Uv),inv)
        A0=Legendre(model['A']);at=lambda f:unary(z,f(z[:,0]),f.deriv()(z[:,0]),f.deriv(2)(z[:,0]))
        A=at(A0);Ap=at(A0.deriv());cc=(12*jd(jd(z,Rj),A)-jd(S,jd(Rj,Ap)+8*jd(Rp,A)))/9
        zeta=x+1j*y;z2=jd(zeta,zeta);z3=jd(z2,zeta);z4=jd(z2,z2)
        V=jd(A,z4)/3+2*jd(jd(S,A),z2.conj())/3
        C.X=np.stack((jd(Rj,x),jd(Rj,y),z),axis=-1)*axis
        C.V=np.stack((V.real,V.imag,jd(cc,z3.real)),axis=-1)/axis
        tangent=C.X[:,1:3];C.L=np.linalg.inv(np.linalg.cholesky(tangent@tangent.swapaxes(1,2)))
        for field in fields:append(C,field,axis)
        return C
    return one(n),one(n@R),R


class Body(AbstractBody):
    def __init__(self,model,axis,modes,fields,power):
        self.ax=list(map(F,axis));x,y,z=self.ax
        self.b=F(model['b']);self.a=F(model['a']);self.bias=F(model.get('secondary_bias',0.));self.rad={}
        T=basis(max(max(i for i,k,t in modes)+1,len(model['A'])),'L')
        self.A=combine(map(F,model['A']),T);self.Ap=[i*self.A[i] for i in range(1,len(self.A))] or [0]
        q=[sum(F(t[j]) for t in power) for j in range(len(power[0]))];self.h=q[0]
        def term(i,k,t,v):self.rad[i,k,t]=trim(add(self.rad.get((i,k,t),[0]),v))
        for i,(j,k,t) in enumerate(modes):
            for d in range(3):term(d,k,t,mul(T[j],q[1+3*i+d]))
        k0=1+3*len(modes)
        for i,field in enumerate(fields):
            cs=q[k0+9*i:k0+9*i+9]
            for k,rs in field.items():
                p=[f.polynomial() for f in rs]
                for d in range(3):
                    l,m,n=[cs[3*j+d]/self.ax[j] for j in range(3)]
                    term(d,k+1,0,mul(p[0],l));term(d,k+1,1,mul(p[0],m))
                    if k:term(d,k-1,0,mul(p[1],l));term(d,k-1,1,mul(p[1],-m))
                    term(d,k,0,mul(p[-1],n))
        SA=add(self.A,[0,0]+mul(self.A,-1))
        for i,t,sg in ((0,0,1),(1,1,-1)):
            term(i,2,t,mul(SA,sg*self.h*Q(2,3)/self.ax[i]));term(i,4,t,mul(self.A,self.h/(3*self.ax[i])))
        term(2,0,0,[0,z]);self.maxk=max(k for d,k,t in self.rad)

    def radial(self,l,r):
        z=I(l,r);S=1-z.sq();v=z.sq();d=self.bias
        U=prange([self.b,0,1-self.b+self.a-d,0,-self.a+3*d,0,-2*d] if d else [self.b,0,1-self.b+self.a,0,-self.a],l,r)
        R=U.sqrt();ir=I(1/R.b,1/R.a);s=S.sqrt();sp=[I(1)]
        for k in range(self.maxk):sp.append(sp[-1]*s)
        A=prange(self.A,l,r);ap=prange(self.Ap,l,r)
        Rp=z*(1-self.b+self.a-2*self.a*v+d*(-1+6*v-6*v.sq()))*ir
        C=(12*z*R*A-S*(R*ap+8*Rp*A))*Q(1,9)
        vals={key:prange(f,l,r) for key,f in self.rad.items()}
        for key,t in (((0,1,0),self.ax[0]),((1,1,1),self.ax[1])):
            vals[key]=vals.get(key,I(0))+t*R
        vals[2,3,0]=vals.get((2,3,0),I(0))+C*(self.h/self.ax[2])
        return [(d,k,t,box((v*sp[k]).a,(v*sp[k]).b)) for (d,k,t),v in vals.items()]


def middle(model,axis,tau,limit):
    b=F(model['b']);a=F(model['a']);x,y,z=map(F,axis)
    d=F(model.get('secondary_bias',0.))
    u=[b,b+(1-b+a-d)/3,b+2*(1-b)/3+(a+d)/3,Q(1)]
    if min(u)<=0 or (not d and (min(u)<Q(1,16) or max(u)>1)):
        raise ValueError('positive Bernstein profile required by the meridian cover')
    cert=certified_geometry(u,tau,limit)
    p=[b,1-2*b+a-d,b-1-2*a+4*d,a-5*d,2*d] if d else [b,1-2*b+a,b-1-2*a,a];h=max(x,y);D2=add(mul(p,h*h),[0,z*z])
    D=2*ceiling_sqrt(max(prange(D2,Q(i,64),Q(i+1,64)).b for i in range(64)))
    rad=tau*min(x,y,z)**2/max(x,y,z) if cert['whole_initial_reach'] else Q(0)
    # For the binary finite field the actual pulled-back first derivative reduces by parts
    # to its positive A times sigma + rho'^2/3 - rho rho''/9, even without an exact eigenvalue.
    A=combine(map(F,model['A']),basis(len(model['A']),'L'))
    amin=min(prange(A,Q(i,32),Q(i+1,32)).a for i in range(32))
    sigma=(1/x**2+1/y**2)/2
    ok=amin>0 and 18*sigma>Q(cert['P_second_upper'])
    return dict(meridian=cert,initial_middle_diameter_upper=str(D),middle_reach_lower=str(rad),
                middle_relative_lower=str(rad/D),first_moment_positive=bool(ok),positive_A_lower=str(amin))

def rational_power(u):
    # P(z)=(1-v)sum binom(3,j)u_j v^j(1-v)^{3-j}, v=z^2.
    out=[Q(0)]*9
    for j,coef in enumerate(u):
        for l in range(5-j):
            out[2*(j+l)]+=Q(coef)*comb(3,j)*comb(4-j,l)*(-1)**l
    return out


def certified_geometry(c,tau,budget):
    p=rational_power(c);h=2*tau
    def powers(z):
        a=[BallI(1),z]
        for k in range(2,9):a.append(a[k//2].sq() if k%2==0 else z*a[k-1])
        return a
    def bound(z,w):
        Z,W=powers(z),powers(w);pp=sum(k*p[k]*Z[k-1] for k in range(1,9))
        def P(X):
            # A separate positive Bernstein enclosure avoids subtraction near either pole.
            v=X[2];s=1-v
            u=c
            A=(s*s*s)*Q(u[0])+3*(s*s*v)*Q(u[1])+3*(s*v*v)*Q(u[2])+(v*v*v)
            return BallI(max(Q(0),s.a*max(min(Q(1,16),min(c)),A.a)),s.b*min(max(Q(1),max(c)),A.b))
        Pz,Pw=P(Z),P(W)
        g=(4*Pz+pp.sq()).sqrt().a
        if g<=h:return False
        A=sum(p[k]*sum((k-1-j)*Z[k-2-j]*W[j] for j in range(k-1)) for k in range(2,9))
        if g+h*A.a>0 and g-h*A.b>0:return True
        num=sum(p[k]*sum(Z[k-1-j]*W[j] for j in range(k)) for k in range(1,9)).sq().a
        den=(Pz.sqrt().b+Pw.sqrt().b)**2
        return ((g+h*A.a>0 or (g-h)*num+(g+h*A.a)*den>0)
                and (g-h*A.b>0 or (g+h)*num+(g-h*A.b)*den>0))
    pending=deque([(BallI(0,1),BallI(-1,1))]);paid=ok=0
    while pending and paid<budget:
        z,w=pending.popleft();paid+=1
        if bound(z,w):ok+=1;continue
        if z.b-z.a>w.b-w.a:
            pending.extend((q,w) for q in z.split())
        else:pending.extend((z,q) for q in w.split())
    # Upper bound for P'' in the Bernstein basis for v=z^2.
    d=[(2*j+2)*(2*j+1)*p[2*j+2] for j in range(4)]
    pmax=max(sum(Q(comb(i,j),comb(3,j))*d[j] for j in range(i+1)) for i in range(4))
    return dict(tau=str(tau),whole_initial_reach=not pending,paid=paid,passed=ok,remaining=len(pending),
                P_second_upper=str(pmax),moment_factor_proved_positive=pmax<8)
