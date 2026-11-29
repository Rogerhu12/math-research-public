"""The exact smooth-ended fixed-length spatial trace of R791, read on the actual two hard rims."""
import numpy as np
from scipy.special import beta as beta_function, betainc, fresnel
from scipy.optimize import brentq

import r775_true_annulus_data as native


START=.050069
END=native.ANCHOR
RAD=.097
SMALL=.0001
BETAS=(0.,-1.40,np.pi/2+.78,np.pi/2)
EX=np.array([1.,0.,0.])


def boundary(build,phase):
    mid=2.+build.ring.LU/2
    native_s=np.array([mid/build.ring.length])
    ring=build.target(phase).jets(native_s);source=build.ring.jets(native_s)
    Q=native.old.turn(phase)
    point0=np.r_[native.weak.physical.W+START,ring[0][0]]
    rr=build.radius_at(np.array([END]))
    x,u=build.profile.read(rr)[:2]
    original=np.r_[x[0],source[0][0]-u[0]*source[2][0]]
    point1=native.old.prescribed(build,phase,original)
    # Frames have determinant -1 at both ends. The material normal points towards -N on the early sleeve.
    frame0=np.column_stack((EX,np.r_[0.,ring[1][0]],np.r_[0.,-ring[2][0]]))
    frame1=np.column_stack((np.r_[0.,-source[2][0]],np.r_[0.,source[1][0]],-EX))
    frame1=Q@frame1
    return dict(phase=phase,point0=point0,point1=point1,frame0=frame0,frame1=frame1,
                native_sigma=mid,original_end=original)


def planar(theta):return np.array([np.cos(theta),np.sin(theta)])


def rounded_piece(v,alpha):
    """Length at angle v in a positive sweep. Both endpoint square roots are integrable."""
    def extra(z):
        z=np.minimum(z,SMALL)
        return 2*np.sqrt(SMALL*z)-z
    return RAD*(v+extra(v)+SMALL-extra(alpha-v))


def integrals(theta0,theta1,v):
    sign=np.sign(theta1-theta0);angle=abs(theta1-theta0)
    def f(z):return planar(theta0+sign*z)
    if v==0:return np.zeros(2)
    out=RAD*sign*np.array([np.sin(theta0+sign*v)-np.sin(theta0),
                           np.cos(theta0)-np.cos(theta0+sign*v)])
    # Fresnel functions give the literal same antiderivative on both root-variable intervals.
    def primitive(t,theta,direction):
        S,C=fresnel(t*np.sqrt(2./np.pi))
        value=(2*np.sqrt(SMALL*np.pi/2)*(C+1j*direction*S)
                -np.expm1(1j*direction*t*t)/(1j*direction))*np.exp(1j*theta)
        return np.array([value.real,value.imag])
    out+=RAD*primitive(np.sqrt(min(SMALL,v)),theta0,sign)
    if v>angle-SMALL:
        out+=RAD*(primitive(np.sqrt(SMALL),theta1,-sign)
                  -primitive(np.sqrt(max(0.,angle-v)),theta1,-sign))
    return out


class ExactTrace:
    def __init__(self,ends,order=10):
        if ends['phase']!=1.:raise ValueError('R791 signed straight-length proof applies only at full phase')
        self.ends=ends;self.e=ends['frame1'][:,0]
        self.w=-ends['frame1'][:,1]
        change=ends['point1']-ends['point0']
        self.X=X=change@EX;self.V=V=change@self.e;self.W=W=change@self.w
        self.L=END-START;self.support=self.L-.001;self.A=15*W/(8*self.support)
        if order not in (8,10):raise ValueError('unsupported fixed angular speed polynomial')
        self.binomial=[1.]
        for j in range(1,order+1):
            self.binomial.append(self.binomial[-1]*(j-1.5)/j)
        self.S=self.tau(self.L)
        parts=[];bend=np.zeros(2);length=0.
        for a,b in zip(BETAS[:-1],BETAS[1:]):
            angle=abs(b-a);part=integrals(a,b,angle);size=rounded_piece(angle,angle)
            parts.append((a,b,size,part))
            bend+=part;length+=size
        bx,by=X-bend[0],V-bend[1];ls=self.S-length
        b,g=1.40,.78;c,s=np.cos(g),np.sin(g)
        u=(ls-by+(1-c)*bx/s)/(1+np.sin(b)+(1-c)*np.cos(b)/s)
        v=(u*np.cos(b)-bx)/s;w=ls-u-v
        self.dwells=np.array([u,v,w])
        if not np.all(self.dwells>0):raise ArithmeticError('actual R791 source disagrees with positive lengths')
        self.parts=[]
        for (a,b,sz,vec),st in zip(parts,self.dwells,strict=True):
            self.parts.extend(((a,b,sz,vec),(b,b,st,st*planar(b))))
        self.cuts=np.r_[0.,np.cumsum([r[2] for r in self.parts])]
        self.prefix=np.vstack((np.zeros(2),np.cumsum([r[3] for r in self.parts],axis=0)))

    def latitude(self,s):
        x=np.clip(s/self.support,0.,1.)
        f=16*x*x*(1-x)**2;dw=32*x*(1-x)*(1-2*x)/self.support
        return self.A*f,self.A*dw

    def tau(self,s):
        x=np.clip(s/self.support,0.,1.);result=s
        for j,coeff in enumerate(self.binomial[1:],1):
            p=4*j+1
            result+=self.support*coeff*(16*self.A)**(2*j)*beta_function(p,p)*betainc(p,p,x)
        return result

    def finite_cos(self,z,dz):
        a=1.;ad=0.
        for j,coeff in enumerate(self.binomial[1:],1):
            a+=coeff*z**(2*j);ad+=2*j*coeff*z**(2*j-1)*dz
        return a,ad

    def jets(self,ell):
        s=float(np.clip(ell-START,0.,self.L));t=self.tau(s)
        i=min(np.searchsorted(self.cuts,t,side='right')-1,len(self.parts)-1)
        a,b,size,vec=self.parts[i];offset=np.clip(t-self.cuts[i],0.,size)
        q=self.prefix[i].copy()
        if a==b:
            beta=b;curv=0.;q+=offset*planar(b)
        else:
            angle=abs(b-a);sgn=np.sign(b-a)
            if offset<=0:alpha=0.
            elif offset>=size:alpha=angle
            else:alpha=brentq(lambda v:rounded_piece(v,angle)-offset,0.,angle,xtol=2.e-15,rtol=1.e-14)
            beta=a+sgn*alpha
            h=min(alpha,angle-alpha)
            curv=sgn*min(1.,np.sqrt(max(0.,h)/SMALL))/RAD
            q+=integrals(a,b,alpha)
        lat,dl=self.latitude(s);c,cd=self.finite_cos(lat,dl)
        t0=self.explane(beta);n0=self.explane(beta+np.pi/2)
        x=np.clip(s/self.support,0.,1.)
        z=16*self.A*self.support*x**3*(1./3-x/2+x*x/5)
        P=self.ends['point0']+q[0]*EX+q[1]*self.e+z*self.w
        return P,c*t0+lat*self.w,cd*t0+c*c*curv*n0+dl*self.w

    def explane(self,beta):return np.cos(beta)*EX+np.sin(beta)*self.e
