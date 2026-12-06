"""Resolve the intermediate material space at two observed 30 degree membrane-strain peaks."""
from copy import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import time
from zipfile import ZipFile

import numpy as np

import amplitude_H010_fixed30_two_actual_intermediate_material_fields_4f20805d as intermediate
import amplitude_selected_positive_peak_fields_from_verified_source_shards_4f20805d as verified

peak=verified.peak
shared,radial,require=peak.shared,peak.radial,peak.require
archive=intermediate.archive
TAGS=('G3','G5')


def source_field(a,case,tmp):
    receipt=peak.inputs.document(a,case['source_receipt'])
    body=case['body']
    index=case['index']
    seq=3000+index
    key=str(seq)
    item=receipt['controls'][key]
    plan=peak.inputs.document(a,receipt['original_producer_plan'])
    selection=peak.inputs.document(a,receipt['original_selection'])
    require((body,index) in (('H040',3),('H080',0)) and body==receipt['body']==plan['body']==selection['body']
            and plan['original_selection']==receipt['original_selection'] and
            receipt['h_mm']==selection['h_mm'] and plan['signed_original_inventory_sha256']==selection['preservation_summary']['sha256']
            and all(radial.sha(a.base/n)==v for n,v in {**plan['operators'],**selection['operators']}.items()) and
            item['qualified'] and seq in receipt['recovered_stationary_controls'] and
            (item['degree'],item['index'])==(30,index),'Different original control or source program')
    controls=[r for r in selection['controls'] if (r['degree'],r['i'])==(30,index)]
    fields,records=verified.recover(peak.reader.recover,a,dict(selection,controls=controls),tmp)
    require(set(fields)==set(records)=={seq},'Missing original field')
    parent,row=fields[seq],records[seq]
    require(row['x_sha256']==item['original_x'] and row['original_document']==item['original_source_document']
            and row['original_parent']==item['original_parent'],'Different original displacement or branch')
    path=tmp/'selected.zip'
    shared.received.source.archive_download(receipt['archive'],path)
    state=dict(x=np.r_[parent['x'],np.zeros(24)],controls=parent['controls'],source={},g={},origin={})
    with ZipFile(path) as z:
        def document(ref):
            data,verified_ref=archive.raw(z,ref['member'],ref['sha256'])
            require(verified_ref==ref,'Different numerical archive member')
            return json.loads(data)
        identity=document(receipt['identity'])
        base=identity['inputs']
        ids=sorted(100*d+i for d,i in receipt['selected_controls'])
        require(len(ids)==len(set(ids)) and key in base['original_2985'] and
                base['original_2985'][key]==row['x_sha256'] and
                base['selected_controls']==receipt['selected_controls'] and
                base['plan']==receipt['original_producer_plan']['sha256'] and
                identity['contract']==receipt['contract']==archive.signature(base) and
                base['reference']==selection['joint_matrix'] and
                identity['reference']==receipt['natural_reference'],'Different original source bank or natural frame')
        fine=document(item['original_response'])
        actual=fine['actual_field']
        require(fine['contract']==item['contract']==archive.signature([receipt['contract'],30,index,row['x_sha256']])
                and fine['source_stationarity'] and fine['original_2985_parent']==row and
                (fine['h_mm'],fine['degree'],fine['physical_coefficients'],fine['measured_fixed_directions'])==
                (receipt['h_mm'],30,3045,3037) and fine['target_C_mm']==parent['controls']['target_mm'] and
                abs(fine['target_C_mm']-row['C_mm'])<1e-8 and actual['x_sha256']==item['current']['x'],
                'Different stationary higher-order material field')
        fieldref=item['current']['member']
        bank,ref=archive.arrays(z,fieldref['member'],fieldref['sha256'])
        with bank:
            require(ref==fieldref and ref['sha256']==actual['sha256'] and str(bank['contract'])==fine['contract'] and
                    bank['x'].shape==bank['g'].shape==(3045,) and radial.digest(bank['x'])==actual['x_sha256'] and
                    radial.digest(bank['g'])==actual['g_sha256'],'Different saved higher-order endpoint')
        j=ids.index(seq)
        for tag,rule in zip(TAGS,base['source_rules'],strict=True):
            src=receipt['sources'][tag]
            count=328 if tag=='G3' else 556
            cert=json.loads(z.read('curve_sources/'+tag+'_complete.json'))
            owners=cert['sources']; owner=owners[key]
            expected=archive.signature([receipt['contract'],rule,[base['original_2985'][str(i)] for i in ids],
                                        [owners[str(i)]['original_source'] for i in ids]])
            values,ref=archive.arrays(z,src['member'],src['sha256'])
            with values:
                require(str(values['contract'])==cert['contract']==src['contract']==expected and
                        int(values['done'])==src['completed']==src['total']==count and
                        values['added_work'].shape==(len(ids),60) and values['missing_old_g'].shape==(len(ids),2985) and
                        rule['order']==int(tag[1]) and owner['completed_blocks']==count and owner['source_rule']==rule and
                        owner['original_field']==item['original_x'] and owner['original_source']==row[tag] and
                        owner['original_source_document']==row['original_document'] and owner['shared_source_sha256']==ref['sha256']
                        and owner['shared_source_member']==ref['member'],'Different source or quadrature at embedded field')
                old_g=parent['gradients'].get(tag,values['missing_old_g'][j])
                full=np.r_[old_g,values['added_work'][j]]
                proof=src['rows'][key]
                require(radial.digest(old_g)==proof['original_g'] and
                        radial.digest(full)==proof['full_3045_g']==owner['gradient_3045_sha256'] and
                        full.shape==(3045,) and np.isfinite(full).all(),'Different same-field material gradient')
                energy=values['energy'][j]/1000.
                obs=dict(parent['source'][tag])
                require(np.array_equal(energy,proof['same_field_energy_J']) and
                        np.allclose(energy,[obs['membrane_J'],obs['bending_J']],rtol=1e-8,atol=1e-12) and
                        np.array_equal(energy,[owner['measured_same_field_energies_J'][q] for q in ('membrane_J','bending_J')]),
                        'Different original same-field energy')
                obs.update(owner['measured_same_field_energies_J'])
                obs['min_area_ratio']=float(values['min_area'][j])
                require(obs['min_area_ratio']>0,'Invalid measured area')
                state['g'][tag]=full[:3009].copy()
                state['source'][tag]=obs
                state['origin'][tag]=dict(original=owner,retained_gradient_sha256=radial.digest(state['g'][tag]),
                                          embedded_3009_x=radial.digest(state['x']))
        state['fine']=fine
    return state,selection,base


def solve(a,case,tmp,root_out,correct):
    data,selection,base=source_field(a,case,tmp)
    physical=peak.inputs.document(a,selection['physical'])
    require(physical['h_mm']==selection['h_mm'] and
            all(radial.sha(a.base/n)==v for n,v in physical['operators'].items()),'Different registered wall model')
    native=dict(physical,accepted_joint_matrix_sha256=selection['joint_matrix'])
    model,solver,rules,reference=shared.old_model(a,native,tmp)
    require(model.size==3009 and model.legacy.size==2985 and model.h==selection['h_mm'] and model.scale==1 and
            np.array_equal(model.canonical_indices,np.arange(15,39)) and
            reference['old_matrix_sha256']==selection['joint_matrix']==radial.digest(model._reference) and
            [r.meta for r in rules]==base['source_rules'],'Different 3009 natural operator')
    D=solver.control(30,True)[6];W=solver.W;off,A=model.projected_equator(np.deg2rad(30.))
    require(W.shape==(3009,3003) and D.shape==(3009,3001) and max(np.max(abs(A@D)),
            np.max(abs(model.gauge@D)),np.max(abs(model.gauge@W)))<1e-8 and
            np.max(abs(off+A@data['x']-[data['controls']['target_mm'],0]))<1e-8,'Different fixed C/S controls')
    child=copy(a)
    child.out=root_out/'fields'/('%s_a30_i%02d'%(case['body'],case['index']))
    child.out.mkdir(parents=True,exist_ok=True)
    contract=archive.signature([a.plan_sha,case,base['reference'],radial.digest(data['x'])])
    before={k:shared.joint.observe(model,off,A,D,W,data['x'],data['g'][k],data['controls'],data['source'][k])
            for k in TAGS}
    radial.save(child.out/'original_embedded_state.json',dict(contract=contract,source=data['origin'],observed=before,
                 natural_H0=selection['joint_matrix'],higher_material_field=data['fine']['actual_field']))
    dest=child.out/'material_midpoint_responses.json'
    measured=json.loads(dest.read_bytes()) if dest.is_file() else None
    cache=None
    stop=None
    try:
        if measured is None or not measured['source_stationarity']:
            try:
                cache=shared.correct.transport.MappedSampleCache(model,dict(contract=contract,size=3009),
                    parent=a.grid_dir,audit_path=child.out/'mapped_samples.json')
                cache.original=model.uncached_sample;model.sample_cache=cache
            except OSError as exc:
                radial.save(child.out/'mapped_samples_unavailable.json',dict(reason=str(exc)))
            correct(child,model,off,A,D,W,data['x'],data['g'],dict(controls=data['controls'],source=data['source']),
                    data['origin'],rules,contract,np.empty((3009,0)))
    except TimeoutError as exc:
        stop=str(exc)
    finally:
        model.sample_cache=None
        if cache is not None:cache.close()
    progress=json.loads((child.out/'correction/progress.json').read_bytes())
    line=dict(body=case['body'],degree=30,index=case['index'],target_C_mm=data['controls']['target_mm'],
              current=progress['field'],current_source=progress['source'],contract=contract,
              stop=stop or progress.get('stop'),stationary=False)
    if dest.is_file():
        measured=json.loads(dest.read_bytes())
        require(measured['contract']==contract and measured['actual_field']==progress['field'] and
                (measured['physical_coefficients'],measured['measured_fixed_directions'])==(3009,3001),
                'Different measured intermediate endpoint')
        if measured['source_stationarity']:
            fine=data['fine']['measured_sources']
            line.update(stationary=True,actual_field=measured['actual_field'],
                G3_to_G5=measured['between_two_integrations'],
                original_2985_to_3009={k:shared.held.joint.comparisons(data['source'][k],measured['measured_sources'][k]) for k in TAGS},
                actual_3009_to_actual_3045={k:shared.held.joint.comparisons(measured['measured_sources'][k],fine[k]) for k in TAGS})
    return line


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==v for n,v in p['operators'].items()) and
            [(v['body'],v['index']) for v in p['cases']]==[('H040',3),('H080',0)],'Different two controls')
    root=dict(request=a.plan_sha,cases=p['cases'],degrees=[30],dimensions=[2985,3009,3045],fixed_C_S=3001)
    shared.held.native.bind(intermediate.restore,__file__=__file__)(a,root,tmp)
    radial.save(a.out/'intermediate_identity.json',root)
    correct=intermediate.corrector()
    summary={}
    for i,case in enumerate(p['cases']):
        child=copy(a)
        child.out=a.out/'material_models'/case['body'];child.out.mkdir(parents=True,exist_ok=True)
        child.grid_dir=a.grid_dir/case['body'];child.grid_dir.mkdir(parents=True,exist_ok=True)
        now=time.monotonic();child.deadline=now+max(0.,a.deadline-now)/(len(p['cases'])-i)
        with TemporaryDirectory(dir=tmp) as directory:
            child.tmp=Path(directory)
            summary[case['body']]=solve(child,case,child.tmp,a.out,correct)
        radial.save(a.out/'two_30_degree_intermediate_material_responses.json',summary)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
