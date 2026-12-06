"""Read both completed H.1 fixed-control archives and retain numerical ownership by angle and control."""
import argparse
from copy import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import amplitude_actual_fine_phase_torque_peak_material_comparison_4f20805d as translation
import amplitude_H010_H020_zero_angle_curves_from_own_saved_fields_4f20805d as zero
import read_H010_45_selected_fixed_amplitude_material_sources_and_responses_4f20805d as archive

require, curve = archive.require, archive.curve
save, digest = curve.save_summary, curve.radial.digest


def natural_source(path,row,plan,observed):
    with ZipFile(path) as z:
        binary, ref = archive.arrays(z,row['preserved_member'],row['preserved_member_sha256'])
        with binary:
            j = row['shard_row']
            x = binary['x'][j]
            require(x.shape==(2985,) and np.array_equal(x,np.zeros(2985)) and
                    digest(x)==str(binary['field_sha256'][j])==row['x_sha256'] and
                    str(binary['body'][j])=='H010' and int(binary['degree'][j])==0 and int(binary['control_index'][j])==0,
                    'Different measured registration of the natural-A coefficients')
        data, idx = archive.raw(z,row['index']['path'],row['index']['sha256'])
        original = json.loads(data)
        require(len(original)==1 and all(row.get(k)==v for k,v in original[0].items()) and
                row['provenance']=='analytic natural A, zero coefficients' and abs(row['C_mm']-plan['C0_mm'])<1e-10,
                'Different natural reference or amplitude')
    observed.update(original_index=idx,original_shard=ref,original_x=digest(x),fine_zero_x=digest(np.zeros(3045)),
                    registered_amplitude_mm=row['C_mm'],new_integrations=0)


def zero_case(a,reg):
    plan = archive.original.registered(reg['original_window'])
    jobs = zero.inputs.document(a,reg['original_execution'])
    entry = [j for j in jobs['jobs'] if j['name']==reg['case']]
    ids = tuple(zero.inputs.TARGETS)
    require(len(entry)==1 and entry[0]['script']==Path(zero.__file__).name and
            entry[0]['args'][entry[0]['args'].index('--plan-sha')+1]==reg['original_window'][1] and
            (plan['body'],plan['degree'],plan['h_mm'])==('H010',0,.1) and tuple(plan['priority'])==zero.PRIORITY and
            set(ids)==set(range(25))-{0,12} and all(curve.radial.sha(a.base/k)==v for k,v in plan['operators'].items()),
            'Different original H010 zero-angle producer')
    window = dict(body='H010',degree=0,h_mm=.1,original_curve_plan=reg['original_window'],selected_controls=ids)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        tmp=Path(folder)
        original=tmp/'actual-zero.zip'
        archive.original.archived.archive_download(reg['archive'],original)
        with ZipFile(original) as z:
            origin={}
            def check_fields(p,work,fields):
                row=json.loads(z.read('original_fixed_curve_fields.json'))['original_fields']['0']
                read=translation.translated(archive.original_fields, [('    path.unlink()',
                    '    check_origin(path)\n    path.unlink()')],check_origin=lambda path:natural_source(path,row,p,origin))
                return read(p,work,fields)
            body=translation.translated(archive.received, [
                ("summary['selection']['selected_original_controls']==list(ids)",
                 "summary['new_controls']==list(ids) and summary['original_control_count']==25")],original_fields=check_fields)
            result=body(a,reg,plan,window,z,tmp)
            if 'original_summary' in result:
                summary=json.loads(z.read(result['original_summary']['member']))
                observed=summary['results']['0']
                require(observed['source_kind']=='analytic-natural-A' and observed['x']==origin['fine_zero_x'] and
                        observed['new_integrations']==0 and observed['stationary'] and observed['iterations']==0 and
                        abs(observed['G5']['C_mm']-origin['registered_amplitude_mm'])<1e-8 and
                        all(v==0. for k,v in observed['G5'].items() if k!='C_mm'),
                        'Different reported zero-strain natural origin')
                origin['reported']=observed
            result['natural_A']=origin or None
        return result


def short_files(a,result):
    index={}
    for i,item in result.pop('controls').items():
        name='control_'+str(i).zfill(2)+'.json';path=a.out/name
        each=dict(control=int(i),state=item)
        for tag,source in result['sources'].items():
            if 'fields' in source and i in source['fields']:
                each[tag+'_initial_source']=source['fields'].pop(i)
        if i in result.get('initial_projections',{}):
            each['initial_projections']=result['initial_projections'].pop(i)
        save(path,each)
        index[i]=dict(path=name,bytes=path.stat().st_size,sha256=curve.radial.sha(path),
                      qualified=item['qualified'],original_x=item['original_x'])
    result['control_files']=index
    save(a.out/'original_material_control_index.json',result)



def saddle_stop(a,p):
    request=archive.original.registered(p['original_request'])
    proof=archive.original.registered(request['actual_readback'])
    prior={n:archive.original.registered(pair) for n,pair in request['nodes'].items()}
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        file=Path(folder)/'saddle.zip'
        archive.original.archived.archive_download(p,file)
        with ZipFile(file) as z:
            members=set(z.namelist());require(len(members)==len(z.namelist()),'Duplicate saddle member')
            result=dict(archive=p,physical_contract=proof['contract'],original_negative_middle=request['middle'],
                        original_well=request['accepted_minimum'],stops={},history={},states={})
            for n in ('incomplete.json','failure.json','failure_small.json','retained_source_sections.json','execution.json','identity.json'):
                if n in members:
                    data,ref=archive.raw(z,n)
                    result['history' if n in ('retained_source_sections.json','execution.json','identity.json') else 'stops'][n]=dict(
                        member=ref,document=json.loads(data))
            save(a.out/'original_affine_saddle_stop.json',result)
            for node,record in prior.items():
                for tag,total in [('G3',328),('G5',556)]:
                    root='points/'+node+'/'+tag+'/'
                    name=root+'states/blocks/full_section/index.json'
                    pointer=root+'progress.json'
                    if name not in members and pointer not in members:continue
                    entry={}
                    if name in members:
                        data,ref=archive.raw(z,name)
                        header=json.loads(data)
                        old=record['source_cursors'].get(name)
                        require(header['phase']=='full_section' and header['total']==total and 0<=header['completed']<=total,
                                'Different full-section material source')
                        entry['source']=dict(member=ref,completed=header['completed'],total=total,
                            contract=header['contract_sha256'],original=old,identical_original_index=bool(old and ref['sha256']==old['sha256']))
                    if pointer in members:
                        data,ref=archive.raw(z,pointer)
                        point=json.loads(data)
                        state=root+point['checkpoint_file']
                        entry['state']=dict(progress=ref,source=point['profile_contract'],x=point['x_sha256'],
                            state=point['checkpoint_sha256'],parent=point['parent'],status=point.get('status'),
                            original=record['latest_states'].get(pointer),state_member_present=state in members)
                        if state in members:
                            _,field_ref=archive.raw(z,state,point['checkpoint_sha256'])
                            entry['state']['numeric_member']=field_ref
                    result['states'][node+'/'+tag]=entry
            report='a60_actual_affine_connected_M11_pair.json'
            if report in members:
                data,ref=archive.raw(z,report)
                observed=json.loads(data)
                result['reported_pair']=dict(source=ref,status=observed.get('status'),
                    root_roles=sorted(observed.get('branches',{})),accepted_pair=observed.get('accepted_pair'))
            save(a.out/'original_affine_saddle_stop.json',result)
            return dict(stops=result['stops'],states=sorted(result['states']),document='original_affine_saddle_stop.json')


def main(a):
    a.base=archive.original.BASE
    p=archive.original.registered([str(a.request),a.request_sha])
    require(curve.radial.sha(Path(archive.__file__))==p['reader_sha256'],'Different selected-control archive reader')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    summary={}
    current=copy(a);current.out=a.out/'saddle60'
    try:
        summary['saddle60']=saddle_stop(current,p['saddle_60'])
    except Exception as exc:
        import traceback
        summary['saddle60']=dict(exception=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-2400:])
    for angle in (45,0):
        reg=p[str(angle)]
        current=copy(a);current.out=a.out/str(angle);current.out.mkdir(parents=True,exist_ok=True)
        try:
            if angle==0:
                result=zero_case(current,reg)
            else:
                current.request=Path(reg['reader_plan'][0]);current.request_sha=reg['reader_plan'][1]
                def capture(path,v):
                    if path.name=='actual_selected_fixed_amplitude_sources_and_responses.json':
                        output.update(v)
                    else:
                        save(path,v)
                from types import SimpleNamespace
                target=SimpleNamespace(**vars(curve));target.save_summary=capture
                output={}
                curve.shared.held.native.bind(archive.main,curve=target)(current)
                result=output
            short_files(current,result)
            summary[str(angle)]=dict(stage=result['stage'],stationary=result.get('recovered_stationary_controls',[]),
                                     remaining=result.get('remaining_controls'),index='original_material_control_index.json')
        except Exception as exc:
            import traceback
            summary[str(angle)]=dict(exception=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-2400:])
        save(a.out/'H010_two_fixed_angle_archive_readback.json',summary)
    require(all('exception' not in record for record in summary.values()),'One or more independent archives lack a complete readback')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('grid-dir','out','request'):parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    main(parser.parse_args())
