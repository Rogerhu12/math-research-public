"""Fit bounded, twice-differentiable physical meridians at actual outer heights."""
from types import SimpleNamespace
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BPoly,BSpline
from scipy.optimize import minimize
import r939_select_the_true_hard_shoulder_cut_and_receiver_together_from_two_opposite_physical_length_intersections_and_construct_their_meridians_at_the_actual_outer_height as native

PER=2*np.pi

class Pair:
    """Here r=0 is the evaluation offset. The required normal tube is supplied separately."""
    def __init__(self,base,opt):
        self.raw=base.raw;self.t=base.t;self.lower_material=base.lower_material;self.r=0.
        self.left=self.raw.left;self.right=native.broad.parent.PolarCenter(self.raw.right,0.)
        u=PER*np.arange(1024)/1024
        left=self.left.raw(self.lower_material+u*0,u)[0,:,2]
        right=self.raw.right.intrinsic(0*u,u)[0,:,2]
        deeper=self.left.raw(self.lower_material+.085+0*u,u)[0,:,2]
        self.lo=left.max()+opt['lower_clearance'];self.hi=right.min()-opt['upper_clearance']
        self.reserve=min(.014,.42*(deeper.min()-.001-self.lo))
        if self.reserve<=.003 or self.hi-self.lo<=.3:raise ArithmeticError('Missing actual positive-height donor domain')
        self.anchor=dict(lower=[left.min(),left.max(),self.lo],upper=[right.min(),right.max(),self.hi])
    def for_moments(self,d):
        return SimpleNamespace(raw=self.raw,lower_material=self.lower_material,left=self.left,right=self.right,r=0.,lo=self.lo+d,hi=self.hi-d)

class Seed:
    def __init__(self,archive,base):
        self.spline=BPoly(archive['coeff'],archive['breaks'],extrapolate=False)
        self.base=base
    def q(self,z,j):
        spl=self.spline;r=self.base.r;uu=np.full_like(z,j*np.pi/2)
        def height(c):
            v=spl(c,nu=1)[...,j]
            return c-r*v/np.hypot(1.,v)
        endpoints=height(spl.x[[0,-1]])
        lower=z<=endpoints[0];upper=z>=endpoints[1];mid=~(lower|upper)
        p=np.zeros_like(z)
        if lower.any():p[lower]=self.base.raw.left.section(z[lower],uu[lower])[1]
        if upper.any():p[upper]=native.broad.parent.PolarCenter(self.base.raw.right,0.).section(z[upper],uu[upper])[1]
        if mid.any():
            a=np.full(mid.sum(),spl.x[0]);b=np.full_like(a,spl.x[-1])
            for _ in range(46):
                m=(a+b)/2;take=height(m)<z[mid];a=np.where(take,m,a);b=np.where(take,b,m)
            p[mid]=spl((a+b)/2,nu=1)[:,j]
        return p/np.hypot(1.,p)

class Arc:
    def __init__(self,p,seed,j,target,opt):
        self.p=p;self.axis=j;self.target=target;self.rim=native.moment.hard_arcs(p,24)[j]
        self.u=j*np.pi/2;k=5;self.k=k
        breaks=np.unique(np.r_[np.linspace(0,1,opt['pieces']+1),[.018,.047,.091,.913,.956,.982]])
        knot=np.r_[np.zeros(k),breaks,np.ones(k)];self.knots=knot
        self.s=BSpline(knot,np.eye(len(knot)-k-1),k);n=self.s.c.shape[0];self.L=p.hi-p.lo
        self.B=native.moment.sl.bern
        self.indices=np.arange(2,n-2);self.base=np.zeros(n)
        a=np.array([self.u]);self.left=p.left.section(np.array([p.lo]),a)[:,0]
        self.right=p.right.section(np.array([p.hi]),a)[:,0]
        g0=np.hypot(1.,self.left[1]);g1=np.hypot(1.,self.right[1])
        self.base[0]=self.left[1]/g0;self.base[-1]=self.right[1]/g1
        self.base[1]=self.base[0]+self.left[2]/g0**3*self.L*breaks[1]/k
        self.base[-2]=self.base[-1]-self.right[2]/g1**3*self.L*(1-breaks[-2])/k
        group=np.unique(np.r_[breaks,np.linspace(0,1,opt['wall_panels']+1)])
        self.grid=group;qa,qw=leggauss(opt['order'])
        self.X=(group[:-1,None]+np.diff(group)[:,None]*(1+qa)/2).ravel()
        self.w=(self.L*np.diff(group)[:,None]*qw/2).ravel()
        self.M=self.s(self.X);self.free=self.M[:,self.indices]
        self.A=k*np.diff(np.eye(n),axis=0)/(self.L*(knot[k+1:-1]-knot[1:-k-1]))[:,None]
        self.given=seed.q(p.lo+self.L*self.X,j)
        self.initial=np.clip(np.linalg.lstsq(self.free,self.given-self.M@self.base,rcond=1e-12)[0],-.965,.965)
        self.wall=np.sqrt(np.maximum(1e-5,opt['R']**2-(p.lo+self.L*group[1:])**2))
        self.sw=opt['smooth'];self.power=opt['order'];self.bound=opt['bend']
    def moments(self,want):
        c=self.coeff(want);q=self.M@c;g=1/np.sqrt(1-q*q);w=self.w
        G=(w*g**3)[:,None]*self.free;A=(w*q*g**3)[:,None]*self.free
        prefix=lambda a:np.cumsum(a.reshape(len(self.grid)-1,self.power,*a.shape[1:]).sum(axis=1),axis=0)
        h=self.left[0]+prefix(w*q*g)
        P=prefix(G)
        return np.array([h[-1]-self.right[0],self.rim+w@g]),np.stack((P[-1],A.sum(axis=0))),h,P
    def coeff(self,v):
        c=self.base.copy();c[self.indices]=v;return c
    def energy(self,v):
        q=self.M@self.coeff(v);d2=np.diff(self.coeff(v),n=2);A=np.diff(np.eye(len(self.base)),n=2,axis=0)[:,self.indices]
        mass=self.w/self.L
        return .5*(mass@(q-self.given)**2+self.sw*(d2@d2)),self.free.T@(mass*(q-self.given))+self.sw*(A.T@d2)
    def traces(self,v,x):
        c=self.coeff(v);q=self.s(x)@c;dq=self.s(x,nu=1)@c/self.L;g=1/np.sqrt(1-q*q)
        return q*g,dq*g**3

def solve(arcs,target,op,allow):
    m=len(arcs);n=len(arcs[0].indices);D=m*n+3
    def each(x):
        return [x[i*n:(i+1)*n] for i in range(m)]
    def obj(x):
        v=x[-3]-target
        val=op['target_weight']*v*v+op['size_cost']*x[-2]+op['bend_cost']*x[-1]
        d=np.zeros(D);d[-3:]=[2*op['target_weight']*v,op['size_cost'],op['bend_cost']]
        for i,(a,y) in enumerate(zip(arcs,each(x))):
            z,j=a.energy(y);val+=z;d[i*n:(i+1)*n]=j
        return val,d
    def read(x):
        e=[];E=[];b=[];B=[]
        for i,(a,y) in enumerate(zip(arcs,each(x))):
            (p,l),j,h,H=a.moments(y);sl=slice(i*n,(i+1)*n)
            ej=np.zeros((2,D));ej[:,sl]=j;ej[1,-3]=-1
            e.extend((p,l-x[-3]));E.extend(ej)
            rate=a.A@a.coeff(y);A=a.A[:,a.indices]
            for val,jac,slack in ((a.wall-h,-H,-2),(h-op['floor'],H,None),
                                   (a.bound-rate,-A,-1),(a.bound+rate,A,-1)):
                cj=np.zeros((len(h) if jac is H or jac.shape[0]==len(h) else len(rate),D))
                cj[:,sl]=jac
                if slack is not None:
                    cj[:,slack]=1;val=val+x[slack]
                b.extend(val);B.extend(cj)
        return np.asarray(e),np.asarray(E),np.asarray(b),np.asarray(B)
    memo=[None,None]
    def at(x,i):
        if memo[0] is None or not np.array_equal(x,memo[0]):memo[:]=[x.copy(),read(x)]
        return memo[1][i]
    bounds=[(-op['limit'],op['limit'])]*(m*n)+[(target-allow,target+allow),(0.,.35),(0.,8.)]
    x=np.r_[np.concatenate([a.initial for a in arcs]),target,.025,.5]
    fit=minimize(obj,x,jac=True,method='SLSQP',bounds=bounds,
                 constraints=[dict(type='eq',fun=lambda x:at(x,0),jac=lambda x:at(x,1)),
                              dict(type='ineq',fun=lambda x:at(x,2),jac=lambda x:at(x,3))],
                 options=dict(maxiter=op['iterations'],ftol=2e-11,disp=False))
    x=fit.x;eq,_,bb,_=read(x)
    return each(x),dict(accepted=bool(np.max(abs(eq))<3e-7 and bb.min()>-3e-6),status=str(fit.message),
                        iterations=fit.nit,eq=np.max(abs(eq)),smallest_inequality=bb.min(),
                        common_length=x[-3],size_slack=x[-2],bend_slack=x[-1],energy=fit.fun,
                        ray_bounds=[[np.min(a.A@a.coeff(y)),np.max(a.A@a.coeff(y))] for a,y in zip(arcs,each(x))])

class Meridians(native.Meridians):
    def __init__(self,p,arcs,coeff,opt):
        self.p=p;self.smooth=np.array([.00047,.00255]);self.stops=np.asarray(opt['stops'])
        self.z=p.lo+(p.hi-p.lo)*self.stops;self.nseg=len(self.z)-1;self.width=opt['cut_padding']
        self.rk=np.r_[np.zeros(6),[.12,.3,.5,.7,.9],np.ones(6)]
        a=arcs[0];x=np.unique(np.r_[np.linspace(0,1,opt['mirror_subintervals']+1),a.grid])
        self.raw_breaks=a.p.lo+a.L*x;ga,gw=leggauss(14)
        dx=np.diff(x);xx=(x[:-1,None]+dx[:,None]*(1+ga)/2).ravel()
        rows=[];stats=[]
        for a,c in zip(arcs,coeff):
            pp,_=a.traces(c,xx);g=np.hypot(1,pp)
            inc=dx*(pp.reshape(-1,len(ga))@gw)*a.L/2
            h=a.left[0]+np.r_[0,np.cumsum(inc)];error=h[-1]-a.right[0]
            if abs(error)>3e-7:raise ArithmeticError(f'Physical meridian position has residual {error}')
            h[-1]=a.right[0];s,k=a.traces(c,x)
            rows.append(np.stack((h,s,k),axis=1))
            actual_r=np.sqrt(h*h+self.raw_breaks**2).max()
            stats.append(dict(length=a.rim+(dx*(g.reshape(-1,len(ga))@gw)).sum()*a.L/2,
                              position_error=error,maximum_mirror_radius=actual_r))
        self.poly=BPoly.from_derivatives(self.raw_breaks,list(np.stack(rows,axis=-1)))
        self.info=dict(mirror=stats)
