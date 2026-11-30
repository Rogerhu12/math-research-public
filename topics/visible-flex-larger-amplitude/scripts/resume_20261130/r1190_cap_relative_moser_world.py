"""Finite boundary-relative Moser return on the true new R1190 image.

evaluate(..., resolution, order, terms, angular_nodes, height_panels, steps)
outputs all six spatial jets of one finite flow followed by the physical
Cartesian level evaluation. All original g0 entries stay independently
available through world.initial_metric. area_facts exposes the quadrature
root and the signed material-integration discrepancy before the vector field.
Only analytic R1190 proves exact area density. The finite pullback has its
actual residual, measurable from the returned first derivatives.
"""
from functools import lru_cache

import numpy as np
from scipy.interpolate import CubicSpline

import r1190_expanded_finite_caps_world as world

geo=world.geometry
jet=world.jet
base=world.base
EDGE=3.91
TAU=2.*np.pi


def combine(vals,s,z):
    v,fs,fz,fss,fsz,fzz=vals
    def first(i,j):
        return fs*i+fz*j
    def second(i,j,k,l,p,q):
        return fss*i*k+fsz*(i*l+j*k)+fzz*j*l+fs*p+fz*q
    return jet.Jet(v,first(s.a,z.a),first(s.u,z.u),
                   second(s.a,z.a,s.a,z.a,s.aa,z.aa),
                   second(s.a,z.a,s.u,z.u,s.au,z.au),
                   second(s.u,z.u,s.u,z.u,s.uu,z.uu))


def density(field):
    return np.linalg.norm(np.cross(field['Fa'],field['Fu']),axis=-1)


class FlowData:
    def __init__(self,phase,resolution,order,terms,angular_nodes,height_panels):
        if angular_nodes < 16 or angular_nodes%2 or height_panels < 8:
            raise ValueError('need even angular_nodes >=16 and height_panels >=8')
        self.r=resolution
        self.order=order
        self.terms=terms
        self.phase=phase
        self.v,self.A,self.lo,self.hi=geo.area_root(phase,resolution,order,terms)
        angles=np.arange(angular_nodes)*TAU/angular_nodes
        # Uniform material refinement plus every true original profile edge.
        fixed_z=geo.height_breaks(0.)
        # The same physical soft-clock edge can be reached from either side
        # by floating point sums. Merge sampling knots before spline fitting.
        samples=np.r_[np.linspace(0.,EDGE,height_panels+1),
                      np.clip(fixed_z,0.,EDGE),.10,2.20,2.30,3.90,EDGE]
        zp=np.unique(np.round(samples,12))
        zp[0],zp[-1]=0.,EDGE
        zs=np.unique(np.r_[-zp,zp])
        ref=[];delta=[]
        for z in zs:
            zero=world.evaluate('periodic_belt',angles,z,0.,blend=0.,terms=terms)
            deformed=world.evaluate('periodic_belt',angles,z,phase,blend=self.v,terms=terms)
            a,b=density(zero),density(deformed)
            ref.append(np.fft.rfft(a)[:-1]/angular_nodes)
            delta.append(np.fft.rfft(a-b)[:-1]/angular_nodes)
        self.mode=np.arange(angular_nodes//2)
        self.old=CubicSpline(zs,np.asarray(ref),axis=0)
        self.diff=CubicSpline(zs,np.asarray(delta),axis=0)
        self.mean=CubicSpline(zs,np.asarray(delta)[:,0].real)
        self.mean_int=self.mean.antiderivative()
        self.total=float(self.mean_int(EDGE)-self.mean_int(-EDGE))
        self.strip=EDGE/height_panels
        self.nodes=(angular_nodes,len(zs))
        # Integral of (1-x^2)^3 from -1 to 1 is 32/35.
        self.mass=EDGE*32./35.

    def sums(self,s,z):
        # Cartesian queries here are flat arrays. The evaluator batches them.
        height=np.clip(z.v,-EDGE,EDGE)
        n=self.mode
        exp=np.exp(1j*s.v[:,None]*n)
        weights=np.where(n==0,1.,2.)
        def val(a,w):
            return np.real(np.sum(a*w*weights,axis=-1))
        def derivatives(table):
            a,b,c=(table(height,i) for i in range(3))
            return combine((val(a,exp),val(a,exp*(1j*n)),val(b,exp),
                            val(a,exp*(-n*n)),val(b,exp*(1j*n)),val(c,exp)),s,z)
        ref=derivatives(self.old)
        diff=derivatives(self.diff)
        a,b,c=(self.diff(height,i)[:,1:] for i in range(3))
        mode=n[1:]
        e=exp[:,1:]
        def re(a):
            return 2.*np.real(np.sum(a,axis=-1))
        pr=(e-1.)/(1j*mode)
        ys=combine((re(a*pr),re(a*e),re(b*pr),re(a*(1j*mode)*e),
                    re(b*e),re(c*pr)),s,z)
        x=height/EDGE
        b0=(1.-x*x)**3
        b1=-6.*x*(1.-x*x)**2/EDGE
        bp=EDGE*(x-x**3+3.*x**5/5.-x**7/7.+16./35.)
        yz=z.chain(self.mean_int(height)-self.mean_int(-EDGE)-self.total*bp/self.mass,
                   self.mean(height)-self.total*b0/self.mass,
                   self.mean(height,1)-self.total*b1/self.mass)
        return ref,diff,ys,yz

    def velocity(self,s,z,time):
        ref,diff,ys,yz=self.sums(s,z)
        m=ref-time*diff
        if np.any(m.v<=0.) or not np.all(np.isfinite(m.v)):
            raise ArithmeticError('finite density interpolation lost positivity')
        cutoff=base.smooth_jet((EDGE-np.sign(z.v)*z)/self.strip)
        return cutoff*ys/m,cutoff*yz/m

    def transport(self,s,z,steps):
        if steps<4:
            raise ValueError('at least four Moser time steps required')
        dt=1./steps
        for j in range(steps):
            t=j*dt
            a,b=self.velocity(s,z,t)
            c,d=self.velocity(s+.5*dt*a,z+.5*dt*b,t+.5*dt)
            e,f=self.velocity(s+.5*dt*c,z+.5*dt*d,t+.5*dt)
            g,h=self.velocity(s+dt*e,z+dt*f,t+dt)
            s,z=s+dt*(a+2.*c+2.*e+g)/6.,z+dt*(b+2.*d+2.*f+h)/6.
        if np.any(np.abs(z.v)>EDGE+1.e-12):
            raise ArithmeticError('finite flow left its fixed cap collar')
        return s,z


@lru_cache(maxsize=6)
def flow(phase,resolution,order,terms,angular_nodes,height_panels):
    return FlowData(phase,resolution,order,terms,angular_nodes,height_panels)


def area_facts(phase,*,resolution=1,order=8,terms=12,angular_nodes=80,height_panels=48):
    d=flow(float(phase),resolution,order,terms,angular_nodes,height_panels)
    return {'phase':phase,'area_root':d.v,'frozen_initial_area':d.A,
            'narrow':d.lo,'wide':d.hi,'pre_flow_signed_area_quadrature_difference':TAU*d.total,
            'material_angular_and_height_nodes':d.nodes,
            'fixed_collar_width':d.strip}


def polar_angle(X,Y):
    r=X.v*X.v+Y.v*Y.v
    return combine((np.arctan2(Y.v,X.v),-Y.v/r,X.v/r,
                    2.*X.v*Y.v/r**2,(Y.v**2-X.v**2)/r**2,-2.*X.v*Y.v/r**2),X,Y)


def evaluate(chart,a,u,phase,*,resolution=1,order=8,terms=12,
             angular_nodes=80,height_panels=48,steps=20):
    if phase==0.:
        return world.evaluate(chart,a,u,0.,blend=0.,terms=terms)
    data=flow(float(phase),resolution,order,terms,angular_nodes,height_panels)
    av,uv=np.broadcast_arrays(np.asarray(a,dtype=float),np.asarray(u,dtype=float))
    shape=av.shape
    av,uv=av.ravel(),uv.ravel()
    X,Y,Z=world.original(chart,jet.Jet(av,a=1.),jet.Jet(uv,u=1.))
    cap=np.abs(Z.v)>=EDGE
    out={k:np.empty((av.size,3)) for k in base.KEYS}
    if np.any(cap):
        fixed=world.evaluate(chart,av[cap],uv[cap],phase,terms=terms,blend=data.v)
        for key in base.KEYS:
            out[key][cap]=fixed[key]
    ids=np.flatnonzero(~cap)
    for lo in range(0,len(ids),512):
        idx=ids[lo:lo+512]
        def take(v):
            return jet.Jet(*(np.broadcast_to(c,av.shape)[idx] for c in v.parts()))
        z=take(Z)
        if chart in ('top','bottom'):
            s=polar_angle(take(X),take(Y))
        else:
            s=jet.Jet(av[idx],a=1.)
        # Carry the material map in its own coordinates as well, so the
        # reported result may not silently hide a finite chart-fold.
        p=jet.Jet(s.v,a=1.);q=jet.Jet(z.v,u=1.)
        S,Q=data.transport(p,q,steps)
        if np.any(S.a*Q.u-S.u*Q.a<=0.):
            raise ArithmeticError('finite Moser map has nonpositive Jacobian')
        S=combine(S.parts(),s,z);Q=combine(Q.parts(),s,z)
        get=world.evaluate('periodic_belt',S.v,Q.v,phase,terms=terms,blend=data.v)
        for axis in range(3):
            c=combine(tuple(get[k][:,axis] for k in base.KEYS),S,Q)
            for key,x in zip(base.KEYS,c.parts()):
                out[key][idx,axis]=x
    return {k:t.reshape(shape+(3,)) for k,t in out.items()}
