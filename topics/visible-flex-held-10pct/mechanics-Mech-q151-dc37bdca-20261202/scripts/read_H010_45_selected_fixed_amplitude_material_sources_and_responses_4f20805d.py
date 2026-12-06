"""Recover the selected fixed-amplitude responses and physical source cursors from their signed archive."""
import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import amplitude_H010_H020_registered_nonzero_curves_from_preserved_fields_4f20805d as curve
import receive_a90_actual_positive_neighbor_wall_archive_4f20805d as original

require, digest = curve.require, curve.radial.digest
signature = curve.shared.half.screen.signature
checksum = lambda data: hashlib.sha256(data).hexdigest()


def raw(z,name,expected=None):
    data=z.read(name)
    tag=checksum(data)
    require(expected is None or tag==expected,'Changed original member '+name)
    return data,dict(member=name,bytes=len(data),sha256=tag)


def arrays(z,name,expected=None):
    data,ref=raw(z,name,expected)
    return np.load(BytesIO(data),allow_pickle=False),ref


def store(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_bytes(data)


def original_fields(p,tmp,fields):
    # Only the rows of the requested physical controls are opened from the already preserved original.
    path=tmp/'preserved.zip'
    original.archived.archive_download(p['preserved_archive'],path)
    result={}
    with ZipFile(path) as z:
        for member in sorted({r['preserved_member'] for r in fields.values()}):
            rows={i:r for i,r in fields.items() if r['preserved_member']==member}
            digests={r['preserved_member_sha256'] for r in rows.values()}
            require(len(digests)==1,'Different ownership of original field shard')
            bank,_=arrays(z,member,digests.pop())
            with bank:
                for i,r in rows.items():
                    j=r['shard_row']
                    x=bank['x'][j]
                    require(x.shape==(2985,) and digest(x)==r['x_sha256']==str(bank['field_sha256'][j]) and
                            int(bank['control_index'][j])==i and int(bank['degree'][j])==p['degree'] and
                            str(bank['body'][j])==p['body'],'Different original physical field')
                    forces={}
                    for tag in ('G3','G5'):
                        ids=np.flatnonzero(bank[tag+'_indices']==j)
                        require(len(ids)==(0 if r[tag] is None else 1),'Different same-field original source')
                        if len(ids):
                            g=bank[tag+'_gradients'][ids[0]]
                            require(g.shape==(2985,) and digest(g)==r[tag]['gradient_sha256'],'Different original full gradient')
                            forces[tag]=g.copy()
                    require('G5' in forces,'Missing actual original G5')
                    result[i]=(x.copy(),forces)
    path.unlink()
    return result


def received(a,p,curveplan,window,z,tmp):
    names=set(z.namelist())
    require(len(names)==len(z.namelist()),'Repeated original archive member')
    ids=tuple(window['selected_controls'])
    read=lambda name:json.loads(z.read(name))
    result=dict(archive=p['archive'],producer_plan=p['original_window'],curve_plan=window['original_curve_plan'],
        selected_controls=list(ids),reused_midpoint=curveplan['accepted_midpoint'],sources={},controls={},
        original_stops={},new_source_integrations=0,new_equilibria=0)
    for name in ('incomplete.json','failure_small.json'):
        if name in names:result['original_stops'][name]=read(name)
    if 'curve_identity.json' not in names:
        result['stage']='original_material_identity_absent'
        result['setup_records']={name:raw(z,name)[1] for name in sorted(names) if name.endswith('.json') and '/' not in name}
        return result
    ident=read('curve_identity.json')
    body=ident['inputs'];contract=ident['contract']
    require(body['plan']==p['original_window'][1] and signature(body)==contract and
            (body['body'],body['degree'],body['h_mm'])==(window['body'],window['degree'],window['h_mm']) and
            (body['coarse_coefficients'],body['fine_coefficients'],body['fine_fixed_directions'])==(2985,3045,3037) and
            ident['existing_midpoint']==curveplan['accepted_midpoint'] and not ident['existing_midpoint_recomputed'],
            'Different original fixed-control material frame')
    records=read('original_fixed_curve_fields.json')['original_fields']
    require(len(records)==25 and all(records[str(i)]['x_sha256']==body['original_fields'][str(i)] for i in range(25)) and
            all(records[str(i)]['preceding_csv_x_sha256']==records[str(i-1)]['x_sha256'] for i in range(1,25)),
            'Different original coefficient chain')
    fields={i:records[str(i)] for i in ids}
    originals=original_fields(curveplan,tmp,fields)
    result.update(stage='measured_material_inputs',contract=contract,natural_reference=body['old_reference'],
        midpoint_transform=body['midpoint_transform'],original_identity=raw(z,'curve_identity.json')[1])
    source_data={}
    for tag,total in [('G3',328),('G5',556)]:
        file='curve_sources/'+tag+'.npz'
        if file not in names:continue
        rule=next(r for r in body['source_rules'] if r['order']==int(tag[1]))
        expected=signature([contract,rule,[fields[i]['x_sha256'] for i in ids],[fields[i][tag] for i in ids]])
        bank,ref=arrays(z,file)
        with bank:
            done=int(bank['done'])
            require(str(bank['contract'])==expected and 0<=done<=total and
                    bank['added_work'].shape==(len(ids),60) and bank['missing_old_g'].shape==(len(ids),2985) and
                    bank['energy'].shape==(len(ids),2),'Different original shared material cursor')
            result['sources'][tag]=dict(**ref,completed=done,total=total,contract=expected,fields={})
            if done!=total:continue
            complete='curve_sources/'+tag+'_complete.json'
            owners=read(complete)['sources'] if complete in names else {}
            if complete in names:require(read(complete)['contract']==expected,'Different full source owners')
            for j,i in enumerate(ids):
                old=originals[i][1].get(tag,bank['missing_old_g'][j])
                force=np.r_[old,bank['added_work'][j]]
                gd=digest(force); owner=owners.get(str(i))
                if owner is not None:
                    require(owner['original_field']==fields[i]['x_sha256'] and owner['original_source']==fields[i][tag] and
                            owner['original_source_document']==fields[i]['original_document'] and owner['completed_blocks']==total and
                            owner['source_rule']==rule and owner['shared_source_sha256']==ref['sha256'] and
                            owner['gradient_3045_sha256']==gd,'Different same-field measured gradient')
                result['sources'][tag]['fields'][str(i)]=dict(original_x=fields[i]['x_sha256'],old_g=digest(old),
                    retained_complete_original=tag in originals[i][1],full_g=gd,
                    measured_same_field_energy_J=(bank['energy'][j]/1000.).tolist(),
                    original_source_document=fields[i]['original_document'])
                source_data[i,tag]=gd
    stem=body['body']+'_'+str(body['degree'])
    summary_name=stem+'_actual_fixed_curve_material_comparison.json'
    summary=read(summary_name) if summary_name in names else None
    if summary is not None:
        require(summary['contract']==contract and summary['selection']['selected_original_controls']==list(ids) and
                summary['accepted_midpoint_recomputed'] is False and summary['results']['12']['x']==curveplan['midpoint_3045_x'],
                'Different original response selection or midpoint')
        result['original_summary']=raw(z,summary_name)[1]
        result['pending_at_last_summary']=summary['pending']
        result['summary_stops']=summary.get('stopped',{})
        result['reused_midpoint_result']=summary['results']['12']
        store(a.out/summary_name,z.read(summary_name))
    csv_name=stem+'_fixed_amplitude_material_curve.csv'
    if csv_name in names:
        data,result['original_csv']=raw(z,csv_name)
        store(a.out/csv_name,data)
    if 'original_fields_in_the_full_material_space.json' in names:
        before=read('original_fields_in_the_full_material_space.json')
        require(before['contract']==contract and before['actual_original_2985_hashes']=={str(i):fields[i]['x_sha256'] for i in ids},
                'Different original field in the projected-work table')
        result['initial_projections']=before['projected']
    for i in ids:
        folder='fields/i%02d/'%i
        own=signature([contract,i,fields[i]['x_sha256']])
        item=dict(original_x=fields[i]['x_sha256'],original_predecessor_x=fields[i].get('preceding_csv_x_sha256'),
            actual_original_source=fields[i]['original_document'],contract=own,current=None,
            original_response=None,qualified=False,sources={})
        result['controls'][str(i)]=item
        progress=folder+'correction/progress.json'
        field=None
        if progress in names:
            state=read(progress)
            require(state['contract']==own,'Different corrected-control contract')
            f=state['field']
            name=folder+f['member']
            bank,ref=arrays(z,name,f['sha256'])
            with bank:
                x,g=bank['x'],bank['g']
                require(x.shape==g.shape==(3045,) and np.isfinite(x).all() and np.isfinite(g).all() and
                        str(bank['contract'])==own and int(bank['iteration'])==f['iteration'] and
                        digest(x)==f['x_sha256'] and digest(g)==f['g_sha256'],'Different saved nonlinear state')
                field=x.copy()
                item['current']=dict(member=ref,source=state['source'],x=f['x_sha256'],g=f['g_sha256'],
                    iteration=f['iteration'],energy_J=float(bank['energy_N_mm'])/1000.,stop=state.get('stop'),
                    progress=raw(z,progress)[1])
        fn=folder+'material_midpoint_responses.json'
        if fn not in names:continue
        doc=read(fn)
        require(doc['contract']==own and doc['h_mm']==window['h_mm'] and doc['degree']==window['degree'] and
                doc['physical_coefficients']==3045 and doc['measured_fixed_directions']==3037,
                'Different registered measured response')
        item['original_response']=raw(z,fn)[1]
        item['qualified']=doc['source_stationarity']
        field_hash=doc['actual_field']['x_sha256']
        if doc['source_stationarity']:
            require(field is not None and field_hash==item['current']['x'] and all(v['qualified'] for v in doc['measured_sources'].values()),
                    'Different stationary source field')
        for tag,ob in doc['measured_sources'].items():
            owner=ob['current_force_provenance']
            if 'gradient_3045_sha256' in owner:
                require(owner['original_field']==fields[i]['x_sha256'] and owner['gradient_3045_sha256']==source_data[i,tag] and
                        digest(np.r_[originals[i][0],np.zeros(60)])==field_hash,'Different retained same-field force')
                identity=owner['gradient_3045_sha256']
                coverage=owner['completed_blocks']
                source_member=owner['shared_source_member']
            else:
                name=folder+owner['member']
                bank,ref=arrays(z,name,owner['sha256'])
                with bank:
                    coverage=int(bank['done'])
                    g=bank['gradient']
                    require(g.shape==(3045,) and digest(g)==owner['gradient_sha256'] and
                            str(bank['contract'])==owner['coverage']['contract'] and coverage==owner['coverage']['blocks'] and
                            Path(owner['member']).name.endswith('-'+field_hash+'.npz'),
                            'Different corrected whole-field material source')
                identity=owner['gradient_sha256']
                source_member=name
            item['sources'][tag]=dict(x=field_hash,g=identity,source_member=source_member,completed_blocks=coverage,
                projected_inf=ob['projected_inf'],qualified=ob['qualified'])
        if 'original_2985_to_3045' in doc:
            require(doc['original_2985_parent']['x_sha256']==fields[i]['x_sha256'] and
                    doc['original_2985_parent']['original_document']==fields[i]['original_document'],
                    'Different starting material state')
            short=curve.short_result(doc,dict(path=fn,sha256=item['original_response']['sha256']))
            item['response']=short
            if summary and str(i) in summary['results']:
                require(short==summary['results'][str(i)],'Different published response table')
        else:
            item['observations_before_final_summary']={tag:{k:obs[k] for k in curve.METRICS}
                                                       for tag,obs in doc['measured_sources'].items()}
    result['recovered_stationary_controls']=[i for i in ids if result['controls'][str(i)]['qualified']]
    result['remaining_controls']=[i for i in ids if i not in result['recovered_stationary_controls']]
    return result


def main(a):
    a.base=original.BASE
    p=original.registered([str(a.request),a.request_sha])
    window=original.registered(p['original_window']); job=original.registered(p['original_job'])
    plan=curve.inputs.document(a,window['original_curve_plan'])
    require(job['script']==Path(p['entry']).name and job['name']==p['case'] and
            job['args'][job['args'].index('--plan-sha')+1]==p['original_window'][1] and
            set(window['priority'])==set(window['selected_controls']) and
            (window['body'],window['degree'],window['h_mm'])==(plan['body'],plan['degree'],plan['h_mm']) and
            all(curve.radial.sha(a.base/k)==v for k,v in window['operators'].items()),'Different selected material history')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        tmp=Path(folder); archive=tmp/'original.zip'
        original.archived.archive_download(p['archive'],archive)
        with ZipFile(archive) as z:
            result=received(a,p,plan,window,z,tmp)
    curve.save_summary(a.out/'actual_selected_fixed_amplitude_sources_and_responses.json',result)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('grid-dir','out','request'):parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    main(parser.parse_args())
