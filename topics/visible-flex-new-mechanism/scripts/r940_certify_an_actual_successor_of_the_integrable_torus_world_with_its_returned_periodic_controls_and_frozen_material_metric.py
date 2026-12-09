"""Reconstruct one accepted post-429 world, retaining material masks and comparison metric as data and integrating the actual images."""
import json,hashlib
from pathlib import Path
import numpy as np
from flint import arb
from registered_torus_changed_physical_proof import accepted
from large_periodic_world_loads import Projector
from positive_registered_final_world import CDEN,det_margin
from selected_embedded_reference import load_world
from directed_energy_pairs import distance
from constant_area_parallel_repair import report as original_report
import verify_selected_anisotropic_world as verifier

def load_actual():
    p=Path('previous');K,ts,maps,base,branch=accepted();P=Projector()
    if branch!='integrable_periodic_spatial_controls':raise ArithmeticError('missing accepted spatial parent')
    h=p/'actual_successive_registered_world_steps_from_the_429_control_integrable_torus_parent.json'
    a=p/'independent_physical_torus_step_with_one_frozen_affine_surface_metric_and_both_of_its_marked_harmonic_coordinates.json'
    if h.exists()==a.exists():raise ArithmeticError('one unambiguous successor required')
    older=json.loads((p/'directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json').read_text())
    if older['physical_branch']!=branch:raise ArithmeticError('incorrect parent cohomology receipt')
    for j,v in older['physical_hashes'].items():
        if hashlib.sha256(K[int(j)].astype('<i8').tobytes()).hexdigest()!=v:raise ArithmeticError('initial world identity')
    if h.exists():
        info=json.loads(h.read_text());u=np.load(p/'successive_integrable_periodic_worlds_after_registered_spatial_exchange.npz')
        n=sum(r['selected'] is not None for r in info['history'])
        if n==0:raise ArithmeticError('no accepted physical h16 successor')
        for j in range(n):K=P.world(K,u['accepted_ticks_'+str(j)])
        proof=info['physical_endpoint_proof'];identity=dict(target='fixed h16',world_steps=n,material='same previously anchored chart')
    else:
        info=json.loads(a.read_text());u=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')
        i=info['selected']
        if i is None:raise ArithmeticError('no accepted joint affine-target successor')
        K=P.world(K,u['selected_ticks']);c=u['material_ticks'];_,_,g,_=load_world()
        if len(c)!=len(ts) or c.shape[1:]!=(11,13,2) or int(g['chart_den'])!=CDEN:raise ArithmeticError('material shape or denominator')
        margins=det_margin(c,g['locks'].radius);proof=info['physical_endpoint_proof']
        if any(v<=0 for v in margins):raise ArithmeticError('material shear orientation')
        stored=np.array(info['trials'][i]['shear_diagonals'])
        if np.max(abs(stored-margins))>2e-14:raise ArithmeticError('material replay')
        identity=dict(target='immutable affine section 144',world_steps=1,shear_diagonals=margins,
            material_sha256=hashlib.sha256(c.astype('<i8').tobytes()).hexdigest(),locks=g['locks'].labels)
    return (K,ts,maps,proof),identity,older

def main():
    X,identity,old=load_actual();p=Path('previous')
    def save(o,name,rec):
        if 'class_interval' in rec and 'physical_hashes' in rec:
            rec['successor_identity']=identity
            rec['marked_class_reduction_from_429_parent']=str((arb(old['class_interval'][0])-arb(rec['class_interval'][1])).lower())
            target=p/'actual_fixed_affine_reference_harmonic_matrix_and_its_canonical_metric_error_from_the_returned_429_control_world.json'
            if target.exists():
                T=list(map(arb,json.loads(target.read_text())['matrix']));rows=[]
                for j,v in rec['H'].items():
                    l,h=distance(list(map(arb,v)),T)
                    rows.append([int(j),str(l),str(h),str(((l*l-1)/(l*l+1)).lower())])
                rec['actual_single_affine_target']=rows
            print('independent physical successor from the integrable parent',identity,rec['class_interval'],rec['marked_class_reduction_from_429_parent'],rec.get('actual_single_affine_target'),flush=True)
        original_report(o,name,rec)
    verifier.actual_selected=lambda:X;verifier.report=save;verifier.main()
if __name__=='__main__':main()
