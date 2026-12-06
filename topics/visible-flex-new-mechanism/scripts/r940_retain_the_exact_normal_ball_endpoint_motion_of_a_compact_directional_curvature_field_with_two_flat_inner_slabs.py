"""A signed curvature field whose entire inner slab is an exact quadratic, including both measured contact endpoints."""
from fractions import Fraction
import numpy as np
import r940_evaluate_two_width_compact_directional_curvature_fields_and_bound_both_hessian_signs_and_their_global_speed as strip


def smooth(x):return x**3*(10+x*(-15+6*x))


def plateau_tails(x,lam):
    w=np.clip((1-x)/(1-lam),0.,1.)
    remain=np.maximum(0.,lam-x)
    F=(1-lam)*w**4*(2.5+w*(-3+w))+remain
    H=(1-lam)**2*w**5*(.5+w*(-.5+w/7))+remain*((1-lam)+remain)/2
    return smooth(w),F,H


class CoreStrip(strip.Strip):
    def __init__(self,center,direction,axis,inner,outer,radius,axial_core=.6,transverse_core=.35):
        super().__init__(center,direction,axis,inner,outer,radius)
        if not 0<axial_core<1 or not 0<transverse_core<1:raise ValueError("Positive flat cores and positive transition widths required")
        self.lam=float(axial_core);self.tau=float(transverse_core)

    def axial(self,s):
        a,b,l=self.a,self.b,self.lam
        x=abs(s)/a;y=abs(s)/b
        Qa,Fa,Ha=plateau_tails(x,l);Qb,Fb,Hb=plateau_tails(y,l)
        ratio=a/b;den=1-ratio
        h=(a*a*Ha-ratio*b*b*Hb)/den
        h1=np.sign(s)*a*(Fb-Fa)/den;h2=(Qa-ratio*Qb)/den
        inside=(x<=l)
        center=-a*b*(l/2+(1-l)**2/7)
        return np.where(inside,center+s*s/2,h),np.where(inside,s,h1),np.where(inside,1.,h2)

    def read(self,X,order=2):
        delta=X-self.C;s=delta@self.v;y=delta-s[:,None]*self.v
        rho=np.linalg.norm(y,axis=1)
        R,tau=self.radius,self.tau
        w=(1-tau)*R;t=np.clip((rho-tau*R)/w,0,1)
        psi=1-smooth(t);b,g,k=self.axial(s)
        value=b*psi
        if not order:return value,
        direction=np.divide(y,rho[:,None],out=np.zeros_like(y),where=rho[:,None]>0)
        gp=-30*(t*(1-t))**2/w;grad=gp[:,None]*direction
        D=(g*psi)[:,None]*self.v+b[:,None]*grad
        if order==1:return value,D
        pp=-60*t*(1-t)*(1-2*t)/w**2
        angular=np.divide(gp,rho,out=np.zeros_like(rho),where=rho>0)
        Hpsi=(pp-angular)[:,None,None]*np.einsum('ni,nj->nij',direction,direction)+angular[:,None,None]*self.projection
        H=(k*psi)[:,None,None]*np.outer(self.v,self.v)
        H+=g[:,None,None]*(self.v[None,:,None]*grad[:,None,:]+grad[:,:,None]*self.v[None,None,:])
        H+=b[:,None,None]*Hpsi
        return value,D,H

    def bounds(self):
        a,b,R,lam,tau=map(Fraction,(self.a,self.b,self.radius,self.lam,self.tau))
        d=a*(1+lam)/2;mag=a*b*(lam/2+(1-lam)**2/7)
        C1=Fraction(15,8)/(R*(1-tau))
        C2=max(6/(R*(1-tau))**2,C1/(R*tau))
        return dict(displacement=mag,gradient_squared=d*d+(mag*C1)**2,
                    lower_block=(a/(b-a),d*C1,mag*C2),upper_block=(Fraction(1),d*C1,mag*C2))

    def chord_in_core(self,P,Q):
        delta=np.asarray([P,Q])-self.C;s=delta@self.v
        return np.all(abs(s)<self.lam*self.a) and np.all(np.linalg.norm(delta-s[:,None]*self.v,axis=1)<self.tau*self.radius)


def check_core():
    P=np.array([.13,-.04,.2]);n=np.array([0.,0.,1.]);v=np.array([.8,.6,0.])
    F=CoreStrip(P,n,v,.024,.091,.106)
    Q=P+.011*v+np.array([-.00018,.00024,.00022]);alpha=-.62
    if not F.chord_in_core(P,Q):raise ArithmeticError("True endpoint fixture escaped the core")
    X=np.array([P,Q,P+.041*v+.052*n,P-.066*v+.02*n,P+.085*v+.098*n,P+.104*v,P+.13*n])
    f,g,H=F.read(X);Y=X+alpha*f[:,None]*n;actual=Y[1]-Y[0]-(Q-P)
    expected=.5*alpha*(v@(Q-P))**2*n
    grad=[];hess=[]
    for axis in np.eye(3):
        fp,gp=F.read(X+2e-7*axis,1);fm,gm=F.read(X-2e-7*axis,1)
        grad.append((fp-fm)/4e-7);hess.append((gp-gm)/4e-7)
    errors=[np.max(abs(actual-expected)),np.max(abs(g[0])),np.max(abs(H[0]-np.outer(v,v))),
            np.max(abs(np.stack(grad,axis=1)-g)),np.max(abs(np.stack(hess,axis=2)-H))]
    if max(errors)>1e-6:raise ArithmeticError(("The finite source-anchored chord or the true two-jet differs",errors))
    return list(map(float,errors))


if __name__=='__main__':print("Compact focal fields",strip.check_transverse_bounds(),strip.check_jet(),check_core())
