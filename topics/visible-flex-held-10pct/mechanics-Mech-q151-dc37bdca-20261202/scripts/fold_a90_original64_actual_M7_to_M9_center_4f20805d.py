"""Continue the measured near-full 90-degree fold on its original 64-ring body from M7 into M9."""
import argparse
import json
from pathlib import Path
import tempfile
import time

import numpy as np

import amplitude_nested_equilibria_4f20805d as nested
import amplitude_radial_equilibrium_4f20805d as radial
import fold_a60_original48_actual_M7_to_M9_center_4f20805d as common
import fold_original48_M7_to_M9_deformed_border_4f20805d as border
import fold_original64_actual_M7_center_inputs_4f20805d as inputs
import fold_original64_M9_native_direct_border_4f20805d as metric
import fold_K65_source_M5_to_M7_center_4f20805d as previous
import fold_source_native_angle_4f20805d as enhanced
from fold_actual_K49_to_K65_source_4f20805d import compare

require=common.require
STAGES=('G3','G5')


def evidence(model,x,off,rows,e,stored,raw,plan):
    require(plan['original_grid']==[64,128,25,5],'Different original material ring')
    return previous.evidence(model,x,off,rows,e,stored,raw)


def run(a,p,tmp):
    operators=enhanced.source_id(a,a.fold_plan)
    require(all(radial.sha(a.base/k)==v for k,v in p['additional_source'].items()),'Different auxiliary operators')
    operators=dict(operators,**p['additional_source'])
    contract=nested.signature(dict(request=a.request_sha,source=operators,entry=radial.sha(Path(__file__)),
                              physical_model_plan=a.plan_sha,math='K65 M7 to M9; original 64 sample control',angle=a.angle))
    border.bound(previous.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'continuation_identity.json',dict(contract=contract,producer=p['parent'],inputs=p['stages'],
        request_sha256=a.request_sha,solver_source_sha256=radial.sha(Path(__file__))))
    parents=inputs.recover(a,p,tmp)
    require(np.array_equal(parents[3]['x'],parents[5]['x']),'Independent source levels do not share the signed parent field')
    setup=border.bound(common.models, components=metric, evidence=evidence)(a,p,parents,contract,tmp)
    h,C=p['parent']['h_mm'],p['parent']['C_mm']
    x=setup[5]
    stages={}
    for order in (3,5):
        x,m,doc=border.bound(common.stage,evidence=evidence)(a,contract,operators,setup,parents,order,h,C,x)
        h,C=m['h_mm'],m['C_mm']
        o=m.get('latest_observation')
        label='G'+str(order)
        stages[label]=dict(status=m['status'],order=order,K=65,M=9,h_mm=h,C_mm=C,x_sha256=m['x_sha256'],
            checkpoint_file=label+'/'+doc['checkpoint_file'],checkpoint_sha256=doc['checkpoint_sha256'],
            observation=o,physical_stop=(json.loads((a.out/label/'physical_stop.json').read_bytes())
                       if (a.out/label/'physical_stop.json').exists() else None))
        out=dict(original=p['parent'],contract=contract,angle_deg=a.angle,native_grid=a.fold_plan['original_grid'],
            reference_seed_h_mm=a.fold_plan['seed_h_mm'],centers=stages,both_center_equations_solved=False,
            source_side_brackets_verified=False,adjacent_radial_space_at_M9_measured=False,
            physical_branch='near-full local equilibrium and saddle coalescence')
        radial.save(a.out/'rule_pair.json',out)
        if m['status']!='solved':
            return
    names=('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')
    old=parents[5]['m']
    rule=compare(stages['G3'],stages['G5'],('h_mm','C_mm'))
    across=compare(old,stages['G5'],('h_mm','C_mm'))
    K5=old['latest_observation']
    observed=compare(stages['G3']['observation'],stages['G5']['observation'],names)
    corresponding=compare(K5,stages['G5']['observation'],names)
    require(all(stages[s]['observation']['all_fixed_coefficients']==3712 for s in STAGES),'Incomplete M9 physical tangents')
    out.update(both_center_equations_solved=True,source_rule_h_and_C=rule,angular_M7_to_M9=across,
        critical_h_adjacent_angular_2pct=across['h_mm']['passes_2pct'],critical_h_radial_source_2pct=rule['h_mm']['passes_2pct'],
        source_center_observables=observed,angular_observables_at_each_centers_own_h=corresponding,
        new_side_points_solved=False,old_complete_M7_section_reused_only_at_identical_field_and_rule=True,
        no_requirement_of_center_energy_2pct_for_hc=True)
    radial.save(a.out/'rule_pair.json',out)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('cache','grid-dir','out','request'):
        p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--base',default=Path(__file__).resolve().parents[1],type=Path)
    p.add_argument('--minutes',type=float,default=278.)
    p.add_argument('--resume')
    a=p.parse_args()
    if not a.request.is_absolute():a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and np.isfinite(a.minutes) and a.minutes>0,'Wrong physical request or budget')
    v=json.loads(a.request.read_bytes())
    a.plan_sha=v['fold_plan_sha256']
    a.angle=v['degree']
    require(radial.sha(a.base/v['fold_plan'])==a.plan_sha and v['original_ring']==[64,128] and
         v['K']==65 and v['M']==[7,9],'Wrong physical model')
    a.fold_plan=json.loads((a.base/v['fold_plan']).read_bytes())
    require(a.fold_plan['original_grid']==[64,128,25,5] and a.fold_plan['angle_deg']==a.angle==90,'Wrong native material controls')
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.mode='fold'
    a.outer_steps,a.inner_steps,a.fast_inner_steps=16,8,12
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,v,Path(tmp))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
