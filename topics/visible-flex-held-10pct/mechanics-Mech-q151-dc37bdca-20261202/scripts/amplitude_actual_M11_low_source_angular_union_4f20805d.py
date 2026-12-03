"""Read missing G5 azimuths at the two actual M11 low-amplitude fields without new equilibria."""
import argparse
import gc
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace
import numpy as np
import amplitude_actual_M11_low_anchor_angular_inputs_4f20805d as source
import free_shell_source_angular_half_4f20805d as angular

radial=source.radial
require=source.require
OBS=dict(energy_J='total_J',membrane_J='membrane_J',bending_J='bending_J',
    mid_abs='quadrature_mid_abs',exterior_abs='quadrature_exterior_abs',
    interior_abs='quadrature_interior_abs',min_area_ratio='min_area_ratio')


def restore_fields(a,p,tmp):
    actual=source.l4.signed(a,p['actual_M11_plan']['path'],p['actual_M11_plan']['sha256'])
    return source.restore_fields(a,actual,tmp)


def retained_projection(D,lift,model,row,x,g):
    reduced=g[model.angular_parent_indices]
    projected=D.T@reduced
    off,A=model.projected_equator(np.deg2rad(row['degree']))
    if row['target_mm'] is None and (off+A@x)[0]<=1.e-7:
        projected[0]=min(0.,projected[0])
    return dict(retained_M9_projected_inf=float(np.max(abs(projected))),
                retained_M9_affine_reactions_N=(lift.T@reduced).tolist())


def restore_own(a,signature,tmp):
    if not a.resume:
        return
    run,att,name,_,_=a.resume.split('/')
    path=a.base/'results'/'runs'/run/f'extension-{att}-{name}'/'run.json'
    manifest=json.loads(path.read_bytes())
    require(manifest['script_sha256']==radial.sha(Path(__file__)),'Different angular reader on resume')
    names=[n for n in manifest['outputs'] if n.startswith('points/') or n=='source.json']
    folder,proof=source.spectra.fetch_members(a,a.resume,names,tmp)
    doc=json.loads((folder/'source.json').read_bytes())
    require(doc['contract']==signature,'Different fields, layouts or half-orbit implementation')
    for name in names:
        target=a.out/name
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(folder/name,target)
    radial.save(a.out/'resume.json',dict(producer=a.resume,receipt_sha256=proof['receipt_sha256'],
        members=len(names),physical_fields_unchanged=True))


def observables(doc):
    out={key:float(doc[value]) for key,value in OBS.items()}
    out['surface_abs']=max(out['exterior_abs'],out['interior_abs'])
    require(np.isfinite(list(out.values())).all() and out['min_area_ratio']>0,
            'Incomplete signed original G5 observations')
    return out


def assess(model,solver,retained,row,x,gradient,obs):
    result=radial.assess(model,solver,row,x,gradient)
    _,_,_,_,_,lift,D,_=retained.control(row['degree'],row['target_mm'] is not None)
    old=retained_projection(D,lift,model,row,x,gradient)
    result.update(old)
    result['source_observables']=obs
    result['complete_and_retained_stationary']=bool(result['stationarity_pass'] and
        result['constraint_pose_pass'] and old['retained_M9_projected_inf']<=radial.GATE and
        obs['min_area_ratio']>0)
    return result


def compare_one(coarse,fine):
    delta=abs(float(fine)-float(coarse))
    relative=delta/abs(float(fine)) if fine!=0 else None
    return dict(original_128=float(coarse),combined_256=float(fine),absolute_difference=delta,
        relative_to_abs_256=relative,adjacent_2pct=(relative<=.02 if relative is not None else None),
        zero_fine_denominator=bool(fine==0))


def point(a,folder,name,item,rule,identity,solvers):
    folder.mkdir(parents=True,exist_ok=True)
    result_path=folder/'result.json'
    if result_path.is_file():
        previous=json.loads(result_path.read_bytes())
        require(previous['identity']==identity,'Different saved angular observation')
        if previous.get('complete'):
            member=folder/previous['arrays']['file']
            require(member.is_file() and radial.sha(member)==previous['arrays']['sha256'],
                    'Missing saved same-field first variations')
            return previous
    model,old=item['model'],item['retained_model']
    x,row,g128=item['x'],item['row'],item['gradient_G5']
    xhash=radial.digest(x)
    solver,retained=solvers
    require(solver.s is model and retained.s is old,'Different actual low-anchor solvers')
    even=dict(gradient=g128,gradient_bend=None,observables=observables(item['doc']['G5']))
    before=assess(model,solver,retained,row,x,g128,even['observables'])
    # A current principal-metric whitening basis need not be the historical
    # retained L3 M9 basis. Record both; never equate their infinity norms.
    reported={key:value for key,value in item['doc']['G5'].items()
              if key=='projected_inf' or key.startswith('retained_')}
    radial.save(folder/'original_128.json',dict(x_sha256=xhash,source_field=item['spec']['field'],
        signed_full_gradient_sha256=item['spec']['G5_gradient_raw_sha256'],
        original_reported=reported,current_principal_metric=before,
        retained_metric_sha256=radial.digest(old._reference),
        retained_metric_is_current_M11_angular_principal_submatrix=True,
        original_retained_metric_or_basis_bitwise_equality_claimed=False))
    odd=angular.read_half(a,folder/'half',model,x,rule,identity,include_bend_gradient=False)
    fine=angular.combine(even,odd)
    after=assess(model,solver,retained,row,x,fine['gradient'],fine['observables'])
    require(radial.digest(x)==xhash and radial.digest(g128)==item['spec']['G5_gradient_raw_sha256'],
            'Angular read changed the signed coordinates or original gradient')
    quantities={key:compare_one(even['observables'][key],fine['observables'][key])
        for key in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs','surface_abs')}
    reactions={}
    for key in ('C_reaction_N','torque_Nm'):
        lo,hi=before.get(key),after.get(key)
        if lo is not None and hi is not None:
            reactions[key]=compare_one(lo,hi)
    difference=fine['gradient']-g128
    _,_,_,_,_,_,D,_=solver.control(row['degree'],row['target_mm'] is not None)
    projected=D.T@difference
    filename='same_field_first_variations.npz'
    source.sweeps.write_npz(folder/filename,x=x,original_128_gradient=g128,
        odd_128_gradient=odd['gradient'],combined_256_gradient=fine['gradient'])
    energies=all(quantities[key]['adjacent_2pct'] for key in ('energy_J','membrane_J','bending_J'))
    both=before['complete_and_retained_stationary'] and after['complete_and_retained_stationary']
    result=dict(schema='q151-actual-M11-same-field-angular-source-v1',identity=identity,case=name,
        complete=True,x_sha256=xhash,source_field=item['spec']['field'],control=row,
        old_128_rule=rule.meta,odd_128_receipt=odd['block_receipt'],
        original_128=before,odd_128_observables=odd['observables'],combined_256=after,
        actual_128_to256_gradient_increment=dict(raw_l2=float(np.linalg.norm(difference)),
            raw_inf=float(np.max(abs(difference))),complete_projected_inf=float(np.max(abs(projected))),
            complete_projected_l2=float(np.linalg.norm(projected))),
        original_reported_128=reported,observable_comparisons=quantities,reaction_comparisons=reactions,
        energy_source_angular_2pct=bool(energies),current_128_and_256_full_and_retained_stationary=bool(both),
        energy_and_gradient_angular_axis_qualified=bool(energies and both),
        finite_or_zero_torque_relative_comparison_not_silently_omitted=True,
        original_accepted_128_audit_preserved=True,new_equilibria=0,new_even_128_integrations=0,
        new_natural_H_integrations=0,new_deformed_H_integrations=0,new_deformed_spectra=0,
        independent_physical_peak_scans_repeated=0,preserved_field_geometry_and_both_surface_signs=True,
        stability_classification_inferred_from_this_read=False,
        arrays=dict(file=filename,sha256=radial.sha(folder/filename),x_sha256=xhash,
            original_128_gradient_sha256=radial.digest(g128),odd_128_gradient_sha256=radial.digest(odd['gradient']),
            combined_256_gradient_sha256=radial.digest(fine['gradient'])))
    radial.save(result_path,result)
    return result


def work(a,p,tmp):
    require(radial.sha(Path(source.__file__))==p['source_restorer_sha256'] and
            radial.sha(Path(angular.__file__))==p['half_orbit_core_sha256'],
            'Different source restorer or half-orbit implementation')
    require(p['source_stationarity_gate']==radial.GATE and p['adjacent_relative_gate']==.02,
            'The original acceptance gates changed')
    big,states,rules,proof=restore_fields(a,p,tmp)
    require(all(item['model'].h==p['thickness_mm'] for item in states.values()),'Different actual thickness')
    require(p['cases']==list(states) and rules[1].meta['order']==5 and rules[1].meta['nt']==128,
            'Different registered cases or original G5 rule')
    rule=rules[1]
    odd=angular.half_rule(rule)
    signature=source.nested.signature(dict(plan=a.plan_sha,script=radial.sha(Path(__file__)),
        source_restorer=p['source_restorer_sha256'],half_orbit=p['half_orbit_core_sha256'],
        fields={name:item['spec']['field'] for name,item in states.items()},
        original_G5_rule=rule.meta,odd_G5_rule=odd.meta,full_natural_metric=radial.digest(big._reference)))
    restore_own(a,signature,tmp)
    radial.save(a.out/'source.json',dict(contract=signature,plan_sha256=a.plan_sha,actual_source=proof,
        original_G5_rule=rule.meta,odd_G5_rule=odd.meta,operator=p,scope=p['scope'],same_x_only=True,
        old_even_integrals_repeated=False,complete_natural_matrix_restored_not_reassembled=True))
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    retained=next(iter(states.values()))['retained_model']
    require(all(z['model'] is big and z['retained_model'] is retained for z in states.values()),
            'Expected a shared complete M11/L3 and retained M9/L3 pair')
    solvers=(radial.PathSolver(big,opts),radial.PathSolver(retained,opts))
    results={}
    def summary():
        radial.save(a.out/'summary.json',dict(contract=signature,
            complete=len(results)==len(states) and all(z.get('complete') for z in results.values()),
            fields=results,scope=p['scope'],no_other_field_or_M_level_inherits_this_angular_check=True))
    for name,item in states.items():
        folder=a.out/'points'/name
        identity=source.nested.signature(dict(source=signature,case=name,
            x_sha256=item['spec']['field']['x_sha256']))
        try:
            value=point(a,folder,name,item,rule,identity,solvers)
            results[name]=dict(complete=value['complete'],path=str((folder/'result.json').relative_to(a.out)),
                sha256=radial.sha(folder/'result.json'),x_sha256=value['x_sha256'],
                energy_and_gradient_angular_axis_qualified=value['energy_and_gradient_angular_axis_qualified'],
                observable_comparisons=value['observable_comparisons'],reaction_comparisons=value['reaction_comparisons'],
                original_128_full_inf=value['original_128']['projected_inf'],
                original_128_retained_inf=value['original_128']['retained_M9_projected_inf'],
                combined_256_full_inf=value['combined_256']['projected_inf'],
                combined_256_retained_inf=value['combined_256']['retained_M9_projected_inf'])
        except TimeoutError:
            results[name]=dict(complete=False,status='time_budget',actual_saved_prefix=True)
            summary()
            return
        except Exception as exc:
            folder.mkdir(parents=True,exist_ok=True)
            error=dict(complete=False,status='failed',exception=type(exc).__name__,reason=str(exc))
            radial.save(folder/'failure.json',error)
            results[name]=error
        summary()
        gc.collect()
    failures=[name for name,z in results.items() if z.get('status')=='failed']
    if failures:
        raise RuntimeError('Other independent angular reads preserved; failures: '+', '.join(failures))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--resume')
    a=parser.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0,'Wrong signed angular plan')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            work(a,json.loads(a.plan.read_bytes()),Path(tmp))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
