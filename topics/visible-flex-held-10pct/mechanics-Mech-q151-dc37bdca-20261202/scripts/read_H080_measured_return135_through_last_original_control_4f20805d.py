"""Recover the measured H.8 F5 return, comparing only source-stationary controls in the original archive."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive

require=archive.require
VALUES=dict(C_mm='C_mm',total_J='total_J',membrane_J='membrane_J',bending_J='bending_J',
            torque_Nm='torque_Nm',membrane_peak_abs='quadrature_mid_abs',
            exterior_peak_abs='quadrature_exterior_abs',interior_peak_abs='quadrature_interior_abs',
            maximum_surface_abs='maximum_surface_abs')


def registered(spec):
    return archive.original(archive.BASE/spec[0],spec[1])


def digest(values):
    return hashlib.sha256(np.ascontiguousarray(values,dtype='<f8').tobytes()).hexdigest()


def stored(z,name,expected=None):
    require(not Path(name).is_absolute() and '..' not in Path(name).parts,'Unexpected source path')
    raw=z.read(name)
    checksum=archive.digest(raw)
    require(expected is None or checksum==expected,'Different recorded original '+name)
    return raw,dict(member=name,bytes=len(raw),sha256=checksum)


def numerical(z,rec,node):
    field=rec['field']
    raw,info=stored(z,field['member'],field['npz_sha256'])
    with np.load(io.BytesIO(raw),allow_pickle=False) as data:
        x=data['x']
        require(x.shape==(3009,) and np.isfinite(x).all() and str(data['contract'])==node and
                digest(x)==field['x_sha256'],'Different displacement or point owner')
    checked={}
    for source in ('G3','G5'):
        force=rec.get(source+'_force')
        if force is None:
            continue
        require(force['contract']==node and force['x_sha256']==field['x_sha256'],'Different force owner')
        blob,descriptor=stored(z,force['member'],force['npz_sha256'])
        with np.load(io.BytesIO(blob),allow_pickle=False) as data:
            require(data.files==['g'] and data['g'].shape==(3009,) and np.isfinite(data['g']).all() and
                    digest(data['g'])==force['g_payload_sha256'],'Different original full material gradient')
        checked[source]=dict(descriptor,payload=force['g_payload_sha256'])
    return dict(field=field,verified_field_bytes=info['bytes'],forces=checked)


def retained_state(z,folder,parent,hist):
    prefix=folder+'/'
    names=set(z.namelist())
    result={}
    for member in ('progress.json','point_result.json','corrector_resume_cache.json','corrector_resume_cache_use.json'):
        if prefix+member not in names:
            continue
        raw,entry=stored(z,prefix+member)
        doc=json.loads(raw)
        if member in ('progress.json','point_result.json'):
            require(doc['actual_previous_parent']==parent,'Stopped field has a different predecessor')
            key='node_contract' if member=='point_result.json' else 'contract'
            if member=='point_result.json':
                require(doc['contract']==hist,'Different stopped history')
            entry.update(node=doc[key],numeric=numerical(z,doc,doc[key]),stage=doc.get('status',doc.get('G3_status')),
                         G3_inf=(doc.get('G3') or {}).get('projected_inf'),G5_inf=(doc.get('G5') or {}).get('projected_inf'))
            if 'sample_witness' in doc:
                w=doc['sample_witness']
                _,entry['sample_witness']=stored(z,w['file'],w['sha256'])
        elif member=='corrector_resume_cache.json':
            pay=doc['array']
            blob,numeric=stored(z,prefix+pay['name'],pay['sha256'])
            with np.load(io.BytesIO(blob),allow_pickle=False) as data:
                require(data['gradient'].shape==(3009,) and np.isfinite(data['gradient']).all() and
                        digest(data['gradient'])==pay['gradient_sha256'],'Different saved optimizer gradient')
                if doc['has_BFGS_inverse']:
                    dim=doc['owner']['reduced_dimension']
                    require(data['inverse'].shape==(dim,dim) and np.isfinite(data['inverse']).all() and
                            digest(data['inverse'])==pay['inverse_sha256'],'Different saved optimizer inverse')
            entry.update(owner=doc['owner'],iteration=doc['iteration'],array=numeric,
                         gradient_sha256=pay['gradient_sha256'],inverse_sha256=pay['inverse_sha256'])
        result[member]=entry
    return result


def collect(z,p,previous,src,out):
    names=set(z.namelist())
    require(len(names)==len(z.namelist()),'Duplicate numerical archive member')
    raw,ident=stored(z,'history_identity.json',p['history_identity_sha256'])
    identity=json.loads(raw)
    degrees=[5*min(i,72-i) for i in range(73)]
    require(identity['expected_degrees']==degrees and identity['contract']==p['history_contract'] and
            identity['h_mm']==.8 and src['h_mm']==.8 and src['stationarity_gate']==2e-5 and
            src['degrees']==degrees,'Different F5 control schedule')
    raw,table=stored(z,'phase_history.csv')
    require(raw.startswith(previous),'The 45 previously accepted controls changed')
    rows=list(csv.DictReader(io.StringIO(raw.decode('utf8'),newline='')))
    require(45<=len(rows)<=73,'Unexpected history length')
    (out/'H080_original_measured_phase_history.csv').write_bytes(raw)
    summary_raw,summary_source=stored(z,'path_summary.json')
    summary=json.loads(summary_raw)
    require(summary['contract']==identity['contract'] and summary['expected_degrees']==degrees and
            summary['completed_points']==len(summary['actual_rows'])==len(rows) and
            summary['full_control_history_complete']==(len(rows)==73),'Inconsistent original history summary')
    parent=None
    added=[]
    comparisons=[]
    exceptions=[]
    for i,row in enumerate(rows):
        require(float(row['degree'])==degrees[i] and int(row['index'])==i and row['leg']==('out' if i<=36 else 'return')
                and row['source_stationarity_both']=='True','Different control, history leg or source qualification')
        if i<44:
            continue
        key=row['document']
        require(key==f'points/cycle_{i:03d}/point_result.json','Changed physical point path')
        body,entry=stored(z,key,row['document_sha256'])
        d=json.loads(body)
        require(d['contract']==identity['contract'] and d['index']==i and d['degree']==degrees[i]
                and d['h_mm']==.8 and d['size']=='H150' and d['n_coeff']==3009 and d['source_stationarity_both']
                and d['same_fixed_material_dictionary_for_every_control'],'Different source-stationary field')
        if i==44:
            require(entry['sha256']==p['last_original_sha256'],'Different incoming return at 140 degrees')
        else:
            require(d['actual_previous_parent']==parent,'Return field has a different chronological predecessor')
        require(all(float(row[metric])==d['G5'][source_key] for metric,source_key in VALUES.items()),
                'Published observables and original G5 disagree')
        owner=dict(index=i,degree=d['degree'],field=d['field'],node_contract=d['node_contract'],document_sha256=entry['sha256'])
        if i==44:
            parent=owner
            continue
        field=numerical(z,d,d['node_contract'])
        require(set(field['forces'])=={'G3','G5'} and
                all(d[tag]['stationarity_gate']==2e-5 and d[tag]['stationarity_pass'] and d[tag]['constraint_pose_pass']
                    for tag in ('G3','G5')),'Incomplete field gradients or source stationarity')
        point=dict(index=i,degree=d['degree'],node_contract=d['node_contract'],source=entry,parent=parent['document_sha256'],
                   G3_inf=d['G3']['projected_inf'],G5_inf=d['G5']['projected_inf'],**field)
        if i==45:
            method=d.get('return_face_source',{})
            require(method.get('stopped_document')==p['original_stopped_sha256'],'Different returning boundary correction')
            point['return_boundary']=method
        added.append(point)
        for metric,trial in d['source_quadrature']['all_observables'].items():
            if not trial['passes_fine_2pct']:
                exceptions.append(dict(index=i,degree=d['degree'],observable=metric,**trial))
        parent=owner

    for r in rows[37:]:
        i=int(r['index'])
        former=rows[72-i]
        require(former['degree']==r['degree'],'Different return comparison angles')
        for key in VALUES:
            u,v=float(former[key]),float(r[key])
            delta=abs(v-u)
            relative=delta/abs(u) if u else None
            comparisons.append(dict(index=i,degree=degrees[i],quantity=key,outgoing=u,returning=v,absolute_difference=delta,
                                    relative_to_abs_outgoing=relative,within_2pct=relative<=.02 if u else delta==0))
    with (out/'H080_actual_outgoing_return_comparisons.csv').open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(comparisons[0]))
        writer.writeheader()
        writer.writerows(comparisons)
    def work(segment):
        return sum(.5*(float(x['torque_Nm'])+float(y['torque_Nm']))*np.deg2rad(float(y['degree'])-float(x['degree']))
                   for x,y in zip(segment,segment[1:]))
    completed=len(rows)==73
    result=dict(status=summary['status'],accepted_rows=len(rows),originally_received=45,planned_rows=73,
                cycle_complete=completed,actual_last_control=parent,source_stationarity_gate=2e-5,
                source_identity=ident,source_csv=table,source_summary=summary_source,producer=p['archive_sha256'],
                exceptions_on_new_sources=exceptions,compared_out_return=len(comparisons),within_2pct=sum(r['within_2pct'] for r in comparisons),
                outgoing_work_J=work(rows[:37]),actual_return_work_J=work(rows[36:]),cycle_work_J=None,
                measured_maximum_absolute={metric:max(abs(float(r[metric])) for r in rows) for metric in VALUES},
                terminal=None,next_control=None)
    if completed:
        result.update(cycle_work_J=work(rows),terminal=dict(angle=degrees[-1],C_mm=float(rows[-1]['C_mm']),
            C_over_C0=float(rows[-1]['C_over_C0']),total_J=float(rows[-1]['total_J']),
            terminal_minus_initial_total_J=float(rows[-1]['total_J'])-float(rows[0]['total_J'])))
    else:
        i=len(rows)
        result['next_control']=dict(index=i,degree=degrees[i],original_stop=summary.get('stop'),
                                   files=retained_state(z,f'points/cycle_{i:03d}',parent,identity['contract']))
    archive.save(out/'H080_new_return_field_sources.json',added)
    for filename in ('prior_return135_trial.json','return_face_135/candidate_trials.json',
                     'return_face_135/returned_boundary_controls.json','incomplete.json'):
        if filename in names:
            _,descriptor=stored(z,filename)
            result.setdefault('other_originals',[]).append(descriptor)
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--grid-dir',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    p=json.loads(registered([a.registration,a.sha256]))
    src=json.loads(registered(p['producer_request']))
    registered(p['producer_entry'])
    registered(p['archive_reader'])
    reg=json.loads(registered(p['incoming_registration']))
    previous=registered(p['incoming_history'])
    require(len(previous)==reg['members']['phase_history.csv'][0] and
            p['incoming_history'][1]==reg['members']['phase_history.csv'][1] and reg['h_mm']==.8 and
            reg['stopped_index']==45 and reg['contract']==p['history_contract'],'Different original prefix')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path=Path(folder)/'original.zip'
        archive.archive_download(p,path)
        with ZipFile(path) as z:
            result=collect(z,p,previous,src,a.out)
    archive.save(a.out/'H080_actual_45_to_last_return_status.json',result)
    print(json.dumps({k:result[k] for k in ('status','accepted_rows','cycle_complete','cycle_work_J','terminal')},
                     allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
