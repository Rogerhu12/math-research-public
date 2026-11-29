"""The same actual C2 four-piece shell with a nonlinear material registration on both closed lips."""
from collections import OrderedDict
import numpy as np
import consistent_prefix_five_arc_world as physical
import harmonic_lip_coordinates as coordinates
import harmonic_lip_material_flow as motion

control=physical.control
size,lift=physical.size,physical.lift

class World:
    def __init__(self,sp,family,design,z,level=1.,material_level=None):
        if material_level is None:material_level=level
        object.__setattr__(self,"material_level",material_level)
        object.__setattr__(self,"base",physical.World(sp,family,design,z,level))
        object.__setattr__(self,"harmonic",coordinates.System(sp,material_level))
        object.__setattr__(self,"material_cache",OrderedDict())
        object.__setattr__(self,"registration_reports",{})
        object.__setattr__(self,"registration_failures",{})
        object.__setattr__(self,"registered_words",z)
    def __getattr__(self,key):return getattr(self.base,key)
    def __setattr__(self,key,value):
        if key in self.__dict__:object.__setattr__(self,key,value)
        else:setattr(self.base,key,value)
    def reset(self):
        if self.registered_words is not self.base.z:
            self.registered_words=self.base.z;self.material_cache.clear();self.registration_reports.clear()
            self.registration_failures.clear();self.harmonic.initial={}
    def registration(self,side,phase):
        self.reset();key=side,float(phase)
        if key in self.registration_failures:raise ArithmeticError(self.registration_failures[key])
        if key not in self.material_cache:
            try:r=motion.Registration(self.harmonic,self.base,side,float(phase),self.material_level,self.base.family)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                detail="actual material lip %d phase %.17g: %s"%(side,phase,e)
                self.registration_failures[key]=detail;raise ArithmeticError(detail) from e
            self.material_cache[key]=r;self.registration_reports[key]=r.facts
        self.material_cache.move_to_end(key);return self.material_cache[key]
    def chart(self,piece,local,q,phase):
        x,q=np.broadcast_arrays(np.asarray(local),np.asarray(q));sh=x.shape
        if piece in (0,2) or not phase:return self.base.chart(piece,x,q,phase)
        side=(piece-1)//2;r=self.registration(side,phase)
        xx=x.ravel();qq=q.ravel();out=[]
        for i in range(0,len(xx),768):out.append(r.field(xx[i:i+768],qq[i:i+768]))
        r.facts["minimum_sampled_material_jacobian"]=r.minimum_material_det
        r.facts["maximum_material_ode_evaluation_refinement"]=r.maximum_ode_refinement
        return np.concatenate(out).reshape(sh+(6,3))
    def grid(self,side,local,qs,phase):
        return self.chart(1+2*side,*np.meshgrid(local,qs,indexing="ij"),phase)
    def read(self,x,q,phase):
        x,q=np.broadcast_arrays(np.asarray(x),np.asarray(q));sh=x.shape
        old=np.mod(x.ravel(),4.);qq=q.ravel();out=np.empty((len(old),6,3))
        parts=old.astype(int)
        for i in range(4):
            mask=parts==i
            if np.any(mask):out[mask]=self.chart(i,old[mask]-i,qq[mask],phase)
        return out.reshape(sh+(6,3))
    read_pairs=read
