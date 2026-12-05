"""Strictly positive two-dimensional spline area coordinates with identical open endpoint collars."""
import numpy as np
from scipy.interpolate import BSpline
import r939_match_positive_material_meridian_speeds_by_two_cumulative_integrals_on_whole_open_collars_and_differentiate_the_actual_diffeomorphism_twice as primitive

PER=2*np.pi

def smooth(x,a,b):
    v=np.clip((x-a)/(b-a),0,1)
    return v**3*(10-15*v+6*v*v),30*v**2*(1-v)**2/(b-a),60*v*(1-v)*(1-2*v)/(b-a)**2

def mask(x,c):
    l,l1,l2=smooth(x,c[0],c[1]);r,r1,r2=smooth(x,c[2],c[3])
    return l*(1-r),l1*(1-r)-l*r1,l2*(1-r)-2*l1*r1-l*r2

def angular_basis(u,n):
    # The cubic B-spline cardinal is integrated panel by panel in the same physical angle.
    step=PER/n;y=u/step;k=np.floor(y).astype(int);v=y-k
    idx=(k[:,None]+np.arange(-1,3))%n;t=1-v
    B=np.stack((t**3,3*v**3-6*v*v+4,-3*v**3+3*v*v+3*v+1,v**3),axis=1)/6
    D=np.stack((-t*t/2,1.5*v*v-2*v,-1.5*v*v+v+.5,v*v/2),axis=1)/step
    part=np.stack(((1-(1-v)**4)/24,(.75*v**4-2*v**3+4*v)/6,
                   (-.75*v**4+v**3+1.5*v*v+v)/6,v**4/24),axis=1)*step
    H=np.zeros((len(v),n));rows=np.arange(len(v))
    # Every full panel carries the exact four nonnegative cardinal masses.
    base=np.eye(n);full=step*sum(m*np.roll(base,-j,axis=0) for m,j in zip((1/24,11/24,11/24,1/24),(-1,0,1,2)))
    pref=np.concatenate((np.zeros((1,n)),np.cumsum(full,axis=0)))
    H[:]=pref[k%n]+(k//n)[:,None]*step
    for j in range(4):H[rows,idx[:,j]]+=part[:,j]
    return idx,B,D,H

class AreaCoordinates:
    def __init__(self,ref,cur):
        self.ref=ref;self.cur=cur;self.b=ref.b
        self.cr=ref.c.mean(axis=1);self.ci=cur.c.mean(axis=1)
        one=np.array([1.]);w=self.b.table(one,True)[0][0]
        self.multiplier=(w@self.cr)/(w@self.ci)
        self.shift=self.multiplier*cur.c-ref.c
        self.total=self.b.table(one,False)[0][0]@self.cr
    def radial(self,x):
        A,B,D=self.b.table(x,False);W,F,P=self.b.table(x,True);g=self.multiplier*self.ci-self.cr
        return np.stack((A@self.cr+W@g,B@self.cr+F@g,D@self.cr+P@g))
    def phase(self,x,u,full=True):
        m,w,e=mask(x,self.b.cuts);r=self.b.spline(x);p=self.b.spline(x,nu=1);shift=r@self.shift
        W=r@self.ref.c+m[:,None]*shift;D=p@self.ref.c+w[:,None]*shift+m[:,None]*(p@self.shift)
        mean=W.mean(axis=1);mp=D.mean(axis=1)
        ids,B,Bu,H=angular_basis(u,W.shape[1]);dot=lambda v,t:np.einsum('ni,ni->n',v,t)
        contracted=lambda v,t:dot(np.take_along_axis(v,ids,axis=1),t)
        val=dot(W,H)/mean;du=contracted(W,B)/mean
        if not full:return val,du
        two=self.b.spline(x,nu=2)
        D2=two@self.ref.c+e[:,None]*shift+2*w[:,None]*(p@self.shift)+m[:,None]*(two@self.shift)
        dx=(dot(D,H)-mp*val)/mean
        dxx=(dot(D2,H)-D2.mean(axis=1)*val-2*mp*dx)/mean
        dxu=(contracted(D,B)-mp*du)/mean;duu=contracted(W,Bu)/mean
        return np.stack((val,dx,du,dxx,dxu,duu))
    def density(self,x,u):
        val=self.radial(x)[1]*self.phase(x,u,False)[1];return val

def ordered_root(target,guess,lo,hi,fn):
    z=np.clip(guess,lo,hi)
    for k in range(49):
        S,D=fn(z);res=S-target
        if np.min(D)<=0:raise ArithmeticError('A cumulative coordinate lost its positive derivative')
        if abs(res).max()<2.5e-13:break
        left=res<0;lo=np.where(left,z,lo);hi=np.where(left,hi,z)
        trial=z-res/D;trial=np.where((trial>lo)&(trial<hi),trial,(lo+hi)*.5)
        z=np.where(abs(res)<5e-14,z,trial)
    S,D=fn(z)
    if abs(S-target).max()>5e-12:raise ArithmeticError('Monotone cumulative inverse did not close')
    return z

class Shear:
    """A phase in normalized area latitude, identically zero in its two specified open collars."""
    def __init__(self,knots):
        q=np.asarray(knots);
        if q[0]!=0 or q[-1]!=1 or np.any(np.diff(q)<=0):raise ValueError("Expected strictly increasing breakpoints including both endpoints")
        k=np.r_[np.zeros(5),q,np.ones(5)];self.poly=BSpline(k,np.eye(len(k)-6),5)
        self.ids=np.arange(3,self.poly.c.shape[0]-3);self.c=np.zeros(len(self.ids))
        self.cuts=None
    def ready(self,left,right):
        # Use this phase only on the interior radial range common to all required endpoint neighborhoods.
        self.cuts=float(left),float(right);return self
    def base(self,r):
        a,b=self.cuts;t=(r-a)/(b-a);live=(t>0)&(t<1);t=np.clip(t,0,1)
        return [self.poly(t,nu=j)[:,self.ids]*live[:,None]/(b-a)**j for j in (0,1,2)]
    def read(self,r):return np.stack([v@self.c for v in self.base(r)])

class Registration:
    def __init__(self,source,target,shear=None):
        self.source=source;self.target=target;self.shear=shear
    def read(self,x,u):
        A=self.source;B=self.target;R=A.radial(x)
        y=ordered_root(R[0],x,np.zeros_like(x),np.ones_like(x),lambda v:B.radial(v)[:2])
        V=B.radial(y);yx=R[1]/V[1];yxx=(R[2]-V[2]*yx*yx)/V[1]
        src=A.phase(x,u);phi=src[0].copy()
        if self.shear is None:phase=np.zeros((3,len(x)))
        else:phase=self.shear.read(R[0]/A.total)
        phi+=phase[0];turn=np.floor(phi/PER)
        s=ordered_root(phi,u+phase[0],PER*turn,PER*(turn+1),lambda v:B.phase(y,v,False))
        H=B.phase(y,s);sx=(src[1]+phase[1]*R[1]/A.total-H[1]*yx)/H[2];su=src[2]/H[2]
        sxx=(src[3]+phase[2]*(R[1]/A.total)**2+phase[1]*R[2]/A.total
              -H[1]*yxx-H[3]*yx*yx-2*H[4]*yx*sx-H[5]*sx*sx)/H[2]
        sxu=(src[4]-H[4]*yx*su-H[5]*sx*su)/H[2];suu=(src[5]-H[5]*su*su)/H[2]
        J=np.zeros((len(x),2,2));J[:,0,0]=yx;J[:,0,1]=sx;J[:,1,1]=su
        D=np.zeros((len(x),2,2,2));D[:,0,0,0]=yxx;D[:,0,0,1]=sxx;D[:,1,1,1]=suu;D[:,0,1,1]=D[:,1,0,1]=sxu
        return y,s,J,D
