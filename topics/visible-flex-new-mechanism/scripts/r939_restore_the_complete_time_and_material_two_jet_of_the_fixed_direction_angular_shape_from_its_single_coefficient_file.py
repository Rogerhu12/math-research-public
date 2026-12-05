"""Reconstruct the measured whole-time scalar displacement in the original material coordinates."""
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
import r939_restore_the_entire_positive_height_and_two_shear_movie_in_its_original_material_coordinates_and_test_the_exact_vertical_curvature_intervals as retained
import r939_evaluate_both_true_finite_principal_curvature_pencils_and_all_ordered_rolling_chords_of_one_spatial_scalar_field as cone
import r939_redistribute_each_vertical_line_of_the_whole_moving_surface_by_a_positive_speed_with_one_shared_upper_cap_translation as spatial


class Movie:
    def __init__(self,cfg,folder):
        self.parent=retained.Movie(cfg,folder)
        self.initial=self.parent.initial;self.op=cfg['scalar_spatial']
        with np.load(Path(folder)/'whole-time-angular-scalar-world.npz') as z:
            self.C=z['C'];self.e=z['direction'];self.v=z['calibration']
            self.time=BSpline(z['knots'],z['time_control'],int(z['degree']),extrapolate=False)
        if abs(self.time(0))>1e-11:raise ValueError('The new movie changes its initial field')

    def eval(self,t,x,u,second=True):
        Y=self.parent.eval(t,x,u,True)
        if t:
            s=retained.shear.balanced.stored.motion.ease(t)
            c=s*self.C[0]+4*s*(1-s)*self.C[1]+float(self.time(s))*self.v
            op=self.op
            b=spatial.Basis(Y['X'],op['z_grid'],op['x_centers'],op['y_centers'],op['wx'],op['wy'])
            f,g,H=b.evaluate(c,0.)
            Y=cone.field(Y['X'],Y['T'],Y['N'],Y['II'],self.e,f,g,H,Y['acc'])
        Y['frame']=Y['T']
        if not second:Y.pop('acc',None)
        return Y

    def hard(self,t):
        return self.parent.hard(t)
