"""A radial metric whose whole initial annulus is the previously constructed noncircular negative shoulder."""
import numpy as np
from scipy.integrate import solve_ivp
from curvature_radial_weight import CurvatureMetric
from frozen_registered_metric import logcosh


def shoulder_series():
    from fractions import Fraction
    a=[Fraction(1)];b=[Fraction(1)]
    for j in range(1,12):
        a.append(Fraction(9,625)*a[-1]/((4*j)*(4*j-1)))
        b.append(-sum(a[k]*b[j-k] for k in range(1,j+1)))
    return a,b


SERIES,RECIPROCAL=shoulder_series()


def shoulder(v):
    v=np.asarray(v,float);p=v**4
    def poly(c):return np.polynomial.polynomial.polyval(p,np.asarray(c,float))
    J=poly(SERIES)
    Jp=v**3*poly([4*i*a for i,a in enumerate(SERIES) if i])
    w=v*poly([b/(4*i+1) for i,b in enumerate(RECIPROCAL)])
    area=v*poly([a/(4*i+1) for i,a in enumerate(SERIES)])
    return J,Jp,w,area


def intrinsic_controls(knots,R,endpoint,polar_b,log):
    J,Jp,K=endpoint;gh=.0144*R**2*polar_b
    # With the exact interval type the defining decimal is a rational constant.
    if not isinstance(R,(float,np.floating)):gh=R**2*polar_b*144/10000
    a=2*log(J);ap=-1-R*Jp;app=-K*R**2*J**2/2-ap
    c=a-log(polar_b)-2*log(1+gh)
    cp=ap-2*gh/(1+gh);cpp=app+2*(gh/(1+gh))**2
    dh=knots[-4]-knots[-5];prev=knots[-5]-knots[-6]
    b=c-dh*cp/3
    return [b-(dh+prev)*(cp-dh*cpp/2)/3,b,c]


class TrueShoulderMetric(CurvatureMetric):
    width=.43
    def __init__(self):
        super().__init__()
        self.wall=1.08/self.R
        J,Jp,w,self.collar_area=shoulder(self.width)
        self.v0=self.wall+w/self.R
        self.sc=np.exp(-2*w/self.R)
        self.b=5*self.sc;self.g=.0144*self.R**2*self.b
        self.coeff[:]=0
        self.coeff[-3:]=intrinsic_controls(self.knots,self.R,(J,Jp,-(.12*self.width)**2),self.b,np.log)

    def cap_a(self,u):
        return np.log(self.b)+2*np.log1p(self.g*u)+self.basis(np.maximum(self.t0,u))@self.coeff

    def waist_data(self,v):
        w=np.clip((v-self.wall)*self.R,0.,(self.v0-self.wall)*self.R)
        l=w.copy()
        for i in range(3):
            J,Jp,ww,area=shoulder(l);l-=J*(ww-w)
        return shoulder(l)

    def fields(self,signed):
        v=abs(np.asarray(signed));u=np.exp(-2*np.maximum(v-self.v0,0.))
        h=2*np.log(self.R)-2*np.maximum(v-self.v0,0.)+self.cap_a(u)+2*logcosh(v)
        ap=2*self.g/(1+self.g*u)+self.basis(np.maximum(self.t0,u),1)@self.coeff
        hp=2*np.tanh(v)-2*(1+u*ap)
        J,Jp,_,_=self.waist_data(v);cap=v>self.v0
        return np.where(cap,h,2*np.log(self.R*J)+2*logcosh(v)),np.sign(signed)*np.where(cap,hp,2*self.R*Jp+2*np.tanh(v))

    def save(self,path):
        np.savez_compressed(path,knots=self.knots,coeff=self.coeff,independent_coeff=self.coeff[3:-3],
            R=self.R,v0=self.v0,wall=self.wall,b=self.b,polar_t=self.t0,seam_s=self.sc,negative_width=self.width)


class ShoulderPrimitive:
    def __init__(self,g):
        self.g=g;self.end=[]
        self.core=g.b*g.t0*(1+g.g*g.t0+(g.g*g.t0)**2/3);integral=self.core
        for l,h in zip(g.edges,g.edges[1:]):
            ans=solve_ivp(lambda t,y:[np.exp(g.cap_a(t))],(l,h),[integral],rtol=2.3e-14,atol=1e-16,
                          method='DOP853',max_step=(h-l)/8,dense_output=True)
            if not ans.success:raise ArithmeticError(ans.message)
            integral=ans.y[0,-1];self.end.append(ans.sol)
        self.hlim=g.R*(1.08+g.collar_area)+.5*g.R**2*integral

    def F(self,v):
        g=self.g;v=abs(np.asarray(v));u=np.exp(-2*np.maximum(v-g.v0,0.));J,*_=g.waist_data(v)
        return g.R**2*np.where(v>g.v0,u*np.exp(g.cap_a(u)),J**2)

    def H(self,v):
        g=self.g;v=np.asarray(v);z=abs(v);u=np.exp(-2*np.maximum(z-g.v0,0.))
        ii=np.clip(np.searchsorted(g.edges,u,side='right')-1,0,len(g.edges)-2);iv=np.empty_like(u)
        for j in np.unique(ii):
            mask=ii==j;t=u[mask]
            iv[mask]=np.where(t<g.t0,g.b*t*(1+g.g*t+(g.g*t)**2/3),self.end[j](np.maximum(t,g.t0))[0])
        _,_,_,area=g.waist_data(z)
        before=g.R*(np.minimum(1.08,g.R*z)+area)
        return np.sign(v)*np.where(z>g.v0,self.hlim-.5*g.R**2*iv,before)
