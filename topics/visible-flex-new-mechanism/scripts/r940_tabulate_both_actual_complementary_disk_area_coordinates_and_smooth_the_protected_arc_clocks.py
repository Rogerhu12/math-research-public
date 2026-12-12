"""Tabulate a real longitude boundary, cumulative area and smooth through-mark clocks."""
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import PchipInterpolator, CubicSpline
import r940_construct_an_arclength_registered_material_circle_through_all_actual_marks_of_the_certified_two_step_sphere as old

TAU=2*np.pi


class Periodic:
    """A periodic scalar or a lift of a degree-one smooth circle function."""
    def __init__(self,x,y,rise=0.,monotone=False):
        self.origin=x[0];self.period=x[-1]-x[0];self.rise=rise
        y=y.copy();y[-1]=y[0]+rise
        local=x-x[0]
        if monotone:
            xx=np.r_[local[-3:-1]-self.period,local,local[1:3]+self.period]
            yy=np.r_[y[-3:-1]-rise,y,y[1:3]+rise]
            self.function=PchipInterpolator(xx,yy)
        else:
            z=y-rise*local/self.period;z[-1]=z[0]
            self.function=CubicSpline(local,z,bc_type='periodic')
        self.monotone=monotone

    def __call__(self,x,der=0):
        k=np.floor((x-self.origin)/self.period)
        z=(x-self.origin)-k*self.period
        result=self.function(z,der)
        if self.monotone:
            return result+(k*self.rise if der==0 else 0.)
        if der==0:
            return result+self.rise*(z/self.period+k)
        return result+(self.rise/self.period if der==1 else 0.)


def integral(v,x):
    return cumulative_trapezoid(v,x,initial=0.,axis=-1)


def join(v):
    return np.r_[v[:,:-1].ravel(),v[-1,-1]]


class Shape:
    def __init__(self,model,base,t,cfg):
        self.model=model;self.t=t
        self.geo=g=old.AreaChart(model,base,t,cfg['latitude_nodes'],cfg['azimuth_nodes'],cfg['chunk'])
        self.origin=g.angles[0]
        left=g.width/g.gaps;right=np.roll(g.width,-1)/g.gaps
        edges=[np.zeros_like(left),left,.25*np.ones_like(left),.5*np.ones_like(left),.75*np.ones_like(left),1-right,np.ones_like(left)]
        n=cfg['interval_nodes']
        x=np.column_stack([a[:,None]+(b-a)[:,None]*np.arange(n)/n for a,b in zip(edges,edges[1:])]+[np.ones_like(left)])
        with np.errstate(divide='ignore',invalid='ignore',over='ignore'):
            ch=g.coordinate(x,0)
        raw,vel,be=g.locations(ch,np.zeros(len(g.gaps))); phi=ch[0]
        n0=raw.reshape(-1,3);c,sec=model.get(t)
        b,Nray,J=model.model.site(t,n0)
        _,_,D,_,_=old.lat.prior.base.surface(SimpleNamespace(B=(b.B@c)[:,:,None]),Nray,sec)
        J=D@J; frame=old.lat.loop.core.frames(n0)
        vphi=(vel/g.gaps[:,None,None]).reshape(-1,3)
        tangent=np.einsum('nij,nj->ni',J,np.einsum('nji,nj->ni',frame,vphi))
        sb=np.sin(be).ravel();cb=np.cos(be).ravel()
        mer=(-sb[:,None]*(np.cos(phi.ravel())[:,None]*g.E[:,0]+np.sin(phi.ravel())[:,None]*g.E[:,1])
                 +cb[:,None]*g.axis)
        hy=g.sp.ev(phi.ravel(),be.ravel(),dy=1)
        lateral=np.einsum('nij,nj->ni',J,np.einsum('nji,nj->ni',frame,mer))/hy[:,None]
        speed=np.linalg.norm(tangent,axis=1).reshape(x.shape)
        self.x=x;self.angles=g.angles[:,None]+g.gaps[:,None]*x-self.origin
        self.nodes=join(self.angles)
        self.h=g.sp.ev(phi.ravel(),be.ravel()).reshape(x.shape)
        self.m=g.sp.ev(phi.ravel(),np.pi/2).reshape(x.shape)
        self.bump=np.sin(np.pi*x)**4
        self.speed=speed
        self.cross=Periodic(self.nodes,join(np.einsum('ij,ij->i',tangent,lateral).reshape(x.shape)))
        self.lengths=integral(speed,self.angles)[:,-1]
        self.weighted=integral(speed*self.bump,self.angles)[:,-1]
        self.disks=[]
        for h in [self.h,self.m-self.h]:
            val=integral(join(h),self.nodes);total=val[-1];az=TAU*val/total
            self.disks.append(SimpleNamespace(d=total/TAU,p=Periodic(self.nodes,az,TAU,True),
                inv=Periodic(az,self.nodes,TAU,True)))
        self.height=Periodic(self.nodes,join(self.h));self.column=Periodic(self.nodes,join(self.m))

    def clock(self,length):
        rate=self.speed*(1+(length-self.lengths)[:,None]*self.bump/self.weighted[:,None])
        assert rate.min()>0
        s=integral(rate,self.angles)+np.r_[0,np.cumsum(length[:-1])][:,None]
        self.total=float(length.sum())
        self.sl=Periodic(self.nodes,join(s),self.total,True)
        self.si=Periodic(join(s),self.nodes,TAU,True)
        self.metric_scale=Periodic(self.nodes,join(self.speed/rate))

    def xy(self,n):
        g=self.geo;z=np.arcsin(np.clip(n@g.axis,-1.,1.));b=n@g.E
        x=np.arctan2(b[:,1],b[:,0])-self.origin
        y=g.sp.ev((x+self.origin)%TAU,z)
        return x,y

    def points(self,x,y):
        g=self.geo;phi=(x+self.origin)%TAU;m=g.sp.ev(phi,np.pi/2)
        if np.any(y < -1e-8) or np.any(y > m+1e-8):raise ValueError('area column outside the sphere')
        y=np.clip(y,0.,m);lo=np.full(len(phi),-np.pi/2);hi=-lo
        for j in range(46):
            be=(lo+hi)/2;l=g.sp.ev(phi,be)<y
            lo=np.where(l,be,lo);hi=np.where(l,hi,be)
        be=(lo+hi)/2
        return np.cos(be)[:,None]*(np.cos(phi)[:,None]*g.E[:,0]+np.sin(phi)[:,None]*g.E[:,1])+np.sin(be)[:,None]*g.axis
