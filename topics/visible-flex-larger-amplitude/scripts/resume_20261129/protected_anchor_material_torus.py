"""Retained final four-anchor densities and five-arc words and true Cartesian six-jets on the finite polynomial core."""
from types import SimpleNamespace
import numpy as np
import consistent_prefix_five_arc_world as base
import mixed_type_lip_world as original
import reserved_five_arc_endpoint_cone as cone
import safe_polynomial_material_torus as polynomial
import protected_anchor_moment_density as density

control=original.control
size,lift=base.size,base.lift
tc=base.tc


class Beam(original.Beam):
    def words(self,z):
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

    def observe(self):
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


class Shell(base.Shell):
    def __init__(self,world,side,alpha,linearize=False):
        self.w=world;self.side=side;self.alpha=alpha;self.edge=world.edge
        self.basis=b=world.basis;self.collar=world.collar(side,alpha)
        self.beam=Beam(world,side,b.q,alpha,b.l,world.radial_q,derivatives=linearize)
        C,T=self.collar.edge_data(b.q)
        self.ref=base.baseline(b.l,C,T,self.edge,False)[...,0,:]
        self.install()


class World(polynomial.World):
    def shell(self,side,alpha):
        if self.cache_words is not self.z:
            self.cache.clear();self.cache_words=self.z
        key=side,float(alpha)
        if key not in self.cache:
            self.cache[key]=Shell(self,side,alpha)
            if len(self.cache)>8:self.cache.popitem(last=False)
        self.cache.move_to_end(key)
        self.cache[key].beam.observe()
        return self.cache[key]


class Tile(base.Tile):
    def __init__(self,world,side,q,v,alpha,Ds):
        self.shell=s=Shell(world,side,alpha,True)
        self.q=q;self.v=v;self.b=base.BeamSummary(s.beam,world.donor.values(q,alpha)[0])
        self.central=(v>s.edge)&(v<control.L-s.edge)
        self.L,self.Q=s.rates(v[self.central],q)
        self.guide=s.physical(v,q)
        self.fixed=self.guide.copy()
        if np.any(self.central):
            C,T=s.collar.edge_data(q)
            self.fixed[self.central]=base.baseline(v[self.central],C,T,s.edge,False)
