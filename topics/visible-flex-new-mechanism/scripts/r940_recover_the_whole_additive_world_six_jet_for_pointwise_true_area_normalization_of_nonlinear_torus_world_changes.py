"""Recover the additive position as well as the already validated additive tangents in the B11 lineage."""
from pathlib import Path
import json
import numpy as np
from finite_world_frozen_first_metric import additive_disk,FourierField,RotationTable,quaternion_matrix
from protect_tensor_peaks_and_move_actual_marked_periods import DEN,curve,jets
from coupled_affine_and_local_physical_cones import actual_matrix
from mixed_affine_displacement_metric_cones import physical_jets


class Added:
    def __init__(self,B,p):
        self.B=B;self.field=FourierField()
        a=np.load(p/'true_global_common_field_coefficients_and_whole_stress_rotation_paths.npz')
        if not np.array_equal(self.field.waves,a['waves']):raise ArithmeticError('changed global Fourier ordering')
        self.a=a['ticks'][11]/DEN
        qs=a['quaternion_ticks'][int(a['choices'][11,0])]
        self.rot=RotationTable(a['orientation_knots'],np.stack([quaternion_matrix(q) for q in qs]));self.rot.q=qs.copy()
        b=np.load(p/'finite_world_cone_controls_relative_to_the_fixed_first_metric.npz')
        rec=json.loads((p/'finite_world_cone_exchange_on_the_registered_return_and_its_immutable_first_metric.json').read_text())
        if rec['incoming_registration']!=0:raise ArithmeticError('earlier material change requires its complete additive pullback')
        self.b=b;self.h=rec['gains'][rec['selected']]
        c=np.load(p/'integrable_affine_and_dual_displacement_controls_for_the_actual_first_metric.npz')
        memo=json.loads((p/'physical_affine_and_local_displacement_fields_fitted_together_on_the_fixed_first_metric.json').read_text())
        self.c=c;self.k=memo['gains'][memo['chosen']]
        q=np.array([[.61,.379],[.175,.481],[.315,.063]])
        err=max(float(abs(self.at(t,q)[:,1:3]-B.added_tangents(t,q)).max()) for t in (0.,.431,1.))
        if err>1e-9:raise ArithmeticError(('complete additive position and tangent reconstruction',err))
        self.error=err

    def at(self,t,q):
        Y=additive_disk(self.B,t,q)+(self.field.jets(q)@self.a)@self.rot.at(t).T
        b=self.b
        if self.h:
            Y+=self.h*(jets(q,b['centers'],float(b['radius']))@curve(b['ticks'],t,b['clock'])+curve(b['global_gain'],t,b['clock'])*self.B.global_change(t,q))
        c=self.c
        if self.k:
            P=actual_matrix(self.k*curve(c['matrix'],t,c['clock']))
            D=jets(q,c['centers'],float(c['radius']))@(self.k*curve(c['world'],t,c['clock']))
            Y=physical_jets(Y,D,P)
        return Y
