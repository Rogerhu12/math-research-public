"""A frozen physical weighted-area target on each annulus, marked registration and final unit-Jacobian shear correction."""
import numpy as np
import central_cartesian_shape_world as previous
from area_lip_physical_root import Rooted
from area_lip_positive_density import Grid
from area_lip_generating_map import Registration

control=previous.control
size,lift=previous.size,previous.lift

def density(j):
    return np.linalg.norm(np.cross(j[...,1,:],j[...,2,:]),axis=-1)

class World(previous.World):
    def __init__(self,sp,family,design,z,level=1.,material_level=None,graph=None,targets=None):
        super().__init__(sp,family,design,z,level,material_level,graph)
        physical=Rooted(self.base,sp,level)
        object.__setattr__(self,"base",physical)
        object.__setattr__(self,"area_grid",Grid(max(8,round(sp["area_proxy_radial_cells"]*self.material_level)),
                 max(12,round(sp["area_proxy_angular_cells"]*self.material_level)),sp["area_collar_band"]))
        object.__setattr__(self,"area_maps",{})
        object.__setattr__(self,"area_errors",{})
        object.__setattr__(self,"area_initial",{})
        if targets is not None:self.freeze_area(targets)
    def freeze_area(self,targets=None):
        self.area_maps.clear();self.area_errors.clear();self.area_initial.clear()
        self.material_cache.clear();self.registration_reports.clear();self.registration_failures.clear()
        self.harmonic.initial={}
        return self.base.freeze(targets)
    def prechart(self,piece,x,q,t):
        return super().chart(piece,x,q,t)
    def area(self,side,t):
        key=side,float(t)
        if key in self.area_errors:raise ArithmeticError(self.area_errors[key])
        if key not in self.area_maps:
            try:
                G=self.area_grid;x,q=np.meshgrid(G.x,G.q,indexing="ij");piece=1+2*side
                if side not in self.area_initial:self.area_initial[side]=G.fit(density(self.prechart(piece,x,q,0.)))
                c0,f0=self.area_initial[side];ct,ft=G.fit(density(self.prechart(piece,x,q,t)))
                p,target,c=G.densities(c0,ct)
                facts=dict(initial_positive_proxy=f0,current_positive_proxy=ft,
                      finite_proxy_weighted_mass_scale=c,positive_surrogate_total_area_current=float(p.B),
                      positive_surrogate_total_area_target=float(target.B),
                      independent_area_physical_target=self.base.targets[side])
                self.area_maps[key]=Registration(self.prechart,p,target,side,t,self.sp,self.material_level,facts)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                self.area_errors[key]=str(exc);raise
        return self.area_maps[key]
    def chart(self,piece,x,q,t):
        x,q=np.broadcast_arrays(np.asarray(x),np.asarray(q));shape=x.shape
        if piece in (0,2) or not t or not self.base.enabled:return self.prechart(piece,x,q,t)
        side=(piece-1)//2;xx=x.ravel();qq=q.ravel();out=np.empty((len(xx),6,3))
        # The two open end collars have the identity material germ by the marked
        # cotangent-lift formula, also when a central phase is unavailable.
        end=(xx==0.)|(xx==1.)
        if np.any(end):out[end]=self.prechart(piece,xx[end],qq[end],t)
        ids=np.flatnonzero(~end)
        if len(ids):
            reg=self.area(side,t)
            for i in range(0,len(ids),512):
                idx=ids[i:i+512]
                out[idx]=reg.field(xx[idx],qq[idx])
        return out.reshape(shape+(6,3))
