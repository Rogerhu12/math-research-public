"""Resolve the 3009-coordinate stage for the two H.1 fixed-amplitude fields on either side of the midpoint."""
from copy import copy
import json
from pathlib import Path
import time
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np

import amplitude_actual_fine_phase_torque_peak_material_comparison_4f20805d as translation
import amplitude_H010_H020_registered_nonzero_curves_from_preserved_fields_4f20805d as curve
import read_H010_45_selected_fixed_amplitude_material_sources_and_responses_4f20805d as archive

shared, require, radial = curve.shared, curve.require, curve.radial
IDS = (11,13)
TAGS = ('G3','G5')


def inputs(a,p,tmp):
    original_plan = shared.document(a,p['curve_plan'])
    manifest = curve.inputs.document(a,p['producer_manifest'])
    registration = p['archive']
    require(manifest['run_id']==str(registration['run_id']) and manifest['source_sha']==registration['source_commit']
            and manifest['solver_step']=='success' and manifest['source_recovery']=='success' and
            manifest['job']['name']==p['case'] and manifest['script_sha256']==radial.sha(Path(curve.__file__)) and
            p['curve_plan'][1] in manifest['job']['args'] and
            (original_plan['body'],original_plan['h_mm'],original_plan['degree'])==('H010',.1,30),
            'Different completed H010 fixed-angle comparison')
    path = tmp/'original_material_response.zip'
    shared.received.source.archive_download(registration,path)
    fields={}
    with ZipFile(path) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Duplicate original response member')
        def document(name):
            expected=manifest['outputs'][name]; data,ref=archive.raw(z,name,expected['sha256'])
            require(ref['bytes']==expected['bytes'],'Different observed document size')
            return json.loads(data)
        axis=document('curve_identity.json')
        records=document('original_fixed_curve_fields.json')['original_fields']
        base=axis['inputs']; contract=axis['contract']
        require(contract==archive.signature(base) and base['plan']==p['curve_plan'][1] and
                base['fine_coefficients']==3045 and base['coarse_coefficients']==2985 and base['fine_fixed_directions']==3037 and
                (base['h_mm'],base['degree'])==(.1,30) and len(records)==25 and
                all(records[str(i)]['x_sha256']==base['original_fields'][str(i)] for i in range(25)) and
                all(records[str(i)]['preceding_csv_x_sha256']==records[str(i-1)]['x_sha256'] for i in range(1,25)),
                'Different previously measured chain of fixed-amplitude controls')
        sweep_ids=tuple(i for i in range(25) if i!=12)
        selected={i:records[str(i)] for i in IDS}
        originals=archive.original_fields(original_plan,tmp,selected)
        for i in IDS:
            row=selected[i]
            name='fields/i%02d/material_midpoint_responses.json'%i
            fine=document(name)
            require(manifest['outputs'][name]['sha256']==p['fine_responses'][str(i)] and
                    fine['contract']==archive.signature([contract,i,row['x_sha256']]) and fine['source_stationarity'] and
                    fine['original_2985_parent']==row and fine['degree']==30 and fine['h_mm']==.1 and
                    fine['physical_coefficients']==3045 and fine['measured_fixed_directions']==3037 and
                    abs(fine['target_C_mm']-original_plan['C0_mm']*(1-i/24.))<1e-10,
                    'Different stationary 3045 comparison field')
            field=fine['actual_field']; member='fields/i%02d/'%i+field['member']
            require(manifest['outputs'][member]['sha256']==field['sha256'],'Changed fine field registration')
            bank,_=archive.arrays(z,member,field['sha256'])
            with bank:
                require(bank['x'].shape==bank['g'].shape==(3045,) and radial.digest(bank['x'])==field['x_sha256'] and
                        radial.digest(bank['g'])==field['g_sha256'] and str(bank['contract'])==fine['contract'],
                        'Different numerical endpoint of the higher material level')
            x=np.r_[originals[i][0],np.zeros(24)]
            fields[i]=dict(x=x,g={},origin={},source={},row=row,fine=fine,controls=dict(degree=30,target_mm=fine['target_C_mm']))
        for tag,rule in zip(TAGS,base['source_rules'],strict=True):
            count=328 if tag=='G3' else 556
            name='curve_sources/'+tag+'.npz'; doc=document('curve_sources/'+tag+'_complete.json')
            sig=archive.signature([contract,rule,[records[str(i)]['x_sha256'] for i in sweep_ids],[records[str(i)][tag] for i in sweep_ids]])
            expected=manifest['outputs'][name]['sha256']
            bank,_=archive.arrays(z,name,expected)
            with bank:
                require(rule['order']==int(tag[1]) and int(bank['done'])==count and str(bank['contract'])==doc['contract']==sig and
                        bank['added_work'].shape==(24,60) and bank['missing_old_g'].shape==(24,2985),
                        'Different mid-curve full source sweep')
                for i in IDS:
                    j=sweep_ids.index(i); v=fields[i]; row=v['row']; fine=v['fine']
                    owner=doc['sources'][str(i)]
                    original_g=originals[i][1].get(tag,bank['missing_old_g'][j])
                    full=np.r_[original_g,bank['added_work'][j]]
                    require(owner['original_field']==row['x_sha256'] and owner['original_source']==row[tag] and
                            owner['original_source_document']==row['original_document'] and owner['gradient_3045_sha256']==radial.digest(full)
                            and owner['shared_source_member']==name and owner['shared_source_sha256']==expected and
                            owner['completed_blocks']==count and owner['source_rule']==rule,
                            'Different material gradient at the original uncorrected coefficients')
                    coarse={k:fine['original_2985_to_3045'][tag][k]['first'] for k in curve.METRICS}
                    e=bank['energy'][j]/1000.
                    require(np.allclose(e,[coarse['membrane_J'],coarse['bending_J']],rtol=1e-8,atol=1e-12) and
                            np.array_equal(e,[owner['measured_same_field_energies_J'][k] for k in ('membrane_J','bending_J')]),
                            'Different energy at the original coefficients')
                    coarse.update(owner['measured_same_field_energies_J'])
                    coarse['min_area_ratio']=float(bank['min_area'][j])
                    require(coarse['min_area_ratio']>0 and np.isfinite(full).all(),'Invalid signed embedded state')
                    v['g'][tag]=full[:3009].copy()
                    v['source'][tag]=coarse
                    v['origin'][tag]=dict(original_published_field=row['x_sha256'],measured_original_source=owner,
                        embedded_3009_x=radial.digest(v['x']),embedded_3045_x=radial.digest(np.r_[v['x'],np.zeros(36)]),
                        retained_3009_gradient_sha256=radial.digest(v['g'][tag]))
    path.unlink()
    return fields,base,original_plan


def corrector():
    resume=translation.translated(shared.correct.resume_state,[('(3045,)','(3009,)')])
    correction=SimpleNamespace(**vars(shared.correct));correction.resume_state=resume
    return translation.translated(shared.correct_field,[
        ('initial=np.r_[x,np.zeros(36)]','initial=x.copy()'),
        ('full_3037_source_stationarity=interested if D.shape[1]==3037 else None,',
         'full_3001_source_stationarity=interested if D.shape[1]==3001 else None,'),
        ('source_stationarity=interested if D.shape[1]==3037 else None,',
         'source_stationarity=interested if D.shape[1]==3001 else None,'),
        ('displacement_spaces=[3009,3045]','displacement_spaces=[2985,3009]'),
        ('This material comparison concerns the measured phase and fixed half amplitude.',
         'This comparison resolves the actual 3009-coordinate field at its own fixed amplitude and phase.')],correct=correction)


def restore(a,identity,tmp):
    if not a.resume:return
    meta,manifest=shared.mid.history.manifest_for(a,a.resume)
    require(manifest['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in manifest['job']['args'],
            'Different original two-control correction')
    names=[n for n in manifest['outputs'] if n=='intermediate_identity.json' or n.startswith('fields/')]
    root,receipt=shared.mid.archived.archive.fetch_members(a,a.resume,names,tmp)
    require(receipt['receipt_sha256']==radial.sha(meta) and json.loads((root/'intermediate_identity.json').read_bytes())==identity,
            'Different controls or physical space in previous correction')
    for n in names:shared.mid.history.copy_member(root,a,n,receipt['members'][n])


def run(a,p,tmp):
    require(tuple(p['controls'])==IDS and all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),
            'Different material sources or selected controls')
    a.tmp=tmp; data,base,plan=inputs(a,p,tmp)
    own=shared.document(a,plan['own_material_plan'])
    require(all(radial.sha(a.base/k)==v for k,v in own['operators'].items()),'Different own material registration')
    model,solver,rules,reference=curve.own_H010.owner.own_model(a,own,tmp)
    off,A=model.projected_equator(np.deg2rad(30.));D=solver.control(30,True)[6];W=solver.W
    require(model.size==3009 and model.legacy.size==2985 and np.array_equal(model.canonical_indices,np.arange(15,39)) and
            D.shape==(3009,3001) and W.shape==(3009,3003) and
            max(np.max(abs(A@D)),np.max(abs(model.gauge@D)),np.max(abs(model.gauge@W)))<=1e-8 and
            reference['old_matrix_sha256']==base['old_reference']==own['accepted_joint_matrix_sha256'] and
            base['source_rules']==[r.meta for r in rules],'Different natural reference, fixed section or material rules')
    ident=dict(request=a.plan_sha,natural_H0=reference['old_matrix_sha256'],degree=30,h_mm=.1,dimensions=[2985,3009,3045],
        fixed_C_S=3001,controls={str(i):dict(target=data[i]['controls'],legacy_x=data[i]['row']['x_sha256'],
            embedded_x=radial.digest(data[i]['x']),gradient={k:radial.digest(v) for k,v in data[i]['g'].items()},
            fine_x=data[i]['fine']['actual_field']['x_sha256']) for i in IDS})
    restore(a,ident,tmp)
    radial.save(a.out/'intermediate_identity.json',ident)
    solve=corrector()
    cache=None
    try:
        try:
            cache=shared.correct.transport.MappedSampleCache(model,dict(plan=a.plan_sha,physical=3009),
                parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            cache.original=model.uncached_sample;model.sample_cache=cache
        except OSError as exc:
            radial.save(a.out/'mapped_samples_unavailable.json',dict(reason=str(exc)))
        summary={}
        root_deadline=a.deadline
        for num,i in enumerate(IDS):
            v=data[i];child=copy(a);child.out=a.out/'fields'/('i%02d'%i);child.out.mkdir(parents=True,exist_ok=True)
            current=time.monotonic();child.deadline=current+max(0.,root_deadline-current)/(len(IDS)-num)
            contract=archive.signature([ident,i])
            output=child.out/'material_midpoint_responses.json'
            report=json.loads(output.read_bytes()) if output.is_file() else None
            initial={k:shared.joint.observe(model,off,A,D,W,v['x'],v['g'][k],v['controls'],v['source'][k]) for k in TAGS}
            radial.save(child.out/'original_embedded_state.json',dict(contract=contract,source=v['origin'],observed=initial))
            stop=None
            try:
                if report is None or not report['source_stationarity']:
                    solve(child,model,off,A,D,W,v['x'],v['g'],dict(controls=v['controls'],source=v['source']),v['origin'],
                          rules,contract,np.empty((3009,0)))
            except TimeoutError as exc:
                stop=str(exc)
            values=json.loads(output.read_bytes()) if output.is_file() else None
            status=json.loads((child.out/'correction/progress.json').read_bytes())
            small=dict(control=i,target_C_mm=v['controls']['target_mm'],contract=contract,stop=stop or status.get('stop'),
                current=status['field'],current_source=status['source'],stationary=False)
            if values is not None:
                require(values['contract']==contract and values['physical_coefficients']==3009 and values['measured_fixed_directions']==3001,
                        'Different intermediate material observation')
                small.update(stationary=bool(values['source_stationarity']),actual_field=values['actual_field'])
                if values['source_stationarity']:
                    require(values['actual_field']==status['field'],'Different stationary numerical field')
                    small['G3_to_G5']=values['between_two_integrations']
                    small['original_2985_to_3009']={k:shared.held.joint.comparisons(dict(v['source'][k]),values['measured_sources'][k]) for k in TAGS}
                    small['actual_3009_to_actual_3045']={k:shared.held.joint.comparisons(values['measured_sources'][k],v['fine']['measured_sources'][k]) for k in TAGS}
            summary[str(i)]=small
            radial.save(a.out/'H010_fixed30_two_intermediate_material_responses.json',summary)
    finally:
        model.sample_cache=None
        if cache is not None:cache.close()


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
