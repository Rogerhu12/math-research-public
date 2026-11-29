"""Two translated ruled cores and four R863 deterministic sleeves and central reserved-density lips."""
from types import SimpleNamespace
import numpy as np
import travelling_cell_unit_tangent as tc
import travelling_cell_static_system as stencil
import periodic_tail_lip_field as previous
import density_lip_controls as quadrature
import feedback_sleeve_lip_shape as control
import feedback_sleeve_lip_moment as moment

size=control.size
lift=control.lift

class Beam:
    def __init__(self,world,side,q,alpha,v,quad):
        self.w=world;self.side=side;self.q=q;self.full_v=np.asarray(v)
        self.v=np.clip(self.full_v-control.SLEEVE,0.,control.CENTRAL)
        core=world.donor.values(q,alpha)
        self.t=core[0];self.b=beta=core[3];self.P=core[6]
        self.e=e=(1.,-1.)[side];self.r=a=(2.,1.)[side]
        p=np.cos(beta);z=np.sin(beta)
        self.axes=np.zeros((len(q),3,3))
        self.axes[:,0,0]=e*p;self.axes[:,0,1]=z
        self.axes[:,1,2]=1.;self.axes[:,2,0]=e*z;self.axes[:,2,1]=-p
        self.upper=np.stack((a*p,0*p,world.height+a*z),axis=-1)
        self.goal=np.stack((-e*control.H*z,control.H*p,0*p),axis=-1)
        # The projection of the actual rim angular tangent on u-perp, including d N.
        delta=np.arctan2(core[4]/core[1],p)+np.arctan2(tc.core.D,a*world.donor.lam)
        self.rim_E=np.stack((0*p,-np.sin(delta),np.cos(delta)),axis=-1)
        radius=control.SLEEVE
        self.active=(self.full_v>radius)&(self.full_v<control.L-radius)
        lower=self.full_v>=control.L-radius
        inward=np.clip(np.minimum(self.full_v,control.L-self.full_v),0.,radius)
        f,j,co,si=control.pulse(np.r_[inward,radius],world.level)
        axis=np.array([1.,0.,0.])
        self.shift=self.localize(f[-1]*axis[None,None,:]+j[-1]*self.rim_E[None,:,:])
        sleeve=f[:-1,None,None]*axis+j[:-1,None,None]*self.rim_E
        sleeve+=lower[:,None,None]*self.goal[None,:,:]
        self.sleeve_position=self.upper[None,:,:]+self.localize(sleeve)
        sleeve_T=co[:-1,None,None]*axis+si[:-1,None,None]*self.rim_E
        self.sleeve_tangent=self.localize(np.where(lower[:,None,None],-sleeve_T,sleeve_T))
        self.theta=world.theta;self.reserve=world.reserve
        self.s,self.weights=world.quadrature(world.sp,world.level)
        self.sg=self.s[:,None]
        n=world.sp["radial_modes"]
        self.rb=control.radial(self.sg,n)
        T,ts,speed=control.trace(self.sg,self.theta)
        self.A=SimpleNamespace(T=T,ts=ts,speed=speed)
        mode={"theta-02":"material-harmonics","theta-06":"moving-harmonics",
              "theta-12":"warped-harmonics"}[world.family]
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
        W=self.evaluate(self.rb,self.angular_word(z))[...,0]
        T=self.A.T
        self.d=self.w.build_density(T,W,self.A.speed,self.weights,self.goal,self.theta,self.reserve,self.s)
        self.w.observe_density(self.d)
        arc=self.arc=control.Arc(self.s,self.d.residual_density,self.v,self.theta)
        flow=T*self.d.residual_density[...,None]
        self.vel=arc.true*arc.pre_speed[...,None]+flow[arc.i,arc.q]*(1-arc.t[...,None])+flow[arc.i+1,arc.q]*arc.t[...,None]
        self.local=self.upper[None,:,:]+self.localize(arc.pre_pos+arc.integral(flow))
        self.local=np.where(self.active[:,None,None],self.local+self.shift,self.sleeve_position)
        self.U=np.where(self.active[:,None,None],self.localize(arc.true),self.sleeve_tangent)
        self.pos=self.P[None,:,:]+tc.rotation(self.local,self.t)
        self.tangent=tc.rotation(self.U,self.t)
        self.c=self.d.c;self.error=self.d.error;self.minimum_singular=self.d.minimum_singular
        self.w.max_arc_defect=max(self.w.max_arc_defect,float(np.max(np.linalg.norm(self.vel/arc.pq[...,None]-arc.true,axis=-1))))
        self.w.min_physical_cov=min(self.w.min_physical_cov,self.d.physical_minimum_singular)
        self.w.min_factor=min(self.w.min_factor,float(np.min(self.d.lam)))
        self.w.min_margin=min(self.w.min_margin,float(np.min(self.d.remaining_margin)))
        self.w.max_inverse_error=max(self.w.max_inverse_error,arc.inverse_error)
        self.w.max_transverse_k=max(self.w.max_transverse_k,float(np.max(np.linalg.norm(self.A.ts,axis=-1)/self.d.p)))

    def directional(self,z):
        W=self.evaluate(self.rb,self.angular_word(z))[...,0]
        dp=self.d.forward(None,W,None)
        ds=-self.arc.integral(dp[...,None])[...,0]/self.arc.pq
        dx=self.arc.integral(self.A.T*dp[...,None])+self.vel*ds[...,None]
        mask=self.active[:,None,None]
        return self.localize(dx)*mask,self.localize(self.arc.ts*ds[...,None])*mask

    def pull(self,position,tangent):
        mask=self.active[:,None,None]
        x=self.pull_local(position)*mask;t=self.pull_local(tangent)*mask
        h=(np.sum(x*self.vel,axis=-1)+np.sum(t*self.arc.ts,axis=-1))/self.arc.pq
        fp=np.sum(self.arc.adjoint(x)*self.A.T,axis=-1)-self.arc.adjoint(h[...,None])[...,0]
        return self.pull_word(self.rb,self.d.transpose(fp)[1][...,None])


class World(previous.World):
    density_class=moment.Density
    quadrature=staticmethod(quadrature.quadrature)

    def build_density(self,T,W,speed,weights,goal,theta,reserve,s):
        return self.density_class(T,W,speed,weights,goal,theta,reserve)

    def observe_density(self,density):
        pass

    def __init__(self,sp,family,design,z,level=1.):
        super().__init__(sp,family,design,z,level)
        self.level=level;self.theta=control.THETAS[family];self.reserve=control.R
        self.max_arc_defect=0.;self.min_physical_cov=np.inf;self.min_margin=np.inf
        self.min_factor=1.;self.max_transverse_k=0.;self.max_inverse_error=0.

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

