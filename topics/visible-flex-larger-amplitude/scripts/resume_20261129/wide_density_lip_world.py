"""Actual frozen Cartesian density-parametrized world field, including both true translated seams."""
from types import SimpleNamespace
import numpy as np
import travelling_cell_unit_tangent as tc
import travelling_cell_static_system as stencil
import periodic_tail_lip_field as previous
import wide_density_lip_controls as control
from wide_density_lip_moment import Density, Arc

size=control.size
lift=control.lift


class Beam:
    def __init__(self,world,side,q,alpha,v,quad):
        self.w=world;self.side=side;self.q=q;self.v=np.asarray(v)
        core=world.donor.values(q,alpha)
        self.t=core[0];self.b=beta=core[3];self.P=core[6]
        self.e=e=(1.,-1.)[side];self.r=a=(2.,1.)[side]
        p=np.cos(beta);z=np.sin(beta)
        self.axes=np.zeros((len(q),3,3))
        self.axes[:,0,0]=e*p;self.axes[:,0,1]=z
        self.axes[:,1,2]=1.;self.axes[:,2,0]=e*z;self.axes[:,2,1]=-p
        self.upper=np.stack((a*p,0*p,world.height+a*z),axis=-1)
        self.goal=np.stack((-e*control.H*z,control.H*p,0*p),axis=-1)
        self.theta=world.theta;self.reserve=world.reserve
        self.s,self.weights=control.quadrature(world.sp,world.level)
        self.sg=self.s[:,None]
        n=world.sp["radial_modes"]
        self.rb,self.drb=control.radial(self.sg,n)
        mode={"free-density":"material-harmonics","curvature-reserved":"moving-harmonics",
              "warped-reserve":"warped-harmonics"}[world.family]
        proxy=SimpleNamespace(donor=world.donor,sp=world.sp,family=mode)
        self.ab=previous.angular(q,alpha,proxy)
        self.tb=previous.temporal(alpha,world.sp["time_modes"])
        self.words(world.z[side])

    def localize(self,x):
        return np.einsum("qij,nqj->nqi",self.axes,x,optimize=True)

    def pull_local(self,x):
        return np.einsum("qij,nqi->nqj",self.axes,x,optimize=True)

    def angular_word(self,z):
        a=np.einsum("rktc,t->rkc",z,self.tb,optimize=True)
        return np.einsum("rkc,qk->qrc",a,self.ab,optimize=True)

    @staticmethod
    def evaluate(r,angular):
        # An s-only table has a singleton material dimension, a physical
        # inverse-arclength table has one column per material angle.
        return np.einsum("nqr,qrc->nqc",r,angular,optimize=True)

    def pull_word(self,r,x):
        y=np.einsum("nqr,nqc->qrc",r,x,optimize=True)
        a=np.einsum("qrc,qk->rkc",y,self.ab,optimize=True)
        return a[:,:,None,:]*self.tb[None,None,:,None]

    def words(self,z):
        angular=self.angular_word(z)
        self.A=control.Angles(self.sg,self.theta,self.evaluate(self.rb,angular),self.evaluate(self.drb,angular))
        self.d=Density(self.A.T,self.A.log_base,self.A.speed,self.weights,self.goal,self.theta,self.reserve)
        self.arc=Arc(self.s,self.d.p,self.v)
        self.rt,self.drt=control.radial(self.arc.sq,self.w.sp["radial_modes"])
        self.B=control.Angles(self.arc.sq,self.theta,self.evaluate(self.rt,angular),self.evaluate(self.drt,angular))
        flow=self.A.T*self.d.p[...,None]
        self.vel=flow[self.arc.i,self.arc.q]*(1-self.arc.t[...,None])+flow[self.arc.i+1,self.arc.q]*self.arc.t[...,None]
        self.local=self.upper[None,:,:]+self.localize(self.arc.integral(flow))
        self.U=self.localize(self.B.T)
        self.pos=self.P[None,:,:]+tc.rotation(self.local,self.t)
        self.tangent=tc.rotation(self.U,self.t)
        self.c=self.d.c;self.error=self.d.error;self.minimum_singular=self.d.minimum_singular
        self.w.max_arc_defect=max(self.w.max_arc_defect,float(np.max(np.linalg.norm(self.vel/self.arc.pq[...,None]-self.B.T,axis=-1))))
        self.w.min_physical_cov=min(self.w.min_physical_cov,self.d.physical_minimum_singular)
        self.w.min_factor=min(self.w.min_factor,float(np.min(self.d.lam)))
        self.w.max_transverse_k=max(self.w.max_transverse_k,float(np.max(np.linalg.norm(self.A.ts,axis=-1)/self.d.p)))
        self.w.min_margin=min(self.w.min_margin,float(np.min(self.d.remaining_margin)))

    def directional(self,z):
        angular=self.angular_word(z)
        dT,dbase,dk=self.A.forward(self.evaluate(self.rb,angular),self.evaluate(self.drb,angular))
        dp=self.d.forward(dT,dbase,dk)
        ds=-self.arc.integral(dp[...,None])[...,0]/self.arc.pq
        dx=self.arc.integral(self.d.p[...,None]*dT+self.A.T*dp[...,None])+self.vel*ds[...,None]
        dquery=self.B.forward(self.evaluate(self.rt,angular),self.evaluate(self.drt,angular))[0]
        return self.localize(dx),self.localize(dquery+self.B.ts*ds[...,None])

    def pull(self,position,tangent):
        x=self.pull_local(position);t=self.pull_local(tangent)
        h=(np.sum(x*self.vel,axis=-1)+np.sum(t*self.B.ts,axis=-1))/self.arc.pq
        flow=self.arc.adjoint(x)
        fp=np.sum(flow*self.A.T,axis=-1)-self.arc.adjoint(h[...,None])[...,0]
        fT,fb,fk=self.d.transpose(fp)
        u,us=self.A.transpose(fT+flow*self.d.p[...,None],fb,fk)
        v,vs=self.B.transpose(t,0*h,0*h)
        return self.pull_word(self.rb,u)+self.pull_word(self.drb,us)+self.pull_word(self.rt,v)+self.pull_word(self.drt,vs)


class World(previous.World):
    def __init__(self,sp,family,design,z,level=1.):
        super().__init__(sp,family,design,z,level)
        self.level=level
        self.theta={"free-density":.24,"curvature-reserved":.02,"warped-reserve":.02}[family]
        self.reserve={"free-density":0.,"curvature-reserved":.143,"warped-reserve":.143}[family]
        self.max_arc_defect=0.;self.min_physical_cov=np.inf;self.min_margin=np.inf
        self.min_factor=1.;self.max_transverse_k=0.

    def chart(self,piece,local,psi,alpha):
        out=super().chart(piece,local,psi,alpha)
        if piece==2:
            out[...,0,2]-=control.H-.40
        return out

    def grid(self,side,local,qs,alpha):
        e=(1,-1)[side];t=local if side==0 else 1-local
        v,vt,vtt=control.clock(t)
        h=self.step;dv=self.vstep
        v0=np.maximum(0.,v-dv);v1=np.minimum(control.L,v+dv)
        vs=np.r_[v,v0,v1];a=len(v)
        qq=np.concatenate([qs+j*h for j in (-2,-1,0,1,2)]);n=len(qs)
        p=Beam(self,side,qq,alpha,vs,self.radial_q)
        self.max_root=max(self.max_root,p.error);self.min_root_singular=min(self.min_root_singular,p.minimum_singular)
        f=p.pos[:a].reshape(a,5,n,3);u=p.tangent[:a].reshape(a,5,n,3)
        c=2;f0=f[:,c];v0t=u[:,c];fx=e*vt[:,None,None]*v0t
        fpp=(-f[:,4]+16*f[:,3]-30*f[:,2]+16*f[:,1]-f[:,0])/(12*h*h)
        fp=(f[:,0]-8*f[:,1]+8*f[:,3]-f[:,4])/(12*h)
        fxp=e*vt[:,None,None]*(u[:,0]-8*u[:,1]+8*u[:,3]-u[:,4])/(12*h)
        ss=(p.tangent[2*a:,c*n:(c+1)*n]-p.tangent[a:2*a,c*n:(c+1)*n])/(v1-v0)[:,None,None]
        ss[(v<1e-14)|(v>control.L-1e-14)]=0.
        fxx=vtt[:,None,None]*v0t+vt[:,None,None]**2*ss
        return np.stack((f0,fx,fp,fxx,fxp,fpp),axis=2)




class Tile(stencil.Tile):
    def __init__(self,world,side,q,v,alpha,Ds):
        self.b=Beam(world,side,q,alpha,v,world.radial_q);self.side=side
        self.D,self.E,self.V=Ds;self.t=self.b.t
        p=world.donor.values(q,alpha);self.dp=tc.rotation(p[7],self.t,True);self.dd=tc.rotation(p[8],self.t,True)
        self.tq=p[1][None,:,None];self.tqq=p[2][None,:,None];self.guide=self.make(self.b.local,self.b.U,True)

