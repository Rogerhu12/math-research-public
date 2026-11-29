"""Physical R872 world: preserve exact discrete moments; use the differentiated represented position."""
import numpy as np
from numpy.polynomial.chebyshev import chebder,chebvander
import central_height_lip_shape as control
import central_height_lip_world as previous
import central_height_lip_moment as moment
import rotating_gram_moment_primitives as curve
import travelling_cell_unit_tangent as tc
import travelling_cell_static_system as stencil

size = control.size
lift = control.lift


def sleeve_curvature(beam):
    sleeve=beam.w.sleeves[beam.side]
    inward=np.clip(np.minimum(beam.full_v,control.L-beam.full_v),0.,control.SLEEVE)
    lv,inv=np.unique(inward,return_inverse=True)
    r,shift,co,si=sleeve.at(lv)
    v=control.pulse_parameter(lv)
    gp=control.pulse_angle(v)[1]
    dl=gp/(control.R*abs(gp)+control.BASE)
    donor=beam.w.donor
    t,tq,tqq,b,bq,bqq,unused,Pq,Pqq=donor.values(beam.q[None,:]+shift[:,None],beam.alpha)
    c,z=np.cos(b),np.sin(b);zero=0*c
    u=tc.rotation(np.stack((c,zero,z),axis=-1),t)
    uq=tc.rotation(np.stack((-z*bq,c*tq,c*bq),axis=-1),t)
    uqq=tc.rotation(np.stack((-c*(bq*bq+tq*tq)-z*bqq,c*tqq-2*z*tq*bq,-z*bq*bq+c*bqq),axis=-1),t)
    S=np.hypot(r*donor.lam,1.e-7)
    q1=si/S
    r1=beam.e*co-donor.h*q1
    q2=co*dl/S-si*r*donor.lam**2*r1/S**3
    r2=-beam.e*si*dl-donor.h*q2
    y=(r2[:,None,None]*u+2*(r1*q1)[:,None,None]*uq
       +q1[:,None,None]**2*(Pqq+r[:,None,None]*uqq)+q2[:,None,None]*(Pq+r[:,None,None]*uq))
    return tc.rotation(y[inv],beam.t,True)


class Beam(previous.Beam):
    def __init__(self,world,side,q,alpha,physical,quad):
        self.alpha=alpha;self.jac=None;self.sleeve_acc=None
        super().__init__(world,side,q,alpha,physical,quad)

    def words(self,z):
        angular=self.angular_word(z)[...,0]
        yaw_word=np.tanh(angular[:,0]);lo,hi=self.w.yaw_range
        self.theta=(lo+hi)/2+(hi-lo)*yaw_word/2
        self.yaw_sensitivity=(hi-lo)*(1-yaw_word*yaw_word)/2
        n=self.w.sp["radial_modes"]
        if not hasattr(self,"rb_s"):
            deriv=chebder(np.eye(n+1),axis=0)
            self.rb_s=2*chebvander(2*self.s-1,n-1)@deriv[:,1:]
        self.Ws=self.rb_s@angular[:,1:].T
        self.basis=self.rb[:,0,:]
        W=self.basis@angular[:,1:].T
        u,us,_,pre,_,_=curve.trace_data(self.sg,self.theta)
        self.d=moment.Density(u,W,pre/control.R,self.weights,self.goal,self.theta,self.reserve,self.w.theta)
        self.axis_tilt=self.d.c*self.d.axis
        p=self.d.residual_density
        self.profile=curve.Profile(self.s,p,self.Ws,self.axis_tilt,self.theta)
        self.index,self.fraction=self.profile.invert(self.v)
        data=self.profile.packet(self.index,self.fraction)
        length,position,tangent,accel,self.mass,self.vel,self.tan_s,self.accel_s,u_true=data
        self.local=np.where(self.active[:,None,None],self.upper[None,:,:]+self.localize(position),self.sleeve_position)
        self.U=np.where(self.active[:,None,None],self.localize(tangent),self.sleeve_tangent)
        if self.sleeve_acc is None:self.sleeve_acc=sleeve_curvature(self)
        self.Ul=np.where(self.active[:,None,None],self.localize(accel),self.sleeve_acc)
        self.pos=self.P[None,:,:]+tc.rotation(self.local,self.t)
        self.tangent=tc.rotation(self.U,self.t);self.acceleration=tc.rotation(self.Ul,self.t)
        self.c=self.d.c;self.error=self.d.error;self.minimum_singular=self.d.minimum_singular
        self.w.yaw_min=min(self.w.yaw_min,float(np.min(self.theta)))
        self.w.yaw_max=max(self.w.yaw_max,float(np.max(self.theta)))
        self.w.max_arc_defect=max(self.w.max_arc_defect,float(np.max(np.linalg.norm(tangent-u_true,axis=-1))))
        self.w.max_inverse_error=max(self.w.max_inverse_error,float(np.max(abs(length-self.v[:,None]))))
        self.w.min_physical_cov=min(self.w.min_physical_cov,self.d.physical_minimum_singular)
        self.w.min_factor=min(self.w.min_factor,float(np.min(self.d.lam)))
        self.w.min_margin=min(self.w.min_margin,float(np.min(self.d.remaining_margin)))
        self.w.max_transverse_k=max(self.w.max_transverse_k,float(np.max(np.linalg.norm(us,axis=-1)/self.d.p)))
        self.jac=None

    def linearize(self):
        if self.jac is not None:return
        # One independent yaw and n independent radial coefficients suffice
        # at each real material angle. All global angular/time columns compose
        # with these exact local derivative columns and their transpose.
        roots=self.d;theta=self.theta;qs=len(theta);cs=1.e-24
        base=roots.P*roots.w
        columns=[]
        for j in range(1+self.basis.shape[1]):
            dt=self.yaw_sensitivity if j==0 else np.zeros(qs)
            dw=np.zeros_like(roots.P) if j==0 else self.basis[:,j-1,None]+np.zeros((1,qs))
            ds=np.zeros_like(dw) if j==0 else self.rb_s[:,j-1,None]+np.zeros((1,qs))
            dS=control.theta_derivative(self.sg,theta)*dt[None,:,None]*roots.axis
            dm=-2*self.reserve*dt
            dres=np.stack((0*dt,2*self.reserve*(np.cos(theta)-np.sin(theta))*dt,0*dt),axis=-1)*roots.axis
            target=(-dres-dm[:,None]*roots.mu)/roots.M[:,None]
            score=dw+np.sum(dS*roots.c[None,:,:],axis=-1)
            rhs=target-np.sum(base[...,None]*(dS+roots.C*score[...,None]),axis=0)
            dc=np.linalg.solve(roots.cov,rhs[...,None])[...,0]
            score=score+np.sum(roots.S*dc[None,:,:],axis=-1)
            dp=roots.P*dm[None,:]+roots.residual_density*(score-np.sum(base*score,axis=0))
            profile=curve.Profile(self.s,roots.residual_density+1j*cs*dp,self.Ws+1j*cs*ds,
                                  self.axis_tilt+1j*cs*dc*roots.axis,theta+1j*cs*dt)
            m,x,t,a,*_=profile.packet(self.index,self.fraction)
            du=-(m.imag/cs)/self.mass
            block=[self.localize(value.imag/cs+grad*du[...,None])*self.active[:,None,None]
                   for value,grad in ((x,self.vel),(t,self.tan_s),(a,self.accel_s))]
            columns.append(np.stack(block,axis=2))
        self.jac=np.stack(columns,axis=-1)

    def directional(self,z):
        self.linearize()
        angular=self.angular_word(z)[...,0]
        out=np.einsum("vqjcr,qr->vqjc",self.jac,angular,optimize=True)
        return tuple(np.moveaxis(out,2,0))

    def pull(self,position,tangent,acceleration):
        self.linearize()
        force=np.stack((position,tangent,acceleration),axis=2)
        g=np.einsum("vqjc,vqjcr->qr",force,self.jac,optimize=True)
        return np.einsum("qr,qk,t->rkt",g,self.ab,self.tb,optimize=True)[...,None]


class World(previous.World):
    def grid(self,side,local,qs,alpha):
        e=(1,-1)[side];r=local if side==0 else 1-local
        v,vt,vtt=control.clock(r);h=self.step
        qq=np.concatenate([qs+j*h for j in (-2,-1,0,1,2)]);n=len(qs);a=len(v)
        beam=Beam(self,side,qq,alpha,v,self.radial_q)
        self.max_root=max(self.max_root,beam.error);self.min_root_singular=min(self.min_root_singular,beam.minimum_singular)
        f=beam.pos.reshape(a,5,n,3);u=beam.tangent.reshape(a,5,n,3)
        acc=beam.acceleration.reshape(a,5,n,3)[:,2]
        p=(f[:,0]-8*f[:,1]+8*f[:,3]-f[:,4])/(12*h)
        pp=(-f[:,4]+16*f[:,3]-30*f[:,2]+16*f[:,1]-f[:,0])/(12*h*h)
        up=(u[:,0]-8*u[:,1]+8*u[:,3]-u[:,4])/(12*h)
        return np.stack((f[:,2],e*vt[:,None,None]*u[:,2],p,
                         vtt[:,None,None]*u[:,2]+vt[:,None,None]**2*acc,
                         e*vt[:,None,None]*up,pp),axis=2)


class Tile:
    def __init__(self,world,side,q,v,alpha,Ds):
        self.b=Beam(world,side,q,alpha,v,world.radial_q);self.side=side
        self.D,self.E,self.V=Ds;self.t=self.b.t;p=self.b.core
        self.dp=tc.rotation(p[7],self.t,True);self.dd=tc.rotation(p[8],self.t,True)
        self.tq=p[1][None,:,None];self.tqq=p[2][None,:,None]
        self.guide=self.make(self.b.local,self.b.U,self.b.Ul,True)

    def make(self,pos,u,acc,actual=False):
        diff=stencil.angle_der
        d=diff(self.D,pos);p=d+self.tq*tc.cross_z(pos)
        pp=diff(self.E,pos)+2*self.tq*tc.cross_z(d)+self.tqq*tc.cross_z(pos)+self.tq**2*tc.cross_z(tc.cross_z(pos))
        up=diff(self.D,u)+self.tq*tc.cross_z(u)
        j=np.stack((pos,u,p+(self.dp if actual else 0.),acc,up,pp+(self.dd if actual else 0.)),axis=2)
        a=tc.rotation(j,self.t[None,:,None])
        if actual:a[:,:,0,:]+=self.b.P
        return a

    def words(self,z):
        self.b.words(z)
        return self.make(self.b.local,self.b.U,self.b.Ul,True)

    def mat(self,z):return self.make(*self.b.directional(z))

    def adj(self,j):
        v=tc.rotation(j,self.t[None,:,None],True)
        pos=v[:,:,0].copy();u=v[:,:,1].copy();diff=stencil.angle_der
        pos+=diff(self.D.T,v[:,:,2])-self.tq*tc.cross_z(v[:,:,2])
        u+=diff(self.D.T,v[:,:,4])-self.tq*tc.cross_z(v[:,:,4])
        pp=v[:,:,5]
        pos+=diff(self.E.T,pp)-diff(self.D.T,2*self.tq*tc.cross_z(pp))
        pos-=self.tqq*tc.cross_z(pp);pos+=self.tq**2*tc.cross_z(tc.cross_z(pp))
        return self.b.pull(pos,u,v[:,:,3])
