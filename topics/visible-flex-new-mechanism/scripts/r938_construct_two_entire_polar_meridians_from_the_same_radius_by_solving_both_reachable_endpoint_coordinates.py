"""Two positive bending rates subject to one prescribed radius and two independent Cartesian endpoint integrals."""
import numpy as np
from scipy.optimize import brentq
from scipy.special import beta, betainc


def tip_kernel(s, width, slope):
    y = np.clip(s / width, 0, 1)
    y2 = y*y
    value = slope * width * y * (1-y2)**4
    mass = slope * width**2 * y2 * (5-10*y2+10*y2**2-5*y2**3+y2**4) / 10
    moment = slope * width**3 * beta(1.5,5) * betainc(1.5,5,y2) / 2
    return value, mass, moment


def plateau(s, center, width, edge):
    left = center-width
    ramp = width*edge
    mid = 2*(width-ramp)
    def rise(x):
        y = np.clip(x/ramp,0,1)
        density = y**3*(10+y*(-15+6*y))
        mass = ramp*y**4*(2.5+y*(-3+y))
        moment = ramp**2*y**5*(2+y*(-2.5+y*6/7))
        return density, mass, moment
    x = np.clip(s-left,0,2*width)
    reflect = x>width
    z = np.where(reflect,2*width-x,x)
    dens, ma, mo = rise(z)
    flat = np.maximum(0,z-ramp)
    ma += flat
    mo += flat*(ramp+flat/2)
    total = ramp+mid
    fullmom = total*width
    i = np.where(reflect, fullmom-2*width*ma+mo, mo)
    m = np.where(reflect,total-ma,ma)
    return dens/total, m/total, (left*m+i)/total


class Radius:
    def __init__(self, R, Pj, vj, pole_rate, terminal_slope, width, split, edge):
        self.R,self.Pj,self.vj = R,Pj,vj
        self.K0,self.tailslope = pole_rate,terminal_slope
        self.dp,self.dt = .105*R,.09*R
        self.floor = .16
        _,m,i = self.base(np.array([R]))
        self.mass = float(1+vj-m[0])
        self.center = float((Pj+vj*R-i[0])/self.mass)
        self.h,self.offset,self.edge = width*R,split*R,edge
        if not 0 < self.center-self.offset-self.h < self.center+self.offset+self.h < R:
            raise ValueError('The free acceleration touches a hard end')
        if self.mass<=0:raise ValueError('Positive mass unavailable')
        self.centers = [self.center] if split==0 else [self.center-self.offset,self.center+self.offset]
        self.breaks = np.unique([0.,self.dp,R-self.dt,R]+[c+r for c in self.centers for r in (-self.h,-self.h*(1-edge),self.h*(1-edge),self.h)])

    def base(self,s):
        R=self.R
        v,m,i=tip_kernel(s,self.dp,self.K0)
        vr,mr,ir=tip_kernel(R-s,self.dt,self.tailslope)
        _,mt,it=tip_kernel(R,self.dt,self.tailslope)
        y=np.clip(s/R,0,1)**2
        f=self.floor
        return (v+vr+f*s**3*(1-y)**3,
                m+(mt-mr)+f*R**4*beta(2,4)*betainc(2,4,y)/2,
                i+R*(mt-mr)-(it-ir)+f*R**5*beta(2.5,4)*betainc(2.5,4,y)/2)

    def evaluate(self,s):
        s=np.asarray(s,dtype=float);mu,m,i=self.base(s)
        weight=self.mass/len(self.centers)
        for c in self.centers:
            v,b,q=plateau(s,c,self.h,self.edge)
            mu,m,i=mu+weight*v,m+weight*b,i+weight*q
        p=s*(1-m)+i
        k=np.full_like(s,self.K0)
        np.divide(mu,p,out=k,where=s>0)
        return p,1-m,k


def smoothstep(x):
    y=np.clip(x,0,1)
    return y**3*(10+y*(-15+6*y))


def soft_part(x, center, half):
    if half==0:
        q=x-center
        return np.maximum(q,0.),(q>0).astype(float)
    left=center-half
    y=np.clip((x-left)/(2*half),0,1)
    prob=y**3*(10+y*(-15+6*y))
    moment=y**4*(7.5+y*(-12+5*y))
    return (x-left)*prob-2*half*moment,prob


class Heading:
    def __init__(self,clock,angle,D,PoleN,endell,B,grid,order):
        self.clock,self.angle,self.B=clock,angle,B
        self.npole,self.ell=PoleN,endell
        R=clock.R;self.width=.012*R
        self.grid=np.unique(np.r_[np.linspace(0,R,grid),clock.breaks,self.width/3,self.width,R-self.width,R-self.width/3])
        self.D=np.array(D);c=angle/2
        self.F=np.dot(self.D,[-np.sin(c),np.cos(c)])
        self.G=np.dot(self.D,[np.cos(c),np.sin(c)])
        p,w=np.polynomial.legendre.leggauss(order)
        self.dx=np.diff(self.grid)
        self.nodes=(self.grid[:-1,None]+self.dx[:,None]*(1+p)/2).ravel()
        self.weights=(self.dx[:,None]*w/2).ravel()
        self.xgauss,self.wgauss=p,w
        lo,hi=self.bounds(self.nodes)
        kn=self.clock.evaluate(self.nodes)[2]
        self.valid=(min(lo-kn/B)>=-2e-9 and min(hi-lo)>=-2e-9 and max(hi)<=B+2e-9)
        both=np.stack((lo,hi-lo),axis=-1).reshape(len(self.dx),len(w),2)
        integ=self.dx[:,None]*np.einsum('j,ijk->ik',w/2,both)
        self.primitive=np.vstack((np.zeros(2),np.cumsum(integ,axis=0)))
        self.DR=self.primitive[-1,1];self.delta=angle-self.primitive[-1,0];self.spare=self.DR-self.delta
        self.valid=bool(self.valid and min(self.delta,self.spare)>0)
        # Integrate the actual rate functions up to each Gauss node within its own panel.
        self.an,self.dn=self.cumulative(self.nodes)

    def bounds(self,s):
        R=self.clock.R;B=self.B;K=self.clock.evaluate(s)[2]
        a=smoothstep((s-self.width/3)/(2*self.width/3))
        b=smoothstep((R-s-self.width/3)/(2*self.width/3))
        # On the polar collar the two true bending rates have product K at every station.
        npole=self.npole*np.sqrt(np.maximum(K,0)/self.clock.K0)
        hard=K/self.ell
        lo=(1-a)*npole+a*((1-b)*hard+b*K/B)
        hi=(1-a)*npole+a*((1-b)*hard+b*B)
        return lo,hi

    def cumulative(self,s):
        s=np.asarray(s)
        idx=np.clip(np.searchsorted(self.grid,s,side='right')-1,0,len(self.dx)-1)
        width=s-self.grid[idx]
        x=(self.grid[idx,None]+width[:,None]*(1+self.xgauss)/2).ravel()
        lo,hi=self.bounds(x)
        integ=np.stack((lo,hi-lo),axis=1).reshape(len(s),len(self.wgauss),2)
        answer=self.primitive[idx]+width[:,None]*np.einsum('j,ijk->ik',self.wgauss/2,integ)
        return answer[:,0],answer[:,1]

    def correction(self,d,z,t,eps):
        # Shrink the smoothing radius at both parameters 0 and 1. Both endpoint
        # families then give the same two order envelopes for every convex blend.
        # Every smoothed switch location is monotone in z since 4*eps < 1.
        if not 0 <= eps < .25:raise ValueError('Invalid heading smoothing fraction')
        a=self.delta*z;be=self.spare*(1-z);width=4*eps*z*(1-z)
        a0,da0=soft_part(d,a,width*self.delta)
        a1,da1=soft_part(d-self.spare,a,width*self.delta)
        b0,db0=soft_part(d,be,width*self.spare)
        b1,db1=soft_part(d-self.delta,be,width*self.spare)
        return (1-t)*(d-a0+a1)+t*(b0-b1),(1-t)*(1-da0+da1)+t*(db0-db1)

    def moments(self,z,t,eps):
        theta=self.an+self.correction(self.dn,z,t,eps)[0]-self.angle/2
        return np.array([self.weights@np.sin(theta),self.weights@np.cos(theta)])

    def zroot(self,t,eps):
        fun=lambda z:self.moments(z,t,eps)[0]-self.F
        lo,hi=fun(0),fun(1)
        if lo>0 or hi<0:return None,min(-lo,hi)
        return brentq(fun,0,1,xtol=2e-13),min(-lo,hi)

    def window(self,eps):
        roots=[self.zroot(t,eps) for t in [0.,1.]]
        froom=min(r[1] for r in roots)
        if any(r[0] is None for r in roots):
            return dict(F_room=froom,room=froom,kind='transverse')
        g=np.array([self.moments(r[0],t,eps)[1] for t,r in zip((0.,1.),roots)])
        groot=min(float(max(g)-self.G),float(self.G-min(g)))
        return dict(F_room=froom,G_range=g.tolist(),G_required=float(self.G),room=min(froom,groot),kind='two_coordinates')

    def fit(self,eps):
        gate=self.window(eps)
        if gate['room']<0:return None
        def target(t):
            z=self.zroot(t,eps)[0]
            return self.moments(z,t,eps)[1]-self.G
        t=brentq(target,0.,1.,xtol=2e-13)
        z=self.zroot(t,eps)[0]
        return np.array([z,t,eps])

    def physical(self,s,param):
        a,d=self.cumulative(s)
        cor,dc=self.correction(d,*param)
        l,u=self.bounds(s)
        return a+cor,l+(u-l)*dc

    def positions(self,stations,param):
        stations=np.asarray(stations)
        z=np.unique(np.r_[stations,self.grid]);w=np.diff(z)
        s=(z[:-1,None]+w[:,None]*(1+self.xgauss)/2).ravel()
        theta,_=self.physical(s,param)
        vec=np.stack((np.cos(theta),np.sin(theta)),axis=1).reshape(len(w),len(self.wgauss),2)
        dx=w[:,None]*np.einsum('j,ijk->ik',self.wgauss/2,vec)
        pos=np.vstack((np.zeros(2),np.cumsum(dx,axis=0)))
        return pos[np.searchsorted(z,stations)]
