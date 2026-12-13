"""Single static transported-cell inverse solve with exact tangent/exit JVP and its transpose."""
import numpy as np
from math import factorial
from scipy.sparse.linalg import LinearOperator,lsmr
import travelling_cell_unit_tangent as tc
import ruled_closed_lip_system as phys


def differential(x,order,period=None):
    x=np.asarray(x);n=len(x);D=np.zeros((n,n));m=min(7,n)
    for i,c in enumerate(x):
        a=x-c
        if period is not None:a=(a+period/2)%period-period/2
        ids=np.argsort(abs(a))[:m];h=max(abs(a[ids]));t=a[ids]/h
        M=np.stack([t**j for j in range(m)]);rhs=np.eye(m)[order]*factorial(order)/h**order
        D[i,ids]=np.linalg.solve(M,rhs)
    return D


def angle_der(D,x):return np.einsum("ij,vjd->vid",D,x,optimize=True)
def rad_der(D,x):return np.einsum("ij,jqd->iqd",D,x,optimize=True)


class Rows:
    def __init__(self,j,bg,mask,sp):
        u,v=j[...,1,:],j[...,2,:];f=tc.dot(u,v);g=tc.dot(v,v);F=f[:,bg,None];G=g[:,bg,None]
        W=np.maximum(G-F*F,1e-16);w=np.sqrt(W);p=f-F;s=g-G-2*F*p
        A=p/w;B=s/W
        weight=sp["gram_weight"]/np.sqrt(max(1,len(u)*np.sum(mask)))
        self.mask=mask;self.bg=bg;self.u=u;self.v=v;self.f=f;self.g=g
        self.ca=np.stack((1/w+0*p,0*p,-1/w+p*F/(w**3),-.5*p/w**3),axis=-1)*weight
        self.cb=np.stack((-2*F/W+0*p,1/W+0*p,(2*F-2*p)/W+2*s*F/W**2,-1/W-s/W**2),axis=-1)*weight
        self.r=weight*np.stack((A[:,mask],B[:,mask]),axis=-1)
        self.peak=float(np.max(.5*(abs(B[:,mask])+np.sqrt(B[:,mask]**2+4*A[:,mask]**2))))
        self.delta_a=float(np.max(abs(p[:,mask])));self.delta_b=float(np.max(abs((g-G)[:,mask])))
        self.case=(np.unravel_index(np.argmax(.5*(abs(B[:,mask])+np.sqrt(B[:,mask]**2+4*A[:,mask]**2))),A[:,mask].shape))

    def mat(self,j):
        du,dv=j[...,1,:],j[...,2,:];f=tc.dot(self.v,du)+tc.dot(self.u,dv);g=2*tc.dot(self.v,dv)
        y=np.stack((f,g,np.broadcast_to(f[:,self.bg,None],f.shape),np.broadcast_to(g[:,self.bg,None],g.shape)),axis=-1)
        return np.stack((tc.dot(self.ca,y)[:,self.mask],tc.dot(self.cb,y)[:,self.mask]),axis=-1)

    def adj(self,q):
        shape=self.f.shape;c=np.zeros(shape+(4,))
        c[:,self.mask]=q[:,:,0,None]*self.ca[:,self.mask]+q[:,:,1,None]*self.cb[:,self.mask]
        df=c[:,:,0].copy();dg=c[:,:,1].copy()
        df[:,self.bg]+=np.sum(c[:,:,2],axis=1);dg[:,self.bg]+=np.sum(c[:,:,3],axis=1)
        a=np.zeros(shape+(6,3));a[...,1,:]=df[...,None]*self.v
        a[...,2,:]=df[...,None]*self.u+2*dg[...,None]*self.v
        return a


class Tile:
    def __init__(self,world,side,q,v,alpha,Ds):
        self.b=tc.Beam(world,side,q,alpha,v,world.radial_q);self.side=side
        self.D,self.E,self.V=Ds;self.t=self.b.t
        p=world.donor.values(q,alpha);self.dp=tc.rotation(p[7],self.t,True);self.dd=tc.rotation(p[8],self.t,True)
        self.tq=p[1][None,:,None];self.tqq=p[2][None,:,None];self.guide=self.make(self.b.local,self.b.U,True)

    def make(self,l,u,actual=False):
        d=angle_der(self.D,l);p=d+self.tq*tc.cross_z(l)
        pp=angle_der(self.E,l)+2*self.tq*tc.cross_z(d)+self.tqq*tc.cross_z(l)+self.tq**2*tc.cross_z(tc.cross_z(l))
        up=angle_der(self.D,u)+self.tq*tc.cross_z(u)
        j=np.stack((l,u,p+(self.dp if actual else 0.),rad_der(self.V,u),up,pp+(self.dd if actual else 0.)),axis=2)
        a=tc.rotation(j,self.t[None,:,None])
        if actual:a[:,:,0,:]+=self.b.P
        return a

    def words(self,z):self.b.words(z);return self.make(self.b.local,self.b.U,True)
    def mat(self,z):return self.make(*self.b.directional(z))

    def adj(self,j):
        z=tc.rotation(j,self.t[None,:,None],True);l=z[:,:,0].copy();u=z[:,:,1].copy()
        # cross_z is skew-adjoint, while cross_z squared is self-adjoint.
        v=z[:,:,2];l+=angle_der(self.D.T,v)-self.tq*tc.cross_z(v)
        v=z[:,:,3];u+=rad_der(self.V.T,v)
        v=z[:,:,4];u+=angle_der(self.D.T,v)-self.tq*tc.cross_z(v)
        v=z[:,:,5];l+=angle_der(self.E.T,v)-angle_der(self.D.T,2*self.tq*tc.cross_z(v))
        l-=self.tqq*tc.cross_z(v);l+=self.tq**2*tc.cross_z(tc.cross_z(v))
        return self.b.pull(l,u)


class Problem:
    def __init__(self,world,sp):
        self.w=world;self.sp=dict(sp);sp=self.sp
        if world.family=="ray-corrected":sp["gram_weight"]*=1.36
        elif world.family=="curvature-conditioned":sp["curvature_weight"]*=1.85;sp["chord_weight"]*=1.50
        donor=world.donor;h=donor.half;c=donor.center
        qc=np.linspace(c-h,c+h,sp["angular_train"])
        ext=2*np.pi*(np.arange(sp["exterior_angles"])+.19)/sp["exterior_angles"]
        fixed=[]
        for lo,hi in ((.027,.083),(.117,.243)):
            t=np.linspace(lo,hi,9);fixed.extend(donor.psi_at_longitude(t,0.));fixed.extend(donor.psi_at_longitude(t+np.pi,0.))
        self.q=np.sort(np.r_[.009,qc,qc+np.pi,ext,fixed])
        self.q=self.q[np.r_[True,np.diff(self.q)>.00012]]
        bg=self.bg=int(np.argmin(abs(self.q-.009)));self.mask=abs(self.q-c)<=h+1e-12
        self.v=np.unique(np.r_[np.linspace(0,tc.L,sp["radial_train"]),
                .003,.008,.012,tc.L-.012,tc.L-.008,tc.L-.003])
        D=differential(self.q,1,2*np.pi);E=differential(self.q,2,2*np.pi)
        t=donor.values(self.q,0.)[0];v=np.mod(t,np.pi);free=(abs(v-1.10)<.82)|(abs(v-.055)<.025)|(abs(v-.18)<.06)
        D[~free]=0;E[~free]=0;D[bg]=0;E[bg]=0
        self.tiles=[Tile(world,i,self.q,self.v,0.,(D,E,differential(self.v,1))) for i in range(2)]
        xx,qq=np.meshgrid(np.linspace(.03,.97,7),self.q,indexing="ij")
        self.cores=[world.chart(j,xx,qq,0.) for j in (0,2)]
        r,a=np.indices(world.z.shape[1:3]);self.pen=(1+(r/4)**2+(a/6)**2)[None,:,:,None]+np.zeros_like(world.z)
        self.old=world.chart(0,np.array([1.]),np.array([donor.center]),0.)[0,0]

    def prepare(self,z,ref):
        sp=self.sp;self.z=z.copy()
        self.js=[tile.words(z[i]) for i,tile in enumerate(self.tiles)]
        self.rs=[Rows(j,self.bg,self.mask,sp) for j in self.js]
        ls=dict(inverse_radius=sp["inverse_radius"],gram_weight=0.,curvature_weight=sp["curvature_weight"],
                placement_weight=sp["placement_weight"],placement_radius=.040,witness_weight=0.,witness_distance=.91)
        scale=1/np.sqrt(2*len(self.q)*len(self.v))
        self.loc=[phys.Local(j,t.guide,ls,scale,t.guide,self.old,0.) for j,t in zip(self.js,self.tiles)]
        self.ch=phys.Chords([*self.js,*self.cores],sp["inverse_radius"],scale*sp["chord_weight"])
        return np.concatenate([*[s.r.ravel() for s in self.rs],*[s.r.ravel() for s in self.loc],self.ch.r,
                (sp["regularizer"]*self.pen*z).ravel(),sp["predictor"]*(z-ref).ravel()])

    def mat(self,d):
        x=d.reshape(self.z.shape);js=[t.mat(x[i]) for i,t in enumerate(self.tiles)]
        flat=np.concatenate([a.reshape(-1,6,3) for a in js]+[np.zeros_like(a).reshape(-1,6,3) for a in self.cores])
        return np.concatenate([*[s.mat(j).ravel() for s,j in zip(self.rs,js)],
            *[s.jvp(j,0*j).ravel() for s,j in zip(self.loc,js)],self.ch.forward(flat),
            (self.sp["regularizer"]*self.pen*x).ravel(),self.sp["predictor"]*d.ravel()])

    def adj(self,y):
        ix=0;force=[]
        for s in self.rs:
            n=s.r.size;force.append(s.adj(y[ix:ix+n].reshape(s.r.shape)));ix+=n
        for i,L in enumerate(self.loc):
            n=L.r.size;a,_=L.vjp(y[ix:ix+n].reshape(L.r.shape));force[i]+=a;ix+=n
        d=self.ch.transpose(y[ix:ix+self.ch.size]);ix+=self.ch.size;off=0;out=np.zeros_like(self.z)
        for i,(t,a) in enumerate(zip(self.tiles,force)):
            n=a.size//18;a+=d[off:off+n].reshape(a.shape);off+=n;out[i]=t.adj(a)
        n=out.size
        return (out+self.sp["regularizer"]*self.pen*y[ix:ix+n].reshape(out.shape)+self.sp["predictor"]*y[ix+n:].reshape(out.shape)).ravel()

    def optimize(self,z):
        ref=z.copy();sp=self.sp;damp=sp["damping"];hist=[]
        for it in range(sp["iterations"]):
            r=self.prepare(z,ref);cost=float(r@r)
            L=LinearOperator((len(r),z.size),matvec=self.mat,rmatvec=self.adj,dtype=float)
            d=lsmr(L,-r,damp=damp,atol=3e-5,btol=3e-5,maxiter=sp["linear_iterations"])[0].reshape(z.shape)
            amp=min(1.,sp["step_radius"]/max(np.linalg.norm(d),1e-16));ok=0.
            for i in range(sp["line_search"]):
                trial=z+amp*d
                try:
                    v=self.prepare(trial,ref)
                    if np.isfinite(v).all() and v@v<cost:z=trial;ok=amp;break
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):pass
                amp*=.5
            hist.append(dict(iteration=it,objective=cost,accepted=ok));damp=max(.00002,.75*damp) if ok else min(3.,3*damp)
        v=self.prepare(z,ref);eps=max(r.peak for r in self.rs)
        return z,dict(objective=float(v@v),iterations=hist,all_static_coefficients=z.size,static_peak=eps,
               sufficient_full_phase_gram_bound=2*eps/(1-eps) if eps<1 else None,
               necessary_one_cell_from_required_tolerance=1e-6/(1-1e-6),
               lips=[dict(side=i,delta_mixed=r.delta_a,delta_angular=r.delta_b,static_relative_operator=r.peak,
                   worst_physical_l=float(self.v[r.case[0]]),worst_material_psi=float(self.q[self.mask][r.case[1]]),
                   true_vector_exit_residual=t.b.error,endpoint_matrix_minimum_singular=t.b.minimum_singular,
                   maximum_three_d_root=float(np.max(np.linalg.norm(t.b.c,axis=1))))
                        for i,(r,t) in enumerate(zip(self.rs,self.tiles))],
               static_complete_inverse_chord=self.ch.maximum)


# Each lip model binds its own controls and moment equations. The grid
# and both tile initializers use the same transported tangent conventions.
def density_beam_type(module, control, Density, Arc, previous, SimpleNamespace):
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
    Beam.__module__, Beam.__qualname__ = module, "Beam"
    return Beam


def cartesian_lip_grid(Beam, control, self,side,local,qs,alpha):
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


def reserved_density_world_type(module, Beam, control, moment, previous, radial_rule, stencil):
    class World(previous.World):
        density_class=moment.Density
        quadrature=staticmethod(radial_rule.quadrature)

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
            return stencil.cartesian_lip_grid(Beam, control, self,side,local,qs,alpha)
    World.__module__, World.__qualname__ = module, "World"
    return World


def initialize_density_tile(Beam, self,world,side,q,v,alpha,Ds):
    self.b=Beam(world,side,q,alpha,v,world.radial_q);self.side=side
    self.D,self.E,self.V=Ds;self.t=self.b.t
    p=world.donor.values(q,alpha);self.dp=tc.rotation(p[7],self.t,True);self.dd=tc.rotation(p[8],self.t,True)
    self.tq=p[1][None,:,None];self.tqq=p[2][None,:,None];self.guide=self.make(self.b.local,self.b.U,True)


def initialize_core_tile(Beam, self,world,side,q,v,alpha,Ds):
    self.b=Beam(world,side,q,alpha,v,world.radial_q);self.side=side
    self.D,self.E,self.V=Ds;self.t=self.b.t
    p=self.b.core;self.dp=tc.rotation(p[7],self.t,True);self.dd=tc.rotation(p[8],self.t,True)
    self.tq=p[1][None,:,None];self.tqq=p[2][None,:,None];self.guide=self.make(self.b.local,self.b.U,True)
