"""Reconstruct the actual returned first orbit, then compose joint finite rotations in its true material clock."""
import numpy as np
from r940b_energy_preserving_reduced_exact_form_rotations_on_the_returned_B11_positions import ExactPositions,Path,Rotor,PlaneArc

from r940b_true_dirichlet_rescaling_and_free_initial_speed_on_both_quaternion_trajectories import ScaledMotion,TrueEnergy
from r940b_positive_time_frames_on_actual_nonaffine_keyframes_with_material_chords import to_matrix
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class ReturnedModel(ExactPositions):
    @measured('B11_read_the_actual_saved_reduced_basis_and_rebuild_its_physical_observation_rows')
    def __init__(self,quadrature,blob,index):
        self.q=quadrature
        self.nodes=np.asarray(blob[f'origin_{index}']);self.P=to_matrix(np.asarray(blob[f'frame_{index}']))
        self.segments=len(self.nodes)-1;self.lift=np.asarray(blob[f'lift_{index}'])
        self.from0=np.asarray(blob[f'from0_{index}']);self.fromq=np.asarray(blob[f'fromq_{index}'])
        self.m=self.lift.shape[1];self.g=quadrature.U@self.lift;self.phi=quadrature.B0@self.lift
        if self.from0.shape!=(self.m,3) or self.fromq.shape!=(self.m,len(self.lift)) or len(self.P)!=len(self.nodes):
            raise ValueError('inconsistent saved native basis for the previous true orbit')
        H=np.einsum('n,nim,nik->mk',quadrature.w,self.g,self.g,optimize=True)
        self.mean_error=float(np.max(abs(H-np.eye(self.m))))
        if self.mean_error>5.e-8:raise ArithmeticError('saved measured coefficient basis has changed')


class Identity:
    norm=0.
    def apply(self,z,v):return np.array(v,copy=True)


def returned_path(model,blob,index,branch,energy):
    used=bool(branch['positive_whole_space_scale'])
    if used:
        start=branch['positive_scale_readback'][0]
        initial=float(start['qr_energy'])
        eps=float(branch['scale_epsilon'])
        if (float(start['z'])!=0. or not np.isfinite([initial,eps]).all() or min(initial,eps)<=0.
            or not np.isclose(initial,energy.initial,rtol=5.e-12,atol=0.)
            or not np.isclose(eps,1.e-8*initial,rtol=5.e-12,atol=0.)):
            raise ValueError('restored scale and its defining zero-time quadrature disagree')
        energy.initial=initial;energy.epsilon=eps
    if not branch['new_spatial']:
        if used:raise ValueError('incompatible saved identity')
        return ScaledMotion(model,Identity(),Identity(),0.)
    g=float(blob[f'accepted_gain_{index}']);kind=branch['accepted_operator']
    if kind=='two Cayley factors':
        a,b=[Rotor(blob[f'accepted_generator_{k}_{index}']) for k in ('A','B')]
    elif kind=='signed-moment real coefficient-plane rotation':
        e,h=blob[f'accepted_plane_{index}'];a=PlaneArc(e,h,float(blob[f'accepted_plane_angle_{index}']));b=Identity()
    else:raise ValueError('unrecognized returned finite energy orbit')
    return ScaledMotion(model,a,b,g,energy if used else None)
