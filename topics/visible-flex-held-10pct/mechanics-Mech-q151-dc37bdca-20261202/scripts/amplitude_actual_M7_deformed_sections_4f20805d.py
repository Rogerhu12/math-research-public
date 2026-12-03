"""Classify complete source tangents at actual M7 fields, preserving their original physical history."""
import argparse
from copy import copy
import gc
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_actual_angular_M7_inputs_4f20805d as inputs
import amplitude_actual_angular_M7_three_anchors_4f20805d as producer
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
import amplitude_actual_deformed_section_4f20805d as sections

radial=inputs.radial
nested=inputs.nested
spectra=inputs.spectra
require=inputs.require


def signed_text(a,path,expected):
    f=a.base/path
    require(radial.sha(f)==expected,'Different signed text: '+path)
    return json.loads(f.read_bytes())


def source_models(a,p,source):
    """Rebuild only the accepted physical dictionary; do not replay old equilibria or natural integrals."""
    old=signed_text(a,p['original_geometry_plan']['path'],p['original_geometry_plan']['sha256'])
    geometry={k:inputs.l4.signed(a,*v) for k,v in old['geometry'].items()}
    l2,l3,l4=map(geometry.get,('L2','L3','L4'))
    require(all(radial.sha(a.cache/path)==checksum for path,checksum in l2['material'].items()),
            'Different original material input')
    origin=radial.FreeShell(a.cache,48,128,57,5,.6,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    origin._geom=radial.Q151Geometry.from_cache(a.cache)
    a1=inputs.l4.previous.mer.build(origin,l2['parent_knots'])
    a2,_=inputs.l4.previous.deeper.build(a1,np.asarray(l2['target_extra_positive_q']))
    old3,_=inputs.l4.recovered.broad.build(a2,np.asarray(l3['target_source_q']))
    old4,_=inputs.l4.bands.build(old3,l4['target_source_bands'],l4['maximum_source_knot_offset'])
    big,structure=inputs.angular.build(old4)
    require((big.size,big.parent.size)==(5055,4695) and structure==source['hierarchy'],
            'Actual M7 material dictionary or its meridian hierarchy changed')
    return big,dict(full90=big,well30=big.parent,zero90=big.parent)


def restore_actual(a,p,tmp):
    run,attempt,case,_,_=p['producer'].split('/')
    receipt=a.base/'results'/'runs'/run/('extension-'+attempt+'-'+case)/'run.json'
    require(radial.sha(receipt)==p['run_manifest_sha256'],'Actual M7 run receipt differs')
    mf=json.loads(receipt.read_bytes())
    require(mf['source_sha']==p['producer_commit'] and
            mf['script_sha256']==p['producer_script_sha256'] and mf['solver_step']=='success',
            'Different actual M7 producer')
    names=[p['source_member']]
    names += [n for n in mf['outputs'] if n.startswith('reference_matrices/'+p['source_contract']+'/')]
    for spec in p['cases']:
        names += [spec[k] for k in ('result','progress','peaks','witness','G5_gradient')]
        names.append(spec['field']['member'])
    names=sorted(set(names))
    folder,proof=spectra.fetch_members(a,p['producer'],names,tmp)
    require(proof['receipt_sha256']==p['run_manifest_sha256'] and
            proof['members'][p['source_member']]==p['source_member_sha256'] and
            proof['members'][p['reference_index']]==p['reference_index_sha256'],
            'Incorrect actual M7 source or reference index')
    source=json.loads((folder/p['source_member']).read_bytes())
    require(source['contract']==p['source_contract'] and source['operators']==p['operators'],
            'Original physical operator contract differs')
    for name,checksum in p['operators'].items():
        require(radial.sha(a.base/'scripts'/name)==checksum,'Original operator changed: '+name)
    big,models=source_models(a,p,source)
    matrices,reference_audit=sweeps.take_metric(folder,p['source_contract'],big.size)
    require(set(matrices)=={'direct'} and reference_audit['source_blocks']==328 and
            radial.digest(matrices['direct'])==p['reference_full_SHA256'],'Actual M7 natural matrix differs')
    big._reference=matrices['direct']
    small=big.parent
    small._reference=big._reference[np.ix_(big.parent_indices,big.parent_indices)]
    require(radial.digest(small._reference)==p['reference_small_SHA256'],
            'The actual lower meridian natural submatrix differs')
    rules=[radial.RadialRule(big._geom,*t) for t in p['rules']]
    require(producer.rules_identity(rules)==source['axes'],'Actual source integration layout differs')
    states={}
    src_args=copy(a)
    src_args.out=folder
    for spec in p['cases']:
        name=spec['name']
        model=models[name]
        for key in ('result','progress','peaks','witness','G5_gradient'):
            require(proof['members'][spec[key]]==spec[key+'_sha256'],'Wrong signed actual member '+key)
        require(proof['members'][spec['field']['member']]==spec['field']['npz_sha256'],
                'Wrong signed actual field array')
        doc=json.loads((folder/spec['result']).read_bytes())
        progress=json.loads((folder/spec['progress']).read_bytes())
        peaks=json.loads((folder/spec['peaks']).read_bytes())
        require(doc['field']==spec['field'] and doc['contract']==p['source_contract'] and
                progress['field']==spec['field'] and doc['M7_raw']==model.size==spec['raw_dimension'] and
                doc['complete'] and doc['G3_source_pass'] and doc['G5_source_pass'] and
                doc['G3_G5']['energy_force_amplitude_2pct'] and
                doc['G3_G5']['membrane_and_cross_surface_peak_2pct'] and
                all(doc['G3_G5']['each_physical_face_2pct'].values()) and doc['angular_peak_2pct'],
                'The actual source field or its accepted source axes changed')
        x=nested.checked_x(folder/spec['field']['member'],spec['field']['x_sha256'],p['source_contract'])
        row={k:spec[k] for k in ('degree','target_mm')}
        producer.correction.verify_witness(src_args,progress,model,row,x)
        require(np.array_equal(model.grid.q[model.rings],np.asarray(doc['original_ring_q'])),
                'Actual control ring changed')
        with np.load(folder/spec['G5_gradient'],allow_pickle=False) as z:
            require(int(z['completed'])==556,'Original G5 gradient prefix is incomplete')
            g5=z['gradient'].copy()
        require(g5.shape==x.shape and np.isfinite(g5).all() and
                radial.digest(g5)==spec['G5_gradient_raw_sha256'],'Original G5 full physical gradient differs')
        states[name]=dict(spec=spec,model=model,row=row,x=x,gradient_G5=g5,doc=doc,
                          actual_peak_file_sha256=radial.sha(folder/spec['peaks']))
    proof.update(natural_reference_reassembled=False,accepted_equilibria_resolved_again=0,
        reference_full_SHA256=p['reference_full_SHA256'],reference_small_SHA256=p['reference_small_SHA256'],
        source_rules=source['axes'])
    return big,states,rules,proof


def resume(a,sig,tmp):
    if not a.resume:
        return
    run,attempt,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different deformed-spectrum runner')
    names=[n for n in mf['outputs'] if n.startswith('tangents/') or n in ('source.json','summary.json')]
    folder,proof=spectra.fetch_members(a,a.resume,names,tmp)
    require(json.loads((folder/'source.json').read_bytes())['contract']==sig,
            'Different actual fields or physical source section on resume')
    for name in names:
        dest=a.out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(folder/name,dest)
    radial.save(a.out/'resume.json',dict(contract=sig,members=len(names),receipt_sha256=proof['receipt_sha256']))


def summarize(a,sig,states,results):
    points={}
    for name,item in states.items():
        pair=results.get(name,{})
        points[name]=dict(field=item['spec']['field'],control=item['row'],rules=pair,
            complete=all(pair.get(rule,{}).get('complete') for rule in ('G3','G5')),
            independent_membrane_peak_M_axis_still_separate=True)
        if points[name]['complete']:
            one,two=(pair[k] for k in ('G3','G5'))
            points[name]['source_classification_agrees']=one['classification']==two['classification']
            points[name]['positive_in_both_complete_sections']=all(
                v['classification']=='positive_on_full_tangent' for v in (one,two))
            points[name]['negative_direction_in_any_complete_section']=any(
                v['classification']=='negative_feasible_direction' for v in (one,two))
            points[name]['eigenvalue_endpoint_2pct_gate_added']=False
    doc=dict(schema='q151-actual-M7-source-section-summary-v1',contract=sig,points=points,
        complete=all(v['complete'] for v in points.values()),new_equilibria=0,
        new_natural_matrix_integrations=0,finite_precision_and_current_displacement_space_only=True)
    radial.save(a.out/'summary.json',doc)
    return doc


def work(a,p,tmp):
    require(p['stationarity']==radial.GATE and p['relative_gate']==.02 and
            p['spectral_sign_gate']==sections.SIGN_GATE and
            p['rules']==[list(t) for t in radial.RULES] and
            radial.sha(a.base/p['core']['path'])==p['core']['sha256'],'Wrong operator or original gate')
    big,states,rules,proof=restore_actual(a,p,tmp)
    operators={Path(m.__file__).name:radial.sha(Path(m.__file__)) for m in
               (sections,inputs,producer,sweeps,radial,spectra)}
    sig=nested.signature(dict(plan=a.plan_sha,script=radial.sha(Path(__file__)),operators=operators,
        producer=p['producer'],actual_fields=[s['field'] for s in p['cases']],rules=proof['source_rules']))
    resume(a,sig,tmp)
    radial.save(a.out/'source.json',dict(contract=sig,plan_sha256=a.plan_sha,operators=operators,
        actual_source=proof,core_scope=p['scope'],natural_matrix_is_stability_operator=False))
    results={}
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    solver=None
    active_model=None
    for name,item in states.items():
        if time.monotonic()>=a.deadline:
            break
        model=item['model']
        if model is not active_model:
            solver=None
            gc.collect()
            solver=radial.PathSolver(model,opts)
            active_model=model
        results[name]={}
        for label,rule in zip(('G3','G5'),rules):
            if time.monotonic()>=a.deadline:
                break
            identity=nested.signature(dict(origin=sig,case=name,rule=label,x=radial.digest(item['x'])))
            folder=a.out/'tangents'/name/label
            try:
                result=sections.inspect(a,folder,model,solver,item['row'],item['x'],item['doc'][label],
                    rule,identity,name,item['gradient_G5'] if label=='G5' else None)
                results[name][label]=dict(complete=result.get('complete',False),status=result.get('status'),
                    classification=result.get('classification'),path=str((folder/'tangent.json').relative_to(a.out)),
                    sha256=radial.sha(folder/'tangent.json'),
                    generalized=result.get('generalized'),source_stationarity=result.get('source_stationarity'),
                    zero_harmonics=result.get('zero_harmonics'),phase_only_interior=result.get('phase_only_interior'),
                    amplitude_release=result.get('amplitude_release'))
            except Exception as exc:
                folder.mkdir(parents=True,exist_ok=True)
                error=dict(complete=False,status='failed',exception=type(exc).__name__,reason=str(exc))
                radial.save(folder/'failure.json',error)
                results[name][label]=error
            summarize(a,sig,states,results)
            gc.collect()
    summarize(a,sig,states,results)
    failures=[name+'/'+rule for name,pair in results.items() for rule,value in pair.items()
              if value.get('status')=='failed']
    if failures:
        raise RuntimeError('Completed other independent sections; hard failures remain: '+', '.join(failures))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--plan-sha',required=True)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--minutes',type=float,default=275.)
    ap.add_argument('--resume')
    a=ap.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0,'Wrong signed plan')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as scratch:
            work(a,json.loads(a.plan.read_bytes()),Path(scratch))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
