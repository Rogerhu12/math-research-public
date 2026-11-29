"""Actual Cartesian shell with C2 central deformations, followed by the same completely marked registration."""
from collections import OrderedDict
from fractions import Fraction
import numpy as np
import screened_registered_lip_world as previous
import harmonic_lip_coordinates as coordinates
import central_cartesian_shape_modes as shape

control=previous.control
size,lift=previous.size,previous.lift

class Deformed:
    def set_graph(self,g):
        self.shape_graph=g;self.graph_active=bool(np.any(g))
    def correction(self,side,x,q,alpha,tensor):
        signed=1-2*side;v=x if side==0 else 1-x
        l,p,pp=control.clock(v)
        m=self.graph_modes
        j=m.value(self.shape_graph[side],m.radial(l),m.angle(q),m.time(alpha),not tensor)
        return self.material(j,signed*p,pp,not tensor)
    def grid(self,side,local,q,alpha):
        j=super().grid(side,local,q,alpha)
        if alpha and self.graph_active:j=j+self.correction(side,local,q,alpha,True)
        return j
    def chart(self,piece,local,psi,alpha):
        x,q=np.broadcast_arrays(np.asarray(local),np.asarray(psi))
        if piece in (0,2) or not alpha or not self.graph_active:return super().chart(piece,x,q,alpha)
        side=(piece-1)//2
        if x.ndim==2 and np.all(x==x[:,:1]) and np.all(q==q[:1,:]):return self.grid(side,x[:,0],q[0],alpha)
        j=super().chart(piece,x,q,alpha)
        added=self.correction(side,x.ravel(),q.ravel(),alpha,False).reshape(x.shape+(6,3))
        return j+added
        
class OriginalSurface(Deformed,previous.OriginalPhysical):
    pass

class PositiveSurface(Deformed,previous.positive.World):
    pass

class World(previous.World):
    def __init__(self,sp,family,design,z,level=1.,material_level=None,graph=None):
        if material_level is None:material_level=level
        kind=PositiveSurface if sp["screened_physical_input"]=="positive-endpoint-domain" else OriginalSurface
        physical=kind(sp,family,design,z,level);physical.graph_modes=shape.Modes(sp,physical.edge)
        physical.set_graph(np.zeros(physical.graph_modes.shape) if graph is None else graph)
        object.__setattr__(self,"material_level",material_level);object.__setattr__(self,"base",physical)
        object.__setattr__(self,"harmonic",coordinates.System(sp,material_level))
        object.__setattr__(self,"material_cache",OrderedDict())
        object.__setattr__(self,"registration_reports",{});object.__setattr__(self,"registration_failures",{})
        object.__setattr__(self,"registered_words",z)
    def replace_graph(self,g):
        self.base.set_graph(g);self.material_cache.clear();self.registration_reports.clear();self.registration_failures.clear()
        self.harmonic.initial={}
    def graph_enclosure(self):
        rows=[]
        for c in self.base.shape_graph:
            abs_sum=sum(Fraction.from_float(abs(float(x))) for x in c.ravel())
            rows.append(dict(displacement_l1_bound_rational=[str(abs_sum.numerator),str(abs_sum.denominator)],
                displacement_l1_bound_float=float(abs_sum)))
        return dict(outer=rows[0],inner=rows[1],time_zero_unchanged=True,
            exact_open_sleeve_upper_physical_l=self.base.edge,central_length=self.base.central,
            scope="Every Cartesian Chebyshev, trigonometric and temporal factor and the radial window have absolute value at most one on the full compact domain. The rational sum is over the actual binary coefficients of each central shape. Both full collars and their matching strips retain all Cartesian derivatives. Foundation moment reports concern the original skeleton and the boundary jets it continues to supply.")
