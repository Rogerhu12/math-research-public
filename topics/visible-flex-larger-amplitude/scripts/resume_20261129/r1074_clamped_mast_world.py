"""A single marked R1074 closed sphere with two exact rigid physical collars."""
from collections import OrderedDict
import jax
import numpy as np
from r1070_positive_mast_world import World as MastWorld,PeriodicField,native_jets
from r1070_poisson_clock_and_bishop_frame import A,B,TAU
import r1067_rigid_mast_and_fixed_housing as caps
from r1074_rigid_sleeve_chord_geometry import INNER,OUTER,WIDTH,carrier
from r1074_positive_chord_length_model import field,RayEngine

COMPILED=jax.jit(field)
FACTS=("length_root_residual","least_increasing_slope","minimum_native_speed","maximum_length_root",
       "minimum_template_length_margin","minimum_usable_chord_margin","minimum_reference_bow_energy",
       "max_unprojected_bow_correlation","radial_speed_relative","inverse_primitive_residual",
       "max_endpoint_hermite_coefficient","minimum_length_root","outer_raw_position_defect",
       "inner_raw_position_defect")

class World(MastWorld):
    def __init__(self,donor,d,z,level,precision):
        self.donor=donor;self.d=d;self.z=np.asarray(z,float).copy()
        self.z.flags.writeable=False;self.level=level
        self.precision=dict(precision);self.cache=OrderedDict()
        self.y=np.linspace(0.,1.,int(precision["profile"])+1)
        self.engine=RayEngine(donor,d,precision["density"],precision["angular"],self.y,precision["end_graph_fraction"])

    def phase(self,alpha):
        key=float(alpha)
        if key in self.cache:
            self.cache.move_to_end(key);return self.cache[key]
        data,y,w,more=self.engine.inputs(key)
        raw,f=COMPILED(self.z,data,y,w)
        raw=np.asarray(raw);facts=dict(zip(FACTS,map(float,np.asarray(f))))
        facts.update(more)
        if not np.all(np.isfinite(raw)) or not np.all(np.isfinite(list(facts.values()))):
            raise ArithmeticError("nonfinite positive-branch world: "+str(facts))
        if (facts["length_root_residual"]>5e-9 or facts["least_increasing_slope"]<=0 or
            facts["minimum_template_length_margin"]<=0 or facts["minimum_original_projection"]<=0
            or facts["least_real_endpoint_projection"]<=0):
            raise ArithmeticError("inadmissible actual length shooting domain: "+str(facts))
        q=TAU*np.arange(self.engine.nq)/self.engine.nq
        ref=carrier(self.donor,INNER+WIDTH*self.y[None,:],q[:,None],key)
        ref[:,:,[1,4],:]*=WIDTH;ref[:,:,3,:]*=WIDTH**2
        rem=raw-ref
        facts["raw_all_cut_twojet_norm"]=np.max(np.linalg.norm(rem[:,[0,-1]],axis=-1),axis=(0,1)).tolist()
        rem[:,[0,-1]]=0.
        if key==0.:rem.fill(0.)
        result=(PeriodicField(rem),facts)
        self.cache[key]=result
        while len(self.cache)>75:self.cache.popitem(last=False)
        return result

    def middle(self,r,q,alpha):
        r,q=np.broadcast_arrays(np.asarray(r,float),np.asarray(q,float));shape=r.shape
        base=carrier(self.donor,r,q,alpha)
        if float(alpha)==0.:return base
        rv=r.ravel();qv=q.ravel();p=self.phase(alpha)[0]
        parts=[p.read((rv[i:i+448]-INNER)/WIDTH,qv[i:i+448]) for i in range(0,len(rv),448)]
        j=np.concatenate(parts).reshape(shape+(6,3))
        j[...,1,:]/=WIDTH;j[...,3,:]/=WIDTH**2;j[...,4,:]/=WIDTH
        return j+base

    def active(self,r,q,alpha):
        r,q=np.broadcast_arrays(np.asarray(r,float),np.asarray(q,float));shape=r.shape
        rr=r.ravel();qq=q.ravel();out=np.empty((len(rr),6,3))
        mid=(rr>INNER)&(rr<OUTER)
        if np.any(mid):out[mid]=self.middle(rr[mid],qq[mid],alpha)
        if np.any(~mid):out[~mid]=carrier(self.donor,rr[~mid],qq[~mid],alpha)
        return out.reshape(shape+(6,3))

    def landmark_parameters(self):
        mark=caps.landmarks()
        for name,r in (("repaired-old-mixed-ray",1.113),("inner-rigid-cut",INNER),
                       ("inner-shoulder-interior",A+.05),("outer-rigid-cut",OUTER),
                       ("outer-shoulder-interior",B-.05)):
            mark[name]=("top",caps.TOP_JOIN+(r-A)/caps.TOP_SCALE,np.pi/4)
        return mark

    def joins(self,q,alpha):
        q=np.atleast_1d(q)
        out=super().joins(q,alpha)
        out["actual_chord_length"]=out.pop("actual_moment")
        for name,r in (("inner_rigid_cut",INNER),("outer_rigid_cut",OUTER)):
            radii=np.full_like(q,r);a=self.middle(radii,q,alpha);b=carrier(self.donor,radii,q,alpha)
            out[name+"_physical_six_jet"]=np.max(np.linalg.norm(a-b,axis=-1),axis=0).tolist()
        return out
