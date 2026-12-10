"""Resolve the exact curvature cells left by the first cover of the accepted full physical step."""
from pathlib import Path
import hashlib
import json
import numpy as np
from finish_only_the_quarter_step_remaining_ancestors import quarter
from large_periodic_world_loads import Projector
from immediate_joint_successor_focal_replay import main

def digest(x):
    return hashlib.sha256(x.astype('<i8').tobytes()).hexdigest()

def actual(p):
    K,ts,maps,_=quarter(p)
    receipt=json.loads((p/'the_full_tensor_harmonic_and_physical_contact_joint_step_on_the_actual_released_endpoint_torus.json').read_text())
    with np.load(p/'complete_period_informed_gram_newton_world_material_and_reduced_cone_directions.npz') as data:
        if receipt['chosen'] is None or receipt['bridge_selection'] is not None or receipt['previous_world_sha']!=digest(K) or str(data['previous_sha'])!=digest(K):
            raise ArithmeticError('expected the accepted step on the actual quarter')
        K=Projector().world(K,data['selected_ticks'])
        if digest(K)!=str(data['world_sha']):raise ArithmeticError('actual integer field identity')
    return K,ts,maps,receipt['endpoint']

if __name__=='__main__':
    p=Path('previous')
    first=json.loads((p/'actual_continuous_focal_and_two_foot_cover_of_the_nonconstant_conformal_eighty_over_256_torus.json').read_text())
    if first['pair_remaining']!=0 or first['focal_remaining']!=40816 or first['focal_phases']!=[0,1,2,3,227,230,327,328]:
        raise ValueError('this continuation requires exactly resolved far pairs and a nonempty curvature remainder')
    main(actual,expected=int(first['focal_remaining']),tag='shape_changed_by_the_actual_joint_marked_period_and_three_gram_step',
         origin=48465594291,stem='selected_real_period_informed_full_step')
