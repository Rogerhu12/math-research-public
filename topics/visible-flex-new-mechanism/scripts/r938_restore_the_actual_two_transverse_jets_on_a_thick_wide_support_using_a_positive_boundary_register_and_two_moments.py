"""Recover the registered first jet by an orientation-preserving material map, then correct the two transverse accelerations."""
import numpy as np
from numpy.polynomial import Polynomial
import r938_solve_for_one_spatial_support_between_the_two_wide_gauss_rims_in_homogeneous_longitude_coordinates as S
import r938_construct_the_full_wide_annulus_from_its_vertical_or_horizontal_spatial_support_and_check_the_actual_offset_tube as prev
import r938_keep_the_two_registered_support_rims_by_a_continuous_angular_maximum_and_invert_the_actual_spatial_height as cone

class IdentityRim:
    def lift(self,u):return u
    def angle(self,u,nu=0):return np.zeros_like(u)
IDENT=(IdentityRim(),IdentityRim())
def germ(spline,u):
    return S.Jet({(0,i):spline(u,nu=i)/S.factorial(i) for i in range(3)})
def exp(x):return cone.jfun(x,np.exp,np.exp,np.exp,np.exp)
def vector_jet(f):
    return [S.Jet({(i,j):f[k,:,a]/(S.factorial(i)*S.factorial(j)) for k,(i,j) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)))}) for a in range(3)]
def compose(X,a,b):
    # X is the jet in its own two independent parameters; a,b are the new scalar coordinates.
    d=a-a.val();e=b-b.val()
    return [(S.Jet.scalar(v.val())+d*v.val(1,0)+e*v.val(0,1)+
                (d*d)*(v.val(2,0)/2)+(d*e)*v.val(1,1)+(e*e)*(v.val(0,2)/2)) for v in X]
def arr(v):
    return np.stack([S.vec([k.val(i,j) for k in v]) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
def lohi(v):return [float(np.min(v)),float(np.max(v))]
class Registered:
    def __init__(self,world,ends,L,n):
        self.world=world;self.r=world.r;self.rims=IDENT;self.L=L;self.speed=[];self.twist=[];self.info={}
        u=S.tau*np.arange(n)/n
        for i,rim in enumerate(ends):
            _,_,(X,T,U,*_),_,_=prev.pull(world,np.full(n,i),u,None)
            hard=S.sample(rim,u);j=np.stack((T,U),axis=-1)
            b,g=np.einsum('nij,nj->ni',np.linalg.pinv(j,rcond=1e-12),hard[1]).T
            if min(b)<=0:raise ValueError('The physical hard tangent cannot enter the proposed position in its increasing radial register')
            self.speed.append(S.interp(u,b*L));self.twist.append(S.interp(u,g/b))
        floors=[float(f.c.min()) for f in self.speed]
        if min(floors)<=0:raise ValueError('The finite continuous radial-speed spline has a nonpositive control coefficient')
        deriv=sum(float(np.abs(f.derivative(1).c).max()) for f in self.twist)
        self.angle_width=min(.22,.50/max(1e-8,deriv));self.info=dict(radial_boundary_speed_control_floors=floors,angular_width=self.angle_width,
            angular_jacobian_lower=1-self.angle_width*deriv/np.e)
    def geometry(self,s,u,c=None,full=True):
        a=S.Jet({(0,0):s,(1,0):np.ones_like(s)});e=S.Jet({(0,0):u,(0,1):np.ones_like(u)})
        b0,b1=[germ(z,u) for z in self.speed];m=a*(1-a)
        v=(a*a+b0*m)*(1+(b0+b1-2)*m)**-1
        k0,k1=[germ(z,u) for z in self.twist];d=self.angle_width
        w=e+v*(1-v)**3*exp((-1/d)*v)*k0+(v-1)*v**3*exp((-1/d)*(1-v))*k1
        Q,C,old,_,_=prev.pull(self.world,v.val(),w.val(),None)
        x=compose(vector_jet(old),v,w)
        return Q,C,arr(x)

def trace_polynomial(i,k):
    t=Polynomial([0,1]);h=Polynomial([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]][i]);return h.deriv(k)

class Splice:
    """Seam accelerations are interpolated in a short core, followed by two signed moment corrections of small amplitude."""
    def __init__(self,reg,ends,n,width,ratio):
        self.world=reg;self.r=reg.r;self.rims=IDENT;self.L=reg.L;self.width=width;self.ratio=ratio
        u=S.tau*np.arange(n)/n;self.diff=[]
        for i,source in enumerate(ends):
            _,_,s=reg.geometry(np.zeros(n)+i,u);target=S.sample(source,u)
            self.diff.append([S.interp(u,a) for a in (target[0]-s[0],self.L*target[1]-s[1],self.L**2*target[3]-s[3])])
        # Choose two independent return shapes on the complete scale [0,1]. Both vanish at the endpoints.
        x=Polynomial([0.,1.]);one=Polynomial([1.]);psi=x**3*(one-x)**3
        self.bump=[psi,x*psi];self.chi=one-10*x**3+15*x**4-6*x**5
        moment=lambda p,k:(p*(x**k)).integ()(1.)
        mat=np.array([[moment(p,k) for p in self.bump] for k in (0,1)])
        self.ctrl=np.linalg.solve(mat,-np.array([ratio**(k+1)*moment(self.chi,k) for k in (0,1)]))
        self.returning=sum((a*p for a,p in zip(self.ctrl,self.bump)),Polynomial([0.]))
        self.info=dict(width=width,relative_core=ratio,return_coefficients=self.ctrl.tolist(),raw_maximum_zeroth_first_second_differences=[
              [float(np.max(np.linalg.norm(z(u),axis=-1))) for z in rem] for rem in self.diff])
    def kernel(self,x,k):
        rr=self.ratio;yy=np.minimum(x/rr,1.);zc=np.minimum(x,1.)
        if k==2:chi=np.where(x<rr,self.chi(yy),0.)
        elif k==1:chi=rr*self.chi.integ()(yy)
        else:chi=rr**2*self.chi.integ(2)(yy)+np.maximum(x-rr,0.)*(rr*self.chi.integ()(1.))
        val=chi+self.returning.integ(2-k)(zc)
        return np.where(x<1.,val*self.width**(2-k),0.)
    def geometry(self,s,u,c=None,full=True):
        Q,C,f=self.world.geometry(s,u);f=f.copy()
        for side in (0,1):
            sign=1-2*side;x=(s if side==0 else 1-s)/self.width
            for j,spline in enumerate(self.diff[side]):
                for h,(i,k) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                    if j==2:w=self.kernel(x,i)*sign**i
                    else:w=sign**(j+i)*self.width**(j-i)*np.where(x<1.,trace_polynomial(j,i)(np.minimum(x,1.)),0.)
                    f[h]+=w[:,None]*spline(u,nu=k)
        # Recompute both physical forms after the actual shape has changed. The seed support Hessian has no claim on this splice.
        P,T,U,A,M,D=f;V=np.cross(U,T);V/=np.maximum(np.linalg.norm(V,axis=1),1e-18)[:,None]
        C=P-self.r*V
        E=S.dot(T,T);F=S.dot(T,U);G=S.dot(U,U);det=np.maximum(np.sum(np.cross(U,T)**2,axis=1),1e-32)
        b0,b1,b2=(-S.dot(V,Z) for Z in (A,M,D))
        H=(b0*G-2*b1*F+b2*E)/(2*det);K=(b0*b2-b1*b1)/det;root=np.sqrt(np.maximum(0.,H*H-K))
        a,b=H-root,H+root
        Q=np.zeros_like(Q);Q[:,0,0]=np.where(abs(a)>1.e-13,1./np.where(abs(a)>1e-13,a,1.)-self.r,np.nan)
        Q[:,1,1]=np.where(abs(b)>1.e-13,1./np.where(abs(b)>1e-13,b,1.)-self.r,np.nan)
        return Q,C,f
