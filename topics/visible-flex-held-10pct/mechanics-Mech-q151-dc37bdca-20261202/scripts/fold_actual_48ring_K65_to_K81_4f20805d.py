"""Continue a real same-ring K65 fold to K81 where critical thickness still fails its meridian test."""
import argparse
import json
from pathlib import Path
import shutil
import tempfile
import time
import numpy as np
import fold_actual_48ring_K49_to_K65_4f20805d as prior

nested,previous,metrics,radial,fold,cp,require=prior.nested,prior.previous,prior.metrics,prior.radial,prior.fold,prior.cp,prior.require
stage=prior.stage

def resume(a,tmp,contract):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    receipt=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    mf=json.loads(receipt.read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Changed K81 continuation entry')
    names=[n for n in mf['outputs'] if n=='identity.json' or n.startswith(('G3/segment-','G5/segment-'))]
    src,proof=previous.spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((src/'identity.json').read_bytes())['contract']==contract,'Different angle, control, source or parent')
    for name in names:
        dst=a.out/name
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(src/name,dst)
    radial.save(a.out/'resume.json',dict(source_receipt=proof['receipt_sha256'],restored_files=len(names),contract=contract))


def work(a,r,tmp):
    require(r['target_K']==81 and r['extended_edge']==[65,81] and r['parent']['K']==65 and
            r['parent']['order']==5 and r['parent']['h_mm']>0.,'Unsigned model transition')
    plan_path=a.base/r['source_plan']
    a.plan_sha=r['source_plan_sha256']
    require(radial.sha(plan_path)==a.plan_sha,'Changed original 48-ring material plan')
    orig=json.loads(plan_path.read_bytes())
    a.angle=orig['angle_deg']
    require(a.angle in (30,45,60) and orig['original_grid']==[48,128,21,5] and
            orig['allowed_nested_levels']==[[21,25],[25,33],[33,49]],'Unexpected original angle, ring or previous sequence')
    a.fold_plan=dict(orig,allowed_nested_levels=[*orig['allowed_nested_levels'],[49,65],[65,81]])
    a.fresh_native_grid=tmp/'native'
    a.fresh_native_grid.mkdir()
    a.K,a.mode=81,'fold'
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.outer_steps,a.inner_steps,a.fast_inner_steps=12,8,24
    a.h_mm=a.c_fraction=None
    evidence=r['prior_test']
    prior_path=a.base/evidence['path']
    require(radial.sha(prior_path)==evidence['sha256'],'Different preceding meridian comparison')
    signed=json.loads(prior_path.read_bytes())
    old_h=signed['same_ring_K49_K65']['h_mm']
    require(signed['angle_deg']==a.angle and signed['centers']['G5']['x_sha256']==r['parent']['x_sha256'] and
            signed['centers']['G5']['h_mm']==old_h['fine']==r['parent']['h_mm'] and
            signed['all_complete_fixed_sections_positive'] and signed['source_center_h_adjacent_2pct'] and
            old_h['relative_to_abs_fine']>.02 and not signed['h_only_adjacent_2pct'],
            'The signed K65 center does not require this additional meridian level')
    seed=previous.read_actual(a,r['parent'],tmp)
    require(seed[2]['source_sha256']==fold.source_id(a,orig),'Changed original physical operator')
    contract=nested.signature(dict(request=a.request_sha,operator=seed[2]['source_sha256'],driver=radial.sha(Path(__file__)),
        next_edge=[65,81],predecessor_entry=radial.sha(Path(prior.__file__)),parent=r['parent'],original_plan=a.plan_sha,source_angular=128))
    resume(a,tmp,contract)
    radial.save(a.out/'identity.json',dict(contract=contract,source_plan_sha256=a.plan_sha,original_plan_unchanged=True,
        request_sha256=a.request_sha,actual_parent=r['parent'],original_control_grid=orig['original_grid'],
        extended_angularly_fixed_meridian_K_edge=[65,81],new_snapshot_or_control=False))
    pair=dict(schema='q151-source48-K65-to-K81-real-centers-v1',request_sha256=a.request_sha,angle_deg=a.angle,
        source_plan_sha256=a.plan_sha,original_control_grid=orig['original_grid'],target_K=81,centers={},
        source_side_brackets_verified=False,original_native_equilibria_recomputed=False,displacement_space_convergence_verified=False)
    candidate=seed
    for order in (3,5):
        candidate=stage(a,order,candidate)
        path,x,m,e,proof=candidate
        segment=path.parent.parent
        doc=json.loads((segment/'progress.json').read_bytes())
        point=previous.center_entry(doc,a.out,segment)
        pair['centers'][f'G{order}']=point
        radial.save(a.out/'rule_pair.json',pair)
        if m['status']!='solved':
            return
        fold.trusted_parent(m)
    coarse,fine=pair['centers']['G3'],pair['centers']['G5']
    vals=('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')
    ref=seed[2]
    order_diff=metrics.compare(coarse,fine,('h_mm','C_mm'))
    order_diff.update(metrics.compare(coarse['observation'],fine['observation'],vals))
    space=metrics.compare(ref,fine,('h_mm','C_mm'))
    space.update(metrics.compare(ref['latest_observation'],fine['observation'],vals))
    pair.update(same_field_G3_G5=coarse['x_sha256']==fine['x_sha256'],G3_G5=order_diff,same_ring_K65_K81=space,
        h_only_adjacent_2pct=space['h_mm']['passes_2pct'],source_center_h_adjacent_2pct=order_diff['h_mm']['passes_2pct'],
        all_complete_fixed_sections_positive=all(c['observation']['all_fixed_coefficients']==2680 and
            c['observation']['fixed_section_minimum_resolved'] and c['observation']['negative']==0 and
            c['observation']['near_zero']==0 for c in (coarse,fine)),
        observations_at_distinct_critical_thicknesses=True,source_side_brackets_verified=False)
    radial.save(a.out/'rule_pair.json',pair)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('request','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    parser.add_argument('--minutes',type=float,default=270)
    parser.add_argument('--resume')
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=parser.parse_args()
    if not a.request.is_absolute():
        a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and np.isfinite(a.minutes) and a.minutes>0,'Different signed K65 source')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    fold.verify_one_ulp_replay()
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            work(a,json.loads(a.request.read_bytes()),Path(tmp))
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',message=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(e).__name__,message=str(e)))
        raise


if __name__=='__main__':
    main()
