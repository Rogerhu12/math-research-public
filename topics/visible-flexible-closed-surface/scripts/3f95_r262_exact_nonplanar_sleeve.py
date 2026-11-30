"""Closed spatial geodesics and true finite-width, exactly flat rectifying sleeves."""
import argparse
import json
from fractions import Fraction as Q
import numpy as np

R=Q(131,100);V=Q(3,10)
PROFILES={'quarter-turn':(4,2,Q(1,80),Q(1,20)), 'twofold':(2,3,Q(6,25),Q(1,1000))}

def bounds(profile):
    n,m,A,g=PROFILES[profile];p0=1-n*A;p1=1+n*A;pd=n*n*A;pdd=n**3*A
    l1=m*g;l2=m*m*g;l3=m**3*g
    cosine=1-g*g/2;speed0=p0*cosine
    aa=p1;ab=l1;ac=pd+2*p1*g*l1;ad=l2+p1*p1*g
    ap=pd+p1*g*l1;cp=pdd+3*pd*g*l1+2*p1*(l1*l1+g*l2);dp=l3+2*p1*pd*g+p1*p1*l1
    # det(T,T_u,T_uu)=a*d-b*c; retain vertical smallness even when p'' is large.
    numerator=aa*ad+ab*ac;nprime=ap*ad+aa*dp+l2*ac+ab*cp
    h=numerator/speed0**3;hu=nprime/speed0**3+3*numerator*(aa*ap+ab*l2)/speed0**5
    den=R-V*hu
    if den<=0:raise ArithmeticError('The ruled material map needs a smaller range')
    bxy=g+l1/speed0;offset=V*(bxy+h)
    support=R*cosine/p1-offset;outer=R/p0+offset
    radial_numerator=p0*cosine*support-l1*g*outer
    curvature=(p1+l1)*(1+h*h)/den
    if not (support>Q(4,5) and radial_numerator>Q(2,5) and curvature<Q(16,5)):
        raise ArithmeticError(('Singular polar sleeve or curvature budget',support,curvature))
    return dict(h=h,hu=hu,material_denominator=den,speed_lower=speed0,
                polar_support_lower=support,outer_normal_numerator_lower=radial_numerator,
                only_principal_curvature_upper=curvature)

class Sleeve:
    def __init__(self,profile,alpha,gamma):
        self.n,self.m,a,b=PROFILES[profile];self.alpha=float(alpha);self.gamma=float(gamma);self.R=float(R)
        if abs(self.alpha)>float(a) or abs(self.gamma)>float(b):raise ValueError('Outside the declared spatial family')
        self.step=2*np.pi/self.n;cs,ss=np.cos(self.step),np.sin(self.step)
        self.Q=np.array([[cs,-ss,0.],[ss,cs,0.],[0.,0.,-1.]])
        self.xg,self.wg=np.polynomial.legendre.leggauss(48)
        self.origin=np.linalg.solve(self.Q-np.eye(3),self.integral(np.array(self.step)))
    def frame(self,u):
        p=u+self.alpha*np.sin(self.n*u);l=self.gamma*np.sin(self.m*u)
        du=1+self.n*self.alpha*np.cos(self.n*u);ddu=-self.n**2*self.alpha*np.sin(self.n*u);dddu=-self.n**3*self.alpha*np.cos(self.n*u)
        l1=self.m*self.gamma*np.cos(self.m*u);l2=-self.m**2*self.gamma*np.sin(self.m*u);l3=-self.m**3*self.gamma*np.cos(self.m*u)
        cc,ss=np.cos(l),np.sin(l);er=np.stack((np.cos(p),np.sin(p),np.zeros_like(p)),axis=-1);et=np.stack((-er[...,1],er[...,0],er[...,2]),axis=-1)
        ez=np.array([0.,0.,1.]);T=cc[...,None]*et+ss[...,None]*ez
        bu=-er;lv=-ss[...,None]*et+cc[...,None]*ez
        a=du*cc;b=l1;c=ddu*cc-2*du*l1*ss;d=l2+du**2*ss*cc
        a1=ddu*cc-du*l1*ss;c1=dddu*cc-3*ddu*ss*l1-2*du*(l1*l1*cc+l2*ss);d1=l3+2*du*ddu*ss*cc+du*du*(cc*cc-ss*ss)*l1
        speed=np.hypot(a,b);Tu=a[...,None]*bu+b[...,None]*lv
        B=(a[...,None]*lv-b[...,None]*bu)/speed[...,None]
        num=a*d-b*c;h=num/speed**3
        hu=(a1*d+a*d1-l2*c-b*c1)/speed**3-3*num*(a*a1+b*l2)/speed**5
        return T,Tu,B,h,hu
    def integral(self,u):
        # Reduce each segment to <=pi/2 before using the independent smooth quadrature.
        u=np.asarray(u);base=np.zeros((*u.shape,3));steps=max(1,int(np.ceil(np.max(np.abs(u))/(np.pi/2))))
        for j in range(steps):
            r=u/steps/2;v=(2*j+1+self.xg)*r[...,None];T=self.frame(v)[0]
            base+=self.R*r[...,None]*np.einsum('...ic,i->...c',T,self.wg)
        return base
    def jets(self,x,v):
        x,v=np.broadcast_arrays(np.asarray(x,float),np.asarray(v,float));u=x/self.R
        if np.max(abs(v))>float(V)+1e-15:raise ValueError('Outside the registered sleeve')
        for k in range(18):
            T,Tu,B,h,hu=self.frame(u);res=self.R*u+v*h-x
            if np.max(abs(res))<8e-15:break
            den=self.R+v*hu
            if np.min(den)<=0:raise ArithmeticError('Singular actual material point')
            u-=res/den
        else:raise ArithmeticError('Unresolved material inverse')
        den=self.R+v*hu;Xxx=Tu/den[...,None];Y=self.origin+self.integral(u)+v[...,None]*(B+h[...,None]*T)
        return dict(P=Y,U=T,V=B,D=Xxx,B=-h[...,None]*Xxx,A=(h*h)[...,None]*Xxx,
                    material_coordinate=u,shape_trace=np.linalg.norm(Tu,axis=-1)*(1+h*h)/den)

def verify():
    hfd=3e-6;rows=[]
    for profile,params in [('quarter-turn',(.012,.048)),('twofold',(.23,.0009))]:
        body=Sleeve(profile,*params);x=np.linspace(-.3,2*np.pi*float(R),27);v=np.linspace(-.27,.27,len(x));z=body.jets(x,v)
        gram=max(np.max(abs(np.sum(z['U']**2,axis=-1)-1)),np.max(abs(np.sum(z['V']**2,axis=-1)-1)),np.max(abs(np.sum(z['V']*z['U'],axis=-1))))
        error=0.
        for key,dir,want in [('P','x','U'),('P','v','V'),('U','x','D'),('U','v','B'),('V','v','A')]:
            vals=[body.jets(x+(q if dir=='x' else 0),v+(q if dir=='v' else 0))[key] for q in (hfd,-hfd)]
            error=max(error,float(np.max(abs((vals[0]-vals[1])/(2*hfd)-z[want]))))
        sym=float(np.max(abs(body.jets(x+float(R)*body.step,v)['P']-body.jets(x,-v)['P']@body.Q.T)))
        if gram>1e-14 or error>2e-8 or sym>2e-13:raise ArithmeticError((profile,gram,error,sym))
        rows.append(dict(profile=profile,gram=float(gram),finite_derivatives=error,actual_roto_reflection=sym))
    return rows
def support_movement():
    a0=Q(1,100);a1=Q(6,25);g=Q(1,1000)
    # The exact x-positive support on a full sleeve is C_x(0)+V|B_x(0)|; h(0)=0.
    gain=R*((1-g*g/2)*Q(2,3)*(a1-a0)-Q(355,113)*(a1*a1-a0*a0)/8)-V*3*g/(1+2*a0)
    if gain<=Q(17,100):raise ArithmeticError(gain)
    return gain

if __name__=='__main__':
    print(json.dumps({s:{k:str(v) for k,v in bounds(s).items()} for s in PROFILES}))
    print('twofold held-frame x-support difference of the actual sleeve',str(support_movement()))
    print(json.dumps(verify()))
