"""Move levels of the bounded wide carrier in latitude and turn the polar disk by a single proper rotation."""
from fractions import Fraction
from math import factorial
import numpy as np
from scipy.interpolate import BSpline
from r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims import product,function,inverse,constant

def scale(s,v):
    return np.stack([product(s,v[...,j]) for j in range(3)],axis=-1)

def squared(a):
    return product(a,a)

def norm(f):
    q=sum(squared(f[:,:,j]) for j in range(3));r=np.sqrt(q[0])
    if r.min()<=0:raise ValueError('The active annulus contains the origin')
    return function(q,r,.5/r,-.25/r**3)

def window(z,left,right,derivative=0):
    # The transition is constant outside its interval with three continuous derivatives.
    u=(z[0]-left)/(right-left);x=np.clip(u,0.,1.)
    p=np.array([0,0,0,0,35,-84,70,-20.])
    values=[]
    for k in range(derivative,derivative+3):
        q=np.polynomial.polynomial.polyder(p,k)
        v=np.polynomial.polynomial.polyval(x,q)/(right-left)**k
        if k:v=np.where((u>0)&(u<1),v,0.)
        values.append(v)
    return function(z,*values)

def rotate(q,omega,c,derivative=False):
    z=q[:,:,2];chi=window(z,*c);t=chi[0];v=np.asarray(omega);g=float(v@v);k=np.sqrt(g)
    a=t*np.sinc(k*t/np.pi);b=.5*t*t*np.sinc(k*t/(2*np.pi))**2
    cs=np.cos(k*t)
    A=function(chi,a,cs,-g*a);B=function(chi,b,a,cs)
    U=np.cross(v,q);V=np.cross(v,U)
    y=q+scale(A,U)+scale(B,V)
    if not derivative:return y
    if g<1e-6:
        aq=-t**3/6+g*t**5/60-g*g*t**7/1680
        bq=-t**4/24+g*t**6/360-g*g*t**8/13440
    else:
        aq=(t*cs-a)/(2*g);bq=(t*a-2*b)/(2*g)
    Aq=function(chi,aq,-t*a/2,-(a+t*cs)/2)
    Bq=function(chi,bq,aq,-t*a/2)
    effort=[]
    for e,dg in zip(np.eye(3),2*v):
        X=np.cross(e,q)
        effort.append(scale(dg*Aq,U)+scale(A,X)+scale(dg*Bq,V)+scale(B,np.cross(e,U)+np.cross(v,X)))
    return y,np.stack(effort),(A,B,window(z,*c,derivative=1),U)

class Shells:
    def __init__(self,knots,modes,turn):
        self.knots=np.array(knots);self.modes=tuple(int(k) for k in modes);self.turn=turn
        if not np.all(np.diff(self.knots)>0) or not self.knots[0]>0 or not 0<turn[0]<turn[1]:
            raise ValueError('The moving layers must be confined to the positive-height half')
        if min(modes)<0 or any(int(k)!=k for k in modes):raise ValueError('Regular angular powers require integer degrees')
        t=np.r_[np.repeat(knots[0],5),knots,np.repeat(knots[-1],5)];n=len(t)-6
        self.B=BSpline(t,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.n=n-6;self.shape_count=self.n*len(modes);self.size=self.shape_count+3
    def chart_bound(self,parameters,ball):
        Q=Fraction.from_float
        c=np.array([Q(float(x)) for x in parameters[:-3]],dtype=object).reshape(self.n,-1)
        zero=[Fraction(0) for _ in self.modes]
        v=[zero]*3+c.tolist()+[zero]*3
        t=[Q(float(x)) for x in self.B.t]
        first=[sum(abs(5*(a-b)/(t[i+6]-t[i+1])) for a,b in zip(v[i+1],v[i])) for i in range(len(v)-1)]
        harmonics=[sum(k*abs(a) for k,a in zip(self.modes,row)) for row in v]
        tilt=sum(abs(Q(float(a))) for a in parameters[-3:-1])
        floor=1-Q(float(ball))*max(first)-max(harmonics)
        pose=1-Q(float(ball))*Fraction(35,16)*tilt/(Q(float(self.turn[1]))-Q(float(self.turn[0])))
        return dict(passed=bool(min(floor,pose)>0),latitude_floor=str(floor),pose_floor=str(pose),
                    latitude=float(floor),pose=float(pose))
    def prepare(self,F):
        d=norm(F);z=F[:,:,2];v=product(z,inverse(d))
        base=[]
        for i in range(3):base.append(np.nan_to_num(self.B(z[0],nu=i)))
        r=[function(z,*(a[:,j] for a in base)) for j in range(self.n)]
        xy=product(F[:,:,0]+1j*F[:,:,1],inverse(d))
        powers=[constant(np.ones_like(z[0]))]
        for _ in range(max(self.modes)):powers.append(product(powers[-1],xy))
        b=np.stack([product(p,powers[k].real) for p in r for k in self.modes])
        return F,d,v,b
    def apply(self,data,parameters,derivative=False):
        F,d,u,basis=data;omega=parameters[-3:]
        eta=np.tensordot(parameters[:-3],basis,axes=1);ch=np.cosh(eta[0]);sh=np.sinh(eta[0])
        C=function(eta,ch,sh,ch);S=function(eta,sh,ch,sh)
        denominator=C+product(u,S);G=inverse(denominator)
        Y=scale(G,F);U=product(S+product(u,C),G);Y[:,:,2]=product(d,U)
        if not derivative:return rotate(Y,omega,self.turn)
        out,Jp,(A,B,chip,WY)=rotate(Y,omega,self.turn,True)
        t=-scale(U,Y);t[:,:,2]=d-product(d,squared(U))
        # Evaluation is at the deformed height. Both the rotation and its moving argument vary.
        C=np.moveaxis(basis,0,1)
        delta=scale(C,t[:,None,:,:])
        v=delta+scale(product(chip[:,None,:],delta[...,2]),WY[:,None,:,:])
        rot=v+scale(A[:,None,:],np.cross(omega,v))+scale(B[:,None,:],np.cross(omega,np.cross(omega,v)))
        return out,np.concatenate((np.moveaxis(rot,0,1),Jp))
