"""Close every fixed-bearing meridian by a bounded planar turn, then restore the true open polar collars."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import make_interp_spline, NdBSpline
from scipy.special import comb, logsumexp

import r939_register_both_true_continued_polar_sections_at_one_physical_horizontal_bearing_before_mixing_their_heights_and_radii as previous

G=previous.G
PER=2*np.pi


def bernstein(t,n):
    """Scalar values on the interval; exact endpoint values avoid divided differences."""
    k=np.arange(n+1)
    t=np.asarray(t)[...,None]
    return comb(n,k)*t**k*(1-t)**(n-k)


def envelope(z,r,p,k,n,cap,temperature):
    """Lay ordered Bernstein controls on the actual two rim velocities, with their signed curvatures."""
    span=z[1]-z[0];slope=(r[1]-r[0])/span
    v=p/np.sqrt(1+p*p);kp=k/(1+p*p)**1.5
    a=v[0]+span*kp[0]/n;b=v[1]-span*kp[1]/n
    limit=np.maximum(.995,np.maximum(abs(a),abs(b))+.00012)
    if np.max(limit)>=1.:return None
    j=np.arange(1,n-2)[:,None];step=cap*span/n
    def mx(a,b,c):
        return temperature*logsumexp(np.stack(np.broadcast_arrays(a/temperature,b/temperature,c/temperature)),axis=0)
    low=mx(-limit,a-j*step,b-(n-2-j)*step)
    high=-mx(-limit,-a-j*step,-b-(n-2-j)*step)
    A=np.vstack((v[0],a,low,b,v[1]));B=np.vstack((v[0],a,high,b,v[1]))
    if min(np.min(B[2:-2]-A[2:-2]),1.-max(abs(A).max(),abs(B).max()))<=0:return None
    y,w=leggauss(96);y=(1+y)/2;w=w/2;basis=bernstein(y,n)
    h=basis@A;g=basis@(B-A)
    def measured(c):
        t=h+c*g
        return w@(t/np.sqrt(1.-t*t))
    room=[float(np.min(slope-measured(0.))),float(np.min(measured(1.)-slope))]
    if min(room)<=0:return None
    lo=np.zeros_like(slope);hi=np.ones_like(slope)
    for _ in range(46):
        m=(lo+hi)/2;above=measured(m)>slope
        lo=np.where(above,lo,m);hi=np.where(above,m,hi)
    f=(lo+hi)/2;C=A+(B-A)*f
    residual=np.max(abs(measured(f)-slope))
    return C,dict(trial_cap=cap,degree=n,order_room=room,root_residual=float(residual),
                  measured_bernstein_curvature=float(np.max(abs(n*np.diff(C,axis=0)/span))),
                  maximum_tangent_sine=float(abs(C).max()),mixing_interval=[float(f.min()),float(f.max())])


def capped_ratio(x,start):
    """Smooth positive dilation equal to one up to the indicated squared occupancy."""
    a=x.a[0];take=a>start;safe=np.where(take,a,start)
    h=(safe-start)/(1-start);b=1.+h*h;y=start+(1-start)*h/np.sqrt(b)
    dy=b**-1.5;ddy=-3*h*b**-2.5/(1-start)
    f=np.sqrt(y/safe);log1=.5*(dy/y-1/safe);log2=.5*(ddy/y-(dy/y)**2+1/safe**2)
    return x.chain(np.where(take,f,1.),np.where(take,f*log1,0.),
                   np.where(take,f*(log1**2+log2),0.))


def compose(field,t,p):
    value,ft,fp,ftt,ftp,fpp=field
    return G.Jet(value,ft*t.a[1]+fp*p.a[1],ft*t.a[2]+fp*p.a[2],
      ft*t.a[3]+fp*p.a[3]+ftt*t.a[1]**2+2*ftp*t.a[1]*p.a[1]+fpp*p.a[1]**2,
      ft*t.a[4]+fp*p.a[4]+ftt*t.a[1]*t.a[2]+ftp*(t.a[1]*p.a[2]+t.a[2]*p.a[1])+fpp*p.a[1]*p.a[2],
      ft*t.a[5]+fp*p.a[5]+ftt*t.a[2]**2+2*ftp*t.a[2]*p.a[2]+fpp*p.a[2]**2)


def sinh_section(z,r,p,k,settings):
    """Solve one nonlinear moment between clamped hyperbolic slopes at every bearing."""
    start,end=np.arcsinh(p);delta=end-start
    span=z[1]-z[0];target=(r[1]-r[0])/span
    d0,d1=span*k/np.sqrt(1+p*p)-delta
    width=settings['turn_sinh_end_width']
    def at(t):
        t=np.asarray(t).reshape(-1,1)
        def window(s):
            v=np.minimum(s/width,1.)
            return s*(1-v)**3*(1+3*v)
        q=start+t*delta+window(t)*d0-window(1-t)*d1
        return q,16*t*t*(1-t)**2
    y,w=leggauss(128);q,b=at((1+y)/2);w=w/2
    def moment(c):return w@np.sinh(np.clip(q+c*b,-55.,55.))
    lo=np.full_like(target,-24.);hi=-lo
    if (moment(lo)>target).any() or (moment(hi)<target).any():
        raise ArithmeticError('The true physical displacement escaped the hyperbolic slope bracket')
    for _ in range(48):
        c=(lo+hi)/2;above=moment(c)>target;lo=np.where(above,lo,c);hi=np.where(above,c,hi)
    c=(lo+hi)/2
    def slope(t):
        v,b=at(t);return np.sinh(v+b*c)
    return slope,np.stack((start,end,d0,d1,c)),dict(method='clamped-hyperbolic-slope',
         root_residual=float(abs(moment(c)-target).max()),coefficient_range=[float(c.min()),float(c.max())])


class TurnGraph:
    def __init__(self,original,tau,settings):
        self.original=original;self.L=original.L;self.lower=original.lower;self.upper=original.upper
        self.bound=settings['containing_radius'];self.width=settings['width_at_start']+tau*settings['width_slope']
        ntheta=settings['turn_source_bearings'];u=PER*np.arange(settings['turn_rim_labels'])/settings['turn_rim_labels']
        phi=PER*np.arange(ntheta)/ntheta;A=original.rim.at(u)
        left=np.stack((A[0,0],A[1,0],A[0,1],A[2,0],A[1,1],A[0,2]))
        right=G.cap_six(original.S,original.h,original.H,original.alpha,u)
        self.edges=[G.Edge(u,left),G.Edge(u,right)]
        self.chart=G.Cylinder(*self.edges,self.L,[.2,.2],settings['turn_phase_widths'],settings['turn_density_widths'])
        z=np.stack([e.z(phi) for e in self.edges]);r=np.exp([e.logR(phi) for e in self.edges])
        lz=np.stack([e.logR_z(phi) for e in self.edges]);p=r*lz
        k=r*(lz**2+np.stack([e.logR_zz(phi) for e in self.edges]))
        if (z[1]<=z[0]).any():raise ValueError('The two true hard rims intersect in physical height')
        result=None
        for cap in settings['turn_budget_trials'] if settings['turn_method']=='bernstein' else []:
            for deg in settings['turn_degrees']:
                result=envelope(z,r,p,k,deg,cap,settings['turn_temperature'])
                if result is not None:break
            if result is not None:break
        if result is None:
            slope,self.controls,self.info=sinh_section(z,r,p,k,settings)
            self.info['ordered_family_was_requested']=settings['turn_method']=='bernstein'
        else:
            C,self.info=result;self.controls=C
            self.info['method']='ordered-bernstein'
            def slope(t):
                vel=bernstein(t,C.shape[0]-1)@C
                return vel/np.sqrt(1-vel*vel)
        nr=settings['turn_height_cells'];t=np.linspace(0,1,nr+1);v,w=leggauss(12)
        nodes=t[:-1,None]+(.5+.5*v[None,:])/nr
        integrals=(.5/nr)*np.einsum('j,ijk->ik',w,slope(nodes.ravel()).reshape(nr,-1,ntheta))
        span=z[1]-z[0];path=np.vstack((np.zeros(ntheta),np.cumsum(integrals,axis=0)))
        residual=r[1]-r[0]-span*path[-1]
        self.info.update(direct_12_per_cell_closure=float(abs(residual).max()),
                         native_ends=[float(e.minimum_source_determinant) for e in self.edges])
        smooth=t**3*(10+t*(-15+6*t))
        R=r[0]+span*path+smooth[:,None]*residual
        boundary=([(1,span*p[0]),(2,span**2*k[0])],[(1,span*p[1]),(2,span**2*k[1])])
        radial=make_interp_spline(t,R,k=5,axis=0,bc_type=boundary)
        angular=make_interp_spline(np.r_[phi,PER],np.concatenate((radial.c,radial.c[:,:1]),axis=1).T,
                                   k=5,axis=0,bc_type='periodic')
        self.surface=NdBSpline((radial.t,angular.t),angular.c.T,(5,5))
        self.strip=settings['turn_exact_collar']

    def field(self,x,u):
        X=G.Jet(x,1.,0.);U=G.Jet(u,0.,1.);t,p,dc=self.chart.material_chart(X,U)
        xy=np.column_stack((t.a[0],p.a[0]%PER))
        if t.a[0].min() < -1e-8 or t.a[0].max()>1+1e-8 or np.min(dc)<=0:
            raise ArithmeticError('The actual height clock reversed or escaped its source interval')
        Q=compose([self.surface(xy,nu=pair) for pair in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],t,p)
        z=(1-t)*self.edges[0].z(p)+t*self.edges[1].z(p)
        if Q.a[0].min()<=0 or (z.a[0]**2>=self.bound**2).any():
            raise ArithmeticError('The bounded-turn profile reaches the axis or a forbidden height')
        Q=Q*capped_ratio(Q*Q*p.sin()*p.sin()/self.width**2,.965)
        Q=Q*capped_ratio(Q*Q/(self.bound**2-z*z),.975)
        W=np.stack(((Q*p.cos()).a,(Q*p.sin()).a,z.a),axis=-1)
        a,b=self.strip;v=G.smooth(G.clipjet((X-a)/(b-a),0.,1.))*G.smooth(G.clipjet((1-X-a)/(b-a),0.,1.))
        use=v.a[0]<1.-1e-14
        if np.any(use):
            T,_=self.original.field(x[use],u[use])
            W[:,use]=T+previous.moving.product(v.a[:,use,None],W[:,use]-T)
        return W,dict(t=t.a,phase=p.a,density_controls=dc,
                      chart_jacobian=t.a[1]*p.a[2]-t.a[2]*p.a[1])
