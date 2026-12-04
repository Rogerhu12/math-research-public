"""Move the real wide mirror curves and give them a common physical arclength by two scalar roots."""
from math import comb
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq


def bernstein(x,degree):
    x=np.asarray(x,dtype=float)
    return np.stack([comb(degree,j)*x**j*(1-x)**(degree-j) for j in range(degree+1)],axis=-1)


def elevate(rows,n):
    rows=np.asarray(rows,dtype=float)
    while len(rows)<n+1:
        d=len(rows);z=np.arange(1,d)[:,None]/d
        rows=np.vstack((rows[0],z*rows[:-1]+(1-z)*rows[1:],rows[-1]))
    return rows


def jets(controls,x):
    n=len(controls)-1
    return (bernstein(x,n)@controls,bernstein(x,n-1)@(n*np.diff(controls,axis=0)),
            bernstein(x,n-2)@(n*(n-1)*np.diff(controls,n=2,axis=0)))


def velocity(c,x):
    return bernstein(x,len(c)-2)@((len(c)-1)*np.diff(c,axis=0))


def lengths(a):return np.linalg.norm(a,axis=-1)


class Arclength:
    def __init__(self,panels,order):
        self.nodes,self.w=leggauss(order);self.nodes=(1+self.nodes)/2;self.w=self.w/2
        self.edges=np.linspace(0.,1.,panels+1);self.N=panels
        self.x=(np.arange(panels)[:,None]+self.nodes)/panels

    def panel_lengths(self,controls):
        return (lengths(velocity(controls,self.x))@self.w)/self.N

    def common(self,center,rays,extra,smooth):
        z=[velocity(c,self.x) for c in center];br=[velocity(c,self.x) for c in rays]
        def arc(i,a):return float(np.sum(lengths(z[i]+a*br[i])@self.w)/self.N)
        lengths0=[arc(i,0.) for i in range(2)];a,b=lengths0
        L=(a+b+np.hypot(a-b,smooth))/2+extra
        if not L>max(lengths0):raise ValueError("Common length must exceed both initial lengths")
        pos=[];reports=[]
        for i in range(2):
            hi=.1
            while hi<10 and arc(i,hi)<L:hi*=2
            if arc(i,hi)<L:raise ValueError('Positive length branch failed to bracket the common target')
            root=brentq(lambda t:arc(i,t)-L,0.,hi,xtol=2e-14,rtol=2e-14)
            V=z[i]+root*br[i];v=lengths(V)
            if v.min()<1e-7:raise ValueError('A generating mirror curve lost speed')
            slope=float(np.sum(np.sum(V*br[i],axis=-1)/v@self.w)/self.N)
            if slope<=1e-6:raise ValueError('The selected arclength branch lost transversality')
            pos.append(center[i]+root*rays[i])
            reports.append(dict(center_length=lengths0[i],root=root,length=arc(i,root),
                                derivative=slope,minimum_sampled_preliminary_speed=float(v.min())))
        return L,pos,reports

    def evaluate(self,c,L,x):
        # x is a normalized common physical arclength fraction. Every radius
        # and both physical frames below refer to these same fractions.
        x=np.asarray(x);d=self.panel_lengths(c);cum=np.r_[0.,np.cumsum(d)]
        f=x*L;ii=np.clip(np.searchsorted(cum,f,side='right')-1,0,self.N-1)
        start=self.edges[ii];goal=f-cum[ii]
        lo=start.copy();hi=self.edges[ii+1].copy()
        t=lo+(hi-lo)*np.clip(goal/d[ii],0,1)
        for _ in range(8):
            samples=start[:,None]+(t-start)[:,None]*self.nodes
            current=(t-start)*(lengths(velocity(c,samples))@self.w)
            err=current-goal;speed=lengths(velocity(c,t))
            lo=np.where(err<0,t,lo);hi=np.where(err>0,t,hi)
            new=t-err/np.maximum(speed,1e-15)
            converged=abs(err)<=3.e-14*max(1.,L)
            t=np.where(converged,t,np.where((new>lo)&(new<hi),new,(lo+hi)/2))
        t=np.where(x==0,0.,np.where(x==1,1.,t))
        nodes=start[:,None]+(t-start)[:,None]*self.nodes
        fitted=cum[ii]+(t-start)*(lengths(velocity(c,nodes))@self.w)
        max_arc_residual=float(np.max(np.abs(fitted-x*L)))
        x0,v,a=jets(c,t);speed=lengths(v)
        if np.min(speed)<1e-7:raise ValueError('Singular mirror tangent')
        T=v/speed[:,None];N=T[:,[1,0]]*np.array([1.,-1.])
        f=np.sum(N*a,axis=1)/speed**2
        return dict(position=x0,tangent=T,normal=N,curvature=f,original_parameter=t,
                    min_speed=float(np.min(speed)),computed_length=float(cum[-1]),
                    max_arc_residual=max_arc_residual)


class Pair:
    def __init__(self,left,right,turns,options):
        self.port=(left,right);self.degree=options['planar_degree']
        self.nfree=self.degree-5;self.nz=options['radius_degree']+1
        if not 1<=self.nfree<=8 or self.nz<5:raise ValueError('Invalid clamped physical field dimensions')
        self.E=np.asarray(turns,dtype=float);self.options=options
        self.size=4*self.nfree+2+self.nz-2

    def compose(self,pars,ray_sign,quadrature):
        m=4*self.nfree
        coeff=np.asarray(pars[:m]).reshape(2,self.nfree,2);dh,extra=pars[m:m+2]
        centers=[];rays=[];endpoint=[]
        for i in range(2):
            a,b=[self.port[k][i] for k in (0,1)]
            x=np.asarray(a['X']);y=np.array(b['X'])+[0.,dh]
            tang=[np.array([np.sin(j['theta']),np.cos(j['theta'])]) for j in (a,b)]
            nor=[t[[1,0]]*np.array([1.,-1.]) for t in tang]
            chord=y-x;w=np.linalg.norm(chord)*self.options['tangent_scale']
            t,u=[w*v for v in tang];at,au=[w*w*float(j['f'])*n for j,n in zip((a,b),nor,strict=True)]
            rows=[x,x+t/5,x+2*t/5+at/20,y-2*u/5+au/20,y-u/5,y]
            cc=elevate(rows,self.degree);cc[3:-3]+=coeff[i]
            transverse=ray_sign[i]*chord[[1,0]]*np.array([-1.,1.])/np.linalg.norm(chord)
            base=np.zeros((7,2));base[3]=64/comb(6,3)*transverse
            centers.append(cc);rays.append(elevate(base,self.degree));endpoint.append((a,b,dh))
        L,con,rec=quadrature.common(centers,rays,extra,self.options['smooth_max'])
        return L,con,rec

    def shape(self,pars,ray_sign,n,order,curve_panels,curve_order,locked=None):
        quad=Arclength(curve_panels,curve_order)
        if locked is None:
            L,controls,rec=self.compose(pars,ray_sign,quad)
        else:
            L,controls,rec=locked['length'],locked['controls'],locked['roots']
        end=np.arange(n+1)/n;g,w=leggauss(order);g=(1+g)/2;w=w/2
        samples=((np.arange(n)[:,None]+g)/n).ravel()
        x=np.r_[end,samples]
        axes=[quad.evaluate(z,L,x) for z in controls]
        f=np.stack([r['curvature'] for r in axes]);factor=f.prod(axis=0)
        rad=bernstein(x,self.nz-1);h=L/n
        if min(abs(factor[0]),abs(factor[n]))<1e-8:raise ValueError('The supplied nonzero hard shape-product endpoint was lost')
        z=np.r_[self.E[2]/factor[0],pars[4*self.nfree+2:],self.E[5]/factor[n]]
        if len(z)!=self.nz:raise ValueError('The number of radial columns differs from the frozen model')
        # The two rows evaluate the physical moments of p''=z f0 f1.
        # Their exact integral versions specify the canonical profile. Every
        # grid reconstructs the same formula and reports its own quadrature.
        fq=factor[n+1:];rq=rad[n+1:];weight=np.tile(w,n)*h
        M=np.stack(((weight*fq)@rq,(weight*(L*(1-samples))*fq)@rq))
        rhs=np.array([self.E[4]-self.E[1],self.E[3]-self.E[0]-L*self.E[1]])
        A=M[:,1:-1];gram=A@A.T
        if np.linalg.cond(gram)>1e10:raise ValueError('Singular radius moment projection')
        if locked is None:
            z[1:-1]+=A.T@np.linalg.solve(gram,rhs-M@z)
        else:
            z=locked['z'].copy()
        ac=factor*(rad@z);aa=ac[n+1:].reshape(n,order)
        dv=h*(aa@w);dx=h*h*(aa@(w*(1-g)))
        v=np.r_[self.E[1],self.E[1]+np.cumsum(dv)]
        p=np.r_[self.E[0],self.E[0]+np.cumsum(h*v[:-1]+dx)]
        for a in axes:
            for key in ('position','tangent','normal','curvature','original_parameter'):a[key]=a[key][:n+1]
        finite=np.column_stack((p,v,ac[:n+1]))
        return dict(length=L,controls=np.asarray(controls),meridians=axes,physical=finite,
                    z=z,z_on_nodes=rad[:n+1]@z,roots=rec,n=n,
                    endpoint_moment_error=(M@z-rhs).tolist(),end_radius_slope=(finite[-1,:2]-self.E[3:5]).tolist(),
                    minimum_radius=float(p.min()),moment_condition=float(np.linalg.cond(gram)))
