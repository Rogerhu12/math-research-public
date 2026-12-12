"""Use the actual accepted protected period field for the next whole-world upper and lower strains."""
from pathlib import Path
import json
import numpy as np
import attained_joint_world_stresses as stress
from released_stress_identity import RUN as DONOR_RUN,HASH as DONOR_HASH

RUN=48956695372
HASH='2562994477d88b2a2d0c70012b9b83d2db6b21262d9b9f87d516ef3915a75794'
REPORT='two_independent_harmonic_period_responses_on_slack_parts_of_the_complete_attained_world.json'
NET='new_mark_preserving_quintic_world_after_correcting_its_real_harmonic_periods_in_slack_regions.npz'
OUT='complete_tensor_harmonic_periods_and_amplitudes_after_the_globally_protected_world_stress_step.json'
PARAM='retained_world_after_the_actual_protected_period_and_complete_fixed_initial_metric_step.npz'

def recover(p):
    data,rec,a0,end,axes,cut,a,reference,joined,j0=stress.recover(p)
    report=json.loads((p/REPORT).read_text());pick=report['selected']
    if not report['finished'] or report['source']!=DONOR_RUN or report['source_zip']!=DONOR_HASH or report['parent_choice']!=14 or j0!=report['joined_choice'] or pick is None or not report['trial'][pick]['tube']['complete']:
        raise ValueError('no attained protected period correction')
    with np.load(p/NET,allow_pickle=False) as z:
        K=z['net']
        if int(z['source'])!=DONOR_RUN or int(z['choice'])!=pick or int(z['denominator'])!=data[2] or not np.array_equal(z['clock'],data[1]) or not np.array_equal(z['fixed_cap_coefficients'],a) or not np.array_equal(K[:2],reference[:2]):raise ValueError('different initial metric or physical law')
    print('physical period change selected by the donor',pick,report['independent'][str(pick)]['peak'],flush=True)
    return data,rec,a0,end,axes,cut,a,K,joined,j0

def protected_sites(mesh,ep,guards):
    shape=np.array(mesh.shape[:2])
    site_mask=np.ones(tuple(shape))
    for point in stress.early.stored.marks(ep,guards):
        grid_distance=np.max(np.abs((mesh-point+.5)%1-.5)*shape,axis=-1)
        x=np.clip((grid_distance-3.01)/4,0,1)
        site_mask=np.minimum(site_mask,x*x*(3-2*x))
    return site_mask

def material_sites(p):
    # Use the peak locations on the actual immediate predecessor of the period field.
    report=json.loads((p/'time_dependent_whole_world_stresses_after_joining_the_attained_initial_gauss_caps_and_terminal_net.json').read_text())
    if report['selected']!=14 or not report['trial'][14]['tube']['complete']:raise ValueError('different peak witness')
    return np.array(report['actual']['14']['worst'])[:,1:]

def main():
    stress.OUT=OUT;stress.PAR=PARAM
    weights=((.14,(0.,0.,0.)),(.23,(1.5,.8,3.0)),(.32,(1.,.8,5.0)),(.26,(.8,1.2,1.5)))
    stress.main(recover_world=recover,physical_parent=(RUN,HASH),field_mask=protected_sites,objective_weights=weights,stress_sites=material_sites)

if __name__=='__main__':main()
