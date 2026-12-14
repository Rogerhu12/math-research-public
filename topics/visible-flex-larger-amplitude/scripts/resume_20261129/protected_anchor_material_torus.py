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
        return base.five_arc_words(SimpleNamespace, cone, control, density, tc, self, z)

    def observe(self):
        return base.observe_beam(self)


class Shell(base.Shell):
    def __init__(self,world,side,alpha,linearize=False):
        return base.initialize_shell(Beam, base, self, world, side, alpha, linearize)


class World(polynomial.World):
    def shell(self,side,alpha):
        return base.cached_shell(Shell, self, side, alpha)


class Tile(base.Tile):
    def __init__(self,world,side,q,v,alpha,Ds):
        return base.install_cartesian_tile(Shell, base, control, self, world, side, q, v, alpha, Ds)
