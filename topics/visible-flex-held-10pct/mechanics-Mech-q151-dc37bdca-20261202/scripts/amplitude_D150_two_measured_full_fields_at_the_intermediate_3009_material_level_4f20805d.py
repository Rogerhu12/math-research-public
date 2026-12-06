"""Resolve the 30 and 60 degree full-amplitude D150 fields between their two measured material orders."""
from copy import copy
import inspect
import json
from pathlib import Path
import time
from zipfile import ZipFile

import numpy as np

import amplitude_D150_four_original_full_amplitude_fields_in_own_material_space_4f20805d as diameter
import amplitude_H010_fixed30_two_actual_intermediate_material_fields_4f20805d as intermediate
import amplitude_selected_positive_peak_fields_from_verified_source_shards_4f20805d as verified

shared,radial,require = diameter.shared,diameter.radial,diameter.require
archive=intermediate.archive
ANGLES=(30,60)
TAGS=('G3','G5')


def source_fields(a,p,original,physical,tmp):
    plan=dict(physical)
    plan['controls']=[r for r in physical['controls'] if r['degree'] in ANGLES]
    fields,records=verified.recover(diameter.peak.reader.recover,a,plan,tmp)
    require(set(fields)==set(records)=={3000,6000} and all(row['i']==0 for row in records.values()),
            'Expected the two original full fields')
    path=tmp/'D150_selected_actual_material_source.zip'
    shared.received.source.archive_download(p['archive'],path)
    with ZipFile(path) as z:
        require(len(set(z.namelist()))==len(z.namelist()),'Duplicate archive member')
        def document(name,spec):
            raw,ref=archive.raw(z,name,spec[1])
            require(shared.document(a,spec)==json.loads(raw),'Different measured source document')
            return json.loads(raw)
        identity=document('curve_identity.json',p['physical_identity'])
        result=document('measured_selected_fixed_control_peaks.json',p['full_results'])
        base=identity['inputs']
        keys=[100*deg for deg in (30,45,60,90)]
        contract=shared.half.screen.signature(base)
        require(base['plan']==p['producer_request'][1] and contract==identity['contract']==result['contract']
                and base['selected_controls']==result['controls']==[[i//100,0] for i in keys]
                and (base['body'],base['h_mm'])==('D060',.6) and base['reference']==original['joint_matrix']
                and identity['reference']['original']['scale']==plan['scale']==.8268001397202,
                'Different D150 source geometry, natural matrix or displacement hierarchy')
        data={}
        for degree in ANGLES:
            i=100*degree; key=str(i); row=records[i]
            txt=result['measured'][key]; f=txt['file']
            fine=document(f['path'],p['fine_responses'][str(degree)])
            require(f['sha256']==p['fine_responses'][str(degree)][1] and row==fine['original_2985_parent'] and
                    row['x_sha256']==base['original_2985'][key] and fine['contract']==
                    shared.half.screen.signature([contract,degree,0,row['x_sha256']]) and txt['stationary'] and
                    fine['source_stationarity'] and fine['actual_field']['x_sha256']==txt['x'] and
                    (fine['physical_coefficients'],fine['measured_fixed_directions'],fine['degree'])==(3045,3037,degree) and
                    abs(fine['target_C_mm']-physical['C0_mm'])<1e-9 and
                    fine['measured_sources']['G5']['quadrature_mid_abs']==txt['G5']['quadrature_mid_abs'],
                    'Different measured 3045 field or original full control')
            state=fine['actual_field']
            arr,_=archive.arrays(z,str(Path(f['path']).parent/state['member']),state['sha256'])
            with arr:
                require(arr['x'].shape==arr['g'].shape==(3045,) and str(arr['contract'])==fine['contract'] and
                        radial.digest(arr['x'])==state['x_sha256'] and radial.digest(arr['g'])==state['g_sha256'],
                        'Different final displacement at the comparison level')
            data[degree]=dict(x=np.r_[fields[i]['x'],np.zeros(24)],controls=fields[i]['controls'],
                row=row,fine=fine,g={},source={},origin={})
        for tag,rule in zip(TAGS,base['source_rules'],strict=True):
            doc=document('curve_sources/'+tag+'_complete.json',p['source_owners'][tag])
            owners=doc['sources']
            require(set(owners)=={str(i) for i in keys} and all(owners[str(i)]['original_field']==base['original_2985'][str(i)]
                    for i in keys),'Different four rows of the original numerical integration')
            sig=shared.half.screen.signature([contract,rule,[base['original_2985'][str(i)] for i in keys],
                [owners[str(i)]['original_source'] for i in keys]])
            member='curve_sources/'+tag+'.npz'
            digest=owners['3000']['shared_source_sha256']
            arr,_=archive.arrays(z,member,digest)
            with arr:
                count=328 if tag=='G3' else 556
                require(str(arr['contract'])==doc['contract']==sig and rule['order']==int(tag[1]) and
                        int(arr['done'])==count and arr['added_work'].shape==(4,60) and
                        arr['missing_old_g'].shape==(4,2985),'Changed quadrature or order of the added material work')
                for degree,target in data.items():
                    i=100*degree; j=keys.index(i); owner=owners[str(i)]; row=records[i]
                    old_g=fields[i]['gradients'].get(tag,arr['missing_old_g'][j])
                    full=np.r_[old_g,arr['added_work'][j]]
                    require(owner['shared_source_member']==member and owner['shared_source_sha256']==digest and
                            owner['original_source']==row[tag] and owner['original_source_document']==row['original_document'] and
                            owner['completed_blocks']==count and owner['source_rule']==rule and
                            owner['gradient_3045_sha256']==radial.digest(full) and np.isfinite(full).all(),
                            'Different gradient at the uncorrected embedded field')
                    obs=dict(fields[i]['source'][tag])
                    e=arr['energy'][j]/1000.
                    require(np.allclose(e,[obs['membrane_J'],obs['bending_J']],rtol=1e-8,atol=1e-12) and
                            np.array_equal(e,[owner['measured_same_field_energies_J'][k] for k in ('membrane_J','bending_J')]),
                            'Different same-field material energies')
                    obs.update(owner['measured_same_field_energies_J']);obs['min_area_ratio']=float(arr['min_area'][j])
                    require(obs['min_area_ratio']>0,'Invalid stamped surface')
                    target['g'][tag]=full[:3009].copy();target['source'][tag]=obs
                    target['origin'][tag]=dict(original=owner,embedded_3009_x=radial.digest(target['x']),
                        retained_gradient_sha256=radial.digest(target['g'][tag]))
    path.unlink()
    return data,identity


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()) and p['controls']==list(ANGLES),
            'Different D150 two-field correction')
    original=shared.document(a,p['producer_request'])
    physical=diameter.inputs.document(a,original['actual_fields'])
    require(all(radial.sha(a.base/k)==v for k,v in original['operators'].items()) and
            physical['body']=='D060' and physical['size']=='D150' and physical['scale']==.8268001397202 and
            physical['h_mm']==.6,'Different registered D150 body')
    a.tmp=tmp
    data,identity=source_fields(a,p,original,physical,tmp)
    body=inspect.getsource(diameter.frames)
    anchor="    rawpath=tmp/'D150_own_physical_material.zip'"
    require(body.count(anchor)==1,'Changed D150 natural reference recovery')
    env=dict(diameter.frames.__globals__)
    exec(compile(body[:body.index(anchor)]+'    return old,solver,rules,reference\n',diameter.__file__+'::original_3009','exec'),env)
    model,solver,rules,reference=env['frames'](a,original,tmp)
    require(reference['old_matrix_sha256']==identity['inputs']['reference']==radial.digest(model._reference) and
            model.size==3009 and model.scale==.8268001397202 and np.array_equal(model.canonical_indices,np.arange(15,39))
            and [r.meta for r in rules]==identity['inputs']['source_rules'],'Different material space or source')
    root=dict(body='D150',h_mm=.6,scale=model.scale,request=a.plan_sha,fixed_C_S=3001,
              dimensions=[2985,3009,3045],natural_H0=reference['old_matrix_sha256'],
              controls={str(d):dict(original_x=v['row']['x_sha256'],embedded=radial.digest(v['x']),
                  fine=v['fine']['actual_field']['x_sha256'],source={k:radial.digest(g) for k,g in v['g'].items()})
                  for d,v in data.items()})
    shared.held.native.bind(intermediate.restore,__file__=__file__)(a,root,tmp)
    radial.save(a.out/'intermediate_identity.json',root)
    correct=intermediate.corrector();cache=None
    summary={}
    try:
        try:
            cache=shared.correct.transport.MappedSampleCache(model,dict(plan=a.plan_sha,physical=3009),
                parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            cache.original=model.uncached_sample;model.sample_cache=cache
        except OSError as exc:
            radial.save(a.out/'mapped_samples_unavailable.json',dict(reason=str(exc)))
        for n,d in enumerate(ANGLES):
            value=data[d];child=copy(a);child.out=a.out/'fields'/('a%d_i00'%d);child.out.mkdir(parents=True,exist_ok=True)
            now=time.monotonic();child.deadline=now+max(0.,a.deadline-now)/(len(ANGLES)-n)
            off,A=model.projected_equator(np.deg2rad(d)); W=solver.W; D=solver.control(d,True)[6]
            require(W.shape==(3009,3003) and D.shape==(3009,3001) and max(np.max(abs(A@D)),
                    np.max(abs(model.gauge@D)),np.max(abs(model.gauge@W)))<1e-8 and
                    np.max(abs(off+A@value['x']-[value['controls']['target_mm'],0]))<1e-8,'Different fixed section')
            contract=archive.signature([root,d])
            before={k:shared.joint.observe(model,off,A,D,W,value['x'],value['g'][k],value['controls'],value['source'][k])
                    for k in TAGS}
            radial.save(child.out/'original_embedded_state.json',dict(contract=contract,source=value['origin'],observed=before))
            dest=child.out/'material_midpoint_responses.json'
            measured=json.loads(dest.read_bytes()) if dest.is_file() else None
            stop=None
            try:
                if measured is None or not measured['source_stationarity']:
                    correct(child,model,off,A,D,W,value['x'],value['g'],dict(controls=value['controls'],source=value['source']),
                        value['origin'],rules,contract,np.empty((3009,0)))
            except TimeoutError as exc:
                stop=str(exc)
            progress=json.loads((child.out/'correction/progress.json').read_bytes())
            measured=json.loads(dest.read_bytes()) if dest.is_file() else None
            line=dict(degree=d,target_C_mm=value['controls']['target_mm'],contract=contract,stationary=False,
                      current=progress['field'],current_source=progress['source'],stop=stop or progress.get('stop'))
            if measured is not None:
                require(measured['contract']==contract and measured['physical_coefficients']==3009 and
                        measured['measured_fixed_directions']==3001 and measured['actual_field']==progress['field'],
                        'Different corrected field or section')
                if measured['source_stationarity']:
                    line.update(stationary=True,actual_field=measured['actual_field'],
                        G3_to_G5=measured['between_two_integrations'],
                        original_2985_to_3009={k:shared.held.joint.comparisons(value['source'][k],measured['measured_sources'][k]) for k in TAGS},
                        actual_3009_to_actual_3045={k:shared.held.joint.comparisons(measured['measured_sources'][k],
                            value['fine']['measured_sources'][k]) for k in TAGS})
            summary[str(d)]=line
            radial.save(a.out/'D150_full30_full60_intermediate_material_comparison.json',summary)
    finally:
        model.sample_cache=None
        if cache is not None:cache.close()


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
