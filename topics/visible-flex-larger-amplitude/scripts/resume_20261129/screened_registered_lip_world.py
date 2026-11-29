"""Both physical five-arc inputs share the identical whole-lip marked registration and Cartesian read API."""
from collections import OrderedDict
import harmonic_registered_lip_world as registered
import harmonic_lip_coordinates as coordinates
import consistent_prefix_five_arc_world as original
import safe_moment_five_arc_world as positive

control=original.control
size,lift=original.size,original.lift

class OriginalPhysical(original.World):
    def shell(self,side,alpha):
        s=super().shell(side,alpha);b=s.beam
        self.min_root_singular=min(self.min_root_singular,b.d.minimum_singular)
        self.max_root=max(self.max_root,b.d.error)
        return s

class World(registered.World):
    def __init__(self,sp,family,design,z,level=1.,material_level=None):
        if material_level is None:material_level=level
        source=positive.World if sp["screened_physical_input"]=="positive-endpoint-domain" else OriginalPhysical
        object.__setattr__(self,"material_level",material_level)
        object.__setattr__(self,"base",source(sp,family,design,z,level))
        object.__setattr__(self,"harmonic",coordinates.System(sp,material_level))
        object.__setattr__(self,"material_cache",OrderedDict())
        object.__setattr__(self,"registration_reports",{})
        object.__setattr__(self,"registration_failures",{})
        object.__setattr__(self,"registered_words",z)
