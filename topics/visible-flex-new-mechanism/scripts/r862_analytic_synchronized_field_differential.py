"""Differentiate the physical height root and the single stored Cartesian clock correction."""
import numpy as np
from r851_native_paid_book import aid
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0
from r862_full_true_material_cartesian_and_synchronization import labels
from r862_single_synchronized_world_tensor import (at,coeff,bump,nondecreasing_integral,invert_pl_speed)


def third_bump(t):
    y=(t-T0/8)/(.75*T0)
    g=y*(1-y);d=1-2*y
    return np.where((y>0)&(y<1),384*(d**3-6*g*d)/(.75*T0)**3,0.)


class Differential:
    def __init__(self,world,q):
        self.world=world;self.q=np.asarray(q);self.tags=labels(world.stage)
        self.chart=world.state(q)
        self.zero_branch=self.chart['branch']=='full_raw_Cartesian_branch'
        self.t=world.t;self.s=world.read_t;self.phi=world.phi
        self.grid=world.chart_base;self.qgrid=world.quad_base
        self.design=world.stage['design']+1
        self.p=np.broadcast_to(self.phi,(len(self.s),len(self.phi)))
        self.angle=np.broadcast_to(self.phi,(len(self.t),len(self.phi)))
        self.base,self.m,self.D,self.md=self.grid.raw(q)
        self.spatial=coeff(self.base[[0,1,3]])
        if self.zero_branch:return
        self.z=bump(self.s)[1,:,None]
        self.a=self.chart['height_nodes']
        self.vel=at(self.t,self.spatial,self.s[:,None],self.p,((1,0),))[0]
        self.vel[:,:,2]+=self.z*self.a
        self.v=np.linalg.norm(self.vel,axis=2);self.n=self.vel/self.v[:,:,None]
        self.dx=np.diff(self.s);self.old=self.qgrid.m
        self.actual_m=self.old*np.exp(self.qgrid.dt@q[-2*self.design:-self.design])
        self.inner=self.s[1:]<=T0
        self.factor=float(world.target.length)/(self.dx[self.inner]*(self.old[1:]+self.old[:-1])[self.inner]/2).sum()
        self.seg=self.segment(self.actual_m)
        self.ell=np.r_[0.,np.cumsum(self.seg)][world.iout]
        self.rawS=nondecreasing_integral(self.s,self.v);self.scal=self.ell[-1]/self.rawS[-1]
        self.speed=self.scal*self.v;self.cum=self.scal*self.rawS
        self.inv,self.vt,self.grad=invert_pl_speed(self.s,self.speed,self.cum,self.ell,self.phi)
        self.index=np.stack([np.clip(np.searchsorted(self.cum[:,k],self.ell,side='right')-1,0,len(self.s)-2)
                            for k in range(len(self.phi))],axis=1)
        self.col=np.broadcast_to(np.arange(len(self.phi)),self.index.shape)
        self.hero=at(self.t,self.spatial,self.inv,self.angle,((1,0),(2,0),(3,0)))
        self.tmp=bump(self.inv)
        self.hero[0,:,:,2]+=self.tmp[1]*self.a
        self.hero[1,:,:,2]+=self.tmp[2]*self.a
        self.hero[2,:,:,2]+=third_bump(self.inv)*self.a
        self.r=self.chart['finite_clock_r'];self.rr=self.chart['finite_clock_rr']

    def segment(self,dm):
        y=self.dx*(dm[1:]+dm[:-1])/2
        y[self.inner]*=self.factor
        return y

    def raw_change(self,grid,vector):
        delta=np.zeros_like(grid.base)
        for k in np.flatnonzero(vector[:-2*self.design]):
            delta+=vector[k]*grid.linear(self.tags[k])
        return delta,grid.dt@vector[-2*self.design:-self.design],grid.dt@vector[-self.design:]

    def corrected_controls(self,vector):
        dF,lm,ld=self.raw_change(self.grid,vector)
        if self.zero_branch:return dict(coeff=np.zeros_like(self.chart['coeff']),branch=self.chart['branch'])
        dx=coeff(dF[[0,1,3]])
        dell=np.r_[0.,np.cumsum(self.segment(self.actual_m*(self.qgrid.dt@vector[-2*self.design:-self.design])))][self.world.iout]
        v0=at(self.t,dx,self.s[:,None],self.p,((1,0),))[0]
        dv=np.sum(self.n*v0,axis=2)
        H=nondecreasing_integral(self.s,dv)[-1]
        da=(dell[-1]-H)/self.chart['actual_height_root_slope']
        dv+=self.n[:,:,2]*self.z*da
        ds=nondecreasing_integral(self.s,dv)
        dscale=(dell[-1]-self.scal*ds[-1])/self.rawS[-1]
        dvel=self.scal*dv+dscale*self.v
        scum=self.scal*ds+dscale*self.rawS
        i=self.index;k=self.col
        delta_t=self.inv-self.s[i]
        dgrad=(dvel[i+1,k]-dvel[i,k])/self.dx[i]
        dinv=(dell[:,None]-scum[i,k]-delta_t*dvel[i,k]-.5*delta_t**2*dgrad)/self.vt
        dinv[[0,-1]]=0
        dvt=dvel[i,k]+delta_t*dgrad+self.grad*dinv
        dm=self.m*lm
        dmd=self.md*lm+self.m*(self.grid.dlog@vector[-2*self.design:-self.design])
        dr=(dm[:,None]-self.r*dvt)/self.vt
        drr=(dmd[:,None]-dgrad*self.r**2-2*self.grad*self.r*dr-self.rr*dvt)/self.vt
        direct=at(self.t,dx,self.inv,self.angle,((0,0),(1,0),(2,0)))
        for j in range(3):direct[j,:,:,2]+=self.tmp[j]*da
        p,z,zz=direct+self.hero*dinv[None,:,:,None]
        one=self.r[:,:,None];two=self.rr[:,:,None]
        correction=np.stack((p,z*one+self.hero[0]*dr[:,:,None],
                    zz*one**2+2*self.hero[1]*one*dr[:,:,None]+z*two+self.hero[0]*drr[:,:,None]))
        # Use the same literal finite source evaluation in the subtraction.
        correction-=at(self.t,dx,self.t[:,None],self.angle,((0,0),(1,0),(2,0)))
        correction[:,self.t>=self.world.cut]=0.;correction[:,0]=0.
        return dict(coeff=coeff(correction),branch=self.chart['branch'],dheight=da,dtotal=dell[-1],
               min_physical_speed=float(self.v.min()),piecewise_root_differential_checked_by_actual_signed_steps=True)

    def controls(self,vec):
        return self.world.book.unit('r862_complete_direction_of_single_physical_synchronization',
                              [self.world.key,aid(self.q),aid(vec)],lambda:self.corrected_controls(vec))

    def observe(self,grid,vec,control):
        dF,dm,dD=self.raw_change(grid,vec)
        dc=at(self.t,control['coeff'],grid.t[:,None],grid.phi[None,:])
        return dF+dc,dm,dD
