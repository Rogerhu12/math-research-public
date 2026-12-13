"""Actual frozen Cartesian density-parametrized world field, including both true translated seams."""
from types import SimpleNamespace
import numpy as np
import travelling_cell_unit_tangent as tc
import travelling_cell_static_system as stencil
import periodic_tail_lip_field as previous
import wide_density_lip_controls as control
from wide_density_lip_moment import Density, Arc

size=control.size
lift=control.lift


Beam = stencil.density_beam_type(__name__, control, Density, Arc, previous, SimpleNamespace)


class World(previous.World):
    def __init__(self,sp,family,design,z,level=1.):
        super().__init__(sp,family,design,z,level)
        self.level=level
        self.theta={"free-density":.24,"curvature-reserved":.02,"warped-reserve":.02}[family]
        self.reserve={"free-density":0.,"curvature-reserved":.143,"warped-reserve":.143}[family]
        self.max_arc_defect=0.;self.min_physical_cov=np.inf;self.min_margin=np.inf
        self.min_factor=1.;self.max_transverse_k=0.

    def chart(self,piece,local,psi,alpha):
        out=super().chart(piece,local,psi,alpha)
        if piece==2:
            out[...,0,2]-=control.H-.40
        return out

    def grid(self,side,local,qs,alpha):
        return stencil.cartesian_lip_grid(Beam, control, self,side,local,qs,alpha)




class Tile(stencil.Tile):
    def __init__(self,world,side,q,v,alpha,Ds):
        return stencil.initialize_density_tile(Beam, self,world,side,q,v,alpha,Ds)

