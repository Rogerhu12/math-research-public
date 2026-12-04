"""Locate the near-full 30-degree fold on its original 48-ring shell in the registered M9 material space."""
import json
from pathlib import Path
import shutil

import numpy as np

import fold_a30_actual_original48_K81_M7_to_M9_center_4f20805d as recorded
import fold_center_K81_48ring_material_border_4f20805d as border
import fold_center_K81_original48_material_parents_4f20805d as inputs

branch,radial,fold,require=inputs.branch,inputs.radial,inputs.fold,inputs.require


def run(a,p,tmp):
    a.angle=p['angle_deg']
    a.mode='fold'
    a.outer_steps=16
    a.plan_sha=p['fold_plan_sha256']
    path=a.base/p['fold_plan']
    require(radial.sha(path)==a.plan_sha and all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),
            'Changed original physics, registered coordinates or source operator')
    a.fold_plan=json.loads(path.read_bytes())
    require(a.angle==30 and a.fold_plan['original_grid']==[48,128,21,5] and a.fold_plan['seed_h_mm']==.05
            and a.fold_plan['angle_deg']==a.angle,'Different control ring, natural metric or angle')
    operators=branch.enhanced.source_id(a,a.fold_plan)
    operators.update(p['operators'])
    contract=branch.nested.signature(dict(request=a.request_sha,entry=radial.sha(Path(__file__)),source=operators,
                                          original_center=p['center'],material_dictionary=p['material_coordinates']))
    border.bound(recorded.previous.restore,__file__=__file__)(a,contract,tmp)
    if a.resume:
        run_id,attempt,case,_,_=a.resume.split('/')
        mf=json.loads((a.base/'results'/'runs'/run_id/f'extension-{attempt}-{case}'/'run.json').read_bytes())
        names=[name for name in ('G3/initial_material_border.json','G5/initial_material_border.json') if name in mf['outputs']]
        if names:
            prev,_=inputs.archive.spectrum.fetch_members(a,a.resume,names,tmp)
            for name in names:
                dest=a.out/name
                dest.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(prev/name,dest)
    radial.save(a.out/'continuation_identity.json',dict(contract=contract,source=operators,request_sha256=a.request_sha,
                original_center=p['center'],material_coordinate_members=p['material_coordinates']['members']))
    setup,parents=inputs.prepare(a,p,tmp)
    model=setup[0]
    seed=setup[5]
    x,h,C=seed,p['center']['h_mm'],p['center']['C_mm']
    # Keep the production K81 fold corrector, signed checkpoints, source derivatives,
    # line search and unshifted Schur tests. Bind the physical coupling at one call site.
    evaluate=border.bound(recorded.stage,border=border,evidence=recorded.evidence)
    report=dict(contract=contract,angle_deg=a.angle,original_grid=a.fold_plan['original_grid'],K=81,M=9,
                reference_h_mm=a.fold_plan['seed_h_mm'],physical_coefficients=4656,fixed_section_coefficients=4648,
                original_center=p['center'],added_material_labels_deg=list(p['independent_phase_labels']),
                physical_branch='near-full equilibrium coalescing with its saddle',
                absolute_wall_imposed=False,both_center_equations_solved=False,
                new_side_brackets_verified=False,source_angular_256_checked=False,
                displacement_space_2pct_verified=False,centers={})
    for order in (3,5):
        label='G'+str(order)
        first_x=radial.digest(x)
        first_h=h
        x,m,doc=evaluate(a,contract,operators,setup,parents,order,h,C,x)
        h,C=m['h_mm'],m['C_mm']
        obs=m.get('latest_observation')
        if m['status']=='solved':
            require(obs['all_fixed_coefficients']==4648 and obs['physical_coefficients']==4656,
                    'Incomplete augmented fixed section')
        source_test=a.out/label/'initial_material_border.json'
        stop=a.out/label/'physical_stop.json'
        report['centers'][label]=dict(status=m['status'],h_mm=h,C_mm=C,x_sha256=m['x_sha256'],
            first_stage_input_x_sha256=first_x,first_stage_input_h_mm=first_h,
            augmented_source_border_on_original_center_recorded=source_test.exists(),
            augmented_original_center_evidence_sha256=radial.sha(source_test) if source_test.exists() else None,
            observation=obs,checkpoint_file=label+'/'+doc['checkpoint_file'],checkpoint_sha256=doc['checkpoint_sha256'],
            physical_stop=json.loads(stop.read_bytes()) if stop.exists() else None)
        report['eleven_old_material_labels_max_sampled_error']=float(np.max(model.old_label_error_upper))
        radial.save(a.out/'rule_pair.json',report)
        if m['status']!='solved':
            return
    coarse,fine=(report['centers'][tag] for tag in ('G3','G5'))
    compare=recorded.compare
    report.update(both_center_equations_solved=True,source_h_and_C=compare(coarse,fine,('h_mm','C_mm')),
                  phase_space_h_and_C=compare(parents[5]['m'],fine,('h_mm','C_mm')),
                  source_observables=compare(coarse['observation'],fine['observation'],
                     ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')),
                  adjacent_center_observables_at_each_own_h=compare(parents[5]['m']['latest_observation'],fine['observation'],
                     ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')))
    radial.save(a.out/'rule_pair.json',report)


if __name__=='__main__':
    border.bound(branch.main,__file__=__file__,run=run)()
