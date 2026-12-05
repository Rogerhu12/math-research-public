"""Evaluate the entire disjoint-patch movie at arbitrary original material coordinates."""
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
import r939_build_simultaneously_disjoint_scalar_spatial_repair_patches_at_the_actual_curvature_and_boundary_energy_hot_zones as patch
import r939_restore_the_complete_time_and_material_two_jet_of_the_fixed_direction_angular_shape_from_its_single_coefficient_file as old


class Movie:
    def __init__(self,cfg,folder):
        self.parent=old.Movie(cfg,folder);self.initial=self.parent.initial
        with np.load(Path(folder)/'whole-time-disjoint-spindle-definition.npz',allow_pickle=False) as d:
            self.definition=tuple(d[k] for k in ('centers','radii','axes','first','second'))
            self.C=d['C'];self.v=d['calibration'];self.time=BSpline(d['knots'],d['time_control'],int(d['degree']),extrapolate=False)
        if self.C.shape!=(2,len(self.v)) or len(self.v)!=len(self.definition[0])*6 or abs(self.time(0))>1e-13:
            raise ValueError('The saved disjoint-patch family is incompatible with the fixed anchor')
        self.gauges=np.array([patch.gauges(*frame) for frame in zip(*self.definition[2:])])
        bound=(abs(self.C[0])+abs(self.C[1])+np.max(abs(self.time.c))*abs(self.v)).reshape(-1,6)
        self.minimum_rate=1.-float(np.max((bound*self.gauges).sum(axis=1)))
        if self.minimum_rate<=0:raise ValueError('The restored all-time diffeomorphism lost its line-speed reserve')

    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,second)
        if t:
            s=old.retained.shear.balanced.stored.motion.ease(t)
            c=s*self.C[0]+4*s*(1-s)*self.C[1]+float(self.time(s))*self.v
            F=patch.Patches(F,self.definition).read(c)
        F['frame']=F['T']
        return F

    def hard(self,t):
        return self.parent.hard(t)
