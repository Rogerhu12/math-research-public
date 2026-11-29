"""Continuous-length central primitive, the original real matching collars and two periodic cores."""
from collections import OrderedDict
from types import SimpleNamespace
import numpy as np
import safe_polynomial_material_torus as polynomial
import consistent_prefix_five_arc_world as base
import mixed_type_lip_world as original
from continuous_dwell_cartesian_position import Words,Model
control=original.control
size,lift=base.size,base.lift
tc=base.tc


def observe(w,m):
    s=m.stats(w.radial_q)
    w.minimum_dwell_moment_singular=min(getattr(w,"minimum_dwell_moment_singular",np.inf),s["minimum_unscaled_four_anchor_moment_singular"])
    w.min_root_singular=min(w.min_root_singular,s["minimum_scaled_physical_length_covariance"])
    w.min_physical_cov=min(w.min_physical_cov,s["minimum_unscaled_covariance_around_returned_mean"])
    w.min_margin=min(w.min_margin,s["actual_full_six_hull_minimum"])
    w.min_reserve_length=min(w.min_reserve_length,s["minimum_reserved_length"])
    w.max_reserve_length=max(w.max_reserve_length,s["maximum_reserved_length"])
    w.max_reserve_side=max(w.max_reserve_side,float(np.max(abs(m.goal[2].v-m.rhs[3].v))))
    w.max_waypoint_deflection=max(w.max_waypoint_deflection,s["maximum_world_axis_yaw_excursion"])
    w.yaw_min=min(w.yaw_min,s["minimum_yaw"]);w.yaw_max=max(w.yaw_max,s["maximum_yaw"])
    w.max_transverse_k=max(w.max_transverse_k,s["maximum_true_transverse_curvature"],m.curvature_seen)
    w.max_arc_defect=max(w.max_arc_defect,m.tangent_error);w.max_inverse_error=max(w.max_inverse_error,m.inverse_error)
    w.max_root=max(w.max_root,s["actual_endpoint_error"])


class Shell:
    def __init__(self,w,side,alpha):
        self.w=w;self.side=side;self.alpha=alpha;self.edge=w.edge
        self.collar=w.collar(side,alpha);self.cache=OrderedDict()
    def model(self,q):
        key=q.tobytes()
        if key not in self.cache:
            word=Words(self.w,q,self.alpha).values(self.w.z[self.side])
            self.cache[key]=Model(self.w,self.side,self.collar,q,word)
            if len(self.cache)>6:self.cache.popitem(last=False)
        self.cache.move_to_end(key)
        return self.cache[key]
    def physical(self,l,q,pair=False,model=None):
        if pair:l,q=np.broadcast_arrays(np.asarray(l),np.asarray(q))
        else:l,q=np.broadcast_arrays(np.asarray(l)[:,None],np.asarray(q)[None,:])
        shape=l.shape;lv=l.ravel();qv=q.ravel()
        mask=(lv>self.edge)&(lv<control.L-self.edge)
        dtype=float if model is None else np.result_type(model.sc.v)
        out=np.empty((len(lv),6,3),dtype=dtype)
        if np.any(mask):
            if model is None:
                uq,idx=np.unique(qv[mask],return_inverse=True)
                m=self.model(uq)
            else:
                m=model;idx=np.searchsorted(m.q,qv[mask])
            j=m.read(lv[mask]-self.edge,idx);out[mask]=j
            if model is None:observe(self.w,m)
        if np.any(~mask):
            v=lv[~mask];lower=v>self.edge
            j=self.collar.sample_pairs(np.where(lower,control.L-v,v),qv[~mask])
            j[lower,0,2]-=control.H;j[lower,1,:]*=-1;j[lower,4,:]*=-1
            out[~mask]=j
        return out.reshape(shape+(6,3))


class World(polynomial.World):
    def shell(self,side,alpha):
        if self.cache_words is not self.z:
            self.cache.clear();self.cache_words=self.z
        key=side,float(alpha)
        if key not in self.cache:
            self.cache[key]=Shell(self,side,alpha)
            if len(self.cache)>8:self.cache.popitem(last=False)
        self.cache.move_to_end(key)
        return self.cache[key]


class Tile:
    def __init__(self,world,side,q,v,alpha,Ds):
        self.w=world;self.side=side;self.q=q;self.v=v;self.alpha=alpha
        self.shell=Shell(world,side,alpha);self.control=Words(world,q,alpha)
        self.b=SimpleNamespace(t=world.donor.values(q,alpha)[0])
        self.guide=self.words(world.z[side])
    def words(self,z):
        self.word=self.control.values(z);self.columns=None
        self.model=Model(self.w,self.side,self.shell.collar,self.q,self.word)
        return self.shell.physical(self.v,self.q,model=self.model)
    def derivatives(self):
        if self.columns is not None:return self.columns
        n=len(self.word);nq=len(self.q);h=1.e-24
        # Each group is an independent constant material-word perturbation.
        # All groups use original physical collars, central coefficients and phase.
        group=np.repeat(np.arange(n),nq);q=np.tile(self.q,n)
        shifted=[type(v)(np.tile(v.v,n)+1j*h*(group==j),np.tile(v.d,n),np.tile(v.dd,n))
                 for j,v in enumerate(self.word)]
        model=Model(self.w,self.side,self.shell.collar,q,shifted)
        central=(self.v>self.w.edge)&(self.v<control.L-self.w.edge)
        l=self.v[central]-self.w.edge
        cur=model.read(np.repeat(l,len(q)),np.tile(np.arange(len(q)),len(l)))
        col=cur.imag.reshape(len(l),n,nq,6,3)/h
        self.columns=np.zeros((n,len(self.v),nq,6,3))
        self.columns[:,central]=np.swapaxes(col,0,1)
        return self.columns
    def mat(self,z):
        word=self.control.values(z)
        result=np.zeros_like(self.guide)
        for h,col in zip(word,self.derivatives()):
            result+=col*h.v[None,:,None,None]
            for a,b,f in ((2,0,1.),(4,1,1.),(5,2,2.)):
                result[:,:,a]+=f*col[:,:,b]*h.d[None,:,None]
            result[:,:,5]+=col[:,:,0]*h.dd[None,:,None]
        return result
    def adj(self,f):
        allrows=[]
        for c in self.derivatives():
            zero=np.einsum("lqpc,lqpc->q",c,f)
            one=sum(k*np.einsum("lqc,lqc->q",c[:,:,a],f[:,:,b]) for a,b,k in ((0,2,1.),(1,4,1.),(2,5,2.)))
            two=np.einsum("lqc,lqc->q",c[:,:,0],f[:,:,5])
            allrows.append((zero,one,two))
        return self.control.adj([np.stack(a,axis=-1) for a in zip(*allrows)])
