"""Cover the reported ten quarter-step slabs using the original certified paired-path and matched-area kernels."""
import json
import numpy as np
from registered_torus_changed_physical_proof import accepted
from large_periodic_world_loads import Projector
from immediate_joint_successor_focal_replay import main

def quarter(p):
    old,ts,maps,_,kind=accepted()
    if kind!='integrable_periodic_spatial_controls':raise ValueError('incorrect original world')
    prj=Projector()
    a=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')
    half=prj.world(old,a['selected_ticks'])
    info=json.loads((p/'the_joint_integrable_world_and_material_step_using_the_frozen_fourth_product_section_target.json').read_text())
    if info['selected']!=2 or info['trials'][2]['gain']!=.25:raise ValueError('quarter-step was not selected')
    f=np.load(p/'new_physical_and_material_controls_of_the_integrable_torus_against_the_immutable_product_target.npz')
    return prj.world(half,f['selected_ticks']),ts,maps,info['actual_new_endpoint']

if __name__=='__main__':
    main(quarter,expected=53896,tag='accepted_fixed_product_step',origin=48441950095,stem='accepted_product_quarter_step')
