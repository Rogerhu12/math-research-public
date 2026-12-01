"""One material from four actual Bernstein controls, with two-pole charts and complete ordered reach tests."""
from fractions import Fraction as Q
from collections import deque
from math import comb
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import Legendre
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import Chart,jd,unary
from r935_all_initial_quartic_normal_balls_by_two_meridian_variables import I
from r935_global_twofold_stresses_and_higher_spatial_corrections import Stress


def profile(u,x):
    v=x*x;w=1-v;d=np.diff(u);d2=np.diff(d)
    U=w**3*u[0]+3*w*w*v*u[1]+3*w*v*v*u[2]+v**3*u[3]
    uv=3*(w*w*d[0]+2*w*v*d[1]+v*v*d[2]);uvv=6*(w*d2[0]+v*d2[1])
    up=2*x*uv;upp=2*uv+4*v*uvv
    P=w*U;P1=-2*x*U+w*up;P2=-2*U-4*x*up+w*upp
    return U,up,P,P1,P2


class Fixed(Chart):
    def __init__(self,model,pos,w,modes):
        # The old uniform Cartesian chart only supplies the universal scalar dictionary here.
        super().__init__(model,pos,w,modes)
        ix=np.argmin(abs(pos),axis=1);i=np.eye(3)[ix];i-=pos*np.sum(i*pos,axis=1)[:,None];i/=np.linalg.norm(i,axis=1)[:,None]
        j=np.cross(pos,i);base=np.stack((pos,i,j,-pos,np.zeros_like(pos),-pos),axis=1)
        x,y,z=base.transpose(2,0,1);s=jd(z,z);one=np.zeros_like(z);one[:,0]=1;ss=one-s
        u=model['U_bernstein'];du=np.diff(u);ds=jd(ss,s);ss2=jd(ss,ss);s2=jd(s,s)
        U=u[0]*jd(ss,ss2)+3*u[1]*jd(ss,ds)+3*u[2]*jd(s,ds)+u[3]*jd(s,s2)
        up=6*jd(z,du[0]*ss2+2*du[1]*ds+du[2]*s2)
        q=np.sqrt(U[:,0]);root=unary(U,q,.5/q,-.25/q**3);inv=unary(U,1/q,-.5/q**3,.75/q**5)
        self.X=np.stack((jd(root,x),jd(root,y),z),axis=-1)
        f=Legendre(model['A']);zz=z[:,0]
        A=unary(z,f(zz),f.deriv()(zz),f.deriv(2)(zz));Ap=unary(z,f.deriv()(zz),f.deriv(2)(zz),f.deriv(3)(zz))
        C=(6*jd(jd(z,root),A)-jd(ss,jd(root,Ap)+1.5*jd(jd(up,inv),A)))/4
        self.V=np.stack((jd(A,jd(x,jd(x,x))),-jd(A,jd(y,jd(y,y))),jd(C,jd(x,x)-jd(y,y))),axis=-1)
        T=self.X[:,1:3];self.L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))


def stress(C,mod):
    S=Stress(C,mod['b'],mod['A']);z=C.labels[S.i,2];w=C.weights[S.i];s=np.sqrt(1-z*z)
    U,up,P,P1,P2=profile(mod['U_bernstein'],z);rho=np.sqrt(P)
    rp=P1/(2*rho);rpp=P2/(2*rho)-P1**2/(4*rho**3);A=Legendre(mod['A'])
    a=s**3*A(z)
    S.r=(-3*s+3*z*z/s)*A(z)-6*z*s*A.deriv()(z)+s**3*A.deriv(2)(z)+3*rpp*a/rho
    S.t2=-2*a/rho;S.t1=2*((-2*z*A(z)+s*s*A.deriv()(z))/np.sqrt(U)-.5*s*s*A(z)*up/U**1.5)
    S.t0=-2*a*rpp/rho**2
    S.eta_mass=float(4/np.pi*np.sum(w/(2*np.pi)*(abs(S.t2)*(1+rp**2)+abs(S.t1)*rho*np.sqrt(1+rp**2)+abs(S.t0)*P)))
    return S


def rational_power(u):
    # P(z)=(1-v)sum binom(3,j)u_j v^j(1-v)^{3-j}, v=z^2.
    out=[Q(0)]*9
    for j,coef in enumerate(u):
        for l in range(5-j):
            out[2*(j+l)]+=Q.from_float(float(coef))*comb(3,j)*comb(4-j,l)*(-1)**l
    return out


def certified_geometry(c,tau,budget):
    p=rational_power(c);h=2*tau
    def powers(z):
        a=[I(1),z]
        for k in range(2,9):a.append(a[k//2].sq() if k%2==0 else z*a[k-1])
        return a
    def bound(z,w):
        Z,W=powers(z),powers(w);pp=sum(k*p[k]*Z[k-1] for k in range(1,9))
        def P(X):
            # A separate positive Bernstein enclosure avoids subtraction near either pole.
            v=X[2];s=1-v
            u=c
            A=(s*s*s)*Q.from_float(float(u[0]))+3*(s*s*v)*Q.from_float(float(u[1]))+3*(s*v*v)*Q.from_float(float(u[2]))+(v*v*v)
            return I(max(Q(0),s.a*max(Q(1,16),A.a)),s.b*min(Q(1),A.b))
        Pz,Pw=P(Z),P(W)
        g=(4*Pz+pp.sq()).sqrt().a
        if g<=h:return False
        A=sum(p[k]*sum((k-1-j)*Z[k-2-j]*W[j] for j in range(k-1)) for k in range(2,9))
        if g+h*A.a>0 and g-h*A.b>0:return True
        num=sum(p[k]*sum(Z[k-1-j]*W[j] for j in range(k)) for k in range(1,9)).sq().a
        den=(Pz.sqrt().b+Pw.sqrt().b)**2
        return ((g+h*A.a>0 or (g-h)*num+(g+h*A.a)*den>0)
                and (g-h*A.b>0 or (g+h)*num+(g-h*A.b)*den>0))
    pending=deque([(I(0,1),I(-1,1))]);paid=ok=0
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
