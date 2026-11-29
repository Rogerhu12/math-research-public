"""Two enlarged material annuli and two central strong-end fields on one fixed finite director."""
from collections import OrderedDict
from types import SimpleNamespace
import numpy as np
import prescribed_exit_material_torus as previous
from continuous_dwell_cartesian_position import Words
from strong_end_four_moment_position import Model,extra
from strong_end_clamped_normal_profiles import EXTRA
from prescribed_exit_cartesian_shoulders import Shoulder,clock
import curved_dwell_sphere_torus as r122
import full_polynomial_material_director as donor_model
import ruled_closed_lip_geometry as core_geometry
from curved_dwell_bernstein_primitives import CURVE_WORDS
import compensated_common_roll_torus as original

control,tc=previous.control,previous.tc

def size(sp):
    sides,r,a,t,c=previous.size(sp)
    return sides,r+extra(sp),a,t,c

def lift(z,sp):
    out=np.zeros(size(sp))
    old=r122.lift(z[:,:-EXTRA],sp)
    out[:,:-EXTRA]=old
    angular,temporal=z.shape[2:4]
    out[:,-EXTRA:,:angular,:temporal]=z[:,-EXTRA:]
    return out


class Shell(previous.Shell):
    def model(self,q):
        key=q.tobytes()
        if key not in self.cache:
            word=Words(self.w,q,self.alpha).values(self.w.z[self.side])
            self.cache[key]=Model(self.w,self.side,self.collar,q,word,self.alpha)
            if len(self.cache)>6:
                self.cache.popitem(last=False)
        self.cache.move_to_end(key)
        return self.cache[key]

class Tile(previous.Tile):
    def __init__(self,world,side,q,v,alpha,Ds):
        self.w=world
        self.side=side
        self.q=q
        self.v=v
        self.alpha=alpha
        self.shell=Shell(world,side,alpha)
        self.control=Words(world,q,alpha)
        self.b=SimpleNamespace(t=world.donor.values(q,alpha)[0])
        self.guide=self.words(world.z[side])

    def words(self,z):
        self.word=self.control.values(z)
        self.columns=None
        self.model=Model(self.w,self.side,self.shell.collar,self.q,self.word,self.alpha)
        return self.shell.physical(self.v,self.q,model=self.model)

    def derivatives(self):
        if self.columns is not None:
            return self.columns
        n=len(self.word)
        h=1.e-24
        central=(self.v>self.w.edge)&(self.v<control.L-self.w.edge)
        l=self.v[central]-self.w.edge
        self.columns=np.zeros((n,len(self.v),len(self.q),6,3))
        for start in range(0,n,4):
            ids=np.arange(start,min(start+4,n))
            group=np.repeat(ids,len(self.q))
            q=np.tile(self.q,len(ids))
            shifted=[type(v)(np.tile(v.v,len(ids))+1j*h*(group==j),np.tile(v.d,len(ids)),
                            np.tile(v.dd,len(ids))) for j,v in enumerate(self.word)]
            model=Model(self.w,self.side,self.shell.collar,q,shifted,self.alpha,column_base=self.model)
            res=model.read(np.repeat(l,len(q)),np.tile(np.arange(len(q)),len(l)))
            col=res.imag.reshape(len(l),len(ids),len(self.q),6,3)/h
            for off,wordid in enumerate(ids):
                self.columns[wordid,central]=col[:,off]
        return self.columns

class AffineShoulder(Shoulder):
    def incoming(self,q):
        a=np.zeros((len(q),3))
        return [[a,a,a] for _ in range(3)]

    def native_pairs(self,l,q):
        B,U=self.base(q,0.)
        return np.stack((B[0]+l[:,None]*U[0],U[0],B[1]+l[:,None]*U[1],
                         0*U[0],U[1],B[2]+l[:,None]*U[2]),axis=1)

    def matching_pairs(self,l,q):
        t,ds,dds=clock(l,self.w,self.p,self.d)
        B,U=self.base(q,self.w)
        return np.stack((B[0]+(self.d*t)[:,None]*U[0],ds[:,None]*U[0],
                         B[1]+(self.d*t)[:,None]*U[1],dds[:,None]*U[0],
                         ds[:,None]*U[1],B[2]+(self.d*t)[:,None]*U[2]),axis=1)

    def native_constraints(self):
        q=np.linspace(0.,2*np.pi,self.world.sp["probe_angles"],endpoint=False)
        delta=(self.native_pairs(0*q,q)-self.straight(*self.base(q,0.)),
               self.native_pairs(0*q+self.w,q)-self.matching_pairs(0*q+self.w,q),
               self.matching_pairs(0*q+self.edge,q)-self.straight(*self.edge_data(q)))
        out=dict(actual_kind="affine continuation of the same finite material core")
        for k,v in zip(("mouth","radial_clock_start","central_rim"),delta):
            n=np.linalg.norm(v,axis=-1)
            at=np.argmax(n,axis=0)
            out[k]=dict(maximum=n[at,np.arange(6)].tolist(),angle=q[at].tolist())
        return out


class World(previous.World):
    def __init__(self,sp,family,design,z,level=1.):
        super().__init__(sp,family,design,z,level)
        self.gamma=0.
        self.donor=donor_model.Director(sp["strong_fixed_director_intervals"])
        self.guide=core_geometry.Guide(self.donor,height=self.height,translated=True)
        self.cache.clear();self.target_shoulders.clear();self.cache_words=None
        self.gc_reports.clear();self.gc_cache.clear();self.gc_failures.clear()

    def collar(self,side,alpha):
        key=side,float(alpha)
        if key not in self.target_shoulders:
            self.target_shoulders[key]=AffineShoulder(self,side,float(alpha),None)
            if len(self.target_shoulders)>12:self.target_shoulders.popitem(last=False)
        self.target_shoulders.move_to_end(key)
        return self.target_shoulders[key]

    def shell(self,side,alpha):
        if self.cache_words is not self.z:
            self.cache.clear()
            self.cache_words=self.z
        key=side,float(alpha)
        if key not in self.cache:
            self.cache[key]=Shell(self,side,alpha)
            if len(self.cache)>8:
                self.cache.popitem(last=False)
        self.cache.move_to_end(key)
        return self.cache[key]
