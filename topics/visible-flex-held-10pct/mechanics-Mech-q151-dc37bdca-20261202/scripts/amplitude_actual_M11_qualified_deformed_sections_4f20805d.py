"""Complete physical tangent at one frozen M11 field, on G3/128 and independently on G5/256."""
import argparse
import gc
import json
import os
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace
import numpy as np

import amplitude_actual_M11_low_source_angular_union_4f20805d as angular
import amplitude_active_meridian_deformed_tangent_4f20805d as operator
import amplitude_M7_complete_spectra_coordinate_recovery_4f20805d as coordinates
import amplitude_saved_section_coordinates_4f20805d as qr
from fold_source_checkpoint_4f20805d import atomic_json

source = angular.source
baseline = operator.baseline
radial = source.radial
require = source.require


def native_json(value):
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {k: native_json(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [native_json(v) for v in value]
    return value


def save(path, value):
    atomic_json(path, native_json(value))


def same_field(a, p, name, item, rule, tmp):
    spec = p['angular_observation']
    run, attempt, case, _, _ = spec['producer'].split('/')
    base = a.base/'results/runs'/run/('extension-'+attempt+'-'+case)
    mf = source.l4.signed(a, str((base/'run.json').relative_to(a.base)), spec['manifest_sha256'])
    require(str(mf['run_id']) == run and str(mf['attempt']) == attempt and mf['case']==case and
            mf['source_sha']==spec['source_commit'] and mf['script_sha256']==spec['entry_sha256'] and
            mf['solver_step']=='success', 'Different completed angular source')
    prefix = 'points/'+name+'/'
    data = spec['points'][name]
    docname = prefix+'result.json'
    arrname = prefix+'same_field_first_variations.npz'
    docs, proof = source.spectra.fetch_members(a, spec['producer'], ['summary.json',docname,arrname], tmp)
    summary = json.loads((docs/'summary.json').read_bytes())
    doc = json.loads((docs/docname).read_bytes())
    info = summary['fields'][name]
    require(summary['contract']==spec['contract'] and proof['members']['summary.json']==spec['summary_sha256'] and
            summary['complete'] and info['sha256']==data['document_sha256']==proof['members'][docname] and
            data['arrays_sha256']==doc['arrays']['sha256']==proof['members'][arrname] and
            doc['complete'] and doc['old_128_rule']==rule.meta and doc['energy_and_gradient_angular_axis_qualified'] and
            doc['current_128_and_256_full_and_retained_stationary'] and doc['combined_256']['constraint_pose_pass'] and
            doc['x_sha256']==info['x_sha256']==data['x_sha256']==radial.digest(item['x']),
            'The same actual field does not have a qualified angular union')
    with np.load(docs/arrname, allow_pickle=False) as z:
        fields = {key:z[key].copy() for key in ('x','original_128_gradient','odd_128_gradient','combined_256_gradient')}
    for key,v in fields.items():
        h = radial.digest(v)
        require(v.shape==item['x'].shape and np.isfinite(v).all() and
                h==doc['arrays'][key+'_sha256']==mf['outputs'][arrname]['npy_raw_payload_sha256'][key+'.npy'],
                'Wrong actual physical array '+key)
    require(np.array_equal(fields['x'],item['x']) and np.array_equal(fields['original_128_gradient'],item['gradient_G5']) and
            np.array_equal(fields['combined_256_gradient'],.5*(fields['original_128_gradient']+fields['odd_128_gradient'])),
            'Different physical field, old gradient or angular union')
    val = doc['combined_256']
    require(val['stationarity_pass'] and val['complete_and_retained_stationary'], 'Full source stationarity failed')
    obs = val['source_observables']
    parent = dict(total_J=obs['energy_J'], membrane_J=obs['membrane_J'], bending_J=obs['bending_J'], torque_Nm=val['torque_Nm'])
    return fields['combined_256_gradient'], parent, proof


def restore(a, contract, tmp):
    if not a.resume:
        return
    run, attempt, case, _, _ = a.resume.split('/')
    mf = json.loads((a.base/'results/runs'/run/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)), 'Different physical tangent runner on resume')
    # Only the current authenticated block generations are needed. Keep the actual eigensystem and physical probes.
    outputs = mf['outputs']
    indices = [p for p in outputs if p.startswith('sections/') and p.endswith('/index.json') and '/states/blocks/' in p]
    ordinary = [p for p in outputs if p=='source.json' or p=='summary.json' or
                (p.startswith('sections/') and '/states/blocks/' not in p and not p.endswith('failure.json'))]
    signed = sorted(set(indices+ordinary))
    root,proof = source.spectra.fetch_members(a,a.resume,signed,tmp)
    require(json.loads((root/'source.json').read_bytes())['contract']==contract,
            'Saved section belongs to another field, rule or implementation')
    chunks = set()
    for n in indices:
        record = json.loads((root/n).read_bytes())
        for parts in record['members'].values():
            for row in parts:
                member=str(Path(n).parent/row['file'])
                require(row['file']==row['sha256']+'.npz' and outputs[member]['sha256']==row['sha256'],
                        'Invalid signed source-block accumulator')
                chunks.add(member)
    if chunks:
        source.spectra.fetch_members(a,a.resume,sorted(chunks),tmp)
    for n in sorted(chunks.union(signed)):
        dst=a.out/n
        dst.parent.mkdir(parents=True,exist_ok=True)
        if dst.exists():
            require(radial.sha(dst)==outputs[n]['sha256'], 'Conflicting local source checkpoint')
            continue
        try:
            os.link(root/n,dst)
        except OSError:
            shutil.copyfile(root/n,dst)
    save(a.out/'restored.json',dict(producer=a.resume,receipt_sha256=proof['receipt_sha256'],
                                   members=len(chunks.union(signed)),source_contract=contract))


def focused_zero(original):
    def examine(model,solver,x,D,R,H,g,lam,lift,relaxed,positive,negative):
        result=original(model,solver,x,D,R,H,g,lam,lift,relaxed,positive,negative)
        if relaxed.shape!=(model.size,2):
            return result
        # Exact measured first-order section correction along the canonical 45-degree S ray.
        c,err=qr.coefficients(model,D,R,(lift-relaxed)[:,1])
        p=D.T@g
        extended=np.longdouble
        products=np.asarray(c,dtype=extended)*np.asarray(p,dtype=extended)
        correction=float(products.sum(dtype=extended))
        direct=float(np.asarray(lift[:,1]-relaxed[:,1],dtype=extended)@np.asarray(g,dtype=extended))
        sharper=float(np.abs(products).sum(dtype=extended))
        row=result['rays']['45']
        result['focused_45_degree']=dict(observed_finite_section_force_correction_N=correction,
             independently_measured_physical_correction_N=direct,absolute_coordinate_product_sum_N=sharper,
             original_cauchy_schwarz_bound_N=row['finite_section_force_error_bound_N'],
             physical_reconstruction_abs=err,original_classification=row['classification'],
             sharper_sum_is_for_the_current_linearized_residual_only=True,
             positive_curvature_with_unresolved_first_derivative_proves_minimum=False)
        return result
    return examine


def work(a,p,tmp):
    for path,h in p['sources'].items():
        require(radial.sha(a.base/path)==h, 'Different physical implementation '+path)
    actual=source.l4.signed(a,p['actual_plan']['path'],p['actual_plan']['sha256'])
    model,states,rules,original=source.restore_fields(a,actual,tmp)
    name=a.case
    item=states[name]
    require(model.size==7191 and p['angular_observation']['points'][name]['x_sha256']==radial.digest(item['x']),
            'Different M11 physical section')
    gradient,parent,provenance=same_field(a,p,name,item,rules[1],tmp)
    # Drop the M9 principal matrix before forming large complete physical and projected tangents.
    for state in states.values():
        state['retained_model']._reference=None
    del states
    gc.collect()
    signed=source.nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),case=name,
            field=radial.digest(item['x']),H0=original['actual_M11_L3_natural_sha256'],
            rules=[rules[0].meta,operator.union(rules[1]).meta]))
    restore(a,signed,tmp)
    save(a.out/'source.json',dict(contract=signed,plan_sha256=a.plan_sha,case=name,
         actual_field=radial.digest(item['x']),original_source=original,angular_source=provenance,
         source_spaces=['G3/128','G5/(even128+odd128)'],old_deformed_blocks_at_different_x_reused=0,
         new_equilibria=0,new_natural_matrix_blocks=0))
    solver=radial.PathSolver(model,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    low=coordinates.bind(baseline.lowest_specific,physical_coefficients=qr.coefficients,tiles=operator.paired_tiles)
    schur=coordinates.bind(baseline.zero_schur,physical_coefficients=qr.coefficients)
    inspect=coordinates.bind(baseline.inspect,complete_assembly=operator.assemble,lowest_specific=low,
                            zero_schur=focused_zero(schur),atomic_json=save)
    results={}
    # Treat the independently verified production angular rule as the primary engineering section.
    for label,rule,obs,g in [('G5_256',operator.union(rules[1]),parent,gradient),('G3_128',rules[0],item['doc']['G3'],None)]:
        folder=a.out/'sections'/label
        folder.mkdir(parents=True,exist_ok=True)
        identity=source.nested.signature(dict(parent=signed,case=name,rule=label,x=radial.digest(item['x'])))
        try:
            qr.begin(folder)
            rec=inspect(a,folder,model,solver,item['row'],item['x'],obs,rule,identity,name,g)
            results[label]={k:rec.get(k) for k in ('complete','classification','status','generalized','source_stationarity',
                           'zero_harmonics','phase_only_interior','archived_gradient_relative_replay')}
            results[label].update(path='sections/'+label+'/tangent.json',sha256=radial.sha(folder/'tangent.json'))
            if not rec.get('complete'):
                break
        except (ValueError,RuntimeError,np.linalg.LinAlgError) as ex:
            results[label]=dict(complete=False,status='failure',exception=type(ex).__name__,reason=str(ex))
            save(folder/'failure.json',results[label])
        finally:
            yes=len(results)==2 and all(row.get('complete') for row in results.values())
            save(a.out/'summary.json',dict(contract=signed,case=name,complete=yes,sections=results,
                both_full_sections_positive=yes and all(row.get('classification')=='positive_on_full_tangent' for row in results.values()),
                finite_space_only=True,new_equilibria=0))
            gc.collect()
        if time.monotonic() >= a.deadline:
            break
    require(not any(row.get('status')=='failure' for row in results.values()),'One or more actual source sections failed')


def main():
    arg=argparse.ArgumentParser(description=__doc__)
    for n in ('plan','cache','grid-dir','out'):
        arg.add_argument('--'+n,type=Path,required=True)
    arg.add_argument('--case',choices=('well30','zero90'),required=True)
    arg.add_argument('--plan-sha',required=True)
    arg.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    arg.add_argument('--resume')
    arg.add_argument('--minutes',type=float,default=270)
    a=arg.parse_args()
    a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0,'Wrong signed plan or time budget')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as folder:
            work(a,json.loads(a.plan.read_bytes()),Path(folder))
    except Exception as ex:
        save(a.out/'incomplete.json',dict(complete=False,exception=type(ex).__name__,reason=str(ex)))
        raise


if __name__=='__main__':
    main()
