"""Verify the actual changed physical coefficients after the positive registration. Select exactly one returned integrable world."""
import json
from pathlib import Path
import numpy as np
from flint import arb
import verify_selected_anisotropic_world as previous
from actual_remaining_successive_cells import ctx
from selected_embedded_reference import load_world
from spatial_quadratic_world import apply_movie
from constant_area_parallel_repair import report as save_report

def accepted():
    p=Path('previous');K,ts,g,held=load_world()
    s=p/'true_off_knot_physical_update_on_the_actual_quadratic_registered_torus.json'
    w=p/'actual_full_spatial_torus_response_and_finite_geometry_guarded_spectral_steps.json'
    if s.exists()==w.exists():raise ArithmeticError('exactly one physical branch required')
    if s.exists():
        rec=json.loads(s.read_text())
        if not rec['accepted']:raise ArithmeticError('no accepted quadratic step')
        z=np.load(p/'world_changes_steered_by_the_actual_anchored_chart_and_all_off_knot_contact_rows.npz')
        K=apply_movie(K,z['accepted_control']);proof=rec['endpoint_proof'];name='material_anchored_off_knot_quadratic'
    else:
        from large_periodic_world_loads import Projector,QUANT
        rec=json.loads(w.read_text())
        if not rec['accepted']:raise ArithmeticError('no accepted spatial step')
        z=np.load(p/'integrable_coarse_physical_control_updates_of_the_registered_quadratic_torus.npz')
        if int(z['denominator'])!=QUANT:raise ArithmeticError('spatial denominator')
        K=Projector().world(K,z['selected_ticks']);proof=rec['physical_endpoint_proof'];name='integrable_periodic_spatial_controls'
    if int(g['selected_layers'])!=1:raise ArithmeticError('unexpected retained chart')
    return K,ts,g['maps'],proof,name

def geometry():
    K,ts,b,p,n=accepted()
    return K,ts,b,p

def main():
    ctx.prec=185
    def report(o,name,info):
        if 'physical_hashes' in info and 'class_interval' in info:
            branch=accepted()[-1]
            info['physical_branch']=branch
            # The preceding selected eighth step has a separately integrated
            # lower endpoint; retain the original half-parent comparison too.
            up=arb(info['class_interval'][1]);lo=arb('1.18653602777')
            info['strict_gain_below_immediate_eighth_step']=str((lo-up).lower())
            print('actual accepted physical step vs immediate preceding world',branch,info['class_interval'],info['strict_gain_below_immediate_eighth_step'],flush=True)
        save_report(o,name,info)
    previous.actual_selected=geometry;previous.report=report;previous.main()
if __name__=='__main__':main()
