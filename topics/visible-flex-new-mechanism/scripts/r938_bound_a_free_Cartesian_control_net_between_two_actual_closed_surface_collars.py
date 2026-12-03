"""C² annular positions made of a bounded Cartesian control net and the actual end collars."""
from fractions import Fraction
import math

import numpy as np
from numpy.polynomial import Polynomial
from scipy.interpolate import BSpline

import r938_solve_shared_velocity_frames_and_signed_curvatures_on_a_free_Cartesian_bridge as cart


def cutoff(t,a,b,reverse=False):
    y=(t-a)/(b-a)
    x=np.clip(y,0.,1.)
    ok=(0<y)&(y<1)
    w=x**3*(10.+x*(-15.+6.*x))
    d=30*x*x*(1.-x)**2/(b-a)*ok
    dd=60*x*(1.-x)*(1.-2.*x)/(b-a)**2*ok
    return (1.-w,-d,-dd) if reverse else (w,d,dd)


def weighted(J,w):
    a,b,c=[np.asarray(v)[:,None,None] for v in w]
    K=J*a
    K[1]+=b*J[0];K[3]+=2*b*J[1]+c*J[0];K[4]+=b*J[2]
    return K


class ControlNet:
    """Only coefficient vectors are projected; spatial derivatives are always spline derivatives."""
    def __init__(self,opt):
        self.a=opt['left'];self.b=opt['right'];self.width=self.b-self.a
        self.lw=opt['left_collar'];self.rw=opt['right_collar']
        if not (self.lw>0 and self.rw>0 and self.lw+self.rw<self.width):
            raise ValueError('The open end collars overlap')
        breaks=np.asarray(opt['radial_breaks'],float)
        if breaks[0]!=0 or breaks[-1]!=1 or np.any(np.diff(breaks)<=0):
            raise ValueError('Invalid physical knot sequence')
        self.knots=np.r_[np.zeros(3),breaks,np.ones(3)]
        self.nr=len(self.knots)-4
        self.spline=BSpline(self.knots,np.eye(self.nr),3,extrapolate=False)
        self.m=opt['angular_quarter_knots'];self.R=opt['control_ball']
        self.radius=opt['reach'];self.L=opt['ball']
        # No ambient radial transform is part of this position.
        self.r0=self.L+1.
        self.active=[np.arange(self.m),np.arange(1,self.m+1),np.arange(self.m+1)]
        self.sizes=[self.nr*len(k) for k in self.active];self.n=sum(self.sizes)
        if not 0<self.R<self.L<=5*self.radius:raise ValueError('Invalid centered ball')
        self.poly=[Polynomial(v)/6 for v in ([1,-3,3,-1],[4,0,-6,3],[1,3,3,-3],[0,0,0,1])]

    def weights(self,t):
        left=cutoff(t,self.a,self.a+self.lw,True);right=cutoff(t,self.b-self.rw,self.b)
        free=tuple((1. if i==0 else 0.)-left[i]-right[i] for i in range(3))
        return left,right,free

    def radial(self,t,order,*,bare=False):
        t=np.asarray(t);x=np.clip((t-self.a)/self.width,0.,1.)
        b=[self.spline(x,nu=i)/self.width**i for i in range(order+1)]
        if bare:return b[order]
        w=self.weights(t)[2]
        return sum(math.comb(order,i)*b[i]*w[order-i][...,None] for i in range(order+1))

    def angular(self,theta,axis,d):
        shape=theta.shape;v=(np.asarray(theta).ravel()%(2*np.pi))*(2*self.m/np.pi)
        j=np.floor(v).astype(int);z=v-j
        out=np.zeros((len(v),self.m+1));ids=np.arange(len(v))
        for q,k in enumerate((-1,0,1,2)):
            i=(j+k)%(4*self.m)
            folded=np.minimum(i,4*self.m-i)
            idx=np.minimum(folded,2*self.m-folded)
            sign=np.ones(len(v))
            if axis==0:sign[folded>self.m]=-1.
            if axis==1:sign[i>2*self.m]=-1.
            out[ids,idx]+=sign*self.poly[q].deriv(d)(z)*(2*self.m/np.pi)**d
        keep=self.active[axis]
        return out[:,keep].reshape(*shape,len(keep))

    def split(self,c):
        return [x.reshape(self.nr,len(k)) for x,k in zip(np.split(c,np.cumsum(self.sizes)[:-1]),self.active,strict=True)]

    def lattice(self,c):
        pts=np.zeros((self.nr,self.m+1,3))
        for axis,(co,ids) in enumerate(zip(self.split(c),self.active,strict=True)):
            pts[:,ids,axis]=co
        return pts

    def join_controls(self,pts):
        return np.concatenate([pts[:,ids,axis].ravel() for axis,ids in enumerate(self.active)])

    def project(self,c):
        pts=self.lattice(c);n=np.linalg.norm(pts,axis=-1)
        limit=self.R-1.e-11
        pts*=np.minimum(1.,limit/np.maximum(n,1.e-200))[...,None]
        return self.join_controls(pts),int(np.sum(n>limit))

    def certify(self,c):
        pts=self.lattice(c).reshape(-1,3)
        # Exact dyadics of the coefficient file, independent of quadrature.
        norm2=max(sum(Fraction.from_float(float(a))**2 for a in p) for p in pts)
        if norm2>Fraction.from_float(self.R)**2:
            raise ValueError('A Cartesian control point lies outside the certified ball')
        return dict(squared_maximum=str(norm2),all_control_points=len(pts),
                    radius_display=float(np.linalg.norm(pts,axis=-1).max()))

    def evaluate(self,c,t,theta):
        D=np.zeros((6,*theta.shape,3));R=[self.radial(t,i) for i in range(3)]
        for axis,co in enumerate(self.split(c)):
            T=[self.angular(theta,axis,i) for i in range(3)]
            RC=[(x@co)[:,None,:] for x in R]
            for q,(i,j) in enumerate(cart.ORDERS):
                D[q,...,axis]=np.sum(RC[i]*T[j],axis=-1)
        return D

    def design(self,t,theta,*,bare=False):
        R=[self.radial(t,i,bare=bare) for i in range(3)]
        result=[]
        for axis in range(3):
            T=[self.angular(theta,axis,i) for i in range(3)]
            result.append(np.stack([(R[i][:,:,None]*T[j][:,None,:]).reshape(len(t),-1) for i,j in cart.ORDERS]))
        return result

    def boundary(self,group,disk,pole_time):
        left,right,_=self.weights(group.t)
        out=weighted(group.P,left)
        ids=group.t>self.b-self.rw
        if np.any(ids):
            cap=np.stack(disk.eval(group.t[ids],group.th[ids],pole_time,1.))
            out[:,ids]+=weighted(cap,tuple(w[ids] for w in right))
        return out


class Rim:
    """Fourier sampling here supplies internal control-net seeds only."""
    def __init__(self,groups,t,cap):
        rows=[(len(g.u),g,int(ix)) for g in groups for ix in np.flatnonzero(g.t==t)]
        _,g,i=max(rows,key=lambda x:x[0]);y=g.th[i]
        self.k=[np.arange(1,cap+1,2),np.arange(1,cap+1,2),np.arange(0,cap+1,2)]
        self.co=[]
        for axis,k in enumerate(self.k):
            A=cart.trig(axis,k,y,0)
            v=g.P[[0,1,3],i,:,axis].T
            c,_,rank,_=np.linalg.lstsq(A,v,rcond=1e-12)
            if rank!=len(k):raise ValueError('Unresolved left rim seed modes')
            self.co.append(c)

    def get(self,theta):
        return np.stack([cart.trig(axis,k,theta,0)@c for axis,(k,c) in enumerate(zip(self.k,self.co,strict=True))],axis=-1)


def cubic_meridians(t,theta,model,rim,disk,pole):
    # Two actual Cartesian positions and meridian tangents; no Xtt trace is extrapolated over the bridge.
    A=rim.get(theta)
    D=np.stack(disk.eval(np.array([model.b]),theta,pole,1.))[:,0]
    x=((t-model.a)/model.width)[:,None]
    h=(3.-2.*x)*x*x
    return ((1.-h)*A[:,0]+h*D[0]+model.width*x*(1.-x)*((1.-x)*A[:,1]-x*D[1]))


def fit_seed(model,t,u,target,opt,edge_data):
    R=model.design(t,u,bare=True);c=[]
    et,eu,ej=edge_data;endpoint=model.design(et,eu,bare=True)
    for axis,D in enumerate(R):
        val=D[0];nr=model.nr;nu=len(model.active[axis])
        k=np.kron(np.diff(np.eye(nr),n=2,axis=0),np.eye(nu))
        h=np.kron(np.eye(nr),np.diff(np.eye(nu),n=2,axis=0))
        score=val.T@val
        rho=opt['seed_fairing']
        H=score+rho[0]*(k.T@k)+rho[1]*(h.T@h)+1.e-9*np.eye(score.shape[0])
        rhs=val.T@target[:,axis]
        for row,order,weight in zip((0,1,3),range(3),opt['endpoint_jet_weights'],strict=True):
            M=endpoint[axis][row]
            H+=weight**2*(M.T@M);rhs+=weight**2*(M.T@ej[:,order,axis])
        c.append(np.linalg.solve(H,rhs))
    raw=np.concatenate(c);z,count=model.project(raw)
    return z,dict(projected_controls=count,largest_before_projection=float(np.linalg.norm(model.lattice(raw),axis=-1).max()),
                  exact_after_projection=model.certify(z))
