"""Recover the actual full material jet after compact time-local strain-directed spatial shears."""
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
import r939_restore_the_actual_full_time_movie_and_its_complete_marked_second_jet_after_disjoint_spatial_changes as previous
import r939_cover_the_actual_marked_stretch_peaks_by_time_local_spatial_shears_with_prescribed_first_and_second_forms as timed


class Movie:
    def __init__(self,cfg,folder):
        self.parent=previous.Movie(cfg,folder);self.initial=self.parent.initial
        with np.load(Path(folder)/'whole-time-matched-strain-spindle-definition.npz',allow_pickle=False) as d:
            self.regions=tuple(d[k] for k in ('centers','radii','axes','first','second'));self.period=d['period']
            self.C=d['C'];self.v=d['calibration'];self.time=BSpline(d['knots'],d['time_control'],int(d['degree']),extrapolate=False)
        if self.C.shape!=(4,len(self.v)) or self.period.shape!=(len(self.regions[0]),2) or len(self.v)!=6*len(self.period) or abs(self.time(0))>1e-12:
            raise ValueError('The timed spatial coefficients and fixed anchor are inconsistent')
        a=np.array([previous.patch.gauges(*frame) for frame in zip(*self.regions[2:])])
        m=(np.max(abs(self.C),axis=0)+max(abs(self.time.c))*abs(self.v)).reshape(-1,6)
        self.minimum_rate=1.-float(np.max((m*a).sum(axis=1)))
        if self.minimum_rate<=0:raise ValueError('Timed patch speed budget fails globally')

    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,second)
        if t:
            s=previous.old.retained.shear.balanced.stored.motion.ease(t)
            q=timed.clock(s)@self.C+self.time(s)*self.v
            F=previous.patch.Patches(F,self.regions).read(q*np.repeat(timed.gates(s,self.period),6))
        F['frame']=F['T']
        return F

    def hard(self,t):
        return self.parent.hard(t)
