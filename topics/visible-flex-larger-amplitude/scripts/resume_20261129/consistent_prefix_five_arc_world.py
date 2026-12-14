"""One C2 Cartesian shell. Collars and the central interpolation share full spatial two-jets."""
from functools import lru_cache
from collections import OrderedDict
import numpy as np
from scipy.interpolate import CubicSpline,make_interp_spline
import mixed_type_lip_world as original
import consistent_macro_material_director as director
import consistent_macro_cauchy_position as cauchy
import ruled_closed_lip_geometry as geometry
import travelling_cell_unit_tangent as tc

control=original.control
size,lift=control.size,control.lift
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def baseline(l,C,T,edge,pair):
    v=(l-edge)/(control.L-2*edge);length=control.L-2*edge
    V=(v-2*v**3+v**4,1-6*v*v+4*v**3,(-12*v+12*v*v)/length)
    H=(v**3*(10-15*v+6*v*v),30*v*v*(1-v)**2/length,60*v*(1-v)*(1-2*v)/length**2)
    out=[]
    for a,b in ORDERS:
        t=V[a][...,None] if pair else V[a][:,None,None]
        factor=t*(length if a==0 else 1.)
        current=factor*T[b]
        if a==0:current=current+C[b]
        if b==0:current[...,2]-=control.H*(H[a] if pair else H[a][:,None])
        out.append(current)
    return np.stack(out,axis=-2)


class Basis:
    def __init__(self,world):
        sp=world.sp
        count=max(13,2*sp["radial_train"]+1)
        self.l=np.linspace(world.edge,control.L-world.edge,count)
        self.q=np.linspace(0.,2*np.pi,max(64,2*(sp["angular_train"]+sp["exterior_angles"])),endpoint=False)
        bottom=np.zeros(count)
        ends=[(1,bottom),(2,bottom)]
        self.radial=make_interp_spline(self.l,np.eye(count),k=5,axis=0,bc_type=(ends,ends))
        eye=np.eye(len(self.q))
        self.angular=CubicSpline(np.r_[self.q,2*np.pi],np.vstack((eye,eye[:1])),axis=0,bc_type="periodic")


class Shell:
    def __init__(self,world,side,alpha,linearize=False):
        self.w=world;self.side=side;self.alpha=alpha;self.edge=world.edge
        self.basis=b=world.basis;self.collar=world.collar(side,alpha)
        self.beam=original.Beam(world,side,b.q,alpha,b.l,world.radial_q,derivatives=linearize)
        C,T=self.collar.edge_data(b.q)
        self.ref=baseline(b.l,C,T,self.edge,False)[...,0,:]
        self.install()

    def install(self):
        a=self.beam.pos-self.ref
        b=self.beam
        raw_integral=b.arc.pre_pos+b.arc.integral(b.A.T*b.d.residual_density[...,None])
        raw=b.P[None,:,:]+tc.rotation(b.upper[None,:,:]+b.localize(raw_integral),b.t)
        self.endpoint=float(np.max(np.linalg.norm(raw[[0,-1]]-self.ref[[0,-1]],axis=-1)))
        self.residual=a.copy()
        self.residual[[0,-1]]=0.
        self.w.maximum_node_endpoint_correction=max(self.w.maximum_node_endpoint_correction,self.endpoint)

    def rates(self,l,q):
        b=self.basis
        return [b.radial(l,nu=k) for k in range(3)],[b.angular(np.mod(q,2*np.pi),nu=k) for k in range(3)]

    def interpolated(self,l,q,coeff,pair):
        L,Q=self.rates(l,q)
        if pair:
            return np.stack([np.einsum("ij,jkc,ik->ic",L[a],coeff,Q[b],optimize=True) for a,b in ORDERS],axis=-2)
        return np.stack([np.einsum("ij,jkc,nk->inc",L[a],coeff,Q[b],optimize=True) for a,b in ORDERS],axis=-2)

    def physical(self,l,q,pair=False):
        l=np.asarray(l);q=np.asarray(q)
        if pair:l,q=np.broadcast_arrays(l,q)
        mask=(l>self.edge)&(l<control.L-self.edge)
        shape=l.shape if pair else (len(l),len(q))
        ans=np.empty(shape+(6,3))
        if np.any(mask):
            qq=q[mask] if pair else q
            C,T=self.collar.edge_data(qq)
            ans[mask]=baseline(l[mask],C,T,self.edge,pair)+self.interpolated(l[mask],qq,self.residual,pair)
        if np.any(~mask):
            v=l[~mask];lower=v>self.edge
            inward=np.where(lower,control.L-v,v)
            j=self.collar.sample_pairs(inward,q[~mask]) if pair else self.collar.sample_pairs(inward[:,None],q[None,:])
            j[lower,...,0,2]-=control.H
            j[lower,...,1,:]*=-1.;j[lower,...,4,:]*=-1.
            ans[~mask]=j
        return ans


class World(original.World):
    def __init__(self,sp,family,design,z,level=1.):
        super().__init__(sp,family,design,z,level)
        self.donor=director.Director(max(80,round(sp["director_divisions"]*level)))
        self.guide=geometry.Guide(self.donor,height=self.height,translated=True)
        self.basis=Basis(self);self.cache=OrderedDict();self.cache_words=None
        self.maximum_node_endpoint_correction=0.

    def collar(self,side,alpha):
        key=side,float(alpha)
        if key in self.gc_cache:
            self.gc_cache.move_to_end(key);return self.gc_cache[key]
        if key in self.gc_failures:raise ArithmeticError(self.gc_failures[key])
        try:
            wave=cauchy.Collar(self.donor,side,alpha,self.height,self.width,self.pad,self.gamma,
                        self.donor.divisions,max(12,round(self.sp["gc_panels"]*self.level)))
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            self.gc_failures[key]=str(exc);raise
        self.gc_cache[key]=wave;self.gc_reports[key]=wave.report()
        if len(self.gc_cache)>8:self.gc_cache.popitem(last=False)
        return wave

    def shell(self,side,alpha):
        if self.cache_words is not self.z:
            self.cache.clear();self.cache_words=self.z
        key=side,float(alpha)
        if key not in self.cache:
            self.cache[key]=Shell(self,side,alpha)
            if len(self.cache)>8:self.cache.popitem(last=False)
        self.cache.move_to_end(key)
        return self.cache[key]

    @staticmethod
    def material(j,first,second,pair):
        # Pull the physical l derivatives back through one and the same
        # material clock, including the sign of the reversed inner lip.
        f=first[...,None] if pair else first[:,None,None]
        d=second[...,None] if pair else second[:,None,None]
        ans=j.copy();ans[...,1,:]=f*j[...,1,:];ans[...,4,:]=f*j[...,4,:]
        ans[...,3,:]=f*f*j[...,3,:]+d*j[...,1,:]
        return ans

    def grid(self,side,local,qs,alpha):
        r=local if side==0 else 1-local
        l,lp,lpp=control.clock(r)
        return self.material(self.shell(side,alpha).physical(l,qs),lp*(1-2*side),lpp,False)

    def chart(self,piece,local,psi,alpha):
        x,q=np.broadcast_arrays(np.asarray(local),np.asarray(psi))
        if piece in (0,2):
            j=geometry.chart(self.guide,piece,x,q,alpha)
            if piece==2:j[...,0,2]-=control.H-.40
            return j
        side=(piece-1)//2
        if x.ndim==2 and np.all(x==x[:,:1]) and np.all(q==q[:1,:]):
            return self.grid(side,x[:,0],q[0],alpha)
        xx=x.ravel();qq=q.ravel();parts=[];shell=self.shell(side,alpha)
        for start in range(0,len(xx),384):
            sub=xx[start:start+384];angle=qq[start:start+384]
            l,p,pp=control.clock(sub if side==0 else 1-sub)
            j=shell.physical(l,angle,True)
            parts.append(self.material(j,p*(1-2*side),pp,True))
        return np.concatenate(parts).reshape(x.shape+(6,3))

    def read_pairs(self,x,q,alpha):
        x,q=np.broadcast_arrays(np.asarray(x),np.asarray(q));shape=x.shape
        xx=np.mod(x.ravel(),4.);qq=q.ravel();integer=np.floor(xx).astype(int)
        result=np.empty((len(xx),6,3))
        for i in range(4):
            mask=integer==i
            if np.any(mask):result[mask]=self.chart(i,xx[mask]-i,qq[mask],alpha)
        return result.reshape(shape+(6,3))

    def read(self,x,q,alpha):
        x,q=np.broadcast_arrays(np.asarray(x),np.asarray(q))
        if x.ndim!=2 or not np.all(x==x[:,:1]) or not np.all(q==q[:1,:]):
            return self.read_pairs(x,q,alpha)
        xx=x[:,0]%4;which=xx.astype(int);out=np.empty(x.shape+(6,3))
        for i in range(4):
            m=which==i
            if np.any(m):out[m]=self.chart(i,x[m]%1,q[m],alpha)
        return out


class BeamSummary:
    def __init__(self,beam,longitude):
        self.source=beam;self.t=longitude
    def __getattr__(self,name):
        return getattr(self.source,name)


class Tile:
    def __init__(self,world,side,q,v,alpha,Ds):
        self.shell=s=Shell(world,side,alpha,True)
        self.q=q;self.v=v;self.b=BeamSummary(s.beam,world.donor.values(q,alpha)[0])
        self.central=(v>s.edge)&(v<control.L-s.edge)
        self.L,self.Q=s.rates(v[self.central],q)
        self.guide=s.physical(v,q)
        self.fixed=self.guide.copy()
        if np.any(self.central):
            C,T=s.collar.edge_data(q)
            self.fixed[self.central]=baseline(v[self.central],C,T,s.edge,False)

    def render(self,coeff):
        z=np.zeros_like(self.guide)
        if np.any(self.central):
            z[self.central]=np.stack([np.einsum("ij,jkc,nk->inc",self.L[a],coeff,self.Q[b],optimize=True) for a,b in ORDERS],axis=-2)
        return z

    def words(self,z):
        self.shell.beam.words(z);self.shell.install()
        return self.fixed+self.render(self.shell.residual)

    def mat(self,z):
        s=self.shell;b=s.beam
        local,_=b.directional(z)
        coeff=tc.rotation(local,b.t);coeff[[0,-1]]=0.
        return self.render(coeff)

    def adj(self,j):
        s=self.shell;b=s.beam;force=np.zeros_like(s.residual)
        for i,(a,k) in enumerate(ORDERS):
            force+=np.einsum("ij,inc,nk->jkc",self.L[a],j[self.central,...,i,:],self.Q[k],optimize=True)
        force[[0,-1]]=0.
        y=tc.rotation(force,b.t,True)
        return b.pull(y,np.zeros_like(y))


# Five-arc variants supply their own cone, density and local classes.
def five_arc_words(SimpleNamespace, cone, control, density, tc, self,z):
    angular=self.angular_word(z)
    raw=angular[:,:control.NC,0]
    parameters,base_margin,final_margin,active=cone.safe_words(raw,self.w,self.goal)
    self.sensitivity=np.ones_like(raw)
    self.base_masses=base_margin;self.final_masses=final_margin;self.positive_four=active
    self.theta=parameters[:,0];self.curve=curve=control.Trace(parameters)
    W=self.evaluate(self.rb,angular[:,control.NC:])[...,0]
    T,ts,speed,_,_=curve.eval(self.sg)
    self.A=SimpleNamespace(T=T,ts=ts,speed=speed)
    self.d=density.Density(self.s,self.weights,T,W,speed,self.goal,parameters,self.w.central,self.w.theta,active)
    arc=self.arc=control.Arc(self.s,self.d.residual_density,self.v,curve)
    if np.any(~np.isfinite(arc.pq)) or np.any(arc.pq<=0):
        raise ArithmeticError("five-arc inverse physical speed is not representable at the requested material point")
    flow=T*self.d.residual_density[...,None]
    self.vel=arc.true*arc.pre_speed[...,None]+flow[arc.i,arc.q]*(1-arc.t[...,None])+flow[arc.i+1,arc.q]*arc.t[...,None]
    self.local=self.upper[None,:,:]+self.localize(arc.pre_pos+arc.integral(flow))
    self.local=np.where(self.active[:,None,None],self.local,self.sleeve_position)
    self.U=np.where(self.active[:,None,None],self.localize(arc.true),self.sleeve_tangent)
    self.pos=self.P[None,:,:]+tc.rotation(self.local,self.t)
    self.tangent=tc.rotation(self.U,self.t)
    self.param_x=[];self.param_u=[]
    for k in range(control.NC if self.derivatives else 0):
        du=raw.astype(complex);du[:,k]+=1.e-24j
        perturbed=cone.safe_words(du,self.w,self.goal)[0]
        shifted=control.Trace(perturbed)
        TZ=shifted.eval(self.sg)[0]
        dT=TZ.imag/1.e-24
        dp=self.d.parameter_change(perturbed,TZ,W,self.goal,self.w.central,1.e-24)
        upper,_,_,mc,pc=shifted.eval(arc.sq)
        ds=-(mc.imag/1.e-24+arc.integral(dp[...,None])[...,0])/arc.pq
        dx=pc.imag/1.e-24+arc.integral(dT*self.d.residual_density[...,None]+T*dp[...,None])+self.vel*ds[...,None]
        self.param_x.append(self.localize(dx));self.param_u.append(self.localize(upper.imag/1.e-24+arc.ts*ds[...,None]))
    self.param_x=np.asarray(self.param_x);self.param_u=np.asarray(self.param_u)
    self.max_actual_yaw_motion=float(np.max(abs(parameters[:,3:])))
    self.c=self.d.c;self.error=self.d.error;self.minimum_singular=self.d.minimum_singular
    self.observe()


def observe_beam(self):
    self.w.min_root_singular=min(self.w.min_root_singular,self.d.minimum_singular)
    self.w.max_root=max(self.w.max_root,self.d.error)
    self.w.min_reserve_length=min(self.w.min_reserve_length,float(np.min(self.curve.full_mass)))
    self.w.max_reserve_length=max(self.w.max_reserve_length,float(np.max(self.curve.full_mass)))
    self.w.max_reserve_side=max(self.w.max_reserve_side,float(np.max(abs(self.curve.full_vector[:,2]))))
    self.w.max_waypoint_deflection=max(self.w.max_waypoint_deflection,float(self.max_actual_yaw_motion))
    self.w.yaw_min=min(self.w.yaw_min,float(np.min(self.theta)))
    self.w.yaw_max=max(self.w.yaw_max,float(np.max(self.theta)))
    self.w.max_arc_defect=max(self.w.max_arc_defect,float(np.max(np.linalg.norm(self.vel/self.arc.pq[...,None]-self.arc.true,axis=-1))))
    self.w.min_physical_cov=min(self.w.min_physical_cov,self.d.physical_minimum_singular)
    self.w.min_factor=min(self.w.min_factor,float(np.min(self.d.lam)))
    self.w.min_margin=min(self.w.min_margin,float(np.min(self.d.remaining_margin)))
    self.w.max_inverse_error=max(self.w.max_inverse_error,self.arc.inverse_error)
    self.w.max_transverse_k=max(self.w.max_transverse_k,float(np.max(np.linalg.norm(self.A.ts,axis=-1)/self.d.p)))


def initialize_shell(Beam, base, self,world,side,alpha,linearize=False):
    self.w=world;self.side=side;self.alpha=alpha;self.edge=world.edge
    self.basis=b=world.basis;self.collar=world.collar(side,alpha)
    self.beam=Beam(world,side,b.q,alpha,b.l,world.radial_q,derivatives=linearize)
    C,T=self.collar.edge_data(b.q)
    self.ref=base.baseline(b.l,C,T,self.edge,False)[...,0,:]
    self.install()


def cached_shell(Shell, self,side,alpha):
    if self.cache_words is not self.z:
        self.cache.clear();self.cache_words=self.z
    key=side,float(alpha)
    if key not in self.cache:
        self.cache[key]=Shell(self,side,alpha)
        if len(self.cache)>8:self.cache.popitem(last=False)
    self.cache.move_to_end(key)
    self.cache[key].beam.observe()
    return self.cache[key]


def install_cartesian_tile(Shell, base, control, self,world,side,q,v,alpha,Ds):
    self.shell=s=Shell(world,side,alpha,True)
    self.q=q;self.v=v;self.b=base.BeamSummary(s.beam,world.donor.values(q,alpha)[0])
    self.central=(v>s.edge)&(v<control.L-s.edge)
    self.L,self.Q=s.rates(v[self.central],q)
    self.guide=s.physical(v,q)
    self.fixed=self.guide.copy()
    if np.any(self.central):
        C,T=s.collar.edge_data(q)
        self.fixed[self.central]=base.baseline(v[self.central],C,T,s.edge,False)
