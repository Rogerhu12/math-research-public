"""Read three H.6 full-amplitude fields and their own G3/G5 work from the signed original archive."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import numpy as np

import amplitude_H060_three_measured_full_amplitude_fields_on_own_material_space_4f20805d as producer
import read_H010_45_selected_fixed_amplitude_material_sources_and_responses_4f20805d as thin

peak=producer.peak
require,digest,signature=thin.require,thin.digest,thin.signature
raw,arrays=thin.raw,thin.arrays


def save(path,value):
    data=(json.dumps(value,indent=2,sort_keys=True)+'\n').encode()
    require(len(data)<100000,'Small recovered record exceeds transfer bound')
    thin.store(path,data)


def inspect_case(a,case,tmp):
    entry=case['producer_plan']
    physical=peak.inputs.document(a,entry)
    job=case['original_job']
    require(case['archive']['archive_name'].endswith('-1-'+job['name']) and
            job['script']==Path(producer.__file__).name and
            job['args'][job['args'].index('--plan-sha')+1]==entry['sha256'] and
            job['args'][job['args'].index('--plan')+1]==entry['path'] and
            all(peak.radial.sha(a.base/k)==v for k,v in physical['operators'].items()) and
            (physical['body'],physical['size'],physical['h_mm'])==('H060','H150',0.6),
            'Different original H060 producer or wall')
    fields,records=producer.recover(a,physical,tmp)
    ids=tuple(sorted(fields))
    require(ids==(45,60,90) and all(records[i]['i']==0 and records[i]['degree']==i for i in ids),
            'Different original three full-amplitude fields')
    archive=tmp/(physical['body']+'.zip')
    thin.original.archived.archive_download(case['archive'],archive)
    folder=a.out/physical['body']
    folder.mkdir(parents=True,exist_ok=True)
    with ZipFile(archive) as z:
        names=set(z.namelist())
        require(len(names)==len(z.namelist()) and
                all(not Path(n).is_absolute() and '..' not in Path(n).parts for n in names),
                'Invalid or repeated archive member')
        read=lambda name:json.loads(z.read(name))
        ident=read('curve_identity.json')
        body=ident['inputs']; contract=ident['contract']
        require(signature(body)==contract and body['plan']==entry['sha256'] and
                body['body']==physical['body'] and body['h_mm']==physical['h_mm'] and
                body['reference']==physical['joint_matrix'] and
                body['original_2985']=={str(i):records[i]['x_sha256'] for i in ids} and
                sorted(body['selected_controls'])==sorted([[records[i]['degree'],records[i]['i']] for i in ids]),
                'Different original control set or material identity')
        result=dict(schema='q151-H060-three-full-amplitude-actual-sources-v1',
            body=physical['body'],h_mm=physical['h_mm'],archive=case['archive'],
            original_producer_plan=entry,original_field_inventory=physical['inventory'],
            contract=contract,identity=raw(z,'curve_identity.json')[1],natural_reference=ident['reference'],
            selected_controls=body['selected_controls'],original_stops={},sources={},controls={},
            new_integrations=0,new_equilibria=0)
        for name in ('incomplete.json','failure_small.json'):
            if name in names:result['original_stops'][name]=dict(document=raw(z,name)[1],value=read(name))
        inventory={}
        for name in sorted(names):
            if name.endswith('/'):continue
            _,ref=raw(z,name)
            inventory[name]=dict(bytes=ref['bytes'],sha256=ref['sha256'])
        save(folder/'original_signed_archive_members.json',dict(archive=case['archive'],outputs=inventory,
            scope='Derived exact member lengths and SHA-256 from the verified official output archive; not the original workflow run.json.'))
        joined={}
        for tag,total in (('G3',328),('G5',556)):
            file='curve_sources/'+tag+'.npz'
            if file not in names:continue
            rule=next(r for r in body['source_rules'] if r['order']==int(tag[1]))
            expected=signature([contract,rule,[records[i]['x_sha256'] for i in ids],[records[i][tag] for i in ids]])
            bank,ref=arrays(z,file)
            with bank:
                done=int(bank['done'])
                require(str(bank['contract'])==expected and 0<=done<=total and
                        bank['added_work'].shape==(len(ids),60) and bank['missing_old_g'].shape==(len(ids),2985)
                        and bank['energy'].shape==(len(ids),2),'Different original shared source bank')
                result['sources'][tag]=dict(**ref,completed=done,total=total,contract=expected,rows={})
                if done!=total:continue
                complete='curve_sources/'+tag+'_complete.json'
                require(complete in names,'Missing completed actual source ownership')
                certificate=read(complete)
                require(certificate['contract']==expected,'Different source ownership contract')
                for row,i in enumerate(ids):
                    old=fields[i]['gradients'].get(tag,bank['missing_old_g'][row])
                    g=np.r_[old,bank['added_work'][row]]
                    owner=certificate['sources'][str(i)]
                    require(g.shape==(3045,) and np.isfinite(g).all() and
                            owner['original_field']==records[i]['x_sha256'] and
                            owner['original_source']==records[i][tag] and
                            owner['original_source_document']==records[i]['original_document'] and
                            owner['completed_blocks']==total and owner['source_rule']==rule and
                            owner['shared_source_sha256']==ref['sha256'] and
                            owner['gradient_3045_sha256']==digest(g),'Different same-field original work')
                    joined[i,tag]=digest(g)
                    result['sources'][tag]['rows'][str(i)]=dict(original_x=records[i]['x_sha256'],
                        original_g=digest(old),full_3045_g=digest(g),
                        original_source_document=records[i]['original_document'],
                        same_field_energy_J=(bank['energy'][row]/1000.).tolist())
        summary_name='measured_selected_fixed_control_peaks.json'
        summary=read(summary_name) if summary_name in names else None
        if summary is not None:
            require(summary['contract']==contract and summary['body']==physical['body'] and
                    summary['h_mm']==physical['h_mm'],'Different original measured table')
            result['original_summary']=raw(z,summary_name)[1]
            thin.store(folder/summary_name,z.read(summary_name))
        for i in ids:
            rec=records[i]; key='a%d_i%02d'%(rec['degree'],rec['i'])
            prefix='fields/'+key+'/'
            own=signature([contract,rec['degree'],rec['i'],rec['x_sha256']])
            item=dict(degree=rec['degree'],index=rec['i'],original_x=rec['x_sha256'],
                original_source_document=rec['original_document'],original_parent=rec['actual_parent'],
                contract=own,current=None,qualified=False,source_states={})
            result['controls'][str(i)]=item
            progress=prefix+'correction/progress.json'
            if progress in names:
                state=read(progress); f=state['field']
                require(state['contract']==own,'Different saved control contract')
                bank,ref=arrays(z,prefix+f['member'],f['sha256'])
                with bank:
                    x,g=bank['x'],bank['g']
                    require(x.shape==g.shape==(3045,) and np.isfinite(x).all() and np.isfinite(g).all() and
                            str(bank['contract'])==own and int(bank['iteration'])==f['iteration'] and
                            digest(x)==f['x_sha256'] and digest(g)==f['g_sha256'],'Different saved field or force')
                    item['current']=dict(member=ref,source=state['source'],x=f['x_sha256'],g=f['g_sha256'],
                        iteration=f['iteration'],energy_J=float(bank['energy_N_mm'])/1000.,
                        progress=raw(z,progress)[1],accepted_history_rows=len(state.get('history',[])),
                        last_accepted_history=state.get('history',[])[-3:],stop=state.get('stop'))
            item['saved_source_cursors']={}
            if item['current'] is not None:
                for tag,total in (('G3',328),('G5',556)):
                    rule=next(r for r in body['source_rules'] if r['order']==int(tag[1]))
                    member=prefix+'sources/'+tag+'-'+str(rule['nt'])+'-'+item['current']['x']+'.npz'
                    cursor=dict(available=member in names,total=total,source_rule=rule)
                    item['saved_source_cursors'][tag]=cursor
                    if member not in names:continue
                    bank,ref=arrays(z,member)
                    with bank:
                        done=int(bank['done']); g=bank['gradient']
                        require(0<=done<=total and g.shape==(3045,) and np.isfinite(g).all() and
                                np.isfinite(bank['energy']).all() and np.isfinite(bank['peak']).all(),
                                'Invalid saved current-source cursor')
                        cursor.update(member=ref,contract=str(bank['contract']),completed=done,complete=done==total,
                            x=item['current']['x'],gradient_sha256=digest(g),
                            energy_J=bank['energy'].tolist(),source_peak=bank['peak'].tolist(),
                            current_saved_gradient_matches=(digest(g)==item['current']['g']),
                            scope='Actual source cursor from the signed archive; its contract is read verbatim, and no unfinished source is accepted as a stationary response.')
            response=prefix+'material_midpoint_responses.json'
            if response not in names:continue
            doc=read(response)
            require(doc['contract']==own and doc['h_mm']==physical['h_mm'] and doc['degree']==rec['degree'] and
                    doc['target_C_mm']==fields[i]['controls']['target_mm'] and abs(doc['target_C_mm']-physical['C0_mm'])<1e-8 and
                    doc['physical_coefficients']==3045 and
                    doc['measured_fixed_directions']==3037,'Different measured material response')
            x_hash=doc['actual_field']['x_sha256']
            if item['current'] is not None:
                require(x_hash==item['current']['x'],'Response and current field differ')
            else:
                require(doc['original_field_reused'] and digest(np.r_[fields[i]['x'],np.zeros(60)])==x_hash,
                        'Missing corrected field for the response')
            require(set(doc['measured_sources'])=={'G3','G5'},'Missing one measured source')
            for tag,obs in doc['measured_sources'].items():
                owner=obs['current_force_provenance']
                if 'gradient_3045_sha256' in owner:
                    require(owner['original_field']==rec['x_sha256'] and owner['gradient_3045_sha256']==joined[i,tag]
                            and digest(np.r_[fields[i]['x'],np.zeros(60)])==x_hash,'Different original embedded gradient')
                    gh=owner['gradient_3045_sha256'];done=owner['completed_blocks'];source=owner['shared_source_member']
                else:
                    source=prefix+owner['member']
                    bank,ref=arrays(z,source,owner['sha256'])
                    with bank:
                        done=int(bank['done']);g=bank['gradient'];gh=digest(g)
                        require(g.shape==(3045,) and np.isfinite(g).all() and gh==owner['gradient_sha256'] and
                                str(bank['contract'])==owner['coverage']['contract'] and
                                done==owner['coverage']['blocks'] and
                                Path(source).name.endswith('-'+x_hash+'.npz'),'Different actual complete force')
                require(done==(328 if tag=='G3' else 556),'Incomplete response source')
                item['source_states'][tag]=dict(x=x_hash,g=gh,member=source,completed=done,
                    projected_inf=obs['projected_inf'],qualified=obs['qualified'])
            item['qualified']=doc['source_stationarity']
            if item['qualified']:
                require(all(obs['qualified'] and obs['projected_inf']<=2e-5 for obs in doc['measured_sources'].values()),
                        'Unqualified source marked stationary')
            item['original_response']=raw(z,response)[1]
            if 'original_2985_to_3045' in doc:
                require(doc['original_2985_parent']['x_sha256']==rec['x_sha256'] and
                        doc['original_2985_parent']['original_document']==rec['original_document'],'Different coarse field owner')
                short=thin.curve.short_result(doc,dict(path=response,sha256=item['original_response']['sha256']))
                if summary is not None and str(i) in summary['measured']:
                    require(short==summary['measured'][str(i)],'Measured summary differs from actual response')
                item['response']=short
            else:
                item['observations_before_summary']={tag:{k:obs[k] for k in thin.curve.METRICS}
                                                     for tag,obs in doc['measured_sources'].items()}
            thin.store(folder/(key+'_material_midpoint_responses.json'),z.read(response))
        result['recovered_stationary_controls']=[i for i in ids if result['controls'][str(i)]['qualified']]
        result['remaining_controls']=[i for i in ids if not result['controls'][str(i)]['qualified']]
        save(folder/'actual_full_amplitude_sources_and_saved_fields.json',result)
    archive.unlink()
    return dict(body=physical['body'],stationary=result['recovered_stationary_controls'],
                remaining=result['remaining_controls'],archive=case['archive'],
                file=str((folder/'actual_full_amplitude_sources_and_saved_fields.json').relative_to(a.out)),
                sha256=peak.radial.sha(folder/'actual_full_amplitude_sources_and_saved_fields.json'))


def main(a):
    a.base=thin.original.BASE
    request=thin.original.registered([str(a.request),a.request_sha])
    require(all(peak.radial.sha(a.base/k)==v for k,v in request['operators'].items()),'Different registered reader operators')
    require([case['body'] for case in request['cases']]==['H060'],'Different requested original body')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    results=[]
    with TemporaryDirectory(dir=a.grid_dir) as directory:
        tmp=Path(directory)
        for case in request['cases']:
            results.append(inspect_case(a,case,tmp))
    save(a.out/'actual_H060_three_full_amplitude_inventory.json',dict(cases=results,new_integrations=0,new_equilibria=0))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('grid-dir','out','request'):parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    main(parser.parse_args())
